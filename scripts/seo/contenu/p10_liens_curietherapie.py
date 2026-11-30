"""Maillage des deux nouvelles pages de curiethérapie depuis les pages qui en parlent (lien dans le texte + carte « pages liées »)."""
import re
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer  # noqa: E402

GYN = "curietherapie-gynecologique-casablanca"
PRO = "curietherapie-prostate-casablanca"


def carte(s, cible, titre):
    motif = (r'<a class="rel-card" href="curietherapie-casablanca"><span class="rel-card-label">([^<]+)</span>'
             r'<span class="rel-card-title">(Curiethérapie[^<]*)</span></a>')
    assert len(re.findall(motif, s)) == 1, cible
    return re.sub(motif, lambda m: f'<a class="rel-card" href="{cible}"><span class="rel-card-label">{m.group(1)}</span>'
                                   f'<span class="rel-card-title">{titre if m.group(2) == "Curiethérapie" else m.group(2)}</span></a>', s)


TEXTE = {
    "cancer-col-uterus-casablanca.html": [('<strong>Une <a href="curietherapie-casablanca">curiethérapie</a></strong>',
                                           f'<strong>Une <a href="{GYN}">curiethérapie</a></strong>')],
    "cancer-endometre-casablanca.html": [('<strong>Une <a href="curietherapie-casablanca">curiethérapie</a> vaginale</strong>',
                                          f'<strong>Une <a href="{GYN}">curiethérapie</a> vaginale</strong>')],
    "cancer-vagin-casablanca.html": [('<p>Une <a href="curietherapie-casablanca">curiethérapie</a> seule peut suffire',
                                      f'<p>Une <a href="{GYN}">curiethérapie</a> seule peut suffire')],
    "cancer-prostate-casablanca.html": [('<strong>la <a href="curietherapie-casablanca">curiethérapie</a></strong>',
                                         f'<strong>la <a href="{PRO}">curiethérapie</a></strong>')],
    "cancers-gynecologiques-casablanca.html": [('réalise la radiothérapie et la <a href="curietherapie-casablanca">curiethérapie</a>, en lien',
                                                f'réalise la radiothérapie et la <a href="{GYN}">curiethérapie</a>, en lien')],
}
CARTES = {
    "cancer-col-uterus-casablanca.html": (GYN, "Curiethérapie gynécologique"),
    "cancer-endometre-casablanca.html": (GYN, "Curiethérapie gynécologique"),
    "cancer-vagin-casablanca.html": (GYN, "Curiethérapie gynécologique"),
    "cancers-gynecologiques-casablanca.html": (GYN, "Curiethérapie gynécologique"),
    "cancers-urologiques-casablanca.html": (PRO, "Curiethérapie de la prostate"),
}

for f in sorted(set(TEXTE) | set(CARTES)):
    s = lire(f)
    for a, b in TEXTE.get(f, []):
        s = remplacer(s, a, b)
    if f in CARTES:
        s = carte(s, *CARTES[f])
    ecrire(f, s)
    print("ok", f)
