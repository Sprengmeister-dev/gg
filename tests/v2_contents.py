"""Selected declarative V2 with a comma, including coordinated content."""
import re

from coord_root import SENTENCE_ROOTS

SIMPLE = [
    'Er sagte gestern, er komme.', 'Er hat dazu gesagt, er komme.', 'Er hat dazugesagt, er komme.', 'Er glaubt fest, er komme.',
    'Er sagt, er schläft.', 'Er sagt, er schlafe.', 'Er sagt, er werde schlafen.',
    'Er sagt, er sei müde.', 'Er sagt, sie kommen.', 'Er sagt, Peter schlafe.',
    'Er sagt, der Mann schläft.', 'Er sagte, er schlief.', 'Er sagt mir, er schläft.',
    'Er hat gesagt, er schläft.', 'Er hat mir gesagt, er sei krank.',
    'Er sagt, heute schläft er.', 'Heute sagt er, er kommt.',
    'Er sagt, er schläft und liest.', 'Er sagt, er schläft?',
    'Er will sagen, er schlafe.', 'Sie behauptet, der Mann sei müde.',
    'Ich glaube, er schläft.', 'Er glaubt, er kann kommen.',
]
NESTED = ['Er sagt, er glaube, sie komme.', 'Er sagt, dass Peter glaube, sie schlafe.']
JOINT = ['Er glaubt, sie kommt und er geht.', 'Er sagt, er komme und sie gehe.',
         'Er sagt, der Mann schläft und die Frau liest.',
         'Sie behauptet, er kommt und sie geht.']
AMBIGUOUS = ['Ich denke, er schläft.', 'Sie meint, er schläft.', 'Sie erklärt, er schlafe.']
OTHER = ['Er schläft, der Mann sei müde.', 'Er ist froh, er schläft.', 'Er fragt, er kommt.',
         'Er sagt, dass er schläft.', 'Er sagt: Er kommt.', 'Er sagt, wer schläft.',
         'Er sagt, wann er kommt.', 'Wie er sagt, schläft der Mann.', 'Sie kommt und er geht.']
BAD = ['Er sagt er schläft.', 'Er sagt, Er schläft.', 'Er sagt, schläft er.',
       'Er glaubt, kommt er?', 'Er sagt; er kommt.', 'Er sagt: er kommt.',
       'Er sagt, er kommen.', 'Er sagt, er kommt', 'Er glaubt, weil er müde ist.',
       'Wie er sagt, der Mann schläft.', 'Er bedauert, er kommt.',
       'Er bezweifelt, der Mann sei krank.', 'Er leugnet, er schläft.']
SEPARABLE = 'Er sagt dazu, er komme.'
SENTENCES = [SEPARABLE] + SIMPLE + NESTED + JOINT + AMBIGUOUS + OTHER + BAD


def run(parse, ace, image):
    for text, rows in zip(SENTENCES, parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)):
        if bool(rows) != (text not in BAD):
            yield f'{text} Unexpected reading count {len(rows)}.'
        selected = [r for r in rows if ' clause-proj ' in r or ' coordinated-clause-proj ' in r]
        # The finite spelling does not decide between a PP and the
        # particle of dazusagen. The two perfects disambiguate them.
        if text in (SEPARABLE, 'Er hat dazu gesagt, er komme.', 'Er hat dazugesagt, er komme.'):
            want = {'particle', 'pp'} if text == SEPARABLE else (
                {'particle'} if 'dazugesagt' in text else {'pp'})
            found = set()
            for row in selected:
                if '_dazu+sagen_v_n-h-haben_rel' in row and '_dazu_x_sel_rel' in row:
                    found.add('particle')
                if '_sagen_v_n-h-haben_rel' in row and ' dazu-pav-mod ' in row:
                    found.add('pp')
            if found != want:
                yield f'{text} Wrong analysis of dazu, got {found}.'
        if len(selected) != (2 if text == SEPARABLE else int(text not in OTHER + BAD)):
            yield f'{text} Unexpected number of selected readings {len(selected)}.'
        for r in selected:
            if (' coordinated-clause-proj ' in r) != (text in JOINT):
                yield f'{text} Wrong scope of V2 coordination.'
            if r.count(' clause-proj ') != (2 if text == NESTED[0] else int(text not in JOINT)):
                yield f'{text} Wrong embedding depth.'
            if text in ('Er sagt, er schläft.', 'Er sagt, er schlafe.', 'Er hat gesagt, er schläft.'):
                content = re.search(r'"_schlafen_v_n-haben_rel"<[^>]*> LBL: (h\d+) ', r)
                if not content or not re.search(r'"_sagen_v_n-h-haben_rel"[^]]*ARG2: '+content[1]+' ', r):
                    yield f'{text} The speech verb must take scope over sleep.'
