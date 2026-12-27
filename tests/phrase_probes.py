"""Exercise intervention spans without access to the research corpora."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from phrase_probes import render, sites


def run(text, tokens):
    row = dict(text=text, id='sample', tokens=[
        (key, word, word, pos, '_', feats, head, rel)
        for key, word, pos, feats, head, rel in tokens])
    return render(row, list(sites(row)))


if __name__ == '__main__':
    article = ('2', 'dem', 'DET', '_', '3', 'det')
    garden = ('3', 'Garten', 'NOUN', 'Case=Dat|Number=Sing|Gender=Masc', '0', 'obl')
    prep = ('1', 'in', 'ADP', '_', '3', 'case')
    assert run('im Garten', [('1-2', 'im', '_', '_', '_', '_'), prep, article, garden]) == 'im Mann'
    assert run('im Garten', [('2', 'im', 'ADP', '_', '3', 'case'), garden]) == 'im Mann'
    assert run('in dem Garten', [prep, article, garden]) == 'in dem Mann'
    other = ('2', 'dem', 'DET', '_', '0', 'det')
    assert run('dem Garten', [other, garden]) == 'dem Garten'
    assert run('dem Garten', [article, garden]) == 'Dem Mann'
    assert run('am Garten', [prep, garden]) == 'am Garten'
    print('Contractions, boundaries and alignment passed.')
