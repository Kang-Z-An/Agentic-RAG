"""Supplement to the original 60-case D10 archive. All paths written are local to this folder."""
import argparse, sys, json, re, hashlib, os, time, threading, fcntl, urllib.request, urllib.error
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from collections import Counter,defaultdict
from datetime import datetime, timezone
BASE=Path(__file__).resolve().parent
SRC=BASE.parent
sys.path.insert(0,str(SRC))
from query_study import load_key, price, read, PRO, RUBRIC, judge_input, signature, SUITE
from citation_study import AUDIT, split_units, input_text, audit_ok, CITE, CLUSTER, LEX, frozen_rows
from analyze_citations import classify, replay, ledger
from analyze_review import check_verdict
from analyze_fusion import score, valid_grade
from results_table import grounded
from finish_citation_audits import FORMAT
from verify_suite import verify
from tokenizers import Tokenizer
RUN=SRC/'runs'
CALL=BASE/'receipts'
CALL.mkdir(exist_ok=True)
def dump(f,o):
    p=f.with_suffix('.tmp')
    p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n')
    p.replace(f)
def stable(o):
    return hashlib.sha256(json.dumps(o,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()
def now():return datetime.now(timezone.utc).isoformat()
def payload(system,user,limit):
    return {'model':PRO,'messages':[{'role':'system','content':system},{'role':'user','content':user}],
            'temperature':0,'max_tokens':limit,'thinking':{'type':'disabled'},'stream':False,'response_format':{'type':'json_object'}}
class Stop(Exception):pass
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a,**k):return None
class Manager:
    def __init__(self,cap=20.,online=False,max_new=0):
        self.prev=ledger()['total_project_upper_cny']
        assert abs(self.prev-17.46225964)<.000001
        self.cap=cap;self.on=online;self.lock=threading.Lock();self.halt=None
        self.limit=max_new;self.new=0;self.cost=0
        self.key=load_key() if online else None
        for f in CALL.glob('*.json'):
            r=read(f)
            assert f.stem==stable(r['payload'])+'-'+str(r['attempt'])
            if 'usage' in r:
                assert abs(r['peak_cny']-price(r['usage'],PRO))<1e-8
            self.cost+=r.get('peak_cny',r['reserve_cny'])
    def call(self,pay,name,attempt):
        path=CALL/(stable(pay)+'-'+str(attempt)+'.json')
        raw=json.dumps(pay,ensure_ascii=False).encode()
        bound=price({'prompt_tokens':len(raw)+512,'completion_tokens':pay['max_tokens']},PRO)
        with self.lock:
            if path.is_file():
                r=read(path);assert r['payload']==pay
                return r
            if not self.on:raise Stop("offline cache miss")
            if self.halt:raise Stop(self.halt)
            if self.limit and self.new>=self.limit:raise Stop("batch complete")
            if self.prev+self.cost+bound>self.cap-0.000001:raise Stop('budget guard')
            r=dict(payload=pay,attempt=attempt,task=name,sent=now(),reserve_cny=bound)
            dump(path,r)
            self.cost+=bound;self.new+=1
        start=time.monotonic()
        req=urllib.request.Request('https://api.deepseek.com/chat/completions',raw,{'Content-Type':'application/json','Authorization':'Bearer '+self.key})
        error=None
        try:
            with urllib.request.build_opener(NoRedirect()).open(req,timeout=110) as resp:
                obj=json.load(resp)
            ch=obj['choices'][0]
            r.update(usage=obj['usage'],model=obj['model'],fingerprint=obj.get('system_fingerprint'),finish=ch['finish_reason'],
                     text=ch['message'].get('content',''),response_id=obj['id'],peak_cny=price(obj['usage'],PRO))
            if r['model']!=PRO or r['peak_cny']>bound:error='unexpected model or price'
        except urllib.error.HTTPError as e:error='HTTP '+str(e.code)
        except urllib.error.URLError as e:error='URL '+type(e.reason).__name__+' '+str(getattr(e.reason,'errno',''))
        except Exception as e:error=type(e).__name__
        with self.lock:
            if error:self.halt=error;r['error']=error
            self.cost+=r.get('peak_cny',bound)-bound
            r['ms']=round(1000*(time.monotonic()-start),1)
            dump(path,r)
            if error:raise Stop(error)
            if self.new%10==0 or self.new<3:
                print('processed',self.new,'latest',name,'stop',r.get('finish'),'fingerprint',r.get('fingerprint'),'total bound',round(self.prev+self.cost,5),flush=True)
        return r
    def ask(self,pay,name,validate):
        for t in range(2):
            r=self.call(pay,name,t)
            if r.get('finish')!='stop' or r.get('error'):continue
            try:
                v=validate(json.loads(r['text']))
            except (ValueError,TypeError,AttributeError,KeyError,IndexError,AssertionError):
                continue
            return v,stable(pay)+'-'+str(t)
        return None,None
def baseline_rows():
    verify()
    g={q['id']:q for q in read(SUITE/'gold.json')}
    r={q['id']:q for q in read(RUN/'review-v1/pairs.json') if q['phase']=='primary'}
    assert len(r)==len(g)==60
    for i,q in g.items():
        d=read(RUN/'query-study-v2/primary/decompose'/(i+'.json'))
        c=read(RUN/'citation-v2/primary'/(i+'.json'))
        b=read(RUN/'review-v1/primary'/(i+'.json'))
        assert c['question']==d['question']==b['question']==q['question']
        assert c['before']==b['answer'] and CITE.sub('',c['after']).encode()==CITE.sub('',c['before']).encode()
        assert b['passages_sha256']==signature(d['passages']) and c['context_sha256']==b['context_sha256']
        yield q,d,c,b,r[i]
def qa_grade(m,item):
    q,d,c,b,r=item;i=q['id']
    old=dict(b,passages=d['passages'])
    def evaluate(t,g):
        z=score(q,t,g)
        z['supported']=grounded(t,z['complete'],g['citations_support'],q['type'])
        return z
    before=evaluate(old,check_verdict(q,old))
    assert all(before[k]==r['after'][k] for k in ('strict','supported','complete','content'))
    after=dict(old,answer=c['after'])
    u,n=judge_input(q,after)
    if c['before']==c['after']:
        assert judge_input(q,old)==(u,n)
        source='original-'+signature(u);z=before
    else:
        g,source=m.ask(payload(RUBRIC,u,400),'qa-'+i,lambda o:valid_grade(o,n))
        if g is None:
            g,source=m.ask(payload(RUBRIC+' Return exactly '+str(n)+' Boolean entries in facts, one per reference criterion.',u,400),'qa-format-'+i,lambda o:valid_grade(o,n))
        if g is None:raise Stop('unresolved '+i)
        z=evaluate(after,g)
    return dict(id=i,source=source,before=before,after=z)
def perform(m,fn,jobs,n):
    done=[];errors=Counter()
    with ThreadPoolExecutor(max_workers=n) as ex:
        fs=[ex.submit(fn,m,j) for j in jobs]
        for f in as_completed(fs):
            try:done.append(f.result())
            except Stop as e:errors[str(e)]+=1
    print('completed',len(done),'of',len(jobs),'other',dict(errors),'new',m.new,'supplement bound',round(m.cost,7),'cumulative bound',round(m.prev+m.cost,7),flush=True)
    return done
def qa(m,n):
    out=sorted(perform(m,qa_grade,list(baseline_rows()),n),key=lambda x:x['id'])
    if len(out)==60:dump(BASE/'qa_checked.json',out)
    if len(out)==60:
        for name in ['strict','supported']:
            print(name,sum(x['after'][name] for x in out),'changes',[(x['id'],x['after'][name]) for x in out if x['before'][name]!=x['after'][name]])
    return out
def entry():
    p=argparse.ArgumentParser()
    p.add_argument('part',choices=['qa','cite','all','summary'])
    p.add_argument('--online',action='store_true')
    p.add_argument('--cap',type=float,choices=[20,30],default=30.0)
    p.add_argument('--max-new',type=int,default=0)
    p.add_argument('--threads',type=int,default=5)
    args=p.parse_args()
    with open(BASE/'.audit.lock','a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        m=Manager(args.cap,args.online,args.max_new)
        if args.part in ('qa','all') and len(qa(m,args.threads))!=60:raise SystemExit('Incomplete QA')
        if args.part in ('cite','all') and len(cite(m,args.threads))!=360:raise SystemExit('Incomplete citation grading')
        if args.part=='summary':
            from summarize import summary
            summary(m)
        if m.halt:raise SystemExit('Stopped '+m.halt)

ARMS=('raw','rewrite','decompose','fusion','review','edit')
def primary():
    return [r for r in read(RUN/'query-study-v2/paired-results.json') if r['phase']=='primary']
def make_item(arm,t):
    answer=t['answer']
    try:
        units=split_units(answer)
    except AssertionError:
        # Keep the double-backtick RST quote from swallowing a citation as inline code.
        assert (arm,t['id'])==('rewrite','S14') and '~~' not in answer
        assert answer.count(chr(96)*2)==2
        safe=answer.replace(chr(96)*2,'~~')
        units=split_units(safe)
        for u in units:u['text']=u['text'].replace('~~',chr(96)*2)
        assert [x for u in units for x in u['ids']]==[x[1:-1] for x in CITE.findall(answer)]
        assert all(answer[u['start']:u['end']]==''.join('['+x+']' for x in u['ids']) for u in units)
    assert len(t['passages'])<=5
    ev='\n\n'.join("[{label}] {file} lines {start}-{end}\n{body}".format(**p) for p in t['passages'])
    return dict(id=t['id'],question=t['question'],answer=answer,evidence=ev,
                labels=[p['label'] for p in t['passages']],units=units)
def reference_id(it):
    return stable(input_text(it,'audit',[]))
def prepare():
    items={};known={};pending={}
    frozen={t['id']:t for t in frozen_rows('primary')}
    for i,t in frozen.items():
        r,b,a=replay('primary',t)
        k=reference_id(t)
        known[k]=[(row,'original-'+i) for row in r['audit']]
        items['review',i]=(t,b,k)
        items['edit',i]=(dict(t,answer=r['after']),a,k)
    records={(r['arm'],r['id']):SRC/r['trace'] for r in primary()}
    assert len(records)==180 and len(frozen)==60
    for arm in ('decompose','raw','rewrite','fusion'):
        for i,orig in frozen.items():
            path=RUN/'fusion-v1/primary'/(i+'.json') if arm=='fusion' else records[arm,i]
            t=make_item(arm,read(path))
            assert t['id']==i and t['question']==orig['question']
            if arm=='decompose':assert t['evidence']==orig['evidence']
            k=reference_id(t)
            items[arm,i]=(t,[u['ids'] for u in t['units']],k)
            if not t['units']:
                assert not t['answer'].strip()
                known[k]=[]
            elif k not in known:
                pending.setdefault(k,(arm,t))
    assert len(items)==360
    return items,known,pending
def blind(m,job):
    k,arm,t=job
    uid=arm+'-'+t['id']
    def chunk(ids,fmt=False):
        tag=uid+'-'+str(ids[0])+'-'+str(ids[-1])
        pay=payload(AUDIT+(FORMAT if fmt else ''),input_text(t,'audit',ids),1450)
        result,src=m.ask(pay,('fmt-' if fmt else 'cite-')+tag,lambda o:audit_ok(t,ids,o))
        if result is not None:return [(ref,src) for ref in result]
        if len(ids)>1:
            mid=len(ids)//2
            return chunk(ids[:mid],fmt)+chunk(ids[mid:],fmt)
        if not fmt:return chunk(ids,True)
        # A self-inconsistent response such as kind=fact,sets=[] is not a score.
        # Reassert the same three allowed output types without revealing any labels.
        schema=(' Validate before emitting JSON. A unit with sets=[] must be either '
                '"unavailable" or "exempt" under the definitions above. A "fact" must '
                'have one or more actual sufficient sets of passage labels. Never '
                'supply a label just to complete a field. Include each of the required '
                'six keys and only valid neighboring indices in share.')
        pay=payload(AUDIT+FORMAT+schema,input_text(t,'audit',ids),1450)
        result,src=m.ask(pay,'schema-'+tag,lambda o:audit_ok(t,ids,o))
        if result is not None:return [(ref,src) for ref in result]
        raise Stop('unresolved '+tag)
    ids=[u['u'] for u in t['units']]
    out=[]
    for st in range(0,len(ids),8):out.extend(chunk(ids[st:st+8]))
    assert [ref['u'] for ref,_ in out]==ids
    return k,out
def cite(m,n):
    items,known,pending=prepare()
    print('distinct fresh audits',len(pending),Counter(arm for arm,t in pending.values()),'batches',sum((len(t['units'])+7)//8 for arm,t in pending.values()),flush=True)
    jobs=[(k,arm,t) for k,(arm,t) in pending.items()]
    known.update(perform(m,blind,jobs,n))
    out=[]
    for arm in ARMS:
        cnt=Counter();done=0
        for (a,i),(t,assignment,k) in items.items():
            if a!=arm or k not in known:continue
            done+=1;refs=known[k]
            assert len(refs)==len(assignment)==len(t['units'])
            rows=[]
            for unit,(ref,source) in zip(t['units'],refs):
                assert ref['u']==unit['u']
                label,shared=classify(ref,assignment)
                cnt[label]+=1
                rows.append(dict(u=unit['u'],text=unit['text'],cited=assignment[unit['u']-1],
                                 verdict=label,shared=shared,reference=ref,receipt=source))
            out.append(dict(arm=arm,id=i,answer_sha256=signature(t['answer']),context_sha256=signature(t['evidence']),
                            blinded_sha256=k,units=rows))
        print(arm,'checked',done,'cases',dict(cnt))
        if arm in ('review','edit'):
            assert done==60 and sum(cnt[x] for x in ('correct','wrong','missing'))==280
            assert cnt['correct']==(194 if arm=='review' else 208)
    if len(out)==360:dump(BASE/'cite_checked.json',out)
    return out
if __name__=='__main__':entry()
