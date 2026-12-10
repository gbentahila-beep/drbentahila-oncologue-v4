"""Sommaire « Sur cette page » des pages carrefour enrichies (FR + AR).

Les sections ajoutées par p45 (scripts/refonte/contenus/_enrichissement_hubs.py) n'apparaissaient pas dans le
sommaire latéral. Ce script le reconstruit dans l'ordre des titres <h2 id> de la page : les entrées existantes
gardent leur texte, les nouvelles prennent le titre de la section. Les scripts arabes reçoivent les paires
correspondantes via paires_ar(), une régénération conserve donc le sommaire.

Idempotent : python3 scripts/seo/contenu/p49_sommaire_hubs.py
"""
import re
import sys

sys.path.insert(0, "scripts/refonte/contenus")
from _enrichissement_hubs import ENRICHI  # noqa: E402

NAV = re.compile(r'(<details class="[^"]*" id="toc"><summary>[^<]*</summary><nav aria-label="[^"]*">)(.*?)(</nav>)', re.S)


def sommaire(chemin):
    s = open(chemin, encoding="utf-8").read()
    m = NAV.search(s)
    assert m, f"sommaire absent : {chemin}"
    existant = dict(re.findall(r'<a href="#([^"]+)">(.*?)</a>', m.group(2)))
    titres = re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', s)
    assert set(existant) <= {i for i, _ in titres}, chemin
    liens = "".join(f'<a href="#{i}">{existant.get(i, t)}</a>' for i, t in titres)
    nouveau = s[:m.start(2)] + liens + s[m.end(2):]
    if nouveau == s:
        return "à jour"
    open(chemin, "w", encoding="utf-8").write(nouveau)
    return "complété"


if __name__ == "__main__":
    for fichier in ENRICHI:
        for chemin in (fichier, "ar/" + fichier):
            print(chemin, ":", sommaire(chemin))
