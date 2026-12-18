"""Verify review, repair, grade receipts and fixed evidence; regenerate paired results offline."""
from collections import Counter
import json
from math import ceil, comb
from statistics import median

from analyze_fusion import get_grade, score
from query_study import price
from review_study import (FUSION, MAX_OUTPUT, MODEL, OUT, PREVIOUS, PRO, REVIEW, REPAIR, ROOT, RUBRIC,
                          SUITE, Tokenizer, build, check_inputs, fusion_ledger, judge_input, labels,
                          pack, previous, read, repair_input, rows_for, save, signature,
                          user_input, valid_grade, validate_review, verify_answer)


def check_verdict(q, trace):
    data, n = judge_input(q, trace)
    g = valid_grade(read(OUT / 'grades' / (signature(data) + '.json')), n)
    receipt = read(ROOT / g['receipt_dir'] / (g.get('selected_receipt', g['calls'][-1]) + '.json'))
    p = receipt['payload']
    assert p['model'] == PRO and p['messages'][1]['content'] == data and p['messages'][0]['content'].startswith(RUBRIC)
    assert receipt['finish'] == 'stop'
    selected = json.loads(receipt['text'])
    if g.get('normalized_subfacts'):
        selected['facts'] = [all(selected['facts'])]
    assert all(selected[k] == g[k] for k in ('facts', 'material_error', 'citations_support', 'reason'))
    return g


def read_attempts(tags, sys, user, limit):
    assert 1 <= len(tags) <= 2
    rs = [read(OUT / 'calls' / (t + '.json')) for t in tags]
    for r in rs:
        p = r['payload']
        assert p['messages'] == [{'role':'system', 'content':sys}, {'role':'user', 'content':user}]
        assert p['model'] == MODEL and p['max_tokens'] == limit and p['temperature'] == 0
        assert p['thinking'] == {'type':'disabled'} and (p.get('response_format') is not None) == (sys == REVIEW)
    return rs


def matched(phase, q, db, tok, archived):
    qid = q['id']
    d = read(previous(phase, qid))
    r = read(OUT / phase / (qid + '.json'))
    ps, ev, ranks = pack(db, tok, d['queries'])
    assert d['passages'] == ps and ranks == d['raw_candidates'] and len(ps) <= 5
    assert r['context_sha256'] == signature(ev) and r['passages_sha256'] == signature(ps)
    assert r['evidence_tokens'] == d['evidence_tokens'] == len(tok.encode(ev, add_special_tokens=False).ids) <= 3000
    assert r['question'] == d['question'] == q['question']
    verify_answer(d, [t for t in d['calls'] if '-answer-' in t], PREVIOUS, q['question'], ev)
    prompt = user_input(d, ev)
    allowed = {p['label'] for p in ps}
    review_receipts = read_attempts(r['review_calls'], REVIEW, prompt, 400)
    verdict = None
    for rec in review_receipts:
        if rec.get('finish') == 'stop':
            try:
                verdict = validate_review(json.loads(rec['text']), allowed)
                break
            except (ValueError, TypeError, KeyError):
                pass
    assert verdict == r['review']
    if not d['complete']:
        route = 'missing_draft'
    elif labels(d['answer']) - allowed:
        route = 'invalid_draft_citations'
    else:
        route = verdict['action'] if verdict else 'review_unavailable'
    assert route == r['route']
    repairs = []
    answer, complete, used = d['answer'], d['complete'], False
    if route in ('repair', 'missing_draft', 'invalid_draft_citations'):
        repairs = read_attempts(r['repair_calls'], REPAIR, repair_input(prompt, verdict), MAX_OUTPUT)
        for rec in repairs:
            candidate = rec.get('text') or ''
            if rec.get('finish') == 'stop' and candidate.strip() and labels(candidate) <= allowed:
                answer, complete, used = candidate, True, True
                break
    else:
        assert r['repair_calls'] == []
    assert (answer, complete, used) == (r['answer'], r['complete'], r['used_revision'])
    final = dict(r, passages=ps)
    g0, g1 = get_grade(q, d, 'bm25'), check_verdict(q, final)
    before, after = score(q, d, g0), score(q, final, g1)
    assert before['evidence'] == after['evidence']
    assert all(before[k] == archived[k] for k in ('complete', 'content', 'strict', 'evidence'))
    if answer == d['answer']:
        assert before == after
    for scores, trace, g in [(before, d, g0), (after, final, g1)]:
        ids = labels(trace['answer'])
        scores['supported'] = (trace['complete'] and g['citations_support'] and ids <= allowed
                               and (bool(ids) or q['type'] == 'unanswerable'))
    extra = review_receipts + repairs
    elapsed = sum(rec.get('latency_ms', 0) for rec in extra)
    return {'id':qid, 'phase':phase, 'type':q['type'], 'before':before, 'after':after,
            'route':route, 'changed':d['answer'] != answer, 'labels_changed':labels(d['answer']) != labels(answer),
            'review_attempts':len(review_receipts), 'repair_attempts':len(repairs), 'used_revision':used,
            'passages':len(ps), 'evidence_tokens':d['evidence_tokens'], 'context_sha256':r['context_sha256'],
            'baseline_ms':d['online_ms'], 'added_ms':elapsed, 'pipeline_ms':d['online_ms'] + elapsed,
            'added_peak_cny':sum(rec.get('peak_cny', rec['reserve_cny']) for rec in extra)}


def summarize(rows):
    counts, strata = {}, {}
    for name in ('all', 'single', 'multi', 'unanswerable'):
        rs = [r for r in rows if name in ('all', r['type'])]
        if not rs:
            continue
        strata[name] = {'n':len(rs)}
        for arm in ('before', 'after'):
            strata[name][arm] = {k:sum(r[arm][k] for r in rs) for k in ('content', 'strict', 'complete', 'supported')}
        spans = [r['before']['evidence'] for r in rs if r['before']['evidence'] is not None]
        strata[name]['all_spans'] = [sum(spans), len(spans)]
    for a, b, key in [(False, True, 'rescued'), (True, False, 'regressed'),
                       (False, False, 'still_failed'), (True, True, 'retained')]:
        counts[key] = sorted(r['id'] for r in rows if (r['before']['strict'], r['after']['strict']) == (a,b))
    up, down = len(counts['rescued']), len(counts['regressed'])
    n = up + down
    counts['mcnemar_exact_p'] = min(1., 2 * sum(comb(n,k) for k in range(min(up,down)+1)) / 2**n)
    duration = {}
    for k in ('baseline_ms', 'added_ms', 'pipeline_ms'):
        vals = sorted(r[k]/1000 for r in rows)
        duration[k.replace('_ms','_seconds')] = {'p50':median(vals), 'p95':vals[ceil(.95*len(vals))-1]}
    return {'strata':strata, 'paired_strict':counts, 'route_counts':dict(Counter(r['route'] for r in rows)),
            'reviewed':len(rows), 'changed':sum(r['changed'] for r in rows),
            'revised':sum(r['used_revision'] for r in rows), 'changed_citation_ids':sum(r['labels_changed'] for r in rows),
            'by_original_result':{k:{'n':len(group),'changed':sum(r['changed'] for r in group),
                                  'checked_for_repair':sum(bool(r['repair_attempts']) for r in group),
                                  'passed_after':sum(r['after']['strict'] for r in group)}
                        for k,group in [('passing',[r for r in rows if r['before']['strict']]),
                                        ('complete_failing',[r for r in rows if r['before']['complete'] and not r['before']['strict']]),
                                        ('empty',[r for r in rows if not r['before']['complete']])]},
            'timings':duration, 'online_added_peak_cny':sum(r['added_peak_cny'] for r in rows)}


def budget():
    prior = fusion_ledger()['project_upper_cny']
    assert abs(prior - read(FUSION / 'summary.json')['budget']['project_upper_cny']) < 1e-7
    stages, fps = {}, Counter()
    for p in sorted((OUT / 'calls').glob('*.json')):
        r = read(p)
        stage = r['tag'].split('-')[0]
        s = stages.setdefault(stage, {'calls':0, 'receipts':0, 'peak_or_reserve_cny':0.})
        s['calls'] += 1
        if 'usage' in r:
            assert abs(r['peak_cny'] - price(r['usage'], r['payload']['model'])) < 1e-8
            s['receipts'] += 1
            fps[(r['model'],r.get('fingerprint'))] += 1
        s['peak_or_reserve_cny'] += r.get('peak_cny', r['reserve_cny'])
    new = sum(s['peak_or_reserve_cny'] for s in stages.values())
    assert prior + new <= 20
    return {'prior_cny':prior, 'this_round_cny':new, 'total_upper_cny':prior+new,
            'remaining_cny':20-prior-new, 'stages':stages,
            'providers':[{'model':m, 'fingerprint':f, 'n':n} for (m,f),n in fps.items()]}


def write_cases(rows):
    lines = ['# 答案审查逐题对照', '', '原稿链接含逐字证据、行号和引用编号。修订记录含审查意见、最终答案和回执索引。', '']
    keys = {'keep':'保留', 'repair':'修订', 'missing_draft':'补写空答', 'review_unavailable':'审查不可用',
            'invalid_draft_citations':'修正无效编号'}
    for phase, title in [('primary','主实验 60 题'), ('repeat','同题第二轮 24 题')]:
        lines.extend(['## '+title, '', '| 题号 | 原稿 | 审查后 | 处理 | 记录 |', '|---|---|---|---|---|'])
        for r in rows:
            if r['phase'] != phase:
                continue
            i = r['id']
            a,b = ['通过' if r[x]['strict'] else '失败' for x in ('before','after')]
            lines.append(f"| {i} | {a} | {b} | {keys[r['route']]} | [原稿与证据](../query-study-v2/{phase}/decompose/{i}.json) · [审查与最终答案]({phase}/{i}.json) |")
        lines.append('')
    (OUT/'cases.md').write_text('\n'.join(lines)+'\n')


def main():
    check_inputs()
    gold = {r['id']:r for r in read(SUITE / 'gold.json')}
    hist = {(r['phase'],r['id']):r for r in read(PREVIOUS/'paired-results.json') if r['arm']=='decompose'}
    db,_ = build()
    tok = Tokenizer.from_file(str(ROOT / '.cache/deepseek-tokenizer.json'))
    rs, summary = [], {}
    try:
        for phase in ('primary','repeat'):
            rows = [matched(phase,gold[r['id']],db,tok,hist[phase,r['id']]) for r in rows_for(phase)]
            rs.extend(rows)
            summary[phase] = summarize(rows)
    finally:
        db.close()
    assert len(rs)==84 and summary['primary']['strata']['all']['before']['strict']==52
    summary['budget'] = budget()
    save(OUT / 'pairs.json', rs)
    save(OUT / 'summary.json', summary)
    write_cases(rs)
    for ph in ('primary','repeat'):
        print(ph, summary[ph]['strata'], {k:v for k,v in summary[ph]['paired_strict'].items() if k!='retained'})
    print('Peak-price cumulative CNY', round(summary['budget']['total_upper_cny'],5))

if __name__=='__main__':
    main()

