"""Recompute report rows from per-question paired outcomes and individual API receipts."""
import argparse
import csv
import json
import math
from pathlib import Path
import re
from statistics import median
from scoring.verify import verdict
import sys

ROOT = Path(__file__).resolve().parent
RUN = ROOT / "runs"


def read(p):
    return json.loads(p.read_text())


def receipts(stage, tags):
    return [read(RUN / stage / 'calls' / (tag + '.json')) for tag in tags]


def charge(records):
    return sum(r.get('peak_cny', r['reserve_cny']) for r in records)


def grounded(trace, complete, supported, question_type):
    cited = set(re.findall(r'\bE\d+\b', trace['answer']))
    allowed = {p['label'] for p in trace['passages']}
    return complete and supported and cited <= allowed and (bool(cited) or question_type == 'unanswerable')


ARMS=('raw','rewrite','decompose','fusion','review','edit')

def records():
    grades={r['id']:r for r in read(ROOT/'scoring/qa_checked.json')}
    audit={(r['arm'],r['id']):r for r in read(ROOT/'scoring/cite_checked.json')}
    assert len(grades)==60 and len(audit)==360
    qstage, fstage, rstage, cstage = 'query-study-v2', 'fusion-v1', 'review-v1', 'citation-v2'
    data = {k: [] for k in ('Direct BM25', 'Whole rewrite', 'Decomposition', 'Decomp. + fusion', 'Decomp. + review', 'Review + citation edit')}
    for row in read(RUN / qstage / 'paired-results.json'):
        if row['phase'] != 'primary':
            continue
        key = {'raw':'Direct BM25', 'rewrite':'Whole rewrite', 'decompose':'Decomposition'}[row['arm']]
        row['grounded'] = grounded(read(ROOT/row['trace']), row['complete'], row['judge_citations_support'], row['type'])
        data[key].append(row)
    review = {r['id']:r for r in read(RUN / rstage / 'pairs.json') if r['phase']=='primary'}
    fusion = {r['id']:r for r in read(RUN / fstage / 'pairs.json') if r['phase']=='primary'}
    for r in data['Decomposition']:
        i = r['id']
        control = read(RUN / qstage / 'primary/decompose' / (i+'.json'))
        hybrid = read(RUN / fstage / 'primary' / (i+'.json'))
        plan = receipts(qstage,[t for t in control['calls'] if '-plan-' in t])
        ans = receipts(qstage if hybrid['reused'] else fstage,hybrid['answer_receipts'])
        fr = fusion[i]['hybrid']
        support = grounded(hybrid, fr['complete'], fr['citation_support'], r['type'])
        data['Decomp. + fusion'].append(dict(r,strict=fr['strict'],grounded=support,evidence=fr['evidence'],online_ms=fr['online_ms'],peak_cny=charge(plan+ans)))
        rev = review[i]
        assert rev['before']['supported'] == r['grounded']
        row = dict(r,strict=rev['after']['strict'],grounded=rev['after']['supported'],online_ms=rev['pipeline_ms'],peak_cny=r['peak_cny']+rev['added_peak_cny'])
        data['Decomp. + review'].append(row)
        cr = read(RUN / cstage / 'primary' / (i+'.json'))
        edit = receipts(cstage,[t for t in cr['calls'] if '-edit-' in t])
        assert edit and grades[i]['before']['strict']==row['strict']
        assert grades[i]['before']['supported']==row['grounded']
        grade=grades[i]['after']
        assert (cr['before']==cr['after'])==grades[i]['source'].startswith('original-')
        data['Review + citation edit'].append(dict(row,strict=grade["strict"],grounded=grade["supported"],online_ms=row['online_ms']+sum(x['latency_ms'] for x in edit),peak_cny=row['peak_cny']+charge(edit)))
    for arm,subset in zip(ARMS,data.values()):
        for row in subset:
            sample=audit[arm,row['id']]
            units=sample['units']
            ids=[set(u['cited']) for u in units]
            labels=[verdict(u['reference'],ids) for u in units]
            assert labels==[u['verdict'] for u in units]
            row['correct']=labels.count('correct')
            row['supportable']=sum(x in ('correct','missing','wrong') for x in labels)
            assert isinstance(row['strict'],bool) and isinstance(row['grounded'],bool)
            assert not row['strict'] or row['grounded']
    return data

def results():
    rows=[]
    for name, subset in records().items():
        assert len({r['id'] for r in subset})==len(subset)==60
        multi=[r for r in subset if r['type']=='multi']
        assert len(multi)==24
        times=sorted(r['online_ms']/1000 for r in subset)
        good=sum(r['correct'] for r in subset)
        possible=sum(r['supportable'] for r in subset)
        rows.append({'configuration':name,'strict_of_60':sum(r['strict'] for r in subset),
                     'grounded_of_60':sum(r['grounded'] for r in subset),
                     'correct':good,'supportable':possible,'cite_pct':f'{100*good/possible:.1f}',
                     'cross_strict_of_24':sum(r['strict'] for r in multi),
                     'cross_evidence_of_24':sum(r['evidence'] for r in multi),
                     'p50_s':f'{median(times):.2f}','p95_s':f'{times[math.ceil(.95*len(times))-1]:.2f}',
                     'online_peak_cny_60':f"{sum(r['peak_cny'] for r in subset):.3f}"})
    return rows


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true',help='Compare rows to the submitted table')
    args=parser.parse_args()
    rows=results()
    if args.check:
        with (ROOT/'ablation.csv').open() as file:
            assert list(csv.DictReader(file))==[{k:str(v) for k,v in r.items()} for r in rows]
    from span_flow import summarize
    flow=list(csv.DictReader(summarize().splitlines()))
    if args.check:
        with (ROOT/'span_flow.csv').open() as file:
            assert flow==list(csv.DictReader(file))
    keys=list(rows[0])
    keys.insert(keys.index('p50_s'), 'cross_cited_of_24')
    for row,extra in zip(rows,flow):
        assert row['configuration']==extra['configuration']
        row['cross_cited_of_24']=extra['cited_M24']
    if args.check:
        with (ROOT/'scoring/metrics.csv').open() as f:
            reported=list(csv.DictReader(f))
        assert len(reported)==len(rows)==6
        for row,report in zip(rows,reported):
            assert all(str(v)==report[k] for k,v in row.items())
    writer=csv.DictWriter(sys.stdout,fieldnames=keys,lineterminator='\n')
    writer.writeheader()
    writer.writerows(rows)
