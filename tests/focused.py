"""Run a union of related GG regression suites on a single grammar image.

For development only. Keep the exhaustive runner in regression.py independent.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import regression as gg

GROUPS = {
    'names': (gg.company_labels, gg.postnominal, gg.declined_names,
              gg.news_organizations, gg.proper_names, gg.nominal_heads,
              gg.age_supplements, gg.work_titles),
    'shared': (gg.shared_compounds, gg.compound_boundaries, gg.news_compounds),
    'content': (gg.nominal_clauses, gg.content_anchors, gg.question_arguments,
                gg.infinitive_arguments, gg.nominal_heads, gg.relative_heads),
    'time': (gg.day_part, gg.relative_calendar, gg.weekday_dates, gg.weekday_parts,
             gg.degree_standards, gg.nominal_clauses, gg.continuative_relatives),
    'comparison': (gg.degree_standards, gg.day_part, gg.relative_calendar),
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('image', type=Path)
    parser.add_argument('groups', choices=GROUPS, nargs='+')
    parser.add_argument('--ace', default='ace')
    parser.add_argument('--workers', type=int, default=1, choices=range(1, 5))
    args = parser.parse_args()
    suites = list(dict.fromkeys(suite for name in args.groups for suite in GROUPS[name]))

    def check(suite):
        if hasattr(suite, 'run'):
            return list(suite.run(gg.parse, args.ace, args.image))
        rows = gg.parse(args.ace, args.image, suite.SENTENCES, trees=True)
        return list(suite.check(rows))

    failures = 0
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        for suite, errors in zip(suites, pool.map(check, suites)):
            failures += len(errors)
            print(suite.__name__, len(suite.SENTENCES), 'inputs,', len(errors), 'errors', flush=True)
            for error in errors:
                print(error, flush=True)
    if failures:
        raise SystemExit(f'{failures} failures in {len(suites)} focused suites')
    print(f'Passed {len(suites)} focused suites, {sum(len(s.SENTENCES) for s in suites)} inputs.')


if __name__ == '__main__':
    main()
