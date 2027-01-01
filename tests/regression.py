"""Validate an ACE parse image of GG 1341. Requires Python 3.9 or later."""
import argparse
import csv
import os
from pathlib import Path
import re
import subprocess

import ambiguity
import bare_pairs
import bare_series
import mixed_coordination
import nominal_alternatives
import news_morphology
import news_compounds
import relational_prepositions
import genitive_projection
import name_pairs
import news_combinations
import news_organizations
import company_labels
import postnominal
import degree_standards
import proportions
import work_titles
import announcements
import v2_contents
import news_control
import news_support
import region_degree
import news_typography
import nominal_labels
import news_persons
import shared_articles
import plural_articles
import appellative_names
import relative_calendar
import attributive_pp
import value_frames
import boundary_adverbs
import infinitive_arguments
import reduced_adjuncts
import adjunct_focus
import transfer_contrasts
import lexical_perfect
import predicate_boundaries
import correlated_arguments
import adjective_contents
import comparative_amounts
import continuative_relatives
import comparative_groups
import insitu_questions
import shared_predicates
import state_participants
import chart_dependencies
import recipient_frames
import complete_conjuncts
import serial_labels
import selected_correlates
import motion_particles
import traversed_distance
import digit_agreement
import spatial_distance
import temporal_distance
import corroborated_places
import particle_frames
import subtitles
import quoted_messages
import continued_quotes
import recovered_nominals
import pronominal_prepositions
import relative_heads
import report_datelines
import road_references
import postinitial
import shared_extraction
import rate_phrases
import interval_government
import everyday_verbs
import lexical_contrasts
import reviewed_forms
import reviewed_frames
import press_lexemes
import adjective_compounds
import number_allomorphy
import quantity_scope
import route_labels
import content_anchors
import nominal_clauses
import setting_grounds
import editorial_frames
import support_themes
import attested_attributes
import compound_boundaries
import nominal_themes
import setting_intervals
import inclusion
import modal_infinitives
import fronted_sources
import news_valency
import selected_predication
import news_frames
import news_nominals
import news_paradigms
import reviewed_nouns
import news_verbs
import partitives
import declined_names
import bare_singular
import pnc
import coverage_constructions
import verb_scores
import match_minutes
import paradigm_audit
import abstract_case
import abstract_nouns
import nominal_heads
import localized_gaps
import infinitives
import conversion
import proper_names
import titled_people
import shared_compounds
import quantity_bounds
import question_arguments
import scalar_nouns
import measurements
import extent
import lexical_properties
import duration_postposition
import measured_paths
import genitive_numbers
import bare_readings
import weekday_dates
import weekday_parts
import family_names
import multiword_places
import result_participles
import residence
import geographic_extent
import selected_phrases
import dative_valence
import particles_seasons
import clock_hours
import parenthetic_names
import measure_content
import calendar_frames
import invariant_singular
import modified_pp
import coord_root
import fronted_questions
import attributed_turns
import age_supplements
import headings
import dash_adjuncts
import focus_particles
import np_emphasis
import selected_results
import institutional_terms
import asking
import asking_attachment
import attachment_roots
import secondary
import stay
import day_part
import predicate_roles
import capitalization
import comparatives
import degree_judge
import lexical_expansion
import lexical_residual
import numeric_words
import verb_stems
import coordinated_properties
import plural_stems
import umlaut_plurals
import adjective_functions
import copular_gapping
import passive_gapping
import detached_prefaces
import measure_dimensions
import support_frames
import role_adjuncts
import exposure_states
import nominal_joins
import bare_scales
import vehicle_initials
import paired_modifiers
import service_names
import space_separators
import marked_plurals
import participle_inserts
import participial_pp
import compounds
import coord_ellipsis
import coord_series
import compound_joins
import hoehle
import imperatives
import nominal_support
import questions
import swiss
import wh_coordination
from temporal import EDGES, matches

HERE = Path(__file__).resolve().parent
CONTROLS = [
    ('Das Preis - Leistungs - Verhältnis stimmt.', None, '"compound_rel"'),
    ('Das Preis-Leistungs-Verhältnis stimmt.', None, '"compound_rel"'),
    ('Peter - mein Bruder - schläft.', 1, '_schlafen_v_'),
    ('Peter schläft - er ist müde.', 1, '_endash_coord_rel'),
    ('Er ist heute müde.', 1, '_müde_a_rel'),
    ('Der Hund schläft.', 1, '_schlafen_v_'),
    ('Der Hund schläft, oder?', None, '"q-tag"'),
    ('Der Mann sieht die Frau mit dem Fernglas, nicht wahr?', 2, '"q-tag"'),
    ('Der Hund schläft, stimmt’s?', None, '"q-tag"'),
    ('Die Oder fließt.', None, '_fließen_v_'),
    ('Peter schläft – er ist müde.', 1, '_müde_a_'),
    ('Er ist sehr müde.', 1, '_sehr_'),
    ('Er fragt: „Kommst du?“', None, 'SF: ques'),
    ('Peter liest „das Buch“.', None, '_buch_n_'),
    ('Peter liest „das Buch».', 0, ''),
    ('Peter schläft weil er müde ist.', 0, ''),
    ('Peter schläft, weil er müde ist.', None, '_schlafen_v_'),
]


def parse(ace, image, sentences, *, trees=False, roots=None):
    cmd = [ace, '-g', image, '-T', '-n', '501', '--timeout', '12',
           '--max-chart-megabytes', '900', '--max-unpack-megabytes', '900']
    if roots:
        cmd.extend(['-r', ' '.join(roots)])
    if trees:
        cmd.remove('-T')
    proc = subprocess.run(cmd, input='\n'.join(sentences)+'\n', capture_output=True,
                          env=dict(os.environ, LC_ALL='en_US.UTF-8'), encoding='utf8', check=True)
    if re.search('RAM limit|exhausted|taking too long|too much RAM', proc.stderr):
        raise RuntimeError(proc.stderr)
    rows = []
    for line in proc.stdout.splitlines():
        if line.startswith(('SENT:', 'SKIP:')):
            rows.append([])
        elif line.startswith('[ LTOP:'):
            rows[-1].append(line)
    if len(rows) != len(sentences) or any(len(r) >= 501 for r in rows):
        raise RuntimeError('Incomplete ACE output')
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ace', default='ace')
    parser.add_argument('image', type=Path)
    args = parser.parse_args()
    with (HERE / 'attachment.tsv').open(encoding='utf8') as stream:
        cases = list(csv.DictReader(stream, delimiter='\t'))
    counts = {**attachment_roots.ATTACHMENT_COUNTS,
              **secondary.ATTACHMENT_COUNTS, **news_verbs.ATTACHMENT_COUNTS,
              **fronted_questions.ATTACHMENT_COUNTS}
    tests = [(c['sentence'], counts.get(c['sentence'], int(c['after'])), '') for c in cases] + CONTROLS
    rows = parse(args.ace, args.image, [s for s, _, _ in tests])
    errors = []
    for (sentence, count, contains), readings in zip(tests, rows):
        if count is not None and len(readings) != count:
            errors.append(f'{sentence}  Expected {count} readings, got {len(readings)}.')
        if contains and not any(contains in r for r in readings):
            errors.append(f'{sentence}  Missing {contains!r}.')
    # Check the selected and explicit viewpoint readings in the live MRS.
    for key, token, count in [('Wird der Mann von der Frau mit dem Fernglas gesehen worden sein?',
                               '_von_p_sel_rel', 2),
                              ('Wird der Mann die Frau mit dem Fernglas gesehen haben?',
                               '_haben_v_n-a-haben_rel', 0)]:
        result = rows[[s for s, _, _ in tests].index(key)]
        if sum(token in mrs for mrs in result) != count:
            errors.append(f'{key}  Expected {count} readings with {token}.')
    for (sentence, _, _), readings in zip(tests, rows):
        if sentence in capitalization.CAPITALIZED_PARTICIPLES and any('_gefahr_n_rel' in r for r in readings):
            errors.append(f'{sentence}  Unexpected noun reading of gefahren.')
        if 'von der Brücke aus' in sentence and any(
                '_von-aus_p_rel' not in mrs or '_aus_a_rel' in mrs for mrs in readings):
            errors.append(f'{sentence}  Missing viewpoint.')
    unique = {'Heute ist der Mann extrem müde.', 'Der Mann ist heute extrem müde.',
              'Heute ist der Mann sehr müde.', 'Gestern war Peter krank.',
              'Heute ist der Mann krank oder müde.', 'Heute ist die Sitzung.',
              'Die Sitzung ist heute.'}
    for sentence, readings in zip(EDGES, parse(args.ace, args.image, EDGES, trees=True)):
        if sentence in unique and len(readings) != 1:
            errors.append(f'{sentence}  Expected one tree, got {len(readings)}.')
        if not any(matches(line, EDGES[sentence]) for line in readings):
            errors.append(f'{sentence}  Missing required roles or adjective phrase in {len(readings)} trees.')
    commands = imperatives.SENTENCES
    for sentence, readings in zip(commands, parse(args.ace, args.image, commands)):
        if not imperatives.check(sentence, readings):
            errors.append(f'{sentence}  Check imperative force, valence or roles in {len(readings)} readings.')
    spelling = capitalization.SENTENCES
    for sentence, readings in zip(spelling, parse(args.ace, args.image, spelling)):
        if not capitalization.check(sentence, readings):
            errors.append(f'{sentence}  Check capitalization in {len(readings)} readings.')
    errors.extend(swiss.check(parse(args.ace, args.image, swiss.SENTENCES, trees=True)))
    errors.extend(questions.check(parse(args.ace, args.image, questions.SENTENCES, trees=True)))
    errors.extend(asking_attachment.check(parse(args.ace, args.image, asking_attachment.SENTENCES, trees=True)))
    errors.extend(attachment_roots.check(parse(args.ace, args.image, attachment_roots.SENTENCES, trees=True)))
    errors.extend(day_part.check(parse(args.ace, args.image, day_part.SENTENCES, trees=True)))
    errors.extend(stay.check(parse(args.ace, args.image, stay.SENTENCES, trees=True)))
    errors.extend(secondary.check(parse(args.ace, args.image, secondary.SENTENCES, trees=True)))
    errors.extend(predicate_roles.check(parse(args.ace, args.image, predicate_roles.SENTENCES, trees=True)))
    errors.extend(wh_coordination.check(parse(args.ace, args.image, wh_coordination.SENTENCES, trees=True)))
    errors.extend(asking.check(parse(args.ace, args.image, asking.SENTENCES, trees=True)))
    errors.extend(ambiguity.check(parse(args.ace, args.image, ambiguity.SENTENCES, trees=True)))
    errors.extend(coord_series.check(parse(args.ace, args.image, coord_series.SENTENCES, trees=True)))
    errors.extend(hoehle.check(parse(args.ace, args.image, hoehle.SENTENCES, trees=True)))
    errors.extend(coord_ellipsis.check(parse(args.ace, args.image, coord_ellipsis.SENTENCES, trees=True)))
    errors.extend(nominal_support.check(parse(args.ace, args.image, nominal_support.SENTENCES, trees=True)))
    errors.extend(conversion.check(parse(args.ace, args.image, conversion.SENTENCES, trees=True)))
    errors.extend(infinitives.check(parse(args.ace, args.image, infinitives.SENTENCES)))
    errors.extend(localized_gaps.check(parse(args.ace, args.image, localized_gaps.SENTENCES)))
    errors.extend(nominal_heads.check(parse(args.ace, args.image, nominal_heads.SENTENCES, trees=True)))
    errors.extend(abstract_nouns.check(parse(args.ace, args.image, abstract_nouns.SENTENCES)))
    errors.extend(abstract_nouns.inventory(parse, args.ace, args.image))
    errors.extend(abstract_case.check(parse(args.ace, args.image, abstract_case.SENTENCES)))
    errors.extend(pnc.check(parse(args.ace, args.image, pnc.SENTENCES, trees=True)))
    errors.extend(declined_names.check(parse(args.ace, args.image, declined_names.SENTENCES, trees=True)))
    errors.extend(partitives.check(parse(args.ace, args.image, partitives.SENTENCES, trees=True)))
    errors.extend(news_verbs.check(parse(args.ace, args.image, news_verbs.SENTENCES, trees=True)))
    errors.extend(news_paradigms.check(parse(args.ace, args.image, news_paradigms.SENTENCES, trees=True)))
    errors.extend(news_compounds.run(parse, args.ace, args.image))
    errors.extend(news_morphology.check(parse(args.ace, args.image, news_morphology.SENTENCES, trees=True)))
    errors.extend(bare_pairs.check(parse(args.ace, args.image, bare_pairs.SENTENCES, trees=True)))
    errors.extend(coverage_constructions.check(parse(args.ace, args.image, coverage_constructions.SENTENCES, trees=True)))
    errors.extend(paradigm_audit.check())
    errors.extend(verb_scores.check(parse(args.ace, args.image, verb_scores.SENTENCES, trees=True)))
    errors.extend(match_minutes.run(parse, args.ace, args.image))
    errors.extend(shared_compounds.run(parse, args.ace, args.image))
    errors.extend(quantity_bounds.check(parse(args.ace, args.image, quantity_bounds.SENTENCES, trees=True)))
    errors.extend(question_arguments.check(parse(args.ace, args.image, question_arguments.SENTENCES, trees=True)))
    errors.extend(scalar_nouns.check(parse(args.ace, args.image, scalar_nouns.SENTENCES, trees=True)))
    errors.extend(measurements.check(parse(args.ace, args.image, measurements.SENTENCES, trees=True)))
    errors.extend(clock_hours.check(parse(args.ace, args.image, clock_hours.SENTENCES, trees=True)))
    errors.extend(parenthetic_names.check(parse(args.ace, args.image, parenthetic_names.SENTENCES, trees=True)))
    errors.extend(measure_content.check(parse(args.ace, args.image, measure_content.SENTENCES, trees=True)))
    errors.extend(calendar_frames.check(parse(args.ace, args.image, calendar_frames.SENTENCES, trees=True)))
    errors.extend(coord_root.check(parse, args.ace, args.image))
    errors.extend(lexical_properties.run(parse, args.ace, args.image))
    errors.extend(particles_seasons.run(parse, args.ace, args.image))
    errors.extend(dative_valence.run(parse, args.ace, args.image))
    errors.extend(selected_phrases.run(parse, args.ace, args.image))
    errors.extend(geographic_extent.run(parse, args.ace, args.image))
    errors.extend(reviewed_nouns.run(parse, args.ace, args.image))
    errors.extend(relational_prepositions.run(parse, args.ace, args.image))
    errors.extend(genitive_projection.run(parse, args.ace, args.image))
    errors.extend(name_pairs.run(parse, args.ace, args.image))
    errors.extend(news_combinations.run(parse, args.ace, args.image))
    errors.extend(fronted_sources.run(parse, args.ace, args.image))
    errors.extend(modal_infinitives.run(parse, args.ace, args.image))
    errors.extend(news_support.run(parse, args.ace, args.image))
    errors.extend(route_labels.run(parse, args.ace, args.image))
    errors.extend(quantity_scope.run(parse, args.ace, args.image))
    errors.extend(number_allomorphy.run(parse, args.ace, args.image))
    errors.extend(region_degree.run(parse, args.ace, args.image))
    errors.extend(news_typography.run(parse, args.ace, args.image))
    errors.extend(nominal_labels.run(parse, args.ace, args.image))
    errors.extend(particle_frames.run(parse, args.ace, args.image))
    errors.extend(corroborated_places.run(parse, args.ace, args.image))
    errors.extend(attributive_pp.run(parse, args.ace, args.image))
    errors.extend(value_frames.run(parse, args.ace, args.image))
    errors.extend(boundary_adverbs.run(parse, args.ace, args.image))
    errors.extend(infinitive_arguments.run(parse, args.ace, args.image))
    errors.extend(reduced_adjuncts.run(parse, args.ace, args.image))
    errors.extend(adjunct_focus.run(parse, args.ace, args.image))
    errors.extend(transfer_contrasts.run(parse, args.ace, args.image))
    errors.extend(lexical_perfect.run(parse, args.ace, args.image))
    errors.extend(selected_correlates.run(parse, args.ace, args.image))
    errors.extend(serial_labels.run(parse, args.ace, args.image))
    errors.extend(complete_conjuncts.run(parse, args.ace, args.image))
    errors.extend(recipient_frames.run(parse, args.ace, args.image))
    errors.extend(chart_dependencies.run(parse, args.ace, args.image))
    errors.extend(state_participants.run(parse, args.ace, args.image))
    errors.extend(shared_predicates.run(parse, args.ace, args.image))
    errors.extend(adjective_contents.run(parse, args.ace, args.image))
    errors.extend(comparative_amounts.run(parse, args.ace, args.image))
    errors.extend(continuative_relatives.run(parse, args.ace, args.image))
    errors.extend(comparative_groups.run(parse, args.ace, args.image))
    errors.extend(insitu_questions.run(parse, args.ace, args.image))
    errors.extend(correlated_arguments.run(parse, args.ace, args.image))
    errors.extend(predicate_boundaries.run(parse, args.ace, args.image))
    errors.extend(motion_particles.run(parse, args.ace, args.image))
    errors.extend(traversed_distance.run(parse, args.ace, args.image))
    errors.extend(digit_agreement.run(parse, args.ace, args.image))
    errors.extend(spatial_distance.run(parse, args.ace, args.image))
    errors.extend(temporal_distance.run(parse, args.ace, args.image))
    errors.extend(relative_calendar.run(parse, args.ace, args.image))
    errors.extend(shared_articles.run(parse, args.ace, args.image))
    errors.extend(appellative_names.run(parse, args.ace, args.image))
    errors.extend(plural_articles.run(parse, args.ace, args.image))
    errors.extend(news_persons.run(parse, args.ace, args.image))
    errors.extend(subtitles.run(parse, args.ace, args.image))
    errors.extend(quoted_messages.run(parse, args.ace, args.image))
    errors.extend(continued_quotes.run(parse, args.ace, args.image))
    errors.extend(recovered_nominals.run(parse, args.ace, args.image))
    errors.extend(pronominal_prepositions.run(parse, args.ace, args.image))
    errors.extend(relative_heads.run(parse, args.ace, args.image))
    errors.extend(report_datelines.run(parse, args.ace, args.image))
    errors.extend(road_references.run(parse, args.ace, args.image))
    errors.extend(postinitial.run(parse, args.ace, args.image))
    errors.extend(shared_extraction.run(parse, args.ace, args.image))
    errors.extend(everyday_verbs.run(parse, args.ace, args.image))
    errors.extend(lexical_contrasts.run(parse, args.ace, args.image))
    errors.extend(press_lexemes.run(parse, args.ace, args.image))
    errors.extend(reviewed_frames.run(parse, args.ace, args.image))
    errors.extend(reviewed_forms.run(parse, args.ace, args.image))
    errors.extend(interval_government.run(parse, args.ace, args.image))
    errors.extend(rate_phrases.run(parse, args.ace, args.image))
    errors.extend(adjective_compounds.run(parse, args.ace, args.image))
    errors.extend(content_anchors.run(parse, args.ace, args.image))
    errors.extend(nominal_clauses.run(parse, args.ace, args.image))
    errors.extend(editorial_frames.run(parse, args.ace, args.image))
    errors.extend(support_themes.run(parse, args.ace, args.image))
    errors.extend(attested_attributes.run(parse, args.ace, args.image))
    errors.extend(compound_boundaries.run(parse, args.ace, args.image))
    errors.extend(nominal_themes.run(parse, args.ace, args.image))
    errors.extend(setting_intervals.run(parse, args.ace, args.image))
    errors.extend(inclusion.run(parse, args.ace, args.image))
    errors.extend(setting_grounds.run(parse, args.ace, args.image))
    errors.extend(news_control.run(parse, args.ace, args.image))
    errors.extend(v2_contents.run(parse, args.ace, args.image))
    errors.extend(announcements.run(parse, args.ace, args.image))
    errors.extend(work_titles.run(parse, args.ace, args.image))
    errors.extend(proportions.run(parse, args.ace, args.image))
    errors.extend(degree_standards.run(parse, args.ace, args.image))
    errors.extend(postnominal.run(parse, args.ace, args.image))
    errors.extend(news_organizations.run(parse, args.ace, args.image))
    errors.extend(company_labels.run(parse, args.ace, args.image))
    errors.extend(news_valency.run(parse, args.ace, args.image))
    errors.extend(selected_predication.run(parse, args.ace, args.image))
    errors.extend(news_frames.run(parse, args.ace, args.image))
    errors.extend(news_nominals.run(parse, args.ace, args.image))
    errors.extend(bare_series.run(parse, args.ace, args.image))
    errors.extend(mixed_coordination.run(parse, args.ace, args.image))
    errors.extend(nominal_alternatives.run(parse, args.ace, args.image))
    errors.extend(residence.run(parse, args.ace, args.image))
    errors.extend(result_participles.run(parse, args.ace, args.image))
    errors.extend(multiword_places.run(parse, args.ace, args.image))
    errors.extend(family_names.run(parse, args.ace, args.image))
    errors.extend(weekday_dates.run(parse, args.ace, args.image))
    errors.extend(weekday_parts.run(parse, args.ace, args.image))
    errors.extend(bare_readings.run(parse, args.ace, args.image))
    errors.extend(genitive_numbers.run(parse, args.ace, args.image))
    errors.extend(measured_paths.run(parse, args.ace, args.image))
    errors.extend(duration_postposition.run(parse, args.ace, args.image))
    errors.extend(extent.run(parse, args.ace, args.image))
    errors.extend(fronted_questions.run(parse, args.ace, args.image))
    errors.extend(modified_pp.check(parse(args.ace, args.image, modified_pp.SENTENCES, trees=True)))
    errors.extend(invariant_singular.check(parse(args.ace, args.image, invariant_singular.SENTENCES, trees=True)))
    errors.extend(attributed_turns.check(parse(args.ace, args.image, attributed_turns.SENTENCES, trees=True)))
    errors.extend(age_supplements.check(parse(args.ace, args.image, age_supplements.SENTENCES, trees=True)))
    errors.extend(headings.check(parse(args.ace, args.image, headings.SENTENCES, trees=True)))
    errors.extend(dash_adjuncts.check(parse(args.ace, args.image, dash_adjuncts.SENTENCES, trees=True)))
    errors.extend(institutional_terms.run(parse, args.ace, args.image))
    errors.extend(selected_results.run(parse, args.ace, args.image))
    errors.extend(np_emphasis.run(parse, args.ace, args.image))
    errors.extend(focus_particles.check(parse(args.ace, args.image, focus_particles.SENTENCES, trees=True)))
    errors.extend(titled_people.check(parse(args.ace, args.image, titled_people.SENTENCES, trees=True)))
    errors.extend(proper_names.check(parse(args.ace, args.image, proper_names.SENTENCES, trees=True)))
    errors.extend(bare_singular.check(parse(args.ace, args.image, bare_singular.SENTENCES)))
    errors.extend(participial_pp.run(parse, args.ace, args.image))
    errors.extend(participle_inserts.run(parse, args.ace, args.image))
    errors.extend(marked_plurals.run(parse, args.ace, args.image))
    errors.extend(space_separators.run(parse, args.ace, args.image))
    errors.extend(service_names.run(parse, args.ace, args.image))
    errors.extend(paired_modifiers.run(parse, args.ace, args.image))
    errors.extend(vehicle_initials.run(parse, args.ace, args.image))
    errors.extend(bare_scales.run(parse, args.ace, args.image))
    errors.extend(nominal_joins.run(parse, args.ace, args.image))
    errors.extend(exposure_states.run(parse, args.ace, args.image))
    errors.extend(role_adjuncts.run(parse, args.ace, args.image))
    errors.extend(support_frames.run(parse, args.ace, args.image))
    errors.extend(measure_dimensions.run(parse, args.ace, args.image))
    errors.extend(detached_prefaces.run(parse, args.ace, args.image))
    errors.extend(passive_gapping.run(parse, args.ace, args.image))
    errors.extend(copular_gapping.run(parse, args.ace, args.image))
    errors.extend(adjective_functions.run(parse, args.ace, args.image))
    errors.extend(umlaut_plurals.run(parse, args.ace, args.image))
    errors.extend(plural_stems.run(parse, args.ace, args.image))
    errors.extend(coordinated_properties.run(parse, args.ace, args.image))
    errors.extend(verb_stems.run(parse, args.ace, args.image))
    errors.extend(numeric_words.run(parse, args.ace, args.image))
    errors.extend(lexical_residual.check(parse(args.ace, args.image, lexical_residual.SENTENCES, trees=True)))
    errors.extend(lexical_expansion.check(parse(args.ace, args.image, lexical_expansion.SENTENCES, trees=True)))
    errors.extend(degree_judge.check(parse(args.ace, args.image, degree_judge.SENTENCES, trees=True)))
    errors.extend(comparatives.check(parse(args.ace, args.image, comparatives.SENTENCES, trees=True)))
    errors.extend(compounds.check(parse(args.ace, args.image, compounds.SENTENCES, trees=True)))
    errors.extend(compound_joins.check(parse, args.ace, args.image))
    errors.extend(compounds.productivity(parse, args.ace, args.image))
    if errors:
        raise SystemExit('\n'.join(errors))
    print(f"Passed {len(day_part.SENTENCES)} day part and quantity cases.")
    print(f"Passed {len(stay.SENTENCES)} stay and modifier cases.")
    print(f"Passed {len(conversion.SENTENCES)} productive conversion cases.")
    print(f"Passed {len(infinitives.SENTENCES)} conversion, abstract and valence cases.")
    print(f"Passed {len(localized_gaps.SENTENCES)} localized noun and PP cases.")
    print(f"Passed {len(nominal_heads.SENTENCES)} nominal head cases.")
    print(f"Passed {len(abstract_nouns.SENTENCES)} abstract contrasts and "
          f"{len(abstract_nouns.INVENTORY)} quantified noun probes.")
    print(f"Passed {len(abstract_case.SENTENCES)} bare abstract case and selection tests.")
    print(f"Passed {len(pnc.SENTENCES)} bare PP and support verb cases.")
    print(f"Passed {len(declined_names.SENTENCES)} multiword name and agreement cases.")
    print(f"Passed {len(partitives.SENTENCES)} partitive cases.")
    print(f"Passed {len(news_verbs.SENTENCES)} verb and material cases.")
    print(f"Passed {len(news_paradigms.SENTENCES)} adjective, quantity and government cases.")
    print(f"Passed {len(news_compounds.SENTENCES)} quotation, head and compound cases.")
    print(f"Passed {len(news_morphology.SENTENCES)} dictionary compound, place and noun cases.")
    print(f"Passed {len(bare_pairs.SENTENCES)} bare coordination contrasts.")
    print(f"Passed {len(coverage_constructions.SENTENCES)} PP, currency and weak verb contrasts.")
    print(f"Passed {len(verb_scores.SENTENCES)} valence, irregular form and score probes.")
    print(f"Passed {len(match_minutes.SENTENCES)} match clock probes.")
    print(f"Passed {len(shared_compounds.SENTENCES)} shared compound cases.")
    print(f"Passed {len(quantity_bounds.SENTENCES)} quantity bound cases.")
    print(f"Passed {len(question_arguments.SENTENCES)} embedded question cases.")
    print(f"Passed {len(scalar_nouns.SENTENCES)} scalar noun cases.")
    print(f"Passed {len(particles_seasons.SENTENCES)} particle and season cases.")
    print(f"Passed {len(dative_valence.SENTENCES)} dative valence cases.")
    print(f"Passed {len(selected_phrases.SENTENCES)} selected phrase cases.")
    print(f"Passed {len(geographic_extent.SENTENCES)} geographic extent and predicate cases.")
    print(f"Passed {len(news_nominals.SENTENCES)} bare noun sense and agreement cases.")
    print(f"Passed {len(reviewed_nouns.SENTENCES)} gender, plural and noun paradigm cases.")
    print(f"Passed {len(relational_prepositions.SENTENCES)} direct and von complements.")
    print(f"Passed {len(genitive_projection.SENTENCES)} genitive attachment cases.")
    print(f"Passed {len(name_pairs.SENTENCES)} bound and registered name pairs.")
    print(f"Passed {len(news_combinations.SENTENCES)} homographic name and measure cases.")
    print(f"Passed {len(fronted_sources.SENTENCES)} attribution cases.")
    print(f"Passed {len(modal_infinitives.SENTENCES)} modal infinitive cases.")
    print(f"Passed {len(news_support.SENTENCES)} support predicate cases.")
    print(f"Passed {len(route_labels.SENTENCES)} route labels cases.")
    print(f"Passed {len(quantity_scope.SENTENCES)} quantity scope cases.")
    print(f"Passed {len(number_allomorphy.SENTENCES)} inflection and predicate cases.")
    print(f"Passed {len(region_degree.SENTENCES)} region and degree cases.")
    print(f"Passed {len(news_typography.SENTENCES)} news typography cases.")
    print(f"Passed {len(nominal_labels.SENTENCES)} nominal labels cases.")
    print(f"Passed {len(particle_frames.SENTENCES)} particle and valency probes.")
    print(f"Passed {len(corroborated_places.SENTENCES)} town and family name cases.")
    print(f"Passed {len(attributive_pp.SENTENCES)} attributive PP attachments.")
    print(f"Passed {len(value_frames.SENTENCES)} valuation and impersonal frames.")
    print(f"Passed {len(boundary_adverbs.SENTENCES)} adverbial time boundaries.")
    print(f"Passed {len(infinitive_arguments.SENTENCES)} infinitival control and content cases.")
    print(f"Passed {len(reduced_adjuncts.SENTENCES)} reduced adjuncts and standards.")
    print(f"Passed {len(adjunct_focus.SENTENCES)} adjunct focus cases.")
    print(f"Passed {len(transfer_contrasts.SENTENCES)} cross-lexeme contrasts.")
    print(f"Passed {len(lexical_perfect.SENTENCES)} lexical auxiliary contrasts.")
    print(f"Passed {len(selected_correlates.SENTENCES)} selected correlates.")
    print(f"Passed {len(serial_labels.SENTENCES)} serial labels.")
    print(f"Passed {len(complete_conjuncts.SENTENCES)} complete conjuncts.")
    print(f"Passed {len(recipient_frames.SENTENCES)} recipient frames.")
    print(f"Passed {len(chart_dependencies.SENTENCES)} chart dependencies.")
    print(f"Passed {len(state_participants.SENTENCES)} state participant cases.")
    print(f"Passed {len(shared_predicates.SENTENCES)} shared subject cases.")
    print(f"Passed {len(adjective_contents.SENTENCES)} adjective content cases.")
    print(f"Passed {len(comparative_amounts.SENTENCES)} comparative amount cases.")
    print(f"Passed {len(continuative_relatives.SENTENCES)} continuative relative cases.")
    print(f"Passed {len(comparative_groups.SENTENCES)} comparative subset and share cases.")
    print(f"Passed {len(insitu_questions.SENTENCES)} in-situ question cases.")
    print(f"Passed {len(correlated_arguments.SENTENCES)} correlated arguments.")
    print(f"Passed {len(predicate_boundaries.SENTENCES)} predicate and title boundaries.")
    print(f"Passed {len(motion_particles.SENTENCES)} directional particle contrasts.")
    print(f"Passed {len(traversed_distance.SENTENCES)} path and distance contrasts.")
    print(f"Passed {len(digit_agreement.SENTENCES)} digit agreement cases.")
    print(f"Passed {len(spatial_distance.SENTENCES)} spatial offsets.")
    print(f"Passed {len(temporal_distance.SENTENCES)} temporal distances.")
    print(f"Passed {len(relative_calendar.SENTENCES)} relative calendar expressions.")
    print(f"Passed {len(shared_articles.SENTENCES)} shared article constructions.")
    print(f"Passed {len(appellative_names.SENTENCES)} appellative names.")
    print(f"Passed {len(plural_articles.SENTENCES)} plural articles.")
    print(f"Passed {len(news_persons.SENTENCES)} bound personal names cases.")
    print(f"Passed {len(subtitles.SENTENCES)} subtitles cases.")
    print(f"Passed {len(quoted_messages.SENTENCES)} quoted messages cases.")
    print(f"Passed {len(continued_quotes.SENTENCES)} quotation slice cases.")
    print(f"Passed {len(recovered_nominals.SENTENCES)} recovered nominals cases.")
    print(f"Passed {len(pronominal_prepositions.SENTENCES)} pronominal prepositions cases.")
    print(f"Passed {len(relative_heads.SENTENCES)} relative heads cases.")
    print(f"Passed {len(report_datelines.SENTENCES)} report datelines cases.")
    print(f"Passed {len(road_references.SENTENCES)} road reference cases.")
    print(f"Passed {len(postinitial.SENTENCES)} postinitial connector cases.")
    print(f"Passed {len(shared_extraction.SENTENCES)} shared extraction cases.")
    print(f"Passed {len(everyday_verbs.SENTENCES)} everyday verb cases.")
    print(f"Passed {len(lexical_contrasts.SENTENCES)} lexical contrasts.")
    print(f"Passed {len(press_lexemes.SENTENCES)} press lexemes.")
    print(f"Passed {len(reviewed_frames.SENTENCES)} reviewed valence and adjective cases.")
    print(f"Passed {len(reviewed_forms.SENTENCES)} reviewed forms.")
    print(f"Passed {len(interval_government.SENTENCES)} interval and PP cases.")
    print(f"Passed {len(rate_phrases.SENTENCES)} rate phrases cases.")
    print(f"Passed {len(adjective_compounds.SENTENCES)} compound properties cases.")
    print(f"Passed {len(content_anchors.SENTENCES)} nominal content cases.")
    print(f"Passed {len(nominal_clauses.SENTENCES)} nominal clause links.")
    print(f"Passed {len(editorial_frames.SENTENCES)} editorial frames cases.")
    print(f"Passed {len(support_themes.SENTENCES)} support themes cases.")
    print(f"Passed {len(attested_attributes.SENTENCES)} attested attributes cases.")
    print(f"Passed {len(compound_boundaries.SENTENCES)} compound boundaries cases.")
    print(f"Passed {len(nominal_themes.SENTENCES)} nominal themes cases.")
    print(f"Passed {len(setting_intervals.SENTENCES)} postnominal and day interval cases.")
    print(f"Passed {len(inclusion.SENTENCES)} partitive supplement and example cases.")
    print(f"Passed {len(setting_grounds.SENTENCES)} PP ground and temporal attachment cases.")
    print(f"Passed {len(news_control.SENTENCES)} clausal valence and control cases.")
    print(f"Passed {len(v2_contents.SENTENCES)} selected V2 content cases.")
    print(f"Passed {len(announcements.SENTENCES)} detached frames and announcements.")
    print(f"Passed {len(work_titles.SENTENCES)} work titles.")
    print(f"Passed {len(proportions.SENTENCES)} proportions and nominal paradigms.")
    print(f"Passed {len(degree_standards.SENTENCES)} degree and amount standards.")
    print(f"Passed {len(postnominal.SENTENCES)} postnominal cases.")
    print(f"Passed {len(news_organizations.SENTENCES)} organization name and agreement cases.")
    print(f"Passed {len(company_labels.SENTENCES)} business labels and fixed names.")
    print(f"Passed {len(news_valency.SENTENCES)} news valency cases.")
    print(f"Passed {len(selected_predication.SENTENCES)} selected predication and reflexive cases.")
    print(f"Passed {len(news_frames.SENTENCES)} frame, PP and active participle cases.")
    print(f"Passed {len(bare_series.SENTENCES)} bare enumeration cases.")
    print(f"Passed {len(mixed_coordination.SENTENCES)} mixed coordination cases.")
    print(f"Passed {len(nominal_alternatives.SENTENCES)} nominal alternative cases.")
    print(f"Passed {len(residence.SENTENCES)} residence cases.")
    print(f"Passed {len(result_participles.SENTENCES)} result participles cases.")
    print(f"Passed {len(multiword_places.SENTENCES)} multiword places cases.")
    print(f"Passed {len(family_names.SENTENCES)} family name and title cases.")
    print(f"Passed {len(weekday_dates.SENTENCES)} weekday apposition cases.")
    print(f"Passed {len(weekday_parts.SENTENCES)} calendar compound cases.")
    print(f"Passed {len(bare_readings.SENTENCES)} bare noun and inflection cases.")
    print(f"Passed {len(genitive_numbers.SENTENCES)} genitive cardinal cases.")
    print(f"Passed {len(measured_paths.SENTENCES)} path and medial adverb cases.")
    print(f"Passed {len(lexical_properties.SENTENCES)} adjective and {len(duration_postposition.SENTENCES)} duration cases.")
    print(f"Passed {len(extent.SENTENCES)} dimensional adjective cases.")
    print(f"Passed {len(measurements.SENTENCES)} physical measurement cases.")
    print(f"Passed {len(clock_hours.SENTENCES)} clock hour cases.")
    print(f"Passed {len(parenthetic_names.SENTENCES)} parenthetic name cases.")
    print(f"Passed {len(measure_content.SENTENCES)} measure content cases.")
    print(f"Passed {len(calendar_frames.SENTENCES)} calendar and support frame cases.")
    print(f"Passed {len(coord_root.SENTENCES)} coordination root contrasts.")
    print(f"Passed {len(modified_pp.SENTENCES)} preposition and valence cases.")
    print(f"Passed {len(invariant_singular.SENTENCES)} invariant feminine singular cases.")
    print(f"Passed {len(attributed_turns.SENTENCES)} attributed speech cases.")
    print(f"Passed {len(age_supplements.SENTENCES)} parenthesized age cases.")
    print(f"Passed {len(headings.SENTENCES)} direction and report source cases.")
    print(f"Passed {len(dash_adjuncts.SENTENCES)} dash coordination and adjunct cases.")
    print(f"Passed {len(institutional_terms.SENTENCES)} institutional terms cases.")
    print(f"Passed {len(selected_results.SENTENCES)} selected results cases.")
    print(f"Passed {len(np_emphasis.SENTENCES)} adnominal emphasis cases.")
    print(f"Passed {len(focus_particles.SENTENCES)} focus particle and connector cases.")
    print(f"Passed {len(titled_people.SENTENCES)} title and name cases.")
    print(f"Passed {len(proper_names.SENTENCES)} proper name cases.")
    print(f"Passed {len(bare_singular.SENTENCES)} bare singular cases.")
    print(f'Passed {len(participial_pp.SENTENCES)} participial PP cases.')
    print(f'Passed {len(participle_inserts.SENTENCES)} participial insert cases.')
    print(f'Passed {len(marked_plurals.SENTENCES)} inclusive roles cases.')
    print(f'Passed {len(space_separators.SENTENCES)} space separators cases.')
    print(f'Passed {len(service_names.SENTENCES)} service names cases.')
    print(f'Passed {len(paired_modifiers.SENTENCES)} paired modifiers cases.')
    print(f'Passed {len(vehicle_initials.SENTENCES)} vehicle initials cases.')
    print(f'Passed {len(bare_scales.SENTENCES)} bare scales cases.')
    print(f'Passed {len(nominal_joins.SENTENCES)} nominal joins cases.')
    print(f'Passed {len(exposure_states.SENTENCES)} exposure states cases.')
    print(f'Passed {len(role_adjuncts.SENTENCES)} role adjuncts cases.')
    print(f'Passed {len(support_frames.SENTENCES)} support frames cases.')
    print(f'Passed {len(measure_dimensions.SENTENCES)} measure dimensions cases.')
    print(f'Passed {len(detached_prefaces.SENTENCES)} tests for detached prefaces.')
    print(f'Passed {len(passive_gapping.SENTENCES)} tests for passive gapping.')
    print(f'Passed {len(copular_gapping.SENTENCES)} tests for copular gapping.')
    print(f'Passed {len(adjective_functions.SENTENCES)} tests for adjective functions.')
    print(f'Passed {len(umlaut_plurals.SENTENCES)} tests for umlaut plurals.')
    print(f'Passed {len(plural_stems.SENTENCES)} tests for plural stems.')
    print(f'Passed {len(coordinated_properties.SENTENCES)} tests for coordinated properties.')
    print(f'Passed {len(verb_stems.SENTENCES)} verbal stem and frame cases.')
    print(f'Passed {len(numeric_words.SENTENCES)} numerical word cases.')
    print(f'Passed {len(lexical_residual.SENTENCES)} lexical, agreement and particle order cases.')
    print(f'Passed {len(asking_attachment.SENTENCES)} PP attachment and passive cases.')
    print(f'Passed {len(attachment_roots.SENTENCES)} PP attachment and relative clause cases.')
    print(f'Passed {len(secondary.SENTENCES)} secondary predicate cases.')
    print(f'Passed {len(predicate_roles.SENTENCES)} bare role and modifier position cases.')
    print(f'Passed {len(wh_coordination.SENTENCES)} wh-coordination and punctuation cases.')
    print(f'Passed {len(asking.SENTENCES)} fragen cases.')
    print(f'Passed {len(ambiguity.SENTENCES)} ambiguity and valence cases.')
    print(f'Passed {len(coord_series.SENTENCES)} extended coordination cases.')
    print(f'Passed {len(hoehle.SENTENCES)} Höhle coordination cases.')
    print(f'Passed {len(coord_ellipsis.SENTENCES)} coordination ellipsis cases.')
    print(f'Passed {len(nominal_support.SENTENCES)} nominal support and motion cases.')
    print(f'Passed {len(comparatives.SENTENCES)} comparison cases.')
    print(f'Passed {len(compounds.SENTENCES)} compound cases and the productive stem inventory.')
    print(f'Passed {len(questions.SENTENCES)} PP and question cases.')
    print(f'Passed {len(swiss.SENTENCES)} spelling and inflection cases.')
    print(f'Passed {len(cases)} attachment cases with {len(CONTROLS)} controls, '
          f'{len(EDGES)} temporal, {len(commands)} imperative and {len(spelling)} capitalization cases.')


if __name__ == '__main__':
    main()
