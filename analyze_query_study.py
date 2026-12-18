"""Recompute the paired study from saved answers and blinded grader receipts, offline."""
from collections import Counter
from hashlib import sha256
from math import ceil, comb
from statistics import median, mean
from query_study import (ARMS, OLD, OUT, ROOT, SUITE, judge_input, pack, STATE, TOKENIZER_SHA,
                         read, save, signature, trace_path, price, verify, digest, build, SYSTEM)
from tokenizers import Tokenizer
import json
import re

def account(paths):
    rows=[read(p) for p in paths]
    return {'attempts':len(rows),'receipts':sum('usage' in r for r in rows),
            'peak_or_reserve_cny':sum(r.get('peak_cny',r['reserve_cny']) for r in rows)}

def summarize(records):
    ret={}
    for phase in ('primary','repeat'):
        ret[phase]={}
        for arm in ARMS:
            a={}
            for kind in ['all','single','multi','unanswerable']:
                group=[r for r in records if (phase,arm)==(r['phase'],r['arm']) and kind in ('all',r['type'])]
                if not group:continue
                ev=[r['evidence'] for r in group if r['evidence'] is not None]
                times=sorted(r['online_ms'] for r in group)
                a[kind]={'n':len(group),'evidence_n':len(ev),'evidence':sum(ev),
                         'content':sum(r['content'] for r in group),'strict':sum(r['strict'] for r in group),
                         'fallback':sum(r['fallback'] for r in group),'complete':sum(r['complete'] for r in group),
                         'actual_two_queries':sum(len(r['queries'])==2 for r in group),
                         'avg_passages':mean(r['passages'] for r in group),'p50_s':median(times)/1000,
                         'p95_s':times[ceil(len(times)*.95)-1]/1000,
                         'peak_cny':sum(r['peak_cny'] for r in group)}
            ret[phase][arm]=a
    return ret

def paired(records,phase,metric,a,b):
    subset={ (r['id'],r['arm']):r[metric] for r in records if r['phase']==phase and r['type']=='multi'}
    ids=sorted(set(k[0] for k in subset))
    gain=[i for i in ids if not subset[i,a] and subset[i,b]]
    loss=[i for i in ids if subset[i,a] and not subset[i,b]]
    n=len(gain)+len(loss)
    p=min(1,2*sum(comb(n,k) for k in range(min(len(gain),len(loss))+1))/2**n)
    return {'gains':gain,'losses':loss,'net_pp':100*(len(gain)-len(loss))/len(ids),'exact_p':p}

def assess():
    verify()
    tok=Tokenizer.from_file(str(ROOT/'.cache/deepseek-tokenizer.json'));db=build()[0]
    cfg=read(OUT/'config.json')
    assert cfg['source']==digest(ROOT/'query_study.py') and cfg['protocol']==digest(OUT/'protocol.md')
    for filename, checksum in read(OLD/'artifacts.sha256.json').items():
        assert digest(OLD/filename)==checksum
    records=[]
    for q in read(SUITE/'gold.json'):
        for phase in (['primary','repeat'] if q['type']=='multi' else ['primary']):
            for arm in ARMS:
                path=trace_path(phase,arm,q['id']);r=read(path)
                assert q['question']==r['question']
                qs=r.get('queries',[q['question']]);ps,ev,ranks=pack(db,tok,qs)
                assert ps==r['passages'] and len(ps)<=5 and sum(map(len,ranks))<=5 and r['evidence_tokens']<=3000
                if arm=='rewrite':assert len(qs)==1
                assert r['evidence_tokens']==len(tok.encode(ev,add_special_tokens=False).ids)
                if 'raw_candidates' in r:assert ranks==r['raw_candidates']
                calls=[read(OUT/'calls'/(s+'.json')) for s in r.get('calls',[])]
                payload=calls[-1]['payload'] if calls else r['payload']
                assert payload['messages']==[{'role':'system','content':SYSTEM},{'role':'user','content':f"Question: {q['question']}\n\nDocumentation:\n{ev}"}]
                assert payload['temperature']==0 and payload['max_tokens']==350
                if calls and r.get('complete'):
                    assert calls[-1].get('finish')=='stop' and calls[-1]['text']==r['answer']
                if calls and arm!='raw':
                    assert calls[0]['payload']['messages'][1]['content']==q['question']
                facts=q['required_facts']
                hits=[any(p['file']==s['file'] and p['start']<=s['start']<=s['end']<=p['end'] for s in f['evidence'] for p in ps) for f in facts]
                grader_key=signature(judge_input(q,r)[0])
                g=read(OUT/'grades'/(grader_key+'.json'))
                gc=read(OUT/'calls'/(g['calls'][-1]+'.json'))
                assert gc['payload']['messages'][1]['content']==judge_input(q,r)[0]
                assert len(g['facts'])==max(len(facts),1)
                cites=set(re.findall(r'\bE\d+\b',r['answer']))
                valid_cites=cites<={p['label'] for p in ps} and (bool(cites) or not facts)
                complete=r.get('complete',True)
                content=complete and all(g['facts']) and not g['material_error']
                strict=content and valid_cites and g['citations_support']
                cost=sum(c.get('peak_cny',c['reserve_cny']) for c in calls) if calls else price(r['usage'],'deepseek-flash')
                records.append({'phase':phase,'arm':arm,'id':q['id'],'type':q['type'],'queries':qs,
                             'evidence':all(hits) if hits else None,'fact_evidence':hits,'content':content,
                             'strict':strict,'complete':complete,'fallback':r.get('plan_fallback',False),
                             'judge_reason':g['reason'],'judge_facts':g['facts'],'judge_citations_support':g['citations_support'],
                             'judge_file':str((OUT/'grades'/(grader_key+'.json')).relative_to(ROOT)),
                             'trace':str(path.relative_to(ROOT)),'passages':len(ps),'peak_cny':cost,'online_ms':r['online_ms']})
    assert len(records)==252
    totals=summarize(records)
    pairs={ph:{met:{a+'_to_'+b: paired(records,ph,met,a,b) for a,b in [('raw','rewrite'),('raw','decompose'),('rewrite','decompose')]} for met in ('evidence','content','strict')} for ph in ('primary','repeat')}
    past=read(OLD/'summary.json')
    budget={'historical_bound':past['peak_price_estimate_cny']+past['unreceipted_reserve_cny'],
            'superseded':account((ROOT/'runs/query-study-v1/calls').glob('*.json'))}
    for stage in ('dev','primary','repeat','judge'):
        budget[stage]=account((OUT/'calls').glob(stage+'-*.json'))
    budget['project_upper_cny']=budget['historical_bound']+sum(v['peak_or_reserve_cny'] for v in budget.values() if isinstance(v,dict))
    save(OUT/'paired-results.json',records)
    assert budget['project_upper_cny']<=20
    provider=Counter()
    for file in (OUT/'calls').glob('*.json'):
        c=read(file)
        if 'usage' in c:provider[(c['model'],c['fingerprint'])]+=1
    save(OUT/'summary.json',{'metrics':totals,'paired_multi':pairs,'budget':budget,
                             'provider_fingerprints':[{'model':k[0],'fingerprint':k[1],'responses':v} for k,v in provider.items()]})
    return totals,pairs,budget,records

if __name__=='__main__':
    totals,pairs,budget,_=assess()
    for phase,arms in totals.items():
        for arm,a in arms.items():
            print(phase,arm,{k:(v['n'],v['evidence'],v['content'],v['strict']) for k,v in a.items()})
    print(json.dumps(budget,indent=2))
