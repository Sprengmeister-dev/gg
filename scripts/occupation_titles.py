"""Reviewed base forms used as occupational titles before a personal name.

The host grammar already includes Minister, Ministerin, Professor, Doktor,
Herr and Frau. Do not infer title status from capitalization alone.
"""
from pathlib import Path
import sys
import csv

TITLES = """
Trainer Trainerin Präsident Präsidentin Bundeskanzler Bundeskanzlerin
Kanzler Kanzlerin Bundespräsident Bundespräsidentin Finanzminister Finanzministerin
Vorstandschef Vorstandschefin Apotheker Apothekerin Strafrichter Strafrichterin
Torwart Torhüter Torhüterin Anwalt Anwältin Professorin Bürgermeister Bürgermeisterin
Sprecher Sprecherin Lehrer Lehrerin Richter Richterin Staatsanwalt Staatsanwältin
Rechtsanwalt Rechtsanwältin Direktor Direktorin Senator Senatorin Kanzleramtsminister
Oberbürgermeister Oberbürgermeisterin Regierungschef Regierungschefin Ministerpräsident
Ministerpräsidentin Premierminister Premierministerin Bundesminister Bundesministerin
Bundesinnenminister Bundesinnenministerin Bundeswirtschaftsminister Bundeswirtschaftsministerin
Bundesfinanzminister Bundesfinanzministerin Bundesjustizminister Bundesjustizministerin
Bundesbildungsminister Bundesbildungsministerin Bundesgesundheitsminister Bundesgesundheitsministerin
Innenminister Innenministerin Außenminister Außenministerin Justizminister Justizministerin
Wirtschaftsminister Wirtschaftsministerin Gesundheitsminister Gesundheitsministerin
Verteidigungsminister Verteidigungsministerin Verkehrsminister Verkehrsministerin
Regierungssprecher Regierungssprecherin Pressesprecher Pressesprecherin Polizeisprecher Polizeisprecherin
Chef Chefin Geschäftsführer Geschäftsführerin Vorstand
Vorstandssprecher Vorstandssprecherin Konzernchef Konzernchefin Firmenchef Firmenchefin
Firmensprecher Firmensprecherin Unternehmenssprecher Unternehmenssprecherin Finanzchef Finanzchefin
Finanzvorstand Analyst Analystin Experte Expertin Leiter Leiterin Gründer Gründerin
Chefredakteur Chefredakteurin Journalist Journalistin Autor Autorin Regisseur Regisseurin
Schauspieler Schauspielerin Sänger Sängerin Musiker Musikerin Moderator Moderatorin
Pfarrer Pfarrerin Bischof Bischöfin Papst Kardinal König Königin Prinz Prinzessin
General Kapitän Kapitänin Bundestrainer Bundestrainerin Nationaltrainer Nationaltrainerin
Coach Stürmer Stürmerin Verteidiger Verteidigerin Weltmeister Weltmeisterin
Nationalspieler Nationalspielerin Sportdirektor Sportdirektorin Schiedsrichter Schiedsrichterin
""".split()


# Reviewed extensions and gender counterparts from candidates in Leipzig 2022.
NEWS_TITLES = """
Olympiasieger Olympiasiegerin Europameister Europameisterin
Rennfahrer Rennfahrerin Radsportler Radsportlerin Rallyefahrer Rallyefahrerin
Manager Managerin CEO Politiker Politikerin Landrat Landrätin Obmann Obfrau Fraktionschef
Fraktionschefin Künstler Künstlerin Spieler Spielerin Pilot Pilotin Architekt Architektin
Generalsekretär Generalsekretärin Torjäger Torjägerin Cheftrainer Cheftrainerin Spielertrainer
Innenverteidiger Innenverteidigerin Angreifer Angreiferin Unternehmer Unternehmerin Redakteur
Redakteurin Vizebürgermeister Vizebürgermeisterin Teamchef Mittelfeldspieler Mittelfeldspielerin
Veranstalter Veranstalterin Schriftsteller Schriftstellerin Ortsvorsteher Ortsvorsteherin Ökonom
Ökonomin Intendant Intendantin Produzent Produzentin Abwehrspieler Abwehrspielerin
Hauptgeschäftsführer Hauptgeschäftsführerin Dirigent Dirigentin Parteichef Parteichefin
Kommandant Kommandantin Staatssekretär Staatssekretärin Projektleiter Projektleiterin
Vizepräsident Vizepräsidentin Gitarrist Gitarristin Komponist Komponistin Fahrer Fahrerin
Historiker Historikerin Chefcoach Einsatzleiter Meteorologe Meteorologin Schulleiter
Schulleiterin Klubobmann Premier Spielmacher Spielmacherin Oberstaatsanwalt Polizist Polizistin
Juror Jurorin Abteilungsleiter Abteilungsleiterin Forscher Forscherin Arzt Ärztin Politologe
Politologin Landeshauptmann Landeschef Landeschefin Landwirt Landwirtin Organisator
Organisatorin Fotograf Fotografin Komiker Komikerin Gouverneur Gouverneurin Generaldirektor
Generaldirektorin Mediziner Medizinerin Designer Designerin Kurator Kuratorin Ratsherr Ratsfrau
Aufsichtsratschef Aufsichtsratschefin Betriebsleiter Maler Malerin Verleger Verlegerin Diakon
Diakonin Ingenieur Ingenieurin Physiker Physikerin Polizeichef Bezirksvorsteher
Bezirksvorsteherin Betreuer Betreuerin Wissenschaftler Wissenschaftlerin Jurist Juristin
Umweltminister Umweltministerin Redaktionsleiter Redaktionsleiterin Bassist Bassistin
Politikwissenschaftler Museumsdirektor Museumsdirektorin Philosoph Philosophin Redaktor
Redaktorin Biologe Biologin Epidemiologe Generalmajor Firmengründer Soziologe Soziologin
Bildungsminister Bildungsministerin Landtagspräsident Landtagspräsidentin Oberstleutnant
Sozialminister Sozialministerin Keyboarder Keyboarderin Spielleiter Bauleiter Bauleiterin
Ministeriumssprecher Ministeriumssprecherin Bundesgeschäftsführer Modedesigner Modedesignerin
Chefvolkswirt Geschäftsleiter Volkswirt Fußballspieler Fußballspielerin Kameramann Kamerafrau
Physiotherapeut Physiotherapeutin Torwarttrainer Wissenschaftsminister Wissenschaftsministerin
Chorleiter Chorleiterin Polizeipräsident Polizeipräsidentin Kriminalhauptkommissar
Kriminalhauptkommissarin Regierungspräsident Regierungspräsidentin Erzbischof Erzbischöfin
Pastor Pastorin Abt Äbtissin Rabbiner Rabbinerin Genetiker Genetikerin Mathematiker
Mathematikerin Statistiker Statistikerin Informatiker Informatikerin Psychologe
Psychologin Chemiker Chemikerin Kultusminister Kultusministerin Finanzdirektor
Finanzdirektorin Staatspräsident Staatspräsidentin Staatschef Staatschefin Diplomat
Diplomatin Konsul Konsulin Botschafter Botschafterin Insolvenzverwalter
Insolvenzverwalterin Notar Notarin Oberst Hauptmann Kriminalkommissar Kriminalkommissarin
Museumsleiter Museumsleiterin Stadionsprecher Stadionsprecherin Satiriker Satirikerin
Kabarettist Kabarettistin Drehbuchautor Drehbuchautorin Filmemacher Filmemacherin Pianist
Pianistin Violinist Violinistin Skispringer Skispringerin Prokurist Prokuristin
Entwicklungshilfeminister Entwicklungshilfeministerin
""".split()
TITLES += NEWS_TITLES

# Head inheritance applies to this reviewed list, never to a suffix match
# in the parser. Include a counterpart only for transparent head pairs.
BASE = frozenset(TITLES)
TABLE = Path(__file__).with_name('occupation_compounds.tsv')


def compound_titles(base, records):
    pairs = {}
    for m in base:
        for f in (m+'in', m[:-1]+'in' if m.endswith('e') else '',
                  m.replace('arzt', 'ärztin'), m.replace('mann', 'frau')):
            if f != m and f in base:
                pairs[m] = f
    pairs.update({'Arzt':'Ärztin', 'Anwalt':'Anwältin', 'Koch':'Köchin',
                  'Bischof':'Bischöfin', 'König':'Königin'})
    pairs.update({v:k for k,v in pairs.items()})
    heads = sorted((w for w in base if len(w) >= 4), key=lambda w: (-len(w), w))
    result = set()
    for row in records:
        word = row['title']
        head = next((h for h in heads if word.endswith(h.lower())), None)
        if (not head or int(row['distinct_pairs']) < 2 or not word.isalpha()
                or not word.istitle() or word in base):
            raise ValueError(f'Check title evidence for {word}')
        result.add(word)
        if head in pairs:
            result.add(word[:-len(head)] + pairs[head].lower())
    return result - base


with TABLE.open(encoding='utf8') as src:
    COMPOUNDS = compound_titles(BASE, csv.DictReader(src, delimiter='\t'))

# Additional lexicalized titles. Do not build feminine counterparts by
# adding -in to arbitrary stems (e.g. Rat, Arzt, Anwalt).
ROLES = """
Altkanzler Altkanzlerin Gemeinderat Gemeinderätin Stadtrat Stadträtin
Landesrat Landesrätin Nationalrat Nationalrätin Bundesrat Bundesrätin
Regierungsrat Regierungsrätin Tormann Torfrau Schlussmann Schlussfrau
Pflegevater Pflegemutter Vorgänger Vorgängerin Nachfolger Nachfolgerin
Stellvertreter Stellvertreterin Amtsinhaber Amtsinhaberin Illustrator Illustratorin
Comedian Kabarettist Kabarettistin Reporter Reporterin Berater Beraterin
Ernährungsberater Ernährungsberaterin Korrespondent Korrespondentin
Regionalkorrespondent Regionalkorrespondentin Kolumnist Kolumnistin
Klimaaktivist Klimaaktivistin Umweltschützer Umweltschützerin
Strafrechtler Strafrechtlerin Preisträger Preisträgerin Nobelpreisträger Nobelpreisträgerin
Klimaschutzpreisträger Klimaschutzpreisträgerin Militärstratege Militärstrategin
Wirtschaftsminister Wirtschaftsministerin Arbeitsminister Arbeitsministerin
Familienminister Familienministerin Energieminister Energieministerin
Hauptdarsteller Hauptdarstellerin
Oberstaatsanwalt Oberstaatsanwältin Polizeihauptkommissar Polizeihauptkommissarin
Heimleiter Heimleiterin Studienautor Studienautorin Vikar Vikarin
Spitzenkandidat Spitzenkandidatin Unternehmenschef Unternehmenschefin
""".split()
# Additional role designations in journalistic register. These are
# lexical classes, not a conversion of human nouns into titles. The
# combining rule still requires an independently licensed person's name.
PRESS_ROLES = """
Grundschulleiter Grundschulleiterin Schulleiter Schulleiterin
Dschungelcamper Dschungelcamperin Debütant Debütantin Star
Keeper Keeperin Torjäger Torjägerin Torschütze Torschützin
Teamkollege Teamkollegin Kollege Kollegin Amtskollege Amtskollegin
Parteikollege Parteikollegin Fraktionskollege Fraktionskollegin
Investor Investorin Inhaber Inhaberin Eigentümer Eigentümerin
Mitarbeiter Mitarbeiterin Betreiber Betreiberin Besitzer Besitzerin
Pächter Pächterin Initiator Initiatorin Kandidat Kandidatin
Vorgänger Vorgängerin Nachfolger Nachfolgerin Mitbewerber Mitbewerberin
Kämmerer Kämmerin Schatzmeister Schatzmeisterin Wehrführer Wehrführerin
Kreisbrandmeister Kreisbrandmeisterin Stadtbrandmeister Stadtbrandmeisterin
Jugendwart Jugendwartin Schriftführer Schriftführerin Kassierer Kassiererin
Kantonsrat Kantonsrätin Gemeinderat Gemeinderätin Verkehrsstadtrat Verkehrsstadträtin
Landesrat Landesrätin Vorstandsmitglied Rektor Rektorin
Ermittler Ermittlerin Kommissar Kommissarin Stadtplaner Stadtplanerin
Revierförster Revierförsterin Förster Försterin Erzieher Erzieherin
Hotelier Bäckermeister Bäckermeisterin Starkoch Starköchin
Sternekoch Sterneköchin Generalleutnant Pater Ordensschwester
Archäologe Archäologin Virologe Virologin Strafrechtler Strafrechtlerin
Ernährungsberater Ernährungsberaterin Deutschlehrer Deutschlehrerin
Kritiker Kritikerin Aktivist Aktivistin Publizist Publizistin
Kommentator Kommentatorin Illustrator Illustratorin Kolumnist Kolumnistin
Comedian Entertainer Entertainerin Influencer Influencerin
Frontmann Frontfrau Sopranistin Organist Organistin Kapellmeister Kapellmeisterin
Bandleader Bandleaderin Trompeter Trompeterin Schlagzeuger Schlagzeugerin
Fußballer Fußballerin Sprinter Sprinterin Biathlet Biathletin
Kreisläufer Kreisläuferin Lokalmatador Lokalmatadorin
Rückkehrer Rückkehrerin Herausforderer Herausforderin Sturmpartner Sturmpartnerin
Leistungsträger Leistungsträgerin Neuzugang Routinier Youngster
Schlussmann Schlussfrau Topscorer Topscorerin Stammkeeper Stammkeeperin
Oppositionsführer Oppositionsführerin Parteichef Parteichefin Linkenchef Linkenchefin
""".split()
TITLES += sorted((set(ROLES) | set(PRESS_ROLES) | COMPOUNDS) - BASE)


def render():
    assert len(TITLES) == len(set(TITLES))
    entries = [';;; Generated by scripts/occupation_titles.py. Do not edit by hand.',
               ';;; SPDX-License-Identifier: LGPLLR', '']
    for stem in sorted(TITLES):
        pred = stem.lower()
        key = pred.translate(str.maketrans({'ä': 'ae', 'ö': 'oe', 'ü': 'ue', 'ß': 'ss'}))
        agr = 'c-s-f' if stem.endswith(('in', 'frau')) else 'c-s-g'
        entries.extend((f'occupation-{key} := title-noun-le &',
                        f' [ MORPH.LIST.FIRST.STEM < "{stem}" >,',
                        f'   SYNSEM.LKEYS [ KEYAGR {agr}, KEYREL "_{pred}_n_rel",',
                        '                   KEYSORT human, MCLASS pclass ],',
                        '   TOKENS.+LIST *native-trait-list* ].', ''))
    return '\n'.join(entries)


if __name__ == '__main__':
    destination = Path(__file__).resolve().parent.parent / 'occupation-titles.tdl'
    if sys.argv[1:] == ['--write']:
        destination.write_text(render(), encoding='utf8')
    if destination.read_text(encoding='utf8') != render():
        sys.exit('Regenerate with scripts/occupation_titles.py --write')
    print(len(TITLES), 'occupational titles')
