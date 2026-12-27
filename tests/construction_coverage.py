"""Describe recognition on the controlled contrasts, independently of news coverage."""
import argparse
from pathlib import Path

import correlated_arguments
import lexical_perfect
import motion_particles
import predicate_boundaries
import traversed_distance
from coord_root import SENTENCE_ROOTS
from regression import parse


def contrasts():
    # Keep readings with a legitimate homographic alternative out of the
    # binary acceptance test. The module's run() checks individual predicates.
    yield correlated_arguments, [*correlated_arguments.SELECTED, *correlated_arguments.GOOD], correlated_arguments.BAD
    yield lexical_perfect, sorted(set(lexical_perfect.TARGETS) | lexical_perfect.KEEP), sorted(lexical_perfect.REJECT)
    for module in (motion_particles, predicate_boundaries, traversed_distance):
        negative = module.BAD
        excluded = set(negative)
        if module is traversed_distance:
            excluded.update(module.IDENTITY)
        yield module, [s for s in module.SENTENCES if s not in excluded], negative


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('image', type=Path)
    parser.add_argument('--ace', default='ace')
    parser.add_argument('--group', choices=[m.__name__ for m, _, _ in contrasts()])
    args = parser.parse_args()
    print('group\tpositive\tparsed\tnegative\taccepted')
    for module, good, bad in contrasts():
        if args.group and module.__name__ != args.group:
            continue
        assert not set(good) & set(bad)
        rows = parse(args.ace, str(args.image), good + bad, roots=SENTENCE_ROOTS)
        parsed = sum(map(bool, rows[:len(good)]))
        accepted = sum(map(bool, rows[len(good):]))
        print(module.__name__, len(good), parsed, len(bad), accepted, sep='\t', flush=True)


if __name__ == '__main__':
    main()
