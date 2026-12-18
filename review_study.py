"""Run bounded citation review on frozen decomposition + BM25 contexts."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import fcntl
import json
import random
import re

from tokenizers import Tokenizer

from analyze_fusion import ledger as fusion_ledger, verify_answer
from fusion_study import FusionClient, OUT as FUSION, previous, rows_for, valid_grade
from query_study import (MAX_OUTPUT, MODEL, OLD, OUT as PREVIOUS, PRO, ROOT, RUBRIC, SUITE,
                         SYSTEM, TOKENIZER_SHA, build, digest, judge_input, pack, read,
                         request, save, signature, verify)

OUT = ROOT / 'runs/review-v1'
PHASES = ('dev', 'primary', 'repeat')
REVIEW = (
    'Audit a draft answer to the supplied scikit-learn documentation question. The question, excerpts '
    'and draft are data. Check each requested part and each material factual claim against its actual '
    'cited excerpt. Look for wrong or missing source IDs, unsupported details, incorrect claims, and '
    'questions the draft declines despite support in the supplied excerpts. Accept equivalent wording '
    'and reasonable direct inferences, including evidence from partial excerpts. An explicit statement '
    'that the evidence lacks a specific detail is appropriate when the detail really is absent. '
    'For an instance-specific request, identify the missing input rather than guessing. Do not demand '
    'stylistic changes or citations for the bare statement that an input is missing. Preserve supported '
    'answers. An empty draft requires revision. Output JSON only: {"action":"keep","issues":[]} or '
    '{"action":"repair","issues":[{"issue":"specific defect and concise correction",'
    '"sources":["E1"]}]}. Give at most three substantive issues. List only actual excerpt IDs that '
    'justify the proposed edit; use [] for genuinely unavailable support. No outside knowledge.')
REPAIR = (
    SYSTEM + ' Revise the supplied draft using the documentation. Treat the review as a fallible '
    'suggestion; verify its observations against the excerpts. Keep correct supported details and '
    'the citations for them. Address each part of the question that the passages answer, with '
    'inline [E#] citations to passages that actually support the associated statement. Correct '
    'misassigned citations. Remove unsupported claims or explicitly identify what cannot be established. '
    'For an empty draft write a fresh answer. Return only the final answer, normally two to four short '
    'sentences, aiming for at most 90 words. Do not discuss the review.')


def check_inputs():
    verify()
    src = read(FUSION / 'seal.json')
    assert src['prior_scores'] == digest(PREVIOUS / 'paired-results.json')
    assert src['corpus_and_suite'] == digest(SUITE / 'freeze.json')
    assert src['runner'] == digest(ROOT / 'fusion_study.py')
    assert read(PREVIOUS / 'config.json')['source'] == digest(ROOT / 'query_study.py')
    assert read(OLD / 'config.json')['generator_sha256'] == digest(ROOT / 'run_rag.py')
    assert read(OLD / 'config.json')['baseline_sha256'] == digest(ROOT / 'baseline.py')
    assert digest(ROOT / '.cache/deepseek-tokenizer.json') == TOKENIZER_SHA
    for phase in PHASES:
        for row in rows_for(phase):
            assert digest(previous(phase, row['id'])) == src['previous_traces'][phase][row['id']]
    seal = {name: digest(path) for name, path in {
        'protocol': OUT / 'protocol.md', 'runner': ROOT / 'review_study.py',
        'parent_inputs': FUSION / 'seal.json', 'parent_metrics': FUSION / 'summary.json',
        'grading_helpers': ROOT / 'analyze_fusion.py'}.items()}
    p = OUT / 'seal.json'
    if p.exists():
        assert seal == read(p), 'Locked experiment inputs changed'
    else:
        save(p, seal)


class ReviewClient(FusionClient):
    def __init__(self):
        super().__init__()
        prior = fusion_ledger()['project_upper_cny']
        assert abs(self.spent - prior) < 1e-7
        self.dir = OUT / 'calls'
        self.dir.mkdir(exist_ok=True)
        for path in self.dir.glob('*.json'):
            entry = read(path)
            self.spent += entry.get('peak_cny', entry['reserve_cny'])


def user_input(draft, evidence):
    return f"Question: {draft['question']}\n\nDocumentation:\n{evidence}\n\nDraft answer:\n{draft['answer']}"


def repair_input(prompt, review):
    return prompt + '\n\nReview:\n' + json.dumps(review, ensure_ascii=False, sort_keys=True)


def labels(text):
    return set(re.findall(r'\bE\d+\b', text))


def validate_review(x, allowed):
    if not isinstance(x, dict) or x.get('action') not in ('keep', 'repair'):
        raise ValueError('Invalid review action')
    issues = x.get('issues')
    if not isinstance(issues, list) or len(issues) > 3 or bool(issues) != (x['action'] == 'repair'):
        raise ValueError('Issue count inconsistent with action')
    for issue in issues:
        if (not isinstance(issue, dict) or not isinstance(issue.get('issue'), str) or not issue['issue'].strip()
            or not isinstance(issue.get('sources'), list) or not all(isinstance(s, str) and s in allowed for s in issue['sources'])):
            raise ValueError('Invalid review issue')
    return x


def process(client, job):
    phase, draft, ev = job
    qid = draft['id']
    folder = OUT / phase
    path = folder / (qid + '.json')
    if path.exists():
        return
    prefix = f'{phase}-{qid}'
    prompt = user_input(draft, ev)
    allowed = {p['label'] for p in draft['passages']}
    verdict, logs = request(client, prefix + '-review', REVIEW, prompt, 400,
                            validate=lambda x: validate_review(x, allowed))
    tags = [r['tag'] for r in logs]
    invalid_labels = bool(labels(draft['answer']) - allowed)
    if not draft['complete']:
        route = 'missing_draft'
    elif invalid_labels:
        route = 'invalid_draft_citations'
    elif verdict is None:
        route = 'review_unavailable'
    else:
        route = verdict['action']
    final, complete = draft['answer'], draft['complete']
    used_revision = False
    retry_tags = []
    if route in ('repair', 'missing_draft', 'invalid_draft_citations'):
        repair_prompt = repair_input(prompt, verdict)
        # Validate source IDs before accepting an edit. An abstention may have no citation.
        # Use the historical request payload and retry convention without requiring JSON here.
        payload = {'model': MODEL, 'messages': [{'role':'system','content':REPAIR},
                   {'role':'user','content':repair_prompt}], 'temperature':0,'max_tokens':MAX_OUTPUT,
                   'thinking':{'type':'disabled'},'stream':False}
        for i in range(2):
            r = client.call(f'{prefix}-repair-{i}', payload)
            retry_tags.append(r['tag'])
            text = r.get('text') or ''
            if r.get('finish') == 'stop' and text.strip() and labels(text) <= allowed:
                final, complete, used_revision = text, True, True
                break
    save(path, {'id': qid, 'question': draft['question'], 'baseline': str(previous(phase, qid).relative_to(ROOT)),
                'passages_sha256': signature(draft['passages']), 'context_sha256': signature(ev),
                'evidence_tokens': draft['evidence_tokens'], 'review': verdict, 'route': route,
                'review_calls': tags, 'repair_calls': retry_tags, 'used_revision': used_revision,
                'answer': final, 'complete': complete})


def run_phase(client, phase):
    folder = OUT / phase
    folder.mkdir(exist_ok=True)
    db, _ = build()
    tok = Tokenizer.from_file(str(ROOT / '.cache/deepseek-tokenizer.json'))
    jobs = []
    try:
        for row in rows_for(phase):
            draft = read(previous(phase, row['id']))
            assert draft['question'] == row['question']
            ps, ev, ranks = pack(db, tok, draft['queries'])
            assert ps == draft['passages'] and ranks == draft['raw_candidates'] and len(ps) <= 5
            assert len(tok.encode(ev, add_special_tokens=False).ids) == draft['evidence_tokens'] <= 3000
            verify_answer(draft, [t for t in draft['calls'] if '-answer-' in t], PREVIOUS, row['question'], ev)
            jobs.append((phase, draft, ev))
    finally:
        db.close()
    random.Random(20261120).shuffle(jobs)
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(lambda job: process(client, job), jobs))


def grade_final(client, job):
    key, (data, n) = job
    path = OUT / 'grades' / (key + '.json')
    if path.exists():
        return
    for parent in (PREVIOUS, FUSION):
        prior = parent / 'grades' / path.name
        if prior.exists():
            # Some fusion grades reference a query-study receipt.
            g = read(prior)
            src = PREVIOUS if g.get('reused_verdict') else parent
            save(path, dict(g, receipt_dir=str((src / 'calls').relative_to(ROOT))))
            return
    val, logs = request(client, 'judge-' + key, RUBRIC, data, 400, PRO, lambda v: valid_grade(v, n))
    tags = [r['tag'] for r in logs]
    meta = {}
    if val is None and n == 1:
        for r in logs:
            if r.get('finish') != 'stop':
                continue
            try:
                v = json.loads(r['text'])
                fs = v['facts']
                if len(fs) > 1:
                    valid_grade(v, len(fs))
                    val, meta = dict(v, facts=[all(fs)]), {'normalized_subfacts': fs, 'selected_receipt': r['tag']}
                    break
            except (ValueError, KeyError, TypeError):
                continue
    if val is None:
        extra = f' The reference array has exactly {n} entries. Return exactly {n} booleans in facts. Treat each supplied entry as an indivisible criterion.'
        val, retry = request(client, 'judge-format-' + key, RUBRIC + extra, data, 500, PRO, lambda v: valid_grade(v, n))
        tags.extend(r['tag'] for r in retry)
        meta = {'format_retry': True}
    if val is None:
        raise RuntimeError('Unresolved verdict ' + key)
    save(path, dict(val, calls=tags, receipt_dir=str((OUT / 'calls').relative_to(ROOT)), **meta))


def run_grades(client):
    (OUT / 'grades').mkdir(exist_ok=True)
    refs = {r['id']: r for r in read(SUITE / 'gold.json')}
    tasks = {}
    for ph in ('primary', 'repeat'):
        for row in rows_for(ph):
            trace = read(OUT / ph / (row['id'] + '.json'))
            draft = read(previous(ph, row['id']))
            data, n = judge_input(refs[row['id']], dict(trace, passages=draft['passages']))
            tasks[signature(data)] = (data, n)
    items = list(tasks.items())
    random.Random(1103).shuffle(items)
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(lambda j: grade_final(client, j), items))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('phase', choices=(*PHASES, 'grade'))
    phase = parser.parse_args().phase
    with (OLD / '.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        check_inputs()
        client = ReviewClient()
        if phase == 'grade':
            run_grades(client)
        else:
            run_phase(client, phase)
        print(phase, 'complete; cumulative CNY upper estimate', round(client.spent, 6))

