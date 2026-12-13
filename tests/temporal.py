"""Semantic and constituency checks for the temporal attachment regression."""
import re


# These inputs use each predicate once. An edge (source, target) means
# that the source's ARG1 and the target's ARG0 must be the same variable.
EDGES = {
    'Heute ist der Mann extrem müde.': [('heute', 'müde'), ('extrem', 'müde'), ('müde', 'mann')],
    'Heute ist der Mann sehr müde.': [('heute', 'müde'), ('sehr', 'müde'), ('müde', 'mann')],
    'Der Mann ist heute extrem müde.': [('heute', 'müde'), ('extrem', 'müde'), ('müde', 'mann')],
    'Gestern war Peter krank.': [('gestern', 'krank'), ('krank', 'named')],
    'Heute ist es kalt.': [('heute', 'kalt')],
    'Heute ist er krank.': [('heute', 'krank'), ('krank', 'pron')],
    'Anfangs war er müde.': [('anfangs', 'müde'), ('müde', 'pron')],
    'Kürzlich war er müde.': [('kürzlich', 'müde'), ('müde', 'pron')],
    'Heute ist der Mann krank oder müde.': [('heute', 'oder'), ('krank', 'mann'), ('müde', 'mann')],
    'Er ist krank oder müde.': [('krank', 'pron'), ('müde', 'pron')],
    'Ist er krank oder müde?': [('krank', 'pron'), ('müde', 'pron')],
    'Heute ist die Sitzung schon.': [('heute', 'sitzung')],
    'Heute ist die Sitzung wieder.': [('heute', 'sitzung')],
    'Heute ist die Sitzung noch nicht.': [('heute', 'sitzung')],
    'Heute ist die Sitzung.': [('heute', 'sitzung')],
    'Die Sitzung ist heute.': [('heute', 'sitzung')],
}
for word in ('Zunächst', 'Inzwischen', 'Momentan', 'Zurzeit', 'Anfangs', 'Heutzutage', 'Anschließend'):
    EDGES[f'{word} ist er krank.'] = [(word.lower(), 'krank'), ('krank', 'pron')]


def matches(line, edges):
    mrs, _, tree = line.partition(' ; ')
    args = {}
    for rel in mrs.split(' [ '):
        pred = re.match(r'"?_?([^_"< ]+)[^< ]*<\d+:\d+> LBL:', rel)
        if pred:
            args[pred[1]] = dict(re.findall(r'(ARG[01]): ([a-z]\d+)', rel))
    for source, target in edges:
        var = args.get(source, {}).get('ARG1')
        if not var or var != args.get(target, {}).get('ARG0'):
            return False
    # The semantic index alone cannot distinguish the low AP attachment
    # from higher attachment to the same state. Require the two-word span.
    if ('extrem', 'müde') in edges:
        return bool(re.search(r'\(\d+ isect-h \S+ 4 6 ', tree))
    return True
