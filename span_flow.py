"""Independent, deterministic reference coverage checks. No semantic model grading."""
from replay import assemble
from results_table import ROOT, results
from io import StringIO
import argparse
import csv
import re

def summarize():
    data=assemble()
    rows=[]
    for key,row in zip(('raw','rewrite','decompose','fusion','review','citation'),results()):
        facts=shown=cited=0
        full=set()
        referenced=set()
        passes=dict(S=0,M=0,U=0)
        for i,q in data['cases'].items():
            a=q['arms'][key]
            assert isinstance(a['strict'],bool)
            passes[i[0]]+=int(a['strict'])
            if not q['facts']:
                continue
            selected=set(re.findall(r'\bE\d+\b',a['answer']))
            hits=[]
            for fact in q['facts']:
                labels={f'E{j}' for j,k in enumerate(a['passages'],1)
                        for p in (data['docs'][k],)
                        for s in fact['evidence'] if p['file']==s['file']
                        and p['start']<=s['start'] and p['end']>=s['end']}
                hits.append(labels)
            facts+=len(hits)
            shown+=sum(bool(x) for x in hits)
            cited+=sum(bool(x & selected) for x in hits)
            assert all(hits)==a['full']
            if i.startswith('M'):
                if all(hits):
                    full.add(i)
                if all(x & selected for x in hits):
                    referenced.add(i)
        assert facts==76 and len(full)==row['cross_evidence_of_24']
        assert sum(passes.values())==row['strict_of_60'] and passes['M']==row['cross_strict_of_24']
        rows.append(dict(configuration=row['configuration'],qa_S24=passes['S'],qa_M24=passes['M'],
                         qa_U12=passes['U'],facts_in_context_of_76=shown,facts_in_cited_docs_of_76=cited,
                         full_M24=len(full),cited_M24=len(referenced),full_but_uncited=' '.join(sorted(full-referenced))))
    out=StringIO()
    w=csv.DictWriter(out,fieldnames=list(rows[0]),lineterminator='\n')
    w.writeheader()
    w.writerows(rows)
    return out.getvalue()

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    s=summarize()
    if args.check:
        assert s==(ROOT/'span_flow.csv').read_text()
    print(s,end='')
