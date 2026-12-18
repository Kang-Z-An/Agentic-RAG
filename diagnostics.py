"""Post-hoc retrieval controls on archived plans. No generation or judging calls.

Run with --check to match the release. Without a flag, print the JSON result.
The plan and answer records stay immutable. Each fact must match a whole span.
"""
import argparse
from itertools import zip_longest
import json
import math
from random import Random
from statistics import mean, pstdev

from tokenizers import Tokenizer
from query_study import ROOT, OUT, TOKENIZER_SHA, digest, build, pack, search, read
from verify_suite import verify

TARGET = ROOT / 'diagnostics.json'


def allocated(db, tok, queries, quota):
    """Same FTS ranking, left-to-right interleaving, deduplication and token cap as pack."""
    lists = [search(db, query, k) for query, k in zip(queries, quota, strict=True)]
    seen, pieces, hits = set(), [], []
    for rank in zip_longest(*lists):
        for h in rank:
            if h is None or h['url'] in seen:
                continue
            seen.add(h['url'])
            label = f'E{len(hits) + 1}'
            block = f"[{label}] {h['file']} lines {h['start']}-{h['end']}\n{h['body']}"
            if len(tok.encode('\n\n'.join(pieces + [block]), add_special_tokens=False).ids) <= 3000:
                pieces.append(block)
                hits.append(dict(h, label=label))
    return hits


def full(hits, gold):
    return all(any(h['file'] == s['file'] and h['start'] <= s['start'] and h['end'] >= s['end']
                   for s in f['evidence'] for h in hits) for f in gold['required_facts'])


def paired(rows, prior, new):
    gain = [r['id'] for r in rows if r[new] and not r[prior]]
    loss = [r['id'] for r in rows if r[prior] and not r[new]]
    n = len(gain) + len(loss)
    p = min(1., 2 * sum(math.comb(n, k) for k in range(min(len(gain),len(loss)) + 1)) / 2**n)
    return dict(gain=gain, loss=loss, exact_p=round(p,6))


def assess(db, tok, phase, gold, records):
    rows = []
    for q in gold:
        case = q['id']
        old, new = (records[phase,case,arm] for arm in ('rewrite','decompose'))
        plan = new['queries']
        trace = read(ROOT / new['trace'])
        assert plan == trace['queries'] and len(plan) == 2
        original = allocated(db, tok, plan, (3,2))
        assert original == trace['passages'] == pack(db, tok, plan)[0]
        assert full(original, q) == new['evidence']
        # A single FTS5 OR ranking over the union of these same query tokens.
        union = pack(db, tok, [' '.join(plan)])[0]
        swapped = allocated(db, tok, plan, (2,3))
        rows.append(dict(id=case, rewrite=old['evidence'], union=full(union, q),
                         split=full(original, q), swapped=full(swapped, q),
                         rewrite_qa=old['strict'], split_qa=new['strict'],
                         union_docs=[h['url'] for h in union],
                         swapped_docs=[h['url'] for h in swapped]))
    assert len(rows) == 24
    # The 5th slot goes to a randomly chosen side of each two-query plan.
    # The seeds index retrieval policies, never a new model response.
    draws = []
    for seed in range(100):
        rng = Random(seed)
        draws.append(sum(r['split'] if rng.random() < 0.5 else r['swapped'] for r in rows))
    keys = ['rewrite','union','split','swapped','rewrite_qa','split_qa']
    pairing = {a + '_to_' + b:paired(rows,a,b) for a,b in
               [('rewrite','split'),('union','split'),('split','swapped'),('rewrite_qa','split_qa')]}
    gains = pairing['rewrite_qa_to_split_qa']['gain']
    # One observed disagreement with the grader, kept separate from the primary analysis.
    sensitivity = paired([r for r in rows if r["id"] != "M09"], "rewrite_qa","split_qa")
    return dict(omit_M09=sensitivity, counts={k:sum(r[k] for r in rows) for k in keys}, paired=pairing,
                qa_gains_with_new_span=[r['id'] for r in rows if r['id'] in gains and r['split'] and not r['rewrite']],
                qa_gains_still_missing_span=[r['id'] for r in rows if r['id'] in gains and not r['split']],
                random_fifth_slot=dict(seeds='0-99', mean=mean(draws), sd=round(pstdev(draws),4),
                                       minimum=min(draws),maximum=max(draws),counts=draws),
                rows=rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    verify()
    path = ROOT / '.cache/deepseek-tokenizer.json'
    assert digest(path) == TOKENIZER_SHA
    records = {(r['phase'],r['id'],r['arm']):r for r in read(OUT / 'paired-results.json')}
    gold = [q for q in read(ROOT / 'evaluation/v1/gold.json') if q['type']=='multi']
    db, _ = build()
    tok = Tokenizer.from_file(str(path))
    try:
        results = {ph:assess(db,tok,ph,gold,records) for ph in ('primary','repeat')}
    finally:
        db.close()
    if args.check:
        assert read(TARGET) == results
        for name, result in results.items():
            print(name, result['counts'])
    else:
        print(json.dumps(results, indent=2))


if __name__ == '__main__':
    main()
