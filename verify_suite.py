"""Verify the frozen question suite, provenance, and separation from development data."""
import hashlib
import json
from collections import Counter
from pathlib import Path
from difflib import SequenceMatcher
from itertools import combinations
from baseline import PILOT, ROOT

SUITE = ROOT / 'evaluation/v1'
FILES = ['evaluation/v1/questions.json', 'evaluation/v1/gold.json',
         'evaluation/v1/protocol.md', 'pilots/sklearn-v1/manifest.json',
         'pilots/sklearn-v1/development.json']

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def verify():
    frozen = json.loads((SUITE/'freeze.json').read_text())
    assert set(frozen['sha256']) == set(FILES)
    for name, expected in frozen['sha256'].items():
        assert digest(ROOT/name) == expected, f'Frozen file changed: {name}'
    manifest = json.loads((PILOT/'manifest.json').read_text())
    sources = {s['file']: s for s in manifest['sources']}
    for name, src in sources.items():
        assert digest(PILOT/'raw'/name) == src['sha256']
    gold = json.loads((SUITE/'gold.json').read_text())
    dev = json.loads((PILOT/'development.json').read_text())
    public = json.loads((SUITE/'questions.json').read_text())
    assert public == [{k:r[k] for k in ('id','question')} for r in gold]
    assert len({r['id'] for r in gold}) == 60
    assert Counter(r['type'] for r in gold) == {'single':24,'multi':24,'unanswerable':12}
    texts = [r['question'].casefold() for r in gold+dev]
    assert len(texts)==len(set(texts))
    max_dev_similarity = max(SequenceMatcher(None,a,b).ratio() for a in texts[:60] for b in texts[60:])
    max_test_similarity = max(SequenceMatcher(None,a,b).ratio() for a,b in combinations(texts[:60],2))
    span_count = 0
    for r in gold:
        if r['type']=='unanswerable':
            assert not r['required_facts'] and r['missing_information']
            spans = r['related_evidence']
        else:
            assert r['required_facts'] and all(f['fact'] and f['evidence'] for f in r['required_facts'])
            spans = [s for f in r['required_facts'] for s in f['evidence']]
        if r['type']=='multi':
            assert any(a['file']!=b['file'] or abs(a['start']-b['start'])>32 for a,b in combinations(spans,2))
        for s in spans:
            src=sources[s['file']]
            lines=(PILOT/'raw'/s['file']).read_text().splitlines()
            a,b=s['start'],s['end']
            assert 1<=a<=b<=len(lines) and '\n'.join(lines[a-1:b])==s['quote']
            assert s['url']==f"{manifest['repository']}/blob/{manifest['revision']}/{src['path']}#L{a}-L{b}"
            for d in dev:
                for file,first,last in d['evidence']:
                    assert s['file']!=file or a>last or first>b, (r['id'],d['id'])
            span_count += 1
    return {'counts':dict(Counter(r['type'] for r in gold)), 'span_annotations':span_count,
            'max_dev_question_character_similarity':round(max_dev_similarity,3),
            'max_within_test_character_similarity':round(max_test_similarity,3)}

if __name__=='__main__':
    print(json.dumps(verify(),indent=2))
