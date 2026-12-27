"""State participants are linked to the participle, including under fühlen."""
import re
from coord_root import SENTENCE_ROOTS
from coord_series import predicates

STIMULI = {
    'bedroht': 'bedrohen', 'beunruhigt': 'beunruhigen', 'beeindruckt': 'beeindrucken',
    'begeistert': 'begeistern', 'überfordert': 'überfordern', 'verunsichert': 'verunsichern',
    'belastet': 'belasten', 'überrascht': 'überraschen', 'enttäuscht': 'enttäuschen',
    'erfreut': 'erfreuen', 'fasziniert': 'faszinieren',
}
LINKS = {f'Sie ist von dem Mann {form}.': lemma for form, lemma in STIMULI.items()}
LINKS.update({
    'Er fühlt sich von dem Mann bedroht.': 'bedrohen',
    'Das Haus ist von einem Garten umgeben.': 'umgeben',
    'Das Haus ist von einem Garten begrenzt.': 'begrenzen',
    'Das Haus ist von dem Mann bewohnt.': 'bewohnen',
})
ACTIVE = ['Der Mann beeindruckt sie.', 'Der Mann fasziniert sie.']
EVENT = ['Sie wird von dem Mann bedroht.', 'Sie wird von dem Mann beeindruckt.',
         'Sie wird von dem Mann fasziniert.']
RETAIN = ['Der Weg wird gegangen.', 'Der Weg ist oft gegangen worden.',
          'Er ist gegangen.', 'Sie ist durch den Mann beunruhigt.']
EXCLUDE = ['Das Buch ist von dem Mann gelesen.', 'Das Haus ist von dem Mann gebaut.',
           'Sie ist von dem Mann gesehen.', 'Sie ist von den Mann bedroht.',
           'Sie ist mit dem Mann bedroht.', 'Sie ist von dem Mann bedrohen.',
           'Sie ist durch den Mann bedroht.']
BAD = ['Er will gegangen.', 'Der Mann beeindruckt ihm.', 'Der Mann fasziniert ihm.']
SENTENCES = [*LINKS, *ACTIVE, *EVENT, *RETAIN, *EXCLUDE, *BAD]


def linked(row, word, inner):
    eps = {ep['name']: ep for ep in predicates(row)}
    actor = eps.get('_mann_n_rel', eps.get('_garten_n_rel', {})).get('ARG0')
    holder = eps.get('_haus_n_rel', eps.get('_pron_n_ppro_rel', {})).get('ARG0')
    state = eps.get(f'_{word}_v_n-a-haben_rel', {})
    if not (actor and holder and actor != holder
            and state.get('ARG1') == actor and state.get('ARG2') == holder
            and eps.get('_von_p_sel_rel', {}).get('ARG2') == actor
            and eps.get('parg_d_rel', {}).get('ARG2') == holder):
        return False
    if inner:
        experience = eps.get('_fühlen_v_refl-haben_rel', {})
        holes = dict(re.findall(r'(h\d+) qeq (h\d+)', row.partition(' ; ')[0]))
        return (experience.get('ARG1') == holder
                and holes.get(experience.get('ARG2')) == state['LBL'])
    return True


def run(parse, ace, image):
    for text, rows in zip(SENTENCES, parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)):
        selected = [r for r in rows if ' state-von-' in r]
        if text in LINKS:
            if len(selected) != 1 or not linked(selected[0], LINKS[text], 'fühlt' in text):
                yield f'{text} Expected one state reading with both participants linked.'
        elif selected:
            yield f'{text} Leaked state alternation.'
        elif text not in EXCLUDE and bool(rows) != (text not in BAD):
            yield f'{text} Unexpected acceptability.'
        elif text in EVENT and not any(' pers-passiv-pp-lrule-1 ' in r for r in rows):
            yield f'{text} Expected verbal passive with an expressed agent.'
