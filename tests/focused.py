"""Run a union of related GG regression suites on a single grammar image.

For development only. Keep the exhaustive runner in regression.py independent.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import regression as gg

GROUPS = {
    'reviewed': (gg.press_lexemes, gg.reviewed_frames, gg.reviewed_forms, gg.lexical_contrasts, gg.attested_attributes,
                 gg.company_labels, gg.multiword_places, gg.shared_compounds),
    'conjuncts': (gg.complete_conjuncts, gg.role_adjuncts, gg.coord_root, gg.coord_series),
    'activity': (gg.everyday_verbs, gg.lexical_contrasts, gg.bare_singular, gg.news_paradigms, gg.calendar_frames,
                 gg.interval_government, gg.coverage_constructions, gg.reviewed_nouns,
                 gg.predicate_roles, gg.titled_people, gg.role_adjuncts, gg.measure_dimensions,
                 gg.plural_articles, gg.day_part, gg.quantity_scope, gg.news_nominals, gg.abstract_nouns, gg.modified_pp),
    'predications': (gg.passive_gapping, gg.copular_gapping, gg.dash_adjuncts, gg.coord_root,
                     gg.coord_ellipsis, gg.hoehle, gg.secondary),
    'rates': (gg.interval_government, gg.rate_phrases, gg.quantity_scope, gg.measure_dimensions, gg.measure_content,
              gg.digit_agreement, gg.number_allomorphy),
    'prefaces': (gg.detached_prefaces, gg.copular_gapping, gg.nominal_clauses,
                 gg.postinitial, gg.coord_root, gg.quoted_messages, gg.continued_quotes, gg.attributed_turns),
    'wordforms': (gg.marked_plurals, gg.space_separators, gg.service_names,
                  gg.company_labels, gg.paired_modifiers),
    'roads': (gg.road_references, gg.multiword_places, gg.proper_names, gg.digit_agreement),
    'postinitial': (gg.postinitial, gg.np_emphasis, gg.focus_particles, gg.adjunct_focus, gg.coord_root),
    'report_marks': (gg.report_datelines, gg.match_minutes, gg.verb_scores, gg.age_supplements),
    'mass': (gg.news_nominals, gg.abstract_nouns, gg.modified_pp, gg.genitive_projection),
    'report_questions': (gg.asking, gg.asking_attachment, gg.quoted_messages, gg.continued_quotes,
                         gg.attributed_turns, gg.question_arguments),
    'results': (gg.participial_pp, gg.institutional_terms, gg.selected_results, gg.news_support, gg.pnc,
                gg.news_combinations, gg.localized_gaps),
    'focus': (gg.np_emphasis, gg.focus_particles, gg.adjunct_focus, gg.selected_predication),
    'predicate_links': (gg.coordinated_properties, gg.adjective_contents, gg.secondary,
                        gg.conversion, gg.measure_dimensions, gg.nominal_heads),
    'properties': (gg.adjective_functions, gg.lexical_properties, gg.attested_attributes),
    'numeric_words': (gg.numeric_words, gg.lexical_residual, gg.age_supplements),
    'inserts': (gg.participle_inserts, gg.result_participles, gg.secondary),
    'verb_stems': (gg.plural_stems, gg.verb_stems, gg.news_verbs, gg.lexical_perfect),
    'numbers': (gg.measure_dimensions, gg.digit_agreement, gg.clock_hours, gg.measure_content, gg.calendar_frames,
                gg.number_allomorphy),
    'distances': (gg.spatial_distance, gg.temporal_distance, gg.traversed_distance),
    'genitive': (gg.genitive_projection, gg.proper_names, gg.genitive_numbers,
                 gg.partitives, gg.quantity_scope, gg.quantity_bounds, gg.infinitive_arguments),
    'prepositions': (gg.relational_prepositions, gg.questions, gg.bare_pairs),
    'people': (gg.parenthetic_names, gg.name_pairs, gg.news_combinations, gg.titled_people, gg.news_persons,
               gg.family_names, gg.corroborated_places, gg.proper_names),
    'articles': (gg.plural_articles, gg.shared_articles, gg.nominal_alternatives),
    'homographs': (gg.appellative_names, gg.reviewed_nouns),
    'names': (gg.company_labels, gg.postnominal, gg.declined_names,
              gg.news_organizations, gg.proper_names, gg.nominal_heads,
              gg.age_supplements, gg.work_titles),
    'roles': (gg.role_adjuncts, gg.predicate_roles, gg.selected_predication, gg.comparatives,
              gg.degree_standards, gg.secondary, gg.pnc, gg.predicate_boundaries),
    'scales': (gg.bare_scales, gg.exposure_states, gg.nominal_joins, gg.vehicle_initials,
               gg.scalar_nouns, gg.bare_readings),
    'ellipsis': (gg.nominal_support, gg.coord_ellipsis, gg.hoehle),
    'shared': (gg.umlaut_plurals, gg.shared_compounds, gg.compound_boundaries, gg.news_compounds),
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
        if suite is gg.coord_root:
            return list(suite.check(gg.parse, args.ace, args.image))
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
