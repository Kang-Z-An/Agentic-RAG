"""Finish blinded grading when a judge expands a single reference into subfacts."""
import fcntl
import random
from concurrent.futures import ThreadPoolExecutor
from query_study import (ARMS, Client, OLD, OUT, PRO, RUBRIC, SUITE, grade, judge_input, read,
                         request, save, signature, trace_path, verify, digest, ROOT)

def finish(client, job):
    tag,user,n=job
    try:
        grade(client,job)
        return
    except RuntimeError as e:
        if str(e)!='Unresolved judge '+tag:raise
    tags=[f'judge-{tag}-{i}' for i in range(2)]
    if n==1:
        # A conjunction of subfacts can represent a single compound reference.
        for t in tags:
            r=read(OUT/'calls'/(t+'.json'))
            if r.get('finish')!='stop':continue
            import json
            try:v=json.loads(r['text'])
            except ValueError:continue
            fs=v.get('facts',[])
            if (isinstance(fs,list) and len(fs)>1 and all(type(b)==bool for b in fs)
                and all(type(v.get(k))==bool for k in ['material_error','citations_support'])
                and isinstance(v.get('reason'),str)):
                save(OUT/'grades'/(tag+'.json'),dict(v,facts=[all(fs)],calls=tags,
                     normalized_subfacts=fs,selected_receipt=t)); return
    def validate(v):
        if (not isinstance(v.get('facts'),list) or len(v['facts'])!=n
            or any(type(b)!=bool for b in v['facts'])
            or any(type(v.get(k))!=bool for k in ['material_error','citations_support'])
            or not isinstance(v.get('reason'),str)):raise ValueError('Invalid grade')
        return v
    extra=f' The reference array has exactly {n} entries. Return exactly {n} booleans in facts. Treat each supplied entry as an indivisible criterion.'
    v,logs=request(client,'judge-format-'+tag,RUBRIC+extra,user,500,model=PRO,validate=validate)
    if v is None:raise RuntimeError('Cannot resolve grade '+tag)
    save(OUT/'grades'/(tag+'.json'),dict(v,calls=tags+[r['tag'] for r in logs],format_retry=True))

def main():
    verify()
    assert read(OUT/'config.json')['source']==digest(ROOT/'query_study.py')
    qs=read(SUITE/'gold.json');jobs={}
    for q in qs:
        for phase in (['primary','repeat'] if q['type']=='multi' else ['primary']):
            for arm in ARMS:
                user,n=judge_input(q,read(trace_path(phase,arm,q['id'])))
                tag=signature(user);jobs[tag]=(tag,user,n)
    tasks=list(jobs.values());random.Random(1103).shuffle(tasks)
    client=Client()
    with ThreadPoolExecutor(max_workers=8) as pool:
        results=[pool.submit(finish,client,j) for j in tasks]
        for result in results:result.result()
    print('Completed',len(jobs),'unique grades. Cumulative upper CNY',round(client.spent,4))

if __name__=='__main__':
    with (OLD/'.lock').open('a') as f:
        fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
        main()
