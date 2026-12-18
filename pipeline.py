"""Run the selected QA pipeline on a saved case or a new English documentation question."""
import argparse
from collections import deque
from functools import partial
import fcntl
import json
import os
import threading

from tokenizers import Tokenizer

from citation_study import EDIT, apply_ids, edit_ok, input_text, split_units
from query_study import (Client, MAX_OUTPUT, MODEL, PLAN, ROOT, SYSTEM, TOKENIZER_SHA, build, digest,
                         pack, queries_ok, read, request, signature)
from review_study import REVIEW, REPAIR, labels, repair_input, user_input, validate_review


class Archive:
    """Consume ordered saved receipts and require each actual payload to match exactly."""
    def __init__(self, qid):
        base=ROOT/'runs'
        folders=('query-study-v2','review-v1','citation-v2')
        self.draft=read(base/folders[0]/'primary/decompose'/(qid+'.json'))
        self.review=read(base/folders[1]/'primary'/(qid+'.json'))
        self.citations=read(base/folders[2]/'primary'/(qid+'.json'))
        tags=(self.draft['calls'],self.review['review_calls']+self.review['repair_calls'],
              [t for t in self.citations['calls'] if '-edit-' in t])
        self.queue=deque(read(base/f/'calls'/(t+'.json')) for f,group in zip(folders,tags) for t in group)

    def call(self,tag,payload):
        rec=self.queue.popleft()
        if payload!=rec['payload']:
            raise ValueError('Payload mismatch during replay: '+tag)
        return rec


class Live(Client):
    def __init__(self, question):
        from analyze_citations import ledger
        self.key=os.environ['DEEPSEEK_API_KEY']
        self.prefix=signature(question)
        self.dir=ROOT/'.live-runs'
        self.dir.mkdir(exist_ok=True)
        budget=read(ROOT/'scoring/budget.json')
        assert abs(ledger()['total_project_upper_cny']-budget['previous_upper_cny'])<1e-7
        self.allowance=budget['cap_cny']-budget['project_upper_cny']
        self.spent=0.0
        self.lock=threading.Lock()
        for p in self.dir.glob('*.json'):
            rec=read(p)
            self.spent+=rec.get('peak_cny',rec['reserve_cny'])

    def call(self, tag, payload):
        from query_study import price
        name=self.prefix+'-'+tag
        limit=price({'prompt_tokens':len(json.dumps(payload).encode())+512,
                     'completion_tokens':payload['max_tokens']},payload['model'])
        if not (self.dir/(name+'.json')).exists() and self.spent+limit>self.allowance:
            raise RuntimeError('Project budget reached including supplemental grading.')
        return super().call(name, payload)


def answer(client,question,db,tok):
    plan,_=request(client,'plan',PLAN['decompose'],question,150,validate=lambda o:queries_ok(o,'decompose'))
    qs=plan or [question]
    ps,ev,_=pack(db,tok,qs)
    allowed={p['label'] for p in ps}
    draft,_=request(client,'answer',SYSTEM,f'Question: {question}\n\nDocumentation:\n{ev}',MAX_OUTPUT)
    draft=draft or ''
    prompt=user_input({'question':question,'answer':draft},ev)
    review,_=request(client,'review',REVIEW,prompt,400,validate=lambda v:validate_review(v,allowed))
    revised=draft
    if not draft or labels(draft)-allowed or (review and review['action']=='repair'):
        payload={'model':MODEL,'messages':[{'role':'system','content':REPAIR},
                 {'role':'user','content':repair_input(prompt,review)}],'temperature':0,
                 'max_tokens':MAX_OUTPUT,'thinking':{'type':'disabled'},'stream':False}
        for i in range(2):
            rec=client.call('repair-'+str(i),payload)
            text=rec.get('text') or ''
            if rec.get('finish')=='stop' and text.strip() and labels(text)<=allowed:
                revised=text
                break
    final=revised
    if revised:
        units=split_units(revised)
        item={'question':question,'units':units,'labels':sorted(allowed),'evidence':ev}
        edits,_=request(client,'edit',EDIT,input_text(item,'edit'),600,validate=partial(edit_ok,item))
        ids=[u['ids'] for u in units]
        for change in edits or []:
            ids[change['u']-1]=change['ids']
        final=apply_ids(revised,units,ids)
    return {'question':question,'queries':qs,'passages':ps,'draft':draft,'reviewed':revised,'answer':final}


def replay(qid,db,tok):
    client=Archive(qid)
    r=answer(client,client.draft['question'],db,tok)
    assert not client.queue
    assert r['queries']==client.draft['queries'] and r['passages']==client.draft['passages']
    assert r['draft']==client.draft['answer'] and r['reviewed']==client.review['answer']
    assert r['answer']==client.citations['after']
    return r


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    g=parser.add_mutually_exclusive_group(required=True)
    g.add_argument('--case',help='Frozen question ID, for example M03')
    g.add_argument('--verify-all',action='store_true')
    g.add_argument('--question',help='Send a new question to DeepSeek using DEEPSEEK_API_KEY')
    args=parser.parse_args()
    path=ROOT/'.cache/deepseek-tokenizer.json'
    if not path.exists() or digest(path)!=TOKENIZER_SHA:
        parser.exit(2,'First run: python prepare_assets.py --bm25-only\n')
    db,_=build()
    tok=Tokenizer.from_file(str(path))
    try:
        cases={r['id'] for r in read(ROOT/'evaluation/v1/questions.json')}
        if args.verify_all:
            for i in sorted(cases):
                replay(i,db,tok)
            print('All 60 pipeline traces matched.')
        elif args.case:
            if args.case not in cases:
                parser.error('Unknown frozen case ID.')
            r=replay(args.case,db,tok)
            print(r['answer'])
            for p in r['passages']:
                print(p['label'],p['url'])
        else:
            if not os.environ.get('DEEPSEEK_API_KEY'):
                parser.error('Set DEEPSEEK_API_KEY to answer a new question.')
            (ROOT/'.live-runs').mkdir(exist_ok=True)
            with (ROOT/'.live-runs/lock').open('a') as lock:
                fcntl.flock(lock,fcntl.LOCK_EX)
                client=Live(args.question)
                print(json.dumps(answer(client,args.question,db,tok),indent=2,ensure_ascii=False))
    finally:
        db.close()
