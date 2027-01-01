"""Valence, case, extraction and semantic roles of fragen."""

from coord_series import predicates


FRAMES = {
    'fragen-np': (
        'Der Mann, der mich fragte, sah mich.',
        'Der Mann fragte mich.',
        'Er fragte mich.',
        'Der Mann, der mich sah, fragte mich.',
        'Der Mann, der mich fragte, schlief.',
        'Der Mann, der mich fragt, sieht mich.',
        'Der Mann, der mich fragte, sieht mich.',
        'Der Mann, der mich fragte, sah die Frau.',
        'Ich sah den Mann, der mich fragte.',
        'Der Mann, der mich fragte, kam.',
        'Der Mann, der mich fragt, sah mich.',
        'Er fragte die Frau.',
        'Ich frage dich.',
        'Hast du ihn gefragt?',
        'Haben Sie mich gefragt?',
        'Er fragt das.',
        'Er fragt etwas.',
        'Was hat er gefragt?',
        'Wen hast du gefragt?',
        'Wen fragte er?',
        'Der Mann, den ich fragte, sah mich.',
        'Ich frage mich.',
        'Er fragt sich.',
        'Er wurde gefragt.',
        'Ich wurde gefragt.',
        'Er fragt die Polizei.',
        'Ich frage ihn und sie.',
        'Ich frage ihn und sie mich.',
        'Der Mann fragt mich und die Frau dich.',
        'Er fragt das Kind.',
        'Er hat mich gestern gefragt.',
        'Sie fragt ihn.',
        'Er fragt ihn.',
    ),
    'fragen-double': (
        'Der Mann, der mich etwas fragte, sah mich.',
        'Darf ich Sie etwas fragen?',
        'Er fragt mich etwas.',
        'Er fragt mich nichts.',
        'Er fragt mich das.',
        'Er fragte mich eine Frage.',
        'Er fragte die Lehrerin etwas.',
        'Ich habe dich etwas gefragt.',
        'Ich habe ihn das gefragt.',
        'Was hast du mich gefragt?',
        'Was hast du ihn gefragt?',
        'Was hast du sie gefragt?',
        'Wen hast du das gefragt?',
        'Wen fragte er was?',
        'Was fragt er mich?',
        'Das hat er mich gefragt.',
        'Das hat er ihn gefragt.',
        'Ich weiß, was er mich fragte.',
        'Er fragt sich das.',
        'Ich wurde etwas gefragt.',
        'Was wurde ich gefragt?',
        'Was wurde er gefragt?',
        'Er fragt ihn etwas.',
        'Er fragt ihn das.',
        'Er fragt ihn nichts.',
        'Er fragt ihn die Frage.',
        'Er fragt sie das.',
        'Er fragt die Frau die Frage.',
        'Er fragt mich die Uhrzeit.',
        'Er fragt mich den Namen.',
        'Ich frage jemanden etwas.',
        'Ich frage das Kind etwas.',
        'Er fragt die Firma etwas.',
        'Was hast du ihn gestern gefragt?',
        'Er fragte uns etwas.',
        'Er fragte die Frau etwas.',
    ),
    'fragen-np-int': (
        'Er fragte mich, ob ich komme.',
        'Er fragte mich, wer ich bin.',
        'Er fragte mich, wo ich wohne.',
        'Er fragt mich, was ich will.',
        'Er wurde gefragt, ob er kommt.',
        'Er fragt dich, wann du kommst.',
        'Er fragte mich, ob sie ihn sieht.',
        'Er fragt mich, wen ich kenne.',
        'Er fragt mich, ob sie kommt.',
        'Er fragt mich, was er tun soll.',
        'Sie fragte mich, ob ich ihr helfen kann.',
        'Sie hat ihn gefragt, wo er wohnt.',
        'Er fragte den Lehrer, ob er kommt.',
        'Er fragt mich, wie ich heiße.',
        'Ich frage ihn, wie es ihm geht.',
        'Sie fragt ihn, was er will.',
    ),
    'fragen-refl-int-i': (
        'Er fragt sich, ob ich komme.',
        'Er fragte sich, was er tun sollte.',
        'Ich frage mich, ob er kommt.',
        'Ich frage mich, wie das geht.',
        'Ich frage mich, was er gesagt hat.',
    ),
    'fragen_nach-p-var': (
        'Der Mann, der mich nach dem Weg fragte, sah mich.',
        'Er fragte mich nach dem Weg.',
        'Er fragt mich nach dem Preis.',
        'Er fragt ihn nach der Zeit.',
        'Er fragt dich nach dem Weg.',
    ),
    'fragen-i-var-itr': (
        'Er fragte.',
    ),
    'fragen-int-i': (
        'Er fragt, wer ich bin.',
        'Er fragt, wo ich wohne.',
    ),
    None: (
        'Er fragt mir.',
        'Er fragte mir etwas.',
        'Er fragte mir das.',
        'Er fragt mir, ob ich komme.',
        'Er fragt mich ihn.',
        'Er fragt den Mann die Frau.',
        'Er fragt mich den Mann.',
        'Er fragt mich den Tisch.',
        'Er fragt den Tisch etwas.',
        'Er fragt mich, dass sie kommt.',
        'Er fragte mich ob ich komme.',
        'Er fragt mich nach den Weg.',
        'Er fragt die Frau den Mann.',
        'Er fragt mich einen Hund.',
        'Er fragt mich die Frau.',
        'Wem hast du gefragt?',
        'Er fragt mich mir.',
        'Der Mann, der mir fragte, sah mich.',
        'Der Mann der mich fragte sah mich.',
        'Er fragt ihn, dass er kommt.',
        'Er fragt mich ob er kommt.',
    ),
}

UNIQUE = {
    'Der Mann, der mich fragte, sah mich.',
    'Der Mann fragte mich.',
    'Er fragte mich.',
    'Der Mann, der mich etwas fragte, sah mich.',
    'Darf ich Sie etwas fragen?',
    'Er fragt mich etwas.',
    'Er fragt mich nichts.',
    'Er fragt mich das.',
    'Ich habe dich etwas gefragt.',
    'Was hast du mich gefragt?',
    'Was hast du ihn gefragt?',
    'Was hat er gefragt?',
    'Wen hast du gefragt?',
    'Wen hast du das gefragt?',
    'Was fragt er mich?',
    'Das hat er mich gefragt.',
    'Der Mann, den ich fragte, sah mich.',
    'Er fragte mich, ob ich komme.',
    'Er fragte mich, wer ich bin.',
    'Er fragte mich, wo ich wohne.',
    'Er fragt sich, ob ich komme.',
    'Er wurde gefragt.',
    'Ich wurde gefragt.',
    'Er fragt ihn etwas.',
    'Er fragt ihn das.',
    'Er fragt ihn nichts.',
    'Der Mann fragt mich und die Frau dich.',
    'Ich frage jemanden etwas.',
    'Er fragt die Firma etwas.',
    'Er fragt mich, wen ich kenne.',
}
EXPECTED = {sentence: frame for frame, items in FRAMES.items() for sentence in items}
SENTENCES = list(EXPECTED)


def roles(sentence, row):
    rels = list(predicates(row))

    def ep(name, span=None):
        return next(p for p in rels if p['name'] == name and (not span or p['span'] == span))

    if sentence == 'Der Mann, der mich fragte, sah mich.':
        ask = ep('_fragen_v_n-a-haben_rel')
        see = ep('_sehen_v_n-a-haben_rel')
        return (ask['ARG1'] == ep('_mann_n_rel')['ARG0'] == see['ARG1']
                and ask['ARG2'] == ep('_pron_n_rel', '14:18')['ARG0']
                and see['ARG2'] == ep('_pron_n_rel', '31:36')['ARG0'])
    if sentence == 'Er fragte mich, wo ich wohne.':
        return ep('_fragen_v_n-a-h-haben_rel')['ARG3'] == ep('_wohnen_v_n-haben_rel')['LBL']
    if EXPECTED[sentence] == 'fragen-double':
        ask = ep('_fragen_v_n-a-a-haben_rel')
        if sentence == 'Er fragt mich etwas.':
            return (ask['ARG2'] == ep('_pron_n_rel', '9:13')['ARG0']
                    and ask['ARG3'] == ep('_thing_n_rel')['ARG0'])
        if sentence == 'Was hast du mich gefragt?':
            return (ask['ARG2'] == ep('_pron_n_rel', '12:16')['ARG0']
                    and ask['ARG3'] == ep('thing')['ARG0'])
        if sentence == 'Wen hast du das gefragt?':
            return (ask['ARG2'] == ep('person_rel')['ARG0']
                    and ask['ARG3'] == ep('_pron_n_deictic_rel')['ARG0'])
        if sentence == 'Was wurde ich gefragt?':
            return (ask['ARG2'] == ep('parg_d_rel')['ARG2'] == ep('_pron_n_ppro_rel')['ARG0']
                    and ask['ARG3'] == ep('thing')['ARG0'])
    return True


def check(rows):
    for sentence, readings in zip(SENTENCES, rows):
        frame = EXPECTED[sentence]
        if frame is None:
            if readings:
                yield f'{sentence} unexpected parse'
            continue
        matches = [r for r in readings if f' {frame} ' in r]
        if not matches:
            yield f'{sentence} missing {frame}'
        if sentence == 'Er fragt mich, was ich will.':
            # A supplementary relative can also refer to the asking event.
            # Require exactly one of each and check both semantic links.
            kinds = []
            for row in readings:
                ep = {p['name']: p for p in predicates(row)}
                want = ep.get('_wollen_v_n-a-haben_rel', {}).get('LBL')
                link = ep.get('continuation_rel', {})
                if want and 'SF: ques ' in row and ep.get('_fragen_v_n-a-h-haben_rel', {}).get('ARG3') == want:
                    kinds.append('question')
                elif (want and 'SF: ques ' not in row and link.get('ARG2') == want
                      and link.get('ARG1') == ep.get('_fragen_v_n-a-haben_rel', {}).get('ARG0')):
                    kinds.append('relative')
            if len(readings) != 2 or sorted(kinds) != ['question', 'relative']:
                yield f'{sentence} expected one selected question and one event relative'
        if sentence in UNIQUE and len(readings) != 1:
            yield f'{sentence} expected one reading, got {len(readings)}'
        for row in matches:
            try:
                valid = roles(sentence, row)
            except (StopIteration, KeyError):
                valid = False
            if not valid:
                yield f'{sentence} incorrect roles for {frame}'
