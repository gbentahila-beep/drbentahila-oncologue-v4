"""Étape 5 — hub « Cancers gynécologiques » (spécialité du Dr) : 665 mots -> page de référence.
Ajouts : traitements (avec liens), fertilité et vie intime, où se faire traiter à Casablanca."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer, description  # noqa: E402

F = "cancers-gynecologiques-casablanca.html"
s = lire(F)

ANCIEN_TITRE = "Cancers gynécologiques à Casablanca : guides | Dr Bentahila"
NOUVEAU_TITRE = "Cancers gynécologiques à Casablanca | Dr Rita Bentahila"
s = remplacer(s, f"<title>{ANCIEN_TITRE}</title>", f"<title>{NOUVEAU_TITRE}</title>")
s = remplacer(s, f'<meta content="{ANCIEN_TITRE}" property=og:title>', f'<meta content="{NOUVEAU_TITRE}" property=og:title>')
s = remplacer(s, f'<meta content="{ANCIEN_TITRE}" name=twitter:title>', f'<meta content="{NOUVEAU_TITRE}" name=twitter:title>')

ANCIEN_H1 = "Cancers gynécologiques pris en charge à Casablanca"
NOUVEAU_H1 = "Cancers gynécologiques à Casablanca : col, endomètre, ovaire"
s = remplacer(s, f'<h1 class="pg-h1">{ANCIEN_H1}</h1>', f'<h1 class="pg-h1">{NOUVEAU_H1}</h1>')
s = remplacer(s, f'"name":"{ANCIEN_H1}"', f'"name":"{NOUVEAU_H1}"')

s = description(s, "Cancers gynécologiques à Casablanca (col de l'utérus, endomètre, ovaire, vagin, vulve) : signes, traitements, "
                   "radiothérapie, curiethérapie. Dr Bentahila.")

BLOCS = (
    '<section class="blk"><h2 id="traitements">Les traitements</h2>'
    "<p>Le traitement dépend de l'organe touché, du stade et de votre état de santé. Plusieurs traitements sont souvent associés, "
    "dans un ordre précis :</p><ul>"
    "<li><strong>La chirurgie</strong>, faite par le gynécologue ou le chirurgien, est le premier traitement de nombreux cancers de "
    "l'endomètre, de l'ovaire et des formes débutantes du col.</li>"
    '<li><strong>La <a href="radiotherapie-externe-casablanca">radiothérapie externe</a></strong> traite le bassin avec des techniques '
    "modernes (IMRT, VMAT) qui protègent au mieux la vessie, le rectum et l'intestin.</li>"
    '<li><strong>La <a href="curietherapie-gynecologique-casablanca">curiethérapie</a></strong> délivre une dose élevée au contact de la '
    "tumeur ou de la cicatrice vaginale : elle est indispensable pour la plupart des cancers du col traités par radiothérapie, et "
    "fréquente après la chirurgie d'un cancer de l'endomètre.</li>"
    '<li><strong>La <a href="chimiotherapie-casablanca">chimiothérapie</a></strong>, souvent donnée en même temps que la radiothérapie '
    "pour le col de l'utérus, ou après la chirurgie pour l'ovaire.</li>"
    '<li><strong>Les autres traitements médicaux</strong> (<a href="immunotherapie-casablanca">immunothérapie</a>, '
    '<a href="therapies-ciblees-casablanca">thérapies ciblées</a>, <a href="hormonotherapie-casablanca">hormonothérapie</a>) '
    "dans certaines situations, selon le profil de la tumeur.</li></ul></section>"
    '<section class="blk"><h2 id="fertilite">Fertilité et vie intime</h2>'
    "<p>Chez une femme jeune, la question de la fertilité est abordée <strong>avant</strong> de commencer : selon la situation, une "
    "consultation spécialisée peut proposer de conserver des ovocytes ou de déplacer les ovaires hors de la zone de radiothérapie.</p>"
    "<p>Après une radiothérapie du bassin ou une curiethérapie, le vagin peut devenir plus sec et plus étroit : des dilatateurs, un "
    "lubrifiant et la reprise des rapports permettent de l'éviter. Une ménopause provoquée par le traitement se soulage aussi. "
    "N'hésitez pas à en parler en consultation : ces sujets font partie du soin.</p></section>"
    '<section class="blk"><h2 id="ou">Où se faire traiter à Casablanca ?</h2>'
    "<p>Le Dr Bentahila consulte à l'Hôpital Universitaire International Cheikh Khalifa (Hay Hassani) et à l'Hôpital Général de "
    "Casablanca (Sidi Bernoussi). La curiethérapie gynécologique est réalisée à l'Hôpital Cheikh Khalifa, et dans une clinique "
    "partenaire pour les patientes suivies à l'Hôpital Général. Le traitement est coordonné avec votre gynécologue et votre chirurgien.</p>"
    '<p>Un traitement vous a déjà été proposé ? Un <a href="second-avis-cancer-maroc">deuxième avis</a> est possible en consultation.</p></section>')
s = remplacer(s, '<section class="blk"><h2 id="role">', BLOCS + '<section class="blk"><h2 id="role">')
s = remplacer(s, '<a href="#role">Le rôle du Dr Bentahila</a>',
              '<a href="#traitements">Les traitements</a><a href="#fertilite">Fertilité et vie intime</a>'
              '<a href="#ou">Où se faire traiter</a><a href="#role">Le rôle du Dr Bentahila</a>')
ecrire(F, s)
print("ok", F)
