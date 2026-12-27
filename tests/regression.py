"""Validate an ACE parse image of GG 1337. Requires Python 3.9 or later."""
import argparse
import csv
import os
from pathlib import Path
import re
import subprocess

import ambiguity
import bare_pairs
import mixed_coordination
import nominal_alternatives
import news_morphology
import news_paradigms
import news_verbs
import partitives
import declined_names
import bare_singular
import pnc
import coverage_constructions
import verb_scores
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
    errors.extend(news_morphology.check(parse(args.ace, args.image, news_morphology.SENTENCES, trees=True)))
    errors.extend(bare_pairs.check(parse(args.ace, args.image, bare_pairs.SENTENCES, trees=True)))
    errors.extend(coverage_constructions.check(parse(args.ace, args.image, coverage_constructions.SENTENCES, trees=True)))
    errors.extend(paradigm_audit.check())
    errors.extend(verb_scores.check(parse(args.ace, args.image, verb_scores.SENTENCES, trees=True)))
    errors.extend(shared_compounds.check(parse(args.ace, args.image, shared_compounds.SENTENCES, trees=True)))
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
    errors.extend(focus_particles.check(parse(args.ace, args.image, focus_particles.SENTENCES, trees=True)))
    errors.extend(titled_people.check(parse(args.ace, args.image, titled_people.SENTENCES, trees=True)))
    errors.extend(proper_names.check(parse(args.ace, args.image, proper_names.SENTENCES, trees=True)))
    errors.extend(bare_singular.check(parse(args.ace, args.image, bare_singular.SENTENCES)))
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
    print(f"Passed {len(news_morphology.SENTENCES)} dictionary compound, place and noun cases.")
    print(f"Passed {len(bare_pairs.SENTENCES)} bare coordination contrasts.")
    print(f"Passed {len(coverage_constructions.SENTENCES)} PP, currency and weak verb contrasts.")
    print(f"Passed {len(verb_scores.SENTENCES)} valence, irregular form and score probes.")
    print(f"Passed {len(shared_compounds.SENTENCES)} shared compound cases.")
    print(f"Passed {len(quantity_bounds.SENTENCES)} quantity bound cases.")
    print(f"Passed {len(question_arguments.SENTENCES)} embedded question cases.")
    print(f"Passed {len(scalar_nouns.SENTENCES)} scalar noun cases.")
    print(f"Passed {len(particles_seasons.SENTENCES)} particle and season cases.")
    print(f"Passed {len(dative_valence.SENTENCES)} dative valence cases.")
    print(f"Passed {len(selected_phrases.SENTENCES)} selected phrase cases.")
    print(f"Passed {len(geographic_extent.SENTENCES)} geographic extent and predicate cases.")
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
    print(f"Passed {len(focus_particles.SENTENCES)} focus particle and connector cases.")
    print(f"Passed {len(titled_people.SENTENCES)} title and name cases.")
    print(f"Passed {len(proper_names.SENTENCES)} proper name cases.")
    print(f"Passed {len(bare_singular.SENTENCES)} bare singular cases.")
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
