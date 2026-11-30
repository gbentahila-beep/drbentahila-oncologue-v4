"""Étape 5 — hub « Cancers urologiques » (porte la prostate) : 506 mots -> page plus complète.
Ajout : place de la radiothérapie selon chaque cancer (liens), lieux ; titre et description."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer, description  # noqa: E402

F = "cancers-urologiques-casablanca.html"
s = lire(F)
A = "Cancers urologiques à Casablanca : guides patients | Dr Bentahila"
N = "Cancers urologiques à Casablanca : prostate, vessie, rein"
s = remplacer(s, f"<title>{A}</title>", f"<title>{N}</title>")
for attr in ("property=og:title", "name=twitter:title"):
    if f'<meta content="{A}" {attr}>' in s:
        s = remplacer(s, f'<meta content="{A}" {attr}>', f'<meta content="{N}" {attr}>')
s = description(s, "Cancers urologiques à Casablanca : prostate, vessie, rein, testicule. Signes d'alerte, radiothérapie, curiethérapie "
                   "et traitements. Dr Rita Bentahila.")

TRAIT = (
    '<section class="blk"><h2 id="traitements">La place de la radiothérapie</h2>'
    "<p>Le traitement est décidé avec votre urologue, selon l'organe touché et le stade :</p><ul>"
    '<li><strong>Prostate</strong> : la radiothérapie externe, la <a href="radiotherapie-stereotaxique-sbrt-casablanca">radiothérapie '
    'stéréotaxique</a> et la <a href="curietherapie-prostate-casablanca">curiethérapie à haut débit</a> sont des traitements de '
    "référence du cancer localisé, au même titre que la chirurgie ; une hormonothérapie y est souvent associée.</li>"
    "<li><strong>Vessie</strong> : pour certains patients, une radio-chimiothérapie permet de conserver la vessie, après une "
    "résection de la tumeur par l'urologue.</li>"
    "<li><strong>Rein</strong> : la chirurgie reste le traitement principal ; la radiothérapie stéréotaxique est une option pour "
    "certaines petites tumeurs ou des métastases.</li>"
    "<li><strong>Testicule</strong> : après l'ablation du testicule, une surveillance, une chimiothérapie ou, plus rarement, une "
    "radiothérapie sont proposées selon le type de tumeur.</li></ul>"
    "<p>Le Dr Bentahila consulte à l'Hôpital Universitaire International Cheikh Khalifa et à l'Hôpital Général de Casablanca. "
    "La curiethérapie de prostate est réalisée à l'Hôpital Cheikh Khalifa, et dans une clinique partenaire pour les patients suivis "
    "à l'Hôpital Général.</p></section>")
s = remplacer(s, '<section class="blk"><h2 id="role">', TRAIT + '<section class="blk"><h2 id="role">')
s = remplacer(s, '<a href="#role">Le rôle du Dr Bentahila</a>', '<a href="#traitements">La place de la radiothérapie</a><a href="#role">Le rôle du Dr Bentahila</a>')
ecrire(F, s)
print("ok", F)
