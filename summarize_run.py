"""Analyze cached outputs offline without replaying any provider calls."""
import json
import re
from collections import Counter
from math import ceil
from pathlib import Path
from statistics import median
from baseline import ROOT
from verify_suite import SUITE,verify

RUN = ROOT/'runs/bm25-flash-v1'

def main():
    audit=verify()
    gold=json.loads((SUITE/'gold.json').read_text())
    reviews=json.loads((RUN/'content-review.json').read_text())
    stats={}; data=[]
    for q in gold:
        r=json.loads((RUN/'test'/(q['id']+'.json')).read_text())
        assert q['question']==r['question'] and r['finish_reason']=='stop' and r['answer'].strip()
        ps=r['passages']
        assert len(ps)<=5 and r['evidence_tokens']<=3000
        labels={p['label'] for p in ps}
        cites=set(re.findall(r'\bE\d+\b',r['answer']))
        def covered(sp):
            return any(p['file']==sp['file'] and p['start']<=sp['start'] and p['end']>=sp['end'] for p in ps)
        facts=[any(covered(s) for s in f['evidence']) for f in q['required_facts']]
        data.append({'id':q['id'],'type':q['type'],'all_reference_evidence':all(facts) if facts else None,
                     'full_span_for_each_fact':facts,'out_of_range_references':sorted(cites-labels),
                     'cites_any_passage':bool(cites),'online_ms':r['online_ms'],
                     'content_review':reviews[q['id']]['decision']})
    for name in ('single','multi','unanswerable'):
        group=[x for x in data if x['type']==name]
        stats[name]={'n':len(group),'all_evidence':sum(x['all_reference_evidence'] is True for x in group) if name!='unanswerable' else None,
                     'content_review': dict(Counter(x['content_review'] for x in group))}
    outputs=[json.loads(p.read_text()) for split in ('dev','test') for p in (RUN/split).glob('*.json')]
    latency=sorted(r['online_ms'] for r in data)
    units=Counter()
    for r in outputs:
        u=r['usage'];units.update({k:u[k] for k in ('prompt_cache_hit_tokens','prompt_cache_miss_tokens','completion_tokens')})
    # Conservative peak tariff. Receipts do not necessarily report a currency charge.
    rated=(units['prompt_cache_hit_tokens']*.04+units['prompt_cache_miss_tokens']*2+units['completion_tokens']*8)/1e6
    attempts=[json.loads(p.read_text()) for p in (RUN/'attempts').glob('*.json')]
    unmatched=sum(a['reserve_cny'] for a in attempts if (a['id'],a['start_utc']) not in {(r['id'],r['started_utc']) for r in outputs})
    report={'suite_validation':audit,'by_type':stats,'stored_dev_and_test':len(outputs),'attempts':len(attempts),
            'out_of_range_citations':sum(bool(x['out_of_range_references']) for x in data),
            'p50_ms':median(latency),'p95_ms':latency[ceil(len(latency)*.95)-1],
            'usage_with_receipts':dict(units),'peak_price_estimate_cny':rated,'unreceipted_reserve_cny':unmatched,
            'model_ids':sorted({r['served_model'] for r in outputs}),'items':data}
    (RUN/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k!='items'},indent=2))
if __name__=='__main__':main()
