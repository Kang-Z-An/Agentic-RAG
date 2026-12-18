"""Replay the label-only intervention and the blinded common reference without API calls."""
from collections import Counter, defaultdict
import json
from statistics import median

from citation_study import (AUDIT,CITE,EDIT,MODEL,OUT,PRO,REJECTED,REVIEW,apply_ids,audit_ok,
                            check_seal,edit_ok,frozen_rows,input_text,previous_budget,read,save,signature)
from query_study import price
from finish_citation_audits import FORMAT


def replay(phase,item):
    r=read(OUT/phase/(item['id']+'.json'))
    assert r['before']==item['answer'] and r['units']==item['units']
    assert r['context_sha256']==signature(item['evidence'])
    assert r['body_sha256']==signature(CITE.sub('',item['answer']))
    before=[u['ids'] for u in item['units']]
    after=list(before)
    source={}
    edits=None
    for tag in r['calls']:
        rec=read(OUT/'calls'/(tag+'.json'))
        p=rec['payload']
        assert p['temperature']==0 and p['thinking']=={'type':'disabled'} and p['response_format']=={'type':'json_object'}
        sys,user=[m['content'] for m in p['messages']]
        edit='-edit-' in tag
        if edit:
            assert sys==EDIT and user==input_text(item,'edit') and p['model']==MODEL
        else:
            indices=json.loads(user)['requested']
            assert sys==(AUDIT+FORMAT if '-format-' in tag else AUDIT)
            assert user==input_text(item,'audit',indices) and p['model']==PRO
        if rec.get('finish')!='stop':
            continue
        try:
            obj=json.loads(rec['text'])
            v=edit_ok(item,obj) if edit else audit_ok(item,indices,obj)
        except (KeyError,ValueError,TypeError):
            continue
        if edit:
            assert edits is None
            edits=v
        else:
            for a in v:
                assert a['u'] not in source
                source[a['u']]=a
    assert (edits is None)==r['editor_fallback']
    for e in edits or []:
        after[e['u']-1]=e['ids']
    assert after==r['edited_ids'] and apply_ids(item['answer'],item['units'],after)==r['after']
    assert [source[i] for i in range(1,len(source)+1)]==r['audit']
    assert len(r['audit'])==len(before)
    return r,before,after


def classify(ref, ids):
    local=set(ids[ref['u']-1])
    relevant=set(ref['also']).union(*map(set,ref['sets']))
    def sufficient(s):
        return s<=relevant and any(set(a)<=s for a in ref['sets'])
    if ref['kind']!='fact':
        return ref['kind'],False
    if local:
        return ('correct' if sufficient(local) else 'wrong'),False
    shared=any(sufficient(set(ids[n-1])) for n in ref['share'])
    return ('correct' if shared else 'missing'),shared


def ledger():
    old=previous_budget()['total_upper_cny']
    stages=defaultdict(lambda:{'n':0,'receipted':0,'usage_peak_cny':0.,'unreceipted_reserve_cny':0.})
    fps=Counter()
    for folder in (REJECTED,OUT):
        for file in sorted((folder/'calls').glob('*.json')):
            r=read(file)
            stage='rejected_development' if folder==REJECTED else r['tag'].split('-')[0]
            s=stages[stage]
            s['n']+=1
            if 'usage' in r:
                assert abs(price(r['usage'],r['payload']['model'])-r['peak_cny']) < 1e-9
                s['receipted']+=1
                s['usage_peak_cny']+=r['peak_cny']
                fps[(r['model'],r.get('fingerprint'))]+=1
            else:
                s['unreceipted_reserve_cny']+=r['reserve_cny']
    spent=sum(s['usage_peak_cny'] for s in stages.values())
    reserve=sum(s['unreceipted_reserve_cny'] for s in stages.values())
    total=old+spent+reserve
    assert total<=20
    return {'prior_upper_cny':old,'current_usage_peak_cny':spent,'current_reserve_cny':reserve,
            'total_project_upper_cny':total,'remaining_cny':20-total,'stages':dict(stages),
            'provider_fingerprints':{m+' '+fp:n for (m,fp),n in fps.items()}}


def analyze():
    check_seal()
    rows=[]; by_case=[]
    for item in frozen_rows('primary'):
        r,b,a=replay('primary',item)
        units=[]
        for u,ref,ids0,ids1 in zip(r['units'],r['audit'],b,a,strict=True):
            s0,shared0=classify(ref,b)
            s1,shared1=classify(ref,a)
            relevant=set(ref['also']).union(*map(set,ref['sets']))
            units.append({'id':r['id'],'u':u['u'],'text':u['text'],'before':ids0,'after':ids1,
                          'old_status':s0,'new_status':s1,'inherited_before':shared0,'inherited_after':shared1,
                          'irrelevant_before':sorted(set(ids0)-relevant),'irrelevant_after':sorted(set(ids1)-relevant),
                          'reference':ref})
        rows.extend(units)
        fs=[v for v in units if v['reference']['kind']=='fact']
        by_case.append({'id':r['id'],'changed':r['before']!=r['after'],'editor_fallback':r['editor_fallback'],
                        'supportable':len(fs),'before_correct':sum(v['old_status']=='correct' for v in fs),
                        'after_correct':sum(v['new_status']=='correct' for v in fs),
                        'unavailable':sum(v['reference']['kind']=='unavailable' for v in units)})
    groups={}
    for old in ('wrong','missing','correct','unavailable','exempt'):
        subset=[v for v in rows if v['old_status']==old]
        groups[old]={'n':len(subset),'after':dict(Counter(v['new_status'] for v in subset)),
                     'with_citations_before':sum(bool(v['before']) for v in subset),
                     'with_citations_after':sum(bool(v['after']) for v in subset),
                     'irrelevant_labels_before':sum(len(v['irrelevant_before']) for v in subset),
                     'irrelevant_labels_after':sum(len(v['irrelevant_after']) for v in subset)}
    clusters=Counter()
    for r in by_case:
        if r['supportable']:
            b=r['before_correct']==r['supportable']
            a=r['after_correct']==r['supportable']
            clusters['fully_correct_'+{(False,False):'neither',(False,True):'new',(True,False):'lost',(True,True):'both'}[b,a]]+=1
    outcomes={k:sorted({r['id'] for r in rows if pred(r)}) for k,pred in {
        'wrong_to_correct':lambda r:r['old_status']=='wrong' and r['new_status']=='correct',
        'missing_to_correct':lambda r:r['old_status']=='missing' and r['new_status']=='correct',
        'correct_to_error':lambda r:r['old_status']=='correct' and r['new_status']!='correct'}.items()}
    totals={'questions':len(by_case),'spans':len(rows),'origins':groups,'transitions_question_ids':outcomes,
            'question_results':dict(clusters),'changed_answers':sum(c['changed'] for c in by_case),
            'changed_slots':sum(r['before']!=r['after'] for r in rows),
            'editor_fallbacks':sum(c['editor_fallback'] for c in by_case),'budget':ledger()}
    assert len(by_case)==60
    save(OUT/'pairs.json',rows)
    save(OUT/'questions.json',by_case)
    save(OUT/'summary.json',totals)
    write_cases(rows,by_case)
    return totals


def write_cases(rows,qs):
    names={'correct':'正确','wrong':'错引','missing':'漏引','unavailable':'证据不足','exempt':'无需引用'}
    lines=['# 引用逐题对照','','数字为“当地证据足以支撑且归因正确的陈述单元 / 可支撑单元”。证据不足的单元单列。记录中保留前后全文和不显示任一组引用的评审依据。','',
           '| 题号 | 修前 | 修后 | 证据不足 | 引用有变化 |','|---|---:|---:|---:|---|']
    for q in qs:
        i=q['id']; n=q['supportable']
        lines.append(f"| [{i}](primary/{i}.json) | {q['before_correct']}/{n} | {q['after_correct']}/{n} | {q['unavailable']} | {'是' if q['changed'] else '否'} |")
    lines.extend(['','## 改变判定的陈述','','同一问题的不同陈述共享同一组片段。空编号可能通过紧邻的等价陈述取得支持，此类判定已记入配对数据。',''])
    for r in rows:
        if r['old_status']==r['new_status']:
            continue
        label=f"{r['id']} · {r['u']}"
        a=', '.join(r['before']) or '∅'; b=', '.join(r['after']) or '∅'
        lines.append(f"- [{label}](primary/{r['id']}.json) {names[r['old_status']]} → {names[r['new_status']]}（{a} → {b}）。{r['text']}")
    (OUT/'cases.md').write_text('\n'.join(lines)+'\n')


if __name__=='__main__':
    s=analyze()
    print(json.dumps({k:v for k,v in s.items() if k!='budget'},ensure_ascii=False,indent=1))
    print('Cumulative upper CNY',round(s['budget']['total_project_upper_cny'],6))

