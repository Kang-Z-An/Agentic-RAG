
"""Offline, standard-library-only consistency check for the supplemental tables."""
from collections import Counter
from pathlib import Path
from statistics import median
from hashlib import sha256
import json,csv,math
root=Path(__file__).resolve().parent
def load(name):return json.loads((root/name).read_text(encoding='utf-8'))
def table(name):
    with (root/name).open(encoding='utf-8') as f:return list(csv.DictReader(f))
def verdict(ref,assign):
    who=ref['u']-1
    sufficient=[set(s) for s in ref['sets']]
    relevant=set(ref['also']).union(*sufficient)
    if ref['kind']!='fact':
        assert ref['kind'] in ('exempt','unavailable') and not sufficient
        return ref['kind']
    assert sufficient and all(sufficient)
    def good(ids):
        return ids<=relevant and any(s<=ids for s in sufficient)
    if assign[who]:return 'correct' if good(assign[who]) else 'wrong'
    return 'correct' if any(good(assign[j-1]) for j in ref['share']) else 'missing'
def check():
    assert __debug__, 'Run with assertions enabled.'
    checks=root/'SHA256SUMS'
    if checks.exists():
        for row in checks.read_text().splitlines():
            code,name=row.split('  ',1)
            assert sha256((root/name).read_bytes()).hexdigest()==code, name
    data=load('cite_checked.json')
    assert len(data)==360
    citations={(r['arm'],r['id']):r for r in data}
    qa=load('qa_checked.json')
    assert len(qa)==60 and len({r['id'] for r in qa})==60
    assert sum(not r['source'].startswith('original-') for r in qa)==13
    assert all(r['before'][k]==r['after'][k] for k in ['strict','supported'] for r in qa)
    summary=table('metrics.csv')
    one=table('per_question.csv')
    poster=table('poster_table.csv')
    assert len(summary)==len(poster)==6 and len(one)==360
    for arm,s,p in zip(['raw','rewrite','decompose','fusion','review','edit'],summary,poster):
        assert all(p[k]==s[k] for k in p)
        subs=[x for x in one if x['pipeline']==s['pipeline']]
        assert len(subs)==60 and {x['id'] for x in subs}=={x['id'] for x in qa}
        for row in subs:
            unit=citations[arm,row['id']]['units']
            ids=[set(u['cited']) for u in unit]
            dist=Counter()
            for i,u in enumerate(unit,1):
                assert u['u']==u['reference']['u']==i
                assert verdict(u['reference'],ids)==u['verdict']
                dist[u['verdict']]+=1
            for k in ('correct','wrong','missing','exempt','unavailable'):assert dist[k]==int(row[k])
            assert sum(dist[k] for k in ('correct','wrong','missing'))==int(row['supportable'])
            assert int(row['units'])==len(unit)
            if arm in ('review','edit'):
                q=next(t for t in qa if t['id']==row['id'])['before' if arm=='review' else 'after']
                assert int(row['strict'])==q['strict'] and int(row['grounded'])==q['supported']
        for k in ('correct','wrong','missing','exempt','unavailable','units','supportable','strict','grounded'):
            assert sum(int(x[k]) for x in subs)==int(s[k+('_of_60' if k in ('strict','grounded') else '')])
        assert f"{100*int(s['correct'])/int(s['supportable']):.1f}"==s['cite_pct']
        times=sorted(float(x['online_ms'])/1000 for x in subs)
        assert f'{median(times):.2f}'==s['p50_s'] and f'{times[math.ceil(60*.95)-1]:.2f}'==s['p95_s']
        print(s['pipeline'],s['strict_of_60'],s['grounded_of_60'],s['correct']+'/'+s['supportable'],s['cite_pct'],s['p50_s'])
    b=load('budget.json')
    assert b['project_upper_cny']<=b['cap_cny']<=30
    print('Verified all 360 question/configuration pairs, local citation verdicts and poster rows.')
if __name__=='__main__':check()
