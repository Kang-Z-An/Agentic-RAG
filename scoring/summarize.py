
"""Build the six final rows exclusively from archived pipelines and validated audits."""
import csv, math, re
from statistics import median
from audit import BASE, SRC, RUN, CALL, read, dump, price, PRO, ARMS, Counter, primary, signature, verify
from results_table import results,receipts
from replay import assemble
from span_flow import summarize as flow
NAMES=['Direct BM25','Whole rewrite','Split BM25','Split + fusion','Split + review','Review + citation edit']
def save(name,rows):
    with (BASE/name).open('w',encoding='utf-8',newline='') as fp:
        wr=csv.DictWriter(fp,fieldnames=list(rows[0]),lineterminator='\n')
        wr.writeheader()
        wr.writerows(rows)
def budget(m):
    calls=[read(f) for f in sorted(CALL.glob('*.json'))]
    live=[c for c in calls if 'usage' in c]
    reserve=sum(c['reserve_cny'] for c in calls if 'usage' not in c)
    actual=sum(price(c['usage'],PRO) for c in live)
    assert abs(m.cost-reserve-actual)<1e-7 and m.prev+m.cost<=m.cap
    assert all(c.get('error') in ('URL gaierror 8','TimeoutError') for c in calls if 'usage' not in c)
    assert all(c.get('fingerprint')=='d400d062347a13495558bb956f2a0a0c' and c['model']==PRO
               and c['payload']['temperature']==0 and c['payload']['thinking']==dict(type='disabled')
               and c['peak_cny']<=c['reserve_cny'] for c in live)
    assert len({c['response_id'] for c in live})==len(live)
    b=dict(grader=PRO,grader_fingerprint=live[0]['fingerprint'],start_utc=min(c['sent'] for c in live),
           last_sent_utc=max(c['sent'] for c in live),responses=len(live),
           qa_responses=sum(c['task'].startswith('qa-') for c in live),
           citation_responses=sum(not c['task'].startswith('qa-') for c in live),
           usage_peak_cny=round(actual,8),reserve_no_usage_cny=round(reserve,8),
           no_usage=[{k:c[k] for k in ('task','error','reserve_cny')} for c in calls if 'usage' not in c],
           supplement_upper_cny=round(m.cost,8),previous_upper_cny=round(m.prev,8),
           project_upper_cny=round(m.cost+m.prev,8),cap_cny=m.cap,remaining_cny=round(m.cap-m.prev-m.cost,8))
    dump(BASE/'budget.json',b)
    print(b)
def summary(m):
    v=verify()
    old=results()
    assert list(csv.DictReader((SRC/'ablation.csv').open()))==[{k:str(x) for k,x in r.items()} for r in old]
    assert flow()==(SRC/'span_flow.csv').read_text()
    original_flow=list(csv.DictReader((SRC/'span_flow.csv').open()))
    answers=assemble()['cases']
    cc=read(BASE/'cite_checked.json')
    by={(r['arm'],r['id']):r for r in cc}
    edits={r['id']:r for r in read(BASE/'qa_checked.json')}
    assert len(by)==len(cc)==360 and len(edits)==len(answers)==60
    main={(r['arm'],r['id']):r for r in primary()}
    fu={r['id']:r['hybrid'] for r in read(RUN/'fusion-v1/pairs.json') if r['phase']=='primary'}
    rev={r['id']:r for r in read(RUN/'review-v1/pairs.json') if r['phase']=='primary'}
    assert len(rev)==len(fu)==60
    transitions=Counter()
    detail=[];table=[];fields=('correct','wrong','missing','unavailable','exempt')
    for arm,name,base,spans in zip(ARMS,NAMES,old,original_flow):
        group=[]
        for i in sorted(answers,key=lambda x:('SMU'.index(x[0]),x)):
            qa=edits[i]; row=by[arm,i]; units=row['units']
            a=answers[i]['arms']['citation' if arm=='edit' else arm]
            assert row['answer_sha256']==signature(a['answer'])
            if arm in ARMS[:3]:
                q=main[arm,i]
                strict=q['strict']
                g=q['complete'] and q['judge_citations_support']
                ms=q['online_ms']
            elif arm=='fusion':
                q=fu[i];strict=q['strict'];g=q['complete'] and q['citation_support'];ms=q['online_ms']
            else:
                q=qa['after' if arm=='edit' else 'before']
                strict=q['strict'];g=q['supported']
                ms=rev[i]['pipeline_ms']
                if arm=='edit':
                    c=read(RUN/'citation-v2/primary'/(i+'.json'))
                    ms+=sum(r['latency_ms'] for r in receipts('citation-v2',[x for x in c['calls'] if '-edit-' in x]))
                    assert by['review',i]['blinded_sha256']==row['blinded_sha256']
                    assert (qa['source'].startswith('original-'))==(c['before']==c['after'])
                    for e1,e2 in zip(by['review',i]['units'],units):
                        assert e1['text']==e2['text'] and e1['reference']==e2['reference']
                        transitions[e1['verdict'],e2['verdict']]+=1
            labels=set(re.findall(r'\bE\d+\b',a['answer']))
            valid=labels<={'E'+str(j+1) for j in range(len(a['passages']))} and (bool(labels) or i[0]=='U')
            g=bool(g and valid)
            assert not strict or g
            assert strict==a['strict'] and round(ms/1000,2)==a['time']
            assert len(a['passages'])<=5 and ms>0
            counts=Counter(x['verdict'] for x in units)
            assert set(counts)<=set(fields)
            group.append(dict(pipeline=name,id=i,strict=int(strict),grounded=int(g),online_ms=ms,
                              units=len(units),supportable=sum(counts[k] for k in fields[:3]),
                              **{k:counts[k] for k in fields}))
        assert len(group)==60
        detail.extend(group)
        totals={k:sum(r[k] for r in group) for k in ('strict','grounded','units','supportable')+fields}
        rates=[sum(x['strict'] for x in group if x['id'][0]==l) for l in 'SMU']
        ts=sorted(x['online_ms']/1000 for x in group)
        assert (f'{median(ts):.2f}',f'{ts[math.ceil(.95*len(ts))-1]:.2f}')==(base['p50_s'],base['p95_s'])
        r={k:v for k,v in base.items() if k not in ('correct','supportable','cite_pct')}
        assert (base['correct'],base['supportable'])==(totals['correct'],totals['supportable'])
        assert (r['strict_of_60'],r['grounded_of_60'],r['cross_strict_of_24'])==(totals['strict'],totals['grounded'],rates[1])
        assert rates==[int(spans[f]) for f in ('qa_S24','qa_M24','qa_U12')]
        r.update(strict_of_60=totals['strict'],grounded_of_60=totals['grounded'],cross_strict_of_24=rates[1])
        r.update(pipeline=name,cite_pct=f"{100*totals['correct']/totals['supportable']:.1f}",
                 **{k:totals[k] for k in ('correct','supportable','wrong','missing','unavailable','exempt','units')},
                 single_strict_of_24=rates[0],abstain_strict_of_12=rates[2],cross_cited_of_24=int(spans['cited_M24']))
        assert 'NA' not in r.values()
        table.append(r)
        print(name,totals['strict'],totals['grounded'],r['cite_pct'],totals['correct'],totals['supportable'],r['p50_s'],rates)
    costs=read(RUN/'citation-v2/summary.json')['origins']
    assert transitions==Counter({(k,b):v for k,old in costs.items() for b,v in old['after'].items()})
    changed=[k for k,r in edits.items() if not r['source'].startswith('original-')]
    assert len(changed)==13
    dump(BASE/'verification.json',dict(suite=v,distinct_pairs=len(by),qa_regraded=changed,
         strict_changed=[i for i,r in edits.items() if r['before']['strict']!=r['after']['strict']],
         grounded_changed=[i for i,r in edits.items() if r['before']['supported']!=r['after']['supported']],
         transitions={a+' -> '+b:n for (a,b),n in sorted(transitions.items())}))
    budget(m)
    save('metrics.csv',table)
    save('per_question.csv',detail)
    save('poster_table.csv',[{k:r[k] for k in ('pipeline','strict_of_60','grounded_of_60','cite_pct','correct','supportable','p50_s','p95_s')} for r in table])
