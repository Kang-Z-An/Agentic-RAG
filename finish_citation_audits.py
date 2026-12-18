"""Finish unresolved reference forms. Only complete validated, citation-blind source audits."""
from collections import defaultdict
import fcntl
from functools import partial
import json

from citation_study import (AUDIT, CITE, OLD, OUT, PRO, CitationClient, apply_ids, audit_ok,
                            check_seal, edit_ok, frozen_rows, input_text, read, request, save, signature)

FORMAT = (' Every requested object MUST include all six keys u,kind,sets,also,share,why. '
          'For fact use at least one nonempty sufficient source set. If there is no sufficient set, '
          'choose unavailable for a factual assertion, or exempt for a heading or bare missing-input '
          'statement. Use share:[] when nothing is shared. Return JSON for the requested units only.')


def finish(client,item):
    qid=item['id']
    file=OUT/'primary'/(qid+'.json')
    if file.exists():
        return
    prefix='primary-'+qid
    receipts=sorted((read(f) for f in (OUT/'calls').glob(prefix+'-*.json')),key=lambda c:c['sent'])
    good={}
    edits=None
    tags=[]
    for rec in receipts:
        if '-format-' in rec['tag']:
            continue
        tags.append(rec['tag'])
        if rec.get('finish')!='stop':
            continue
        try:
            obj=json.loads(rec['text'])
            if '-edit-' in rec['tag']:
                edits=edit_ok(item,obj)
            else:
                indices=json.loads(rec['payload']['messages'][1]['content'])['requested']
                for row in audit_ok(item,indices,obj):
                    good[row['u']]=row
        except (ValueError,KeyError,TypeError):
            pass
    assignments=[u['ids'] for u in item['units']]
    for e in edits or []:
        assignments[e['u']-1]=e['ids']
    remaining=[u['u'] for u in item['units'] if u['u'] not in good]
    for start in range(0,len(remaining),3):
        ids=remaining[start:start+3]
        verdict,logs=request(client,prefix+'-format-'+'_'.join(map(str,ids)),AUDIT+FORMAT,
                             input_text(item,'audit',ids),1450,model=PRO,validate=partial(audit_ok,item,ids))
        tags.extend(rec['tag'] for rec in logs)
        if verdict is None:
            raise RuntimeError('Unresolved reference format '+qid+str(ids))
        good.update((row['u'],row) for row in verdict)
    after=apply_ids(item['answer'],item['units'],assignments)
    save(file,{'id':qid,'question':item['question'],'before':item['answer'],'after':after,
               'body_sha256':signature(CITE.sub('',after)),'context_sha256':signature(item['evidence']),
               'units':item['units'],'edited_ids':assignments,'editor_fallback':edits is None,
               'audit':[good[u['u']] for u in item['units']],'calls':tags,'format_recovery_units':remaining})


if __name__=='__main__':
    with (OLD/'.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        check_seal()
        client=CitationClient()
        for item in frozen_rows('primary'):
            finish(client,item)
        print('Primary complete; cumulative upper CNY',round(client.spent,5))

