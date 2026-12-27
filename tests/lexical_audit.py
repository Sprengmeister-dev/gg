"""Compare lexical diagnostics with the first gap of an ordinary ACE run."""
import argparse
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
from lexical_coverage import measure
from news_lexical_audit import audit, batches


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('image', type=Path)
    p.add_argument('--ace', default='ace')
    p.add_argument('--audit', default='ace-lexical-audit')
    args = p.parse_args()
    args.timeout, args.memory, args.workers = 14, 900, 1
    jobs = [('valid', 'Der Mann schläft.'), ('agreement', 'Der Mann schlafen.'),
            ('multiple', 'Ich rtsdq rtzqx und xzqvt.'), ('after', 'Er zahlt drei Millionen Euro.')]
    rows = list(audit(args.audit, args.image, jobs))
    chunks = batches(args.audit, args.image, jobs, workers=2, size=3)
    assert rows == [r for chunk in chunks for r in chunk]
    normal = list(measure(args, jobs))
    assert [r['status'] for r in normal] == ['ok', 'zero', 'lex', 'ok'], normal
    assert [r['lexical'] for r in rows] == ['covered', 'covered', 'gap', 'covered'], rows
    assert rows[2]['gaps'][0] == (normal[2]['position'], normal[2]['form'])
    assert [pos for pos, word in rows[2]['gaps']] == [1, 2, 4], rows
    print('Lexical coverage, multiple gaps, first-gap agreement and recovery passed.')


if __name__ == '__main__':
    main()
