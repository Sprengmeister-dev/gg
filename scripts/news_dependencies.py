"""Optional diagnostic annotation of Leipzig development rows. Never sent to ACE."""
import argparse
import hashlib
import json
from pathlib import Path

from localize import align
from news_coverage import split

MODEL = '881bda50fb1e72f88d5765ad5e670af8ceb203c8bd128a6d783ad8de7b4af43a'


def annotate(rows, path):
    from ufal.udpipe import Model, Pipeline, ProcessingError
    if hashlib.sha256(path.read_bytes()).hexdigest() != MODEL:
        raise ValueError('Expected german-hdt-ud-2.5-191206.udpipe')
    model = Model.load(str(path))
    if not model:
        raise ValueError('Cannot load UDPipe model')
    pipe = Pipeline(model, 'tokenizer=presegmented', Pipeline.DEFAULT, Pipeline.DEFAULT, 'conllu')
    for key, text in rows:
        error = ProcessingError()
        parsed = pipe.process(text, error)
        if error.occurred() or parsed.count('# sent_id = ') != 1:
            raise ValueError((key, error.message))
        tokens = [line.split('\t')[:8] for line in parsed.splitlines() if line and line[0].isdigit()]
        row = dict(id=key, text=text, tokens=tokens, sample='news-hdt-automatic')
        row['aligned'] = bool(align(row))
        yield row


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('archive', type=Path)
    p.add_argument('model', type=Path)
    p.add_argument('output', type=Path)
    args = p.parse_args()
    development, _ = split(args.archive)
    errors = 0
    with args.output.open('x', encoding='utf8') as out:
        for n, row in enumerate(annotate(development, args.model), 1):
            errors += int(not row['aligned'])
            print(json.dumps(row, ensure_ascii=False), file=out)
            if n % 500 == 0:
                out.flush()
                print(n, 'unaligned', errors, flush=True)


if __name__ == '__main__':
    main()
