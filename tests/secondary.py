"""Depictives, settings and participant control. Inspect all ACE ranks."""

from coord_series import predicates

# Current counts for the historical attachment sample.
ATTACHMENT_COUNTS = {
    'Peter ist mit dem Zug nach Berlin gefahren.': 19,
    'Peter wird mit dem Zug nach Berlin gefahren sein.': 19,
    'Wird der Mann gestern von der Frau mit dem Fernglas gesehen worden sein?': 8,
    'Peter hat das Fenster weit geöffnet.': 17,
    'Peter hat das Fenster gestern geöffnet.': 7,
    'Peter hat gestern gearbeitet und heute geschlafen.': 2,
    'Peter hätte schon gestern kommen müssen.': 5,
    'Peter hat gestern kommen wollen.': 2,
    'Gestern hat Peter im Garten geschlafen.': 2,
    'Die Tür wird von Peter mit dem Schlüssel geöffnet worden sein.': 4,
    'Der Brief ist von der Frau von Berlin nach Hamburg geschickt worden.': 33,
    # The locative NP is no longer a dative next to the adjective 'in'.
    'Peter hat in Berlin gewohnt.': 1,
    'Die Frau hat das Haus in Berlin gekauft.': 16,
}

LONG = ('Der Mann, der gestern mit seiner Frau in die Stadt gefahren ist, hat mir erzählt, '
        'dass er dort einen alten Freund getroffen hat.')
SETTINGS = ('gestern heute jetzt morgen nachher neulich vorgestern vorhin übermorgen '
            'überübermorgen dort hier da anderswo draußen oben innen daheim nebenan drüben auswärts').split()
ADVERBS = [s for w in SETTINGS for s in (f'Er spielt {w}.', f'{w.capitalize()} spielt er.')]
COPULAS = [f'Er ist {w}.' for w in SETTINGS]
MEET = ['Er hat einen Freund getroffen.', 'Er hat dort einen alten Freund getroffen.',
        'Er hat eine Frau getroffen.', 'Er hat einen Mann getroffen.']
BOTH = ['Er hat das Fenster geöffnet.', 'Er hat die Tür geschlossen.',
        'Ich will den Rechner repariert haben.', 'Ich will das Auto in die Garage gefahren haben.',
        'Er hat eine Entscheidung getroffen.', 'Er hat das Ziel getroffen.']


def transitive_grid(forms):
    return [s for form in forms.split() for obj in ('seinen Freund', 'die Frau', 'den Arzt')
            for s in (f'Er hat {obj} {form}.', f'Ich glaube, dass sie {obj} {form} hat.')]


# Cross both frames with the same human objects and V2/V-final order.
MEET += transitive_grid('getroffen begleitet besucht begrüßt konsultiert bewundert')
BOTH += transitive_grid('verletzt gerettet geweckt befreit eingeschlossen')
ACTIVITIES = [f'Er ist mit seiner Frau {v}.' for v in
              'gefahren gereist geschwommen geklettert geschlendert geschlittert gepilgert flaniert gelaufen'.split()]
CHANGES = [f'Er ist mit seiner Frau {v}.' for v in
           'angekommen eingeschlafen aufgewacht gestürzt verschwunden'.split()]
PASSIVES = ['Er wurde in die Stadt gefahren.', 'Er wurde von seiner Frau in die Stadt gefahren.']
CONTROL = ['Er ist verletzt im Garten.', 'Er ist verletzt Lehrer.']
COLD = ['Er trinkt den Kaffee kalt.', 'Er trinkt den Kaffee heiß.']
OTHERS = ['Es ist kalt.', 'Es ist heiß.', 'Die Sitzung ist heute.', 'Das war gestern.',
          'Er ist in.', 'Er kam müde nach Hause.', 'Sie fand ihn verletzt.',
          'Er hat den Mann schwer getroffen.', 'Der Mann wurde getroffen.',
          'Der Mann ist getroffen.', 'Er ist von allen geliebt Lehrer.',
          'Von allen geliebt ist er Lehrer.',
          'Er ist mit seiner Frau in die Stadt gefahren.', 'Er wurde verletzt Weltmeister.',
          'Die gestern getroffene Entscheidung ist richtig.']
SENTENCES = [LONG] + ADVERBS + COPULAS + MEET + BOTH + CONTROL + COLD + OTHERS + ACTIVITIES + CHANGES + PASSIVES


def ordinary(row):
    eps = {p['name']: p for p in predicates(row)}
    try:
        drive = eps['_fahren_v_n-sein_rel']
        meet = eps['_treffen_v_n-a-haben_rel']
        return (drive['ARG1'] == eps['_mann_n_rel']['ARG0']
                and drive['ARG0'] == eps['_gestern_a_rel']['ARG1']
                == eps['_in_p_dir_rel']['ARG1'] == eps['_mit_p_rel']['ARG1']
                and eps['_in_p_dir_rel']['ARG2'] == eps['_stadt_n_rel']['ARG0']
                and eps['_mit_p_rel']['ARG2'] == eps['_frau_n_rel']['ARG0']
                and meet['ARG0'] == eps['_dort_a_rel']['ARG1']
                and meet['ARG1'] == eps['_pron_n_ppro_rel']['ARG0']
                and meet['ARG2'] == eps['_freund_n_rel']['ARG0'])
    except KeyError:
        return False


def check(rows):
    errors = []
    for s, rr in zip(SENTENCES, rows):
        if not rr:
            errors.append(f'{s} Missing analysis.')
            continue
        if s == LONG:
            if not any(map(ordinary, rr)) or not any(' sein-pas-gen ' in r for r in rr):
                errors.append('Missing ordinary journey or passive alternative.')
            if any('secondary-predication-lrule ' in r or ' haben-t ' in r for r in rr):
                errors.append('Unexpected secondary predicate in long relative clause example.')
        if s in ADVERBS and any(' prd-secondary-predication-lrule ' in r for r in rr):
            errors.append(f'{s} Setting recast as depictive.')
        if s in ACTIVITIES and any(' participle-secondary-predication-lrule ' in r for r in rr):
            errors.append(f'{s} Motion activity projected as a copular depictive.')
        if s in PASSIVES and (not any(' werden-pas-gen ' in r for r in rr)
                              or any(' werd-kopula-np ' in r for r in rr)):
            errors.append(f'{s} Check passive versus nominal copula.')
        if s in CHANGES and not any(' sein-aux-gen ' in r for r in rr):
            errors.append(f'{s} Missing perfect of change of state.')
        if s in MEET:
            # In "dass sie die Frau ... hat", die Frau can be the subject.
            # Check the actual patient, keeping the inverted reading with
            # the underspecified pronoun as object independently available.
            if not any(' haben-aux-gen ' in r for r in rr):
                errors.append(f'{s} Missing perfect.')
            for row in rr:
                if ' haben-t ' not in row:
                    continue
                eps = list(predicates(row))
                obj = next(p['ARG2'] for p in eps if p['name'] == '_haben_v_n-a-haben_rel')
                if not any(p['name'] == '_pron_n_ppro_rel' and p['ARG0'] == obj for p in eps):
                    errors.append(f'{s} Contact recast as an object state.')
        if s in BOTH and not (any(' haben-aux-gen ' in r for r in rr)
                              and any(' haben-t ' in r and ' participle-secondary-predication-lrule ' in r
                                      for r in rr)):
            errors.append(f'{s} Need both perfect and object state.')
        if s in CONTROL:
            selected = [r for r in rr if ' participle-secondary-predication-lrule ' in r]
            if not selected:
                errors.append(f'{s} Missing controlled participle.')
            for row in selected:
                eps = {p['name']: p for p in predicates(row)}
                if eps['_verletzen_v_n-a-haben_rel']['ARG2'] != eps['_pron_n_ppro_rel']['ARG0']:
                    errors.append(f'{s} Unbound patient.')
        if s in COLD and (not any(' prd-secondary-predication-lrule ' in r for r in rr)
                          or any('_a_expl-rel' in r for r in rr)):
            errors.append(f'{s} Expected referential depictive without expletive.')
    return errors
