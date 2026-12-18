"""Fetch the two pinned tokenizers and static lookup weights, validating SHA-256 before use."""
import argparse
from pathlib import Path
import tempfile
import shutil
import urllib.request

from fusion_study import ASSETS, CACHE, MODEL_REV
from query_study import ROOT, TOKENIZER_SHA, digest


def fetch(path,url,sha):
    if path.is_file() and digest(path)==sha:
        return
    path.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent,delete=False) as f:
        temp=Path(f.name)
    try:
        with urllib.request.urlopen(url,timeout=90) as source, temp.open('wb') as dest:
            shutil.copyfileobj(source,dest)
        if digest(temp)!=sha:
            raise ValueError('Checksum mismatch: '+path.name)
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bm25-only',action='store_true')
    args=parser.parse_args()
    fetch(ROOT/'.cache/deepseek-tokenizer.json','https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/resolve/314113f8a7dadb388215396ba5fbee2c610a04d6/tokenizer.json',TOKENIZER_SHA)
    if not args.bm25_only:
        for name,sha in ASSETS.items():
            fetch(CACHE/name,'https://huggingface.co/sentence-transformers/static-retrieval-mrl-en-v1/resolve/'+MODEL_REV+'/0_StaticEmbedding/'+name,sha)
    print('Requested assets verified.')
