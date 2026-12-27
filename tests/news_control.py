"""Object case, scope and controller identity in finite and infinitival clauses."""
import re

from coord_root import SENTENCE_ROOTS
from questions import linked

PARTICLE = {
    'fordert die Frau auf': 'auf+fordern', 'fordert die Frau dazu auf': 'auf+fordern',
    'forderte die Frau auf': 'auf+fordern', 'ruft die Frau auf': 'auf+rufen',
    'rief die Frau auf': 'auf+rufen', 'hält die Frau an': 'an+halten',
    'lädt die Frau ein': 'ein+laden', 'weist die Frau an': 'an+weisen',
    'hat die Frau aufgefordert': 'auf+fordern', 'hat die Frau aufgerufen': 'auf+rufen',
}
OBJECT = {f'Er {v}, zu gehen.': '_'+p+'_v_n-a-h-haben_rel' for v,p in PARTICLE.items()
          if 'dazu' not in v}
ACC = 'bittet ermutigt warnt veranlasst verpflichtet zwingt beauftragt nötigt überredet hindert drängt beschuldigt'.split()
DAT = 'rät erlaubt empfiehlt gestattet untersagt'.split()
SEPARATED = [('fordert','auf'), ('weist','an'), ('ruft','auf'), ('lädt','ein'), ('hält','an')]
PERFECT = ['aufgefordert', 'angewiesen', 'aufgerufen', 'eingeladen', 'angehalten']
SUBJECT = {
    'hofft':'hoffen-dass', 'beabsichtigt':'beabsichtigen', 'erwägt':'erwägen',
    'meint':'meinen', 'erwartet':'erwarten', 'überlegt':'überlegen', 'beschließt':'beschließen',
    'fürchtet':'fürchten', 'befürchtet':'befürchten', 'versichert':'versichern',
    'beteuert':'beteuern', 'bedauert':'bedauern', 'bestreitet':'bestreiten',
    'verkündet':'verkünden', 'erklärt':'erklären', 'kündigt an':'an+kündigen',
    'gibt an':'an+geben', 'schließt aus':'aus+schließen', 'räumt ein':'ein+räumen',
    'strebt an':'an+streben', 'bietet an':'an+bieten', 'lehnt ab':'ab+lehnen',
}
SIMPLE = {f'Die Frau {v}, zu kommen.': f'_{p}_v_n-h-haben_rel' for v,p in SUBJECT.items()}
GOOD = [f'Er {v} ihn, zu gehen.' for v in ACC] + [f'Er {v} ihm, zu gehen.' for v in DAT]
GOOD += [f'Er wird {form}, zu gehen.' for form in PERFECT + ['gebeten', 'gezwungen', 'veranlasst']]
MODAL = ['Er ist zu sehen.', 'Das Buch ist zu lesen.', 'Er hat das Buch zu lesen.',
         'Das Buch ist leicht zu lesen.', 'Diese Aufgabe ist nicht zu lösen.']
READ = ['Er bittet ihn, zu lesen.', 'Er hofft, zu lesen.', 'Er fordert ihn auf, zu lesen.',
        'Er wird aufgefordert, zu lesen.', 'Er hat ihn aufgefordert, zu lesen.']
PASSIVE = ['Er hofft, gesehen zu werden.', 'Er bittet ihn, gesehen zu werden.',
           'Er fordert ihn auf, gesehen zu werden.', 'Er hat ihn aufgefordert, gesehen zu werden.']
WEATHER = ['Es fängt an zu regnen.', 'Es hört auf, zu regnen.', 'Es fing an zu regnen.',
           'Es hat aufgehört zu regnen.', 'Es hat angefangen, zu regnen.',
           'Es beginnt zu regnen.', 'Es beginnt, zu regnen.']
PERSONAL = ['Er fängt an zu lesen.', 'Er hört auf zu arbeiten.', 'Er hört auf, zu arbeiten.',
            'Er hat aufgehört zu arbeiten.', 'Er hat aufgehört, zu arbeiten.',
            'Er beginnt zu arbeiten.', 'Er beginnt, zu arbeiten.',
            'Er will aufhören zu arbeiten.', 'Er will anfangen, das Buch zu lesen.',
            'Er will aufhören, das Buch zu lesen.']
GOOD += MODAL + READ + PASSIVE + WEATHER + PERSONAL + [
    'Er weiß, dass sie aufgehört hat zu lesen.', 'Er weiß, dass sie anfängt zu lesen.',
    'Er fängt den Ball.', 'Er hört auf.', 'Sie hört auf den Mann.',
    'Er fordert ihn zum Gehen auf.', 'Er fordert ihn zu dem Spiel auf.',
    'Er fordert ihn dazu auf.', 'Er fordert ihn dazu auf, zu gehen.',
    'Er fordert die Frau dazu auf, zu gehen.', 'Er fordert die Frau auf, das Buch zu lesen.',
    'Er hat die Frau aufgefordert, das Buch zu lesen.', 'Er lädt die Frau ein, zu kommen.',
    'Er wirft ihm vor, zu spät zu kommen.', 'Er schlägt ihm vor, zu gehen.',
    'Er gibt an, den Mann gesehen zu haben.', 'Er hat angekündigt, zu kommen.',
    'Er hofft, den Mann zu sehen.', 'Er hat gehofft, zu kommen.',
    'Er erzählt, dass er schläft.', 'Er erzählt ihr, dass sie kommt.',
    'Er erzählt, sie komme.', 'Er erzählt ihr, sie komme.', 'Er erzählt ihr, wie sie kommt.',
    'Er erklärt ihr, dass sie kommt.', 'Er berichtet ihr, dass sie kommt.',
    'Er erzählt: „Sie kommt.“', 'Er argumentiert.', 'Hier wird argumentiert.',
    'Er spekuliert.', 'Er will nicht spekulieren und nicht antworten.',
    'Er argumentiert, dass er kommt.', 'Er spekuliert, dass er kommt.',
    'Sie enthält ihm die Bilder vor.', 'Sie hat ihm die Bilder vorenthalten.',
    'Die Bilder werden ihm vorenthalten.', 'Er ist über sich hinausgewachsen.',
    'Er nimmt ab.', 'Er nimmt zu.', 'Das spricht dagegen.', 'Er spricht dazwischen.',
    'Das Angebot soll sukzessive ausgebaut werden.',
]
BAD = [f'Er {v} {p}, zu gehen.' for v in ACC for p in ('er', 'ihm')]
BAD += [f'Er {v} {p}, zu gehen.' for v in DAT for p in ('er', 'ihn')]
BAD += [f'Er {v} {p} {part}, zu gehen.' for v,part in SEPARATED for p in ('er','ihm')]
BAD += [f'Er hat {p} {form}, zu gehen.' for form in PERFECT for p in ('er','ihm')]
BAD += [
    'Er beginnt zu regnen.', 'Er hört auf zu regnen.', 'Er fängt an zu regnen.',
    'Er hört auf arbeiten.', 'Er fängt an arbeiten.', 'Er bietet an arbeiten.',
    'Er lehnt ab arbeiten.', 'Er hört zu arbeiten.',    'Er fordert ihm zum Gehen auf.', 'Er fordert ihn zu den Spiel auf.',    'Er fordert ihn an, zu gehen.', 'Er ruft ihn an, zu gehen.', 'Er fordert ihn auf, gehen.',
    'Er fordert ihn auf, er geht.', 'Er fordert auf, zu gehen.',
    'Er wirft ihn vor, zu gehen.', 'Er schlägt ihn vor, zu gehen.',
    'Er erzählt sie, dass er kommt.', 'Er erzählt er kommt.', 'Er erzählt ihr, er kommen.',
    'Er hat ihn angefordert, zu gehen.', 'Er hat ihn angerufen, zu gehen.',
    'Er hofft, den Mann sehen.', 'Er kündigt an, den Mann sehen.',
]
SENTENCES = [*OBJECT,*SIMPLE,*GOOD,*BAD]


def controls(r, pred, role, verb):
    content = re.search(fr'"{re.escape(pred)}"<[^>]*> LBL: h\d+ (?:(?!  \[ ).)*?{role}: (h\d+)', r)
    target = re.search(fr'"{re.escape(verb)}"<[^>]*> LBL: (h\d+)', r)
    return content and target and f'{content[1]} qeq {target[1]}' in r


def run(parse, ace, image):
    rows = parse(ace, image, SENTENCES, roots=SENTENCE_ROOTS, trees=True)
    for text, readings in zip(SENTENCES, rows):
        if bool(readings) != (text not in BAD):
            yield f'{text} Reading count {len(readings)}.'
        if text in PERSONAL + WEATHER and len(readings) != 1:
            yield f'{text} Expected one phase predicate.'
        if text in WEATHER and any(' es-expl-nom ' not in r for r in readings):
            yield f'{text} Expected a weather expletive.'
        if text in OBJECT or text in SIMPLE:
            obj = text in OBJECT
            pred = OBJECT[text] if obj else SIMPLE[text]
            verb = '_gehen_v_n-sein_rel' if obj else '_kommen_v_n-sein_rel'
            if readings and not any(
                    linked(r,pred,'ARG2' if obj else 'ARG1','_frau_n_rel') and
                    linked(r,verb,'ARG1','_frau_n_rel') and
                    controls(r,pred,'ARG3' if obj else 'ARG2',verb) for r in readings):
                yield f'{text} Check controlled argument and scope.'
        for r in readings:
            if text in READ and ' pers-passiv-lrule-1 ' in r:
                yield f'{text} Modal passive under control.'
            if text in PASSIVE and ' werden-pas-gen ' not in r:
                yield f'{text} Missing passive auxiliary.'
            if text in ['Er nimmt ab.', 'Er spricht dazwischen.'] and (
                    '_zu+nehmen_v_' in r or '_dagegensprechen_v_' in r):
                yield f'{text} Predicate disagrees with particle.'
            if text in ('Er argumentiert, dass er kommt.', 'Er spekuliert, dass er kommt.',
                        'Er erzählt, dass er schläft.') and ' dass-mod ' in r:
                yield f'{text} Unlicensed adjunct.'
