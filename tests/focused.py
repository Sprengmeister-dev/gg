"""Run a union of related GG regression suites on a single grammar image.

For development only. Keep the exhaustive runner in regression.py independent.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import regression as gg

GROUPS = {
    'numbers': (gg.digit_agreement, gg.clock_hours, gg.measure_content, gg.calendar_frames,
                gg.number_allomorphy),
    'distances': (gg.spatial_distance, gg.temporal_distance, gg.traversed_distance),
    'genitive': (gg.genitive_projection, gg.proper_names, gg.genitive_numbers,
                 gg.partitives, gg.quantity_scope, gg.quantity_bounds, gg.infinitive_arguments),
    'prepositions': (gg.relational_prepositions, gg.questions, gg.bare_pairs),
    'people': (gg.name_pairs, gg.news_combinations, gg.titled_people, gg.news_persons,
               gg.family_names, gg.corroborated_places, gg.proper_names),
    'articles': (gg.plural_articles, gg.shared_articles, gg.nominal_alternatives),
    'homographs': (gg.appellative_names, gg.reviewed_nouns),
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
