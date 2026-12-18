"""Reproduce the paired dense–sparse study. See runs/fusion-v1/protocol.md."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import fcntl
from itertools import zip_longest
import json
import random
import time
import urllib.request

import numpy as np
from safetensors.numpy import load_file
from tokenizers import Tokenizer

from query_study import (Client, MAX_OUTPUT, MODEL, OLD, OUT as PREVIOUS, PILOT, PRO, ROOT,
                         RUBRIC, SUITE, SYSTEM, TOKENIZER_SHA, build, digest, judge_input,
                         pack, read, request, save, search, signature, verify)

OUT = ROOT / 'runs/fusion-v1'
CACHE = ROOT / '.cache/static-retrieval-en'
MODEL_REV = 'f60985c706f192d45d218078e49e5a8b6f15283a'
ASSETS = {
    'model.safetensors': '164fc63ee9f9267be7378fcbd7df99d09788a2f45244c92aa99ae5a574925716',
    'tokenizer.json': 'd241a60d5e8f04cc1b2b3e9ef7a4921b27bf526d9f6050ab90f9267a1f9e5c66',
}
PHASES = ('dev', 'primary', 'repeat')


def check_assets():
    CACHE.mkdir(parents=True, exist_ok=True)
    for name, sha in ASSETS.items():
        path = CACHE / name
        if not path.exists():
            base = 'https://huggingface.co/sentence-transformers/static-retrieval-mrl-en-v1/resolve/'
            tmp = path.with_suffix('.download')
            urllib.request.urlretrieve(f'{base}{MODEL_REV}/0_StaticEmbedding/{name}', tmp)
            if digest(tmp) != sha:
                raise ValueError('Invalid download: ' + name)
            tmp.replace(path)
        assert digest(path) == sha, name


def previous(phase, qid):
    return PREVIOUS / phase / 'decompose' / (qid + '.json')


def rows_for(phase):
    rows = read(PILOT / 'development.json' if phase == 'dev' else SUITE / 'questions.json')
    return [r for r in rows if phase != 'repeat' or r['id'].startswith('M')]


def check_inputs():
    verify()
    check_assets()
    cfg = read(PREVIOUS / 'config.json')
    assert cfg['source'] == digest(ROOT / 'query_study.py')
    assert cfg['suite'] == digest(SUITE / 'freeze.json')
    old_cfg = read(OLD / 'config.json')
    assert old_cfg['baseline_sha256'] == digest(ROOT / 'baseline.py')
    assert old_cfg['generator_sha256'] == digest(ROOT / 'run_rag.py')
    assert digest(ROOT / '.cache/deepseek-tokenizer.json') == TOKENIZER_SHA
    seal = {'protocol': digest(OUT / 'protocol.md'), 'runner': digest(ROOT / 'fusion_study.py'),
            'prior_scores': digest(PREVIOUS / 'paired-results.json'), 'corpus_and_suite': cfg['suite'],
            'dense_revision': MODEL_REV, 'dense_assets': ASSETS, 'previous_traces': {}}
    for phase in PHASES:
        seal['previous_traces'][phase] = {r['id']: digest(previous(phase, r['id'])) for r in rows_for(phase)}
    path = OUT / 'seal.json'
    if path.exists() and read(path) != seal:
        raise ValueError('Protocol, code or frozen inputs changed')
    if not path.exists():
        save(path, seal)


class FusionClient(Client):
    def __init__(self):
        super().__init__()
        self.dir = OUT / 'calls'
        self.dir.mkdir(exist_ok=True)
        self.prior_spend = self.spent
        for path in self.dir.glob('*.json'):
            rec = read(path)
            self.spent += rec.get('peak_cny', rec['reserve_cny'])


class RankedIndex:
    def __init__(self):
        self.db, _ = build()
        self.docs = [dict(row) for row in self.db.execute(
            'SELECT file,start,end,url,body FROM docs ORDER BY rowid')]
        self.rows = {p['url']: i for i, p in enumerate(self.docs)}
        self.encoder = Tokenizer.from_file(str(CACHE / 'tokenizer.json'))
        self.table = load_file(CACHE / 'model.safetensors')['embedding.weight']
        self.matrix = np.stack([self.vector(p['body']) for p in self.docs])
        self.budget_tokenizer = Tokenizer.from_file(str(ROOT / '.cache/deepseek-tokenizer.json'))

    def vector(self, text):
        ids = self.encoder.encode(text, add_special_tokens=False).ids
        if not ids:
            return np.zeros(self.table.shape[1], dtype=np.float32)
        vec = self.table[ids].mean(axis=0)
        norm = np.linalg.norm(vec)
        return vec / norm if norm else vec

    def fused(self, query, quota):
        sparse = [self.rows[p['url']] for p in search(self.db, query, 20)]
        cosines = self.matrix @ self.vector(query)
        dense = np.argsort(-cosines, kind='stable')[:20].tolist()
        scores = {}
        for ranked in (sparse, dense):
            for rank, idx in enumerate(ranked, 1):
                scores[idx] = scores.get(idx, 0.) + 1 / (60 + rank)
        best = sorted(scores, key=lambda i: (-scores[i], i))[:quota]
        trace = {'query': query, 'bm25': [self.docs[i]['url'] for i in sparse],
                 'cosine': [[self.docs[i]['url'], float(cosines[i])] for i in dense],
                 'selected': [[self.docs[i]['url'], scores[i]] for i in best]}
        return [self.docs[i] for i in best], trace

    def context(self, queries):
        results = [self.fused(q, n) for q, n in zip(queries, [5] if len(queries) == 1 else [3, 2])]
        seen, passages, parts = set(), [], []
        for hits in zip_longest(*(r[0] for r in results)):
            for p in hits:
                if p is None or p['url'] in seen:
                    continue
                seen.add(p['url'])
                label = f'E{len(passages) + 1}'
                excerpt = f"[{label}] {p['file']} lines {p['start']}-{p['end']}\n{p['body']}"
                if len(self.budget_tokenizer.encode('\n\n'.join(parts + [excerpt]), add_special_tokens=False).ids) <= 3000:
                    parts.append(excerpt)
                    passages.append(dict(p, label=label))
        return passages, '\n\n'.join(parts), [r[1] for r in results]


def answer_phase(client, phase):
    ix = RankedIndex()
    tasks = []
    folder = OUT / phase
    folder.mkdir(exist_ok=True)
    for row in rows_for(phase):
        qid, question = row['id'], row['question']
        old = read(previous(phase, qid))
        assert old['question'] == question
        queries = old['queries']
        old_ps, old_ev, old_ranks = pack(ix.db, ix.budget_tokenizer, queries)
        assert old_ps == old['passages'] and old_ranks == old['raw_candidates']
        t0 = time.perf_counter()
        ps, ev, details = ix.context(queries)
        elapsed = (time.perf_counter() - t0) * 1000
        tokens = len(ix.budget_tokenizer.encode(ev, add_special_tokens=False).ids)
        assert len(ps) <= 5 and tokens <= 3000
        path = folder / (qid + '.json')
        if path.exists():
            saved = read(path)
            assert saved['passages'] == ps and saved['queries'] == queries
            continue
        trace = {'id': qid, 'question': question, 'queries': queries, 'rankings': details,
                 'passages': ps, 'evidence_tokens': tokens, 'retrieval_ms': elapsed,
                 'reused': ev == old_ev}
        tasks.append((path, old, trace, ev))

    def answer(job):
        path, old, trace, ev = job
        if trace['reused']:
            ans = old['answer']
            complete = old['complete']
            tags = [s for s in old['calls'] if '-answer-' in s]
        else:
            prompt = f"Question: {trace['question']}\n\nDocumentation:\n{ev}"
            ans, logs = request(client, f"{phase}-{trace['id']}-answer", SYSTEM, prompt, MAX_OUTPUT)
            tags = [r['tag'] for r in logs]
            complete = ans is not None
        save(path, dict(trace, answer=ans or '', complete=complete, answer_receipts=tags))
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(answer, tasks))


def valid_grade(verdict, n):
    if (not isinstance(verdict, dict) or not isinstance(verdict.get('facts'), list)
        or len(verdict['facts']) != n or any(type(x) is not bool for x in verdict['facts'])
        or any(type(verdict.get(k)) is not bool for k in ('material_error', 'citations_support'))
        or not isinstance(verdict.get('reason'), str)):
        raise ValueError('Malformed grade')
    return verdict


def grade_phase(client):
    folder = OUT / 'grades'
    folder.mkdir(exist_ok=True)
    gold = {r['id']: r for r in read(SUITE / 'gold.json')}
    jobs = {}
    for phase in ('primary', 'repeat'):
        for item in rows_for(phase):
            r = read(OUT / phase / (item['id'] + '.json'))
            data, n = judge_input(gold[item['id']], r)
            jobs[signature(data)] = (data, n)
    def judge(job):
        tag, (data, n) = job
        path = folder / (tag + '.json')
        if path.exists():
            return
        prior = PREVIOUS / 'grades' / path.name
        if prior.exists():
            save(path, dict(read(prior), reused_verdict=True))
            return
        val, logs = request(client, 'judge-' + tag, RUBRIC, data, 400, PRO, lambda v: valid_grade(v, n))
        tags = [r['tag'] for r in logs]
        extra_meta = {}
        if val is None and n == 1:
            for rec in logs:
                if rec.get('finish') != 'stop':
                    continue
                try:
                    parsed = json.loads(rec['text'])
                    facts = parsed['facts']
                    if len(facts) < 2:
                        continue
                    valid_grade(parsed, len(facts))
                    val = dict(parsed, facts=[all(facts)])
                    extra_meta = {'normalized_subfacts': facts, 'selected_receipt': rec['tag']}
                    break
                except (ValueError, TypeError, KeyError):
                    continue
        if val is None:
            extra = f' The reference array has exactly {n} entries. Return exactly {n} booleans in facts. Treat each supplied entry as an indivisible criterion.'
            val, more = request(client, 'judge-format-' + tag, RUBRIC + extra, data, 500, PRO,
                                lambda v: valid_grade(v, n))
            tags.extend(r['tag'] for r in more)
            extra_meta = {'format_retry': True}
        if val is None:
            raise RuntimeError('Unresolved judge ' + tag)
        save(path, dict(val, calls=tags, reused_verdict=False, **extra_meta))

    items = list(jobs.items())
    random.Random(1103).shuffle(items)
    with ThreadPoolExecutor(max_workers=8) as pool:
        list(pool.map(judge, items))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stage', choices=(*PHASES, 'grade'))
    args = parser.parse_args()
    check_inputs()
    client = FusionClient()
    if args.stage == 'grade':
        grade_phase(client)
    else:
        answer_phase(client, args.stage)
    print(args.stage, 'complete; cumulative peak-price CNY', round(client.spent, 5))

if __name__ == '__main__':
    with (OLD / '.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        main()

