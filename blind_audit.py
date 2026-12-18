"""Prepare a masked sample or summarize independently supplied binary QA grades."""
import argparse
import csv
from html import escape as esc
from pathlib import Path
import random
from replay import assemble

def sample():
    data=assemble()
    rng=random.Random(20261214)
    ids=rng.sample(sorted(i for i in data['cases'] if i.startswith('M')),12)
    rows=[(i,key) for i in ids for key in ['rewrite','decompose']]
    rng.shuffle(rows)
    return data, {f'R{j:02}':p for j,p in enumerate(rows,1)}

def prepare(folder):
    data,rows=sample()
    folder.mkdir(exist_ok=True,parents=True)
    if any((folder/f).exists() for f in ('packet.html','grades.csv')):
        raise SystemExit('Choose an empty output folder to protect existing work.')
    text=['''<!doctype html><html lang="en"><meta charset="utf-8"><title>Documentation QA review</title>
<style>body{max-width:900px;margin:3em auto;padding:1em;font:17px/1.5 system-ui;color:#142f46}
details{padding:.6em;border-top:1px solid #ddd}summary{cursor:pointer;font-weight:bold}h2{color:#31517e;margin:0}
pre{white-space:pre-wrap;background:#f0f3f4;padding:1em;font:15px/1.5 monospace}a{color:#00675c;margin:5px}
article{margin-top:3em;border-top:3px solid;padding:1em 0}section{white-space:pre-wrap}</style>
<h1>Blind review of documentation answers</h1>
<p>Read the question and reference. Check the answer against the excerpts supplied to its author.
Record 1 in grades.csv only if all requested facts are correct and all material claims have valid, supporting citations.
Alternative passages are acceptable. Missing answers, material errors and unsupported claims score 0.
Document any uncertainty in the reason column. Review independently without consulting another reviewer or the automatic scores.</p>''']
    text.append(' '.join(f'<a href="#{n}">{n}</a>' for n in rows))
    for n,(i,key) in rows.items():
        q=data['cases'][i]
        a=q['arms'][key]
        text.append(f"<article id='{n}'><h2>{n}</h2><h3>{esc(q['question'])}</h3><b>Reference</b><p>{esc(q['reference'])}</p>")
        text.append(f"<b>Candidate</b><section>{esc(a['answer'] or '[No output]')}</section><h4>Supplied excerpts</h4>")
        for j,p in enumerate(a['passages'],1):
            d=data['docs'][p]
            excerpt='\n'.join(f'{k}  {s}' for k,s in enumerate(d['lines'],d['start']))
            text.append(f"<details><summary>E{j} · {esc(d['file'])} · {d['start']}–{d['end']}</summary><pre>{esc(excerpt)}</pre></details>")
        text.append('<a href="#">Back to index</a></article>')
    (folder/'packet.html').write_text('\n'.join(text)+'</html>',encoding='utf-8')
    with (folder/'grades.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f)
        w.writerow(['item','strict_0_or_1','reason'])
        w.writerows((n,'','') for n in rows)
    print('Prepared 24 masked answers for 12 questions. No grades assigned.')

def summarize(path):
    data,rows=sample()
    with path.open(encoding='utf-8-sig',newline='') as f:
        values=list(csv.DictReader(f))
    by_id={r['item']:r['strict_0_or_1'].strip() for r in values}
    if len(values)!=len(rows) or set(by_id)!=set(rows) or not set(by_id.values())<=set('01'):
        raise SystemExit('Incomplete. Supply exactly one binary rating per item.')
    mismatches=[]
    for arm in ['rewrite','decompose']:
        selected=[(n,i) for n,(i,k) in rows.items() if k==arm]
        pairs=[(int(by_id[n]),int(data['cases'][i]['arms'][arm]['strict'])) for n,i in selected]
        print(arm,'human passes', sum(x for x,y in pairs),'model passes',sum(y for x,y in pairs),
              'agreement',sum(x==y for x,y in pairs),'out of',len(pairs))
        mismatches.extend((n,i,arm) for (n,i),(x,y) in zip(selected,pairs) if x!=y)
    print('Overall agreement',len(rows)-len(mismatches),'out of',len(rows))
    print('Disagreements',mismatches)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    mode=p.add_mutually_exclusive_group(required=True)
    mode.add_argument('--prepare',type=Path,metavar='FOLDER')
    mode.add_argument('--score',type=Path,metavar='GRADES.csv')
    a=p.parse_args()
    if a.prepare: prepare(a.prepare)
    else: summarize(a.score)
