"""Build a standalone, read-only replay of the sixty archived primary cases."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
from results_table import read, ROOT, RUN, records

HERE=ROOT/'docs'
def assemble():
    measured={arm:{r['id']:r for r in rows} for arm,rows in
              zip(('raw','rewrite','decompose','fusion','review','citation'),records().values())}
    post={r['id']:r for r in read(ROOT/'scoring/qa_checked.json')}
    hashes={('citation' if r['arm']=='edit' else r['arm'],r['id']):r['answer_sha256']
            for r in read(ROOT/'scoring/cite_checked.json')}
    gold=read(ROOT/'evaluation/v1/gold.json')
    queries={(r['id'],r['arm']):r for r in read(RUN/'query-study-v2/paired-results.json') if r['phase']=='primary'}
    review={r['id']:r for r in read(RUN/'review-v1/pairs.json') if r['phase']=='primary'}
    fusion={r['id']:r for r in read(RUN/'fusion-v1/pairs.json') if r['phase']=='primary'}
    raw={p.name:p.read_text().splitlines() for p in (ROOT/'pilots/sklearn-v1/raw').rglob('*.rst')}
    docs={}
    cases={}
    def document(p):
        lines=raw[p['file']][p['start']-1:p['end']]
        assert '\n'.join(lines).strip()==p['body'].strip()
        d=dict(file=p['file'],start=p['start'],end=p['end'],lines=lines,url=p['url'])
        k=p['file']+str(p['start'])
        assert docs.setdefault(k,d)==d
        return k
    def arm(q,trace,terms,score,reason,ms,full):
        keys=[document(p) for p in trace['passages']]
        assert [p['label'] for p in trace['passages']]==['E'+str(j+1) for j in range(len(keys))]
        assert len(keys)<=5
        return dict(terms=terms,passages=keys,answer=trace['answer'],strict=score,
                    reason=reason,time=round(ms/1000,2),full=full if q['required_facts'] else None)
    for q in gold:
        i=q['id']
        arms={}
        for name in ('raw','rewrite','decompose'):
            m=queries[i,name]
            t=read(ROOT/m['trace'])
            arms[name]=arm(q,t,m['queries'],m['strict'],m['judge_reason'],m['online_ms'],m['evidence'])
        f=fusion[i]['hybrid']
        ft=read(ROOT/fusion[i]['hybrid_trace'])
        arms['fusion']=arm(q,ft,ft['queries'],f['strict'],f['reason'],f['online_ms'],f['evidence'])
        rt=read(RUN/'review-v1/primary'/f'{i}.json')
        rr=review[i]
        arms['review']=dict(arms['decompose'],answer=rt['answer'],strict=rr['after']['strict'],
            time=round(rr['pipeline_ms']/1000,2),reason=rr['after']['reason'],route=rt['route'])
        ct=read(RUN/'citation-v2/primary'/f'{i}.json')
        assert ct['before']==rt['answer']
        grade=post[i]['after']
        arms['citation']=dict(arms['review'],answer=ct['after'],strict=grade['strict'],
            time=round(measured['citation'][i]['online_ms']/1000,2),reason=grade['reason'])
        for name,a in arms.items():
            r=measured[name][i]
            assert a['strict']==r['strict'] and a['time']==round(r['online_ms']/1000,2)
            assert sha256(json.dumps(a['answer'],ensure_ascii=False).encode()).hexdigest()==hashes[name,i]
            a.update(grounded=r['grounded'],correct=r['correct'],supportable=r['supportable'])
        cases[i]=dict(question=q['question'],reference=q['reference_answer'],arms=arms,
                      facts=q['required_facts'],missing=q.get('missing_information'))
    assert len(cases)==60
    return dict(cases=cases,docs=docs)

def render():
    data=json.dumps(assemble(),ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c')
    tmpl=(HERE/'replay.template.html').read_text()
    assert tmpl.count('@@DATA@@')==1
    return tmpl.replace('@@DATA@@',data)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--check',action='store_true')
    args=p.parse_args()
    html=render()
    if args.check:
        assert (HERE/'index.html').read_text()==html
    else:
        (HERE/'index.html').write_text(html)
    print('Verified 60 primary cases with 6 pipeline views and versioned source lines.')
