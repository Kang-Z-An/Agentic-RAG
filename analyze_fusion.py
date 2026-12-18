"""Reconstruct both contexts, validate API receipts, and score the frozen pairs offline."""
from collections import Counter
from math import ceil, comb
import re
from statistics import median

import numpy as np

from fusion_study import (MAX_OUTPUT, MODEL, OLD, OUT, PREVIOUS, PRO, ROOT, RUBRIC, SUITE,
                          SYSTEM, RankedIndex, check_inputs, digest, judge_input, pack, previous,
                          read, rows_for, save, signature, valid_grade)
from query_study import price


def score(q, trace, grade):
    facts = q['required_facts']
    ps = trace['passages']
    locations = [[p['label'] for p in ps if any(p['file'] == s['file']
                  and p['start'] <= s['start'] <= s['end'] <= p['end'] for s in f['evidence'])] for f in facts]
    citations = set(re.findall(r'\bE\d+\b', trace['answer']))
    valid = citations <= {p['label'] for p in ps} and (bool(citations) or not facts)
    content = trace['complete'] and all(grade['facts']) and not grade['material_error']
    return {'evidence': all(locations) if facts else None, 'evidence_by_fact': locations,
            'content': content, 'strict': content and valid and grade['citations_support'],
            'complete': trace['complete'], 'reason': grade['reason'], 'cited_labels': sorted(citations),
            'judge_facts': grade['facts'], 'citation_support': grade['citations_support']}


def get_grade(q, trace, arm):
    data, n = judge_input(q, trace)
    path = (PREVIOUS if arm == 'bm25' else OUT) / 'grades' / (signature(data) + '.json')
    g = valid_grade(read(path), n)
    source = PREVIOUS if arm == 'bm25' or g['reused_verdict'] else OUT
    tag = g.get('selected_receipt', g['calls'][-1])
    receipt = read(source / 'calls' / (tag + '.json'))
    payload = receipt['payload']
    assert payload['model'] == PRO and payload['messages'][1]['content'] == data
    assert payload['messages'][0]['content'].startswith(RUBRIC) and receipt['finish'] == 'stop'
    return g


def verify_answer(trace, receipts, folder, question, ev):
    expected = [{'role': 'system', 'content': SYSTEM},
                {'role': 'user', 'content': f'Question: {question}\n\nDocumentation:\n{ev}'}]
    attempts = [read(folder / 'calls' / (s + '.json')) for s in receipts]
    assert 1 <= len(attempts) <= 2
    for rec in attempts:
        p = rec['payload']
        assert p['messages'] == expected and p['model'] == MODEL and p['max_tokens'] == MAX_OUTPUT
        assert p['temperature'] == 0 and p['thinking'] == {'type': 'disabled'}
    if trace['complete']:
        assert attempts[-1]['text'] == trace['answer'] and attempts[-1]['finish'] == 'stop'
    else:
        assert not trace['answer'] and len(attempts) == 2
    return sum(r.get('latency_ms', 0) for r in attempts)


def verify_dense(ix, queries, raw_ranks):
    # Also check the Accelerate float32 result against a non-BLAS float64 implementation.
    for q, ranks in zip(queries, raw_ranks, strict=True):
        v = ix.vector(q)
        cosine = np.einsum('ij,j->i', ix.matrix, v, optimize=False, dtype=np.float64)
        assert np.isfinite(cosine).all() and np.max(np.abs(cosine)) <= 1.000001
        ordered = np.argsort(-cosine, kind='stable')[:20]
        assert [ix.docs[i]['url'] for i in ordered] == [url for url, _ in ranks['cosine']]
        assert np.allclose([c for _, c in ranks['cosine']], cosine[ordered], atol=2e-6)


def metrics(rows):
    data = {}
    for arm in ('bm25', 'hybrid'):
        stats = {}
        for split in ('all', 'single', 'multi', 'unanswerable'):
            items = [r[arm] for r in rows if split in ('all', r['type'])]
            if not items:
                continue
            e = [v['evidence'] for v in items if v['evidence'] is not None]
            stats[split] = dict(n=len(items), evidence_n=len(e), evidence=sum(e),
                                **{k: sum(v[k] for v in items) for k in ('content', 'strict', 'complete')})
        data[arm] = stats
    return data


def transition(rows, metric):
    cells = {k: [] for k in ('gain', 'loss', 'retained', 'still_failed')}
    for r in rows:
        a, b = r['bm25'][metric], r['hybrid'][metric]
        if a is not None:
            cells[{(False, True): 'gain', (True, False): 'loss', (True, True): 'retained',
                   (False, False): 'still_failed'}[a, b]].append(r['id'])
    for k in cells:
        cells[k].sort()
    up, down = len(cells['gain']), len(cells['loss'])
    n = up + down
    cells['mcnemar_exact_p'] = min(1., 2 * sum(comb(n, k) for k in range(min(up, down) + 1)) / (2 ** n))
    return cells


def ledger():
    historical = read(OLD / 'summary.json')
    prior = historical['peak_price_estimate_cny'] + historical['unreceipted_reserve_cny']
    for folder in (ROOT / 'runs/query-study-v1/calls', PREVIOUS / 'calls'):
        prior += sum(r.get('peak_cny', r['reserve_cny']) for r in map(read, folder.glob('*.json')))
    assert abs(prior - read(PREVIOUS / 'summary.json')['budget']['project_upper_cny']) < 1e-8
    by_stage, providers = {}, Counter()
    for p in sorted((OUT / 'calls').glob('*.json')):
        r = read(p)
        s = by_stage.setdefault(r['tag'].split('-')[0], {'attempts': 0, 'with_usage': 0, 'peak_or_reserve_cny': 0.})
        s['attempts'] += 1
        if 'usage' in r:
            assert abs(price(r['usage'], r['payload']['model']) - r['peak_cny']) < 1e-9
            providers[(r['model'], r.get('fingerprint'))] += 1
            s['with_usage'] += 1
        s['peak_or_reserve_cny'] += r.get('peak_cny', r['reserve_cny'])
    new = sum(s['peak_or_reserve_cny'] for s in by_stage.values())
    assert prior + new <= 20
    return {'prior_cny': prior, 'incremental_cny': new, 'project_upper_cny': prior + new,
            'remaining_cny': 20 - prior - new, 'counts_by_stage': by_stage,
            'provider_receipts': [{'model': m, 'fingerprint': fp, 'n': n} for (m, fp), n in providers.items()]}


def write_case_table(records):
    lines = ['# 逐题对照', '', '左右顺序均为 BM25 → BM25＋向量。✓ 表示通过，× 表示失败，— 表示该题没有标准证据指标。题号链接包含融合排名、最终证据和完整回答。', '']
    marks = {True: '✓', False: '×', None: '—'}
    for phase, title in [('primary', '主实验 60 题'), ('repeat', '同一批跨章节题的第二轮')]:
        lines.extend(['## ' + title, '', '| 题号 | 找全标准证据 | 答案严格通过 | BM25 原始记录 |',
                      '|---|---|---|---|'])
        for row in records:
            if row['phase'] != phase:
                continue
            fields = [' → '.join(marks[row[arm][k]] for arm in ('bm25', 'hybrid')) for k in ('evidence', 'strict')]
            qid = row['id']
            lines.append(f"| [{qid}]({phase}/{qid}.json) | {fields[0]} | {fields[1]} | [原记录](../query-study-v2/{phase}/decompose/{qid}.json) |")
        lines.append('')
    (OUT / 'cases.md').write_text('\n'.join(lines) + '\n')


def analyze():
    check_inputs()
    index = RankedIndex()
    gold = {r['id']: r for r in read(SUITE / 'gold.json')}
    archived = {(r['phase'], r['id']): r for r in read(PREVIOUS / 'paired-results.json') if r['arm'] == 'decompose'}
    result, summary = [], {}
    for phase in ('primary', 'repeat'):
        for row in rows_for(phase):
            qid = row['id']
            q = gold[qid]
            old = read(previous(phase, qid))
            hybrid = read(OUT / phase / (qid + '.json'))
            assert old['queries'] == hybrid['queries'] and old['question'] == hybrid['question'] == q['question']
            ps, old_ev, ranks = pack(index.db, index.budget_tokenizer, old['queries'])
            assert ps == old['passages'] and ranks == old['raw_candidates']
            with np.errstate(all='ignore'):
                ps2, ev, details = index.context(old['queries'])
            assert ps2 == hybrid['passages'] and len(ps2) <= 5
            for got, saved in zip(details, hybrid['rankings'], strict=True):
                assert all(got[k] == saved[k] for k in ('query', 'bm25', 'selected'))
                assert [v[0] for v in got['cosine']] == [v[0] for v in saved['cosine']]
                assert np.allclose([v[1] for v in got['cosine']], [v[1] for v in saved['cosine']], atol=2e-6)
            assert sum(len(d['selected']) for d in details) <= 5
            assert hybrid['evidence_tokens'] == len(index.budget_tokenizer.encode(ev, add_special_tokens=False).ids) <= 3000
            verify_dense(index, old['queries'], details)
            assert hybrid['reused'] == (old_ev == ev)
            if hybrid['reused']:
                assert old['answer'] == hybrid['answer'] and old['complete'] == hybrid['complete']
            verify_answer(old, [t for t in old['calls'] if '-answer-' in t], PREVIOUS, q['question'], old_ev)
            answer_ms = verify_answer(hybrid, hybrid['answer_receipts'], PREVIOUS if hybrid['reused'] else OUT, q['question'], ev)
            plan_ms = sum(read(PREVIOUS / 'calls' / (t + '.json'))['latency_ms']
                          for t in old['calls'] if '-plan-' in t)
            pair = {'id': qid, 'phase': phase, 'type': q['type'], 'reused_prompt': hybrid['reused'],
                    'bm25_trace': str(previous(phase, qid).relative_to(ROOT)),
                    'hybrid_trace': str((OUT / phase / (qid + '.json')).relative_to(ROOT))}
            for arm, trace in [('bm25', old), ('hybrid', hybrid)]:
                pair[arm] = score(q, trace, get_grade(q, trace, arm))
                pair[arm]['evidence_tokens'] = trace['evidence_tokens']
                pair[arm]['passage_count'] = len(trace['passages'])
            pair['bm25']['online_ms'] = old['online_ms']
            pair['hybrid']['online_ms'] = plan_ms + hybrid['retrieval_ms'] + answer_ms
            assert all(pair['bm25'][k] == archived[phase, qid][k] for k in ('strict', 'content', 'evidence', 'complete'))
            result.append(pair)
        subset = [r for r in result if r['phase'] == phase]
        multi = [r for r in subset if r['type'] == 'multi']
        summary[phase] = {'metrics': metrics(subset), 'reused_prompts': sum(r['reused_prompt'] for r in subset),
                          'multi': {k: transition(multi, k) for k in ('evidence', 'content', 'strict')},
                          'all': {k: transition(subset, k) for k in ('evidence', 'content', 'strict')}}
    assert len(result) == 84
    assert len(summary['primary']['multi']['evidence']['gain']) + len(summary['primary']['multi']['evidence']['still_failed']) == 13
    summary['budget'] = ledger()
    for phase in ('primary', 'repeat'):
        for arm in ('bm25', 'hybrid'):
            items = [r[arm] for r in result if r['phase'] == phase]
            times = sorted(r['online_ms'] / 1000 for r in items)
            summary[phase]['metrics'][arm]['all'].update(
                p50_seconds=median(times), p95_seconds=times[ceil(.95 * len(times)) - 1],
                median_evidence_tokens=median(r['evidence_tokens'] for r in items))
    save(OUT / 'pairs.json', result)
    save(OUT / 'summary.json', summary)
    write_case_table(result)
    return summary

if __name__ == '__main__':
    result = analyze()
    for phase in ('primary', 'repeat'):
        print(phase, result[phase]['metrics'], result[phase]['multi'])
    print('Cumulative CNY', round(result['budget']['project_upper_cny'], 5))

