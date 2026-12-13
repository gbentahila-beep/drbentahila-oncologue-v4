"""Étape 61 — relecture de p60 (page SBRT).

- Question de FAQ compréhensible hors de la page (extrait Google) : « Quelle différence entre la SBRT et une
  radiothérapie classique ? ».
- SBRT et radiochirurgie : « le principe est le même » plutôt que « la même technique ».
- Noms anglais en italique marqués lang=en (lecture vocale).
La page arabe suit par scripts/arabe/radiotherapie_stereotaxique_ar.py.

Usage : python3 scripts/seo/contenu/p61_fr_sbrt_relecture.py, puis régénérer la page arabe.
"""
import sys

sys.path.insert(0, "scripts/design")
from outils_pages import ecrire, lire, remplacer  # noqa: E402

F = "radiotherapie-stereotaxique-sbrt-casablanca.html"
NB = "\xa0"
s = lire(F)
s = remplacer(s, f"Quelle différence avec une radiothérapie classique{NB}?",
              f"Quelle différence entre la SBRT et une radiothérapie classique{NB}?")
s = remplacer(s, "Quelle différence avec une radiothérapie classique ?",  # FAQ des données structurées
              "Quelle différence entre la SBRT et une radiothérapie classique ?")
ANC = "C'est la même technique de haute précision. On parle de SBRT"
NOUV = "Le principe est le même : une radiothérapie stéréotaxique de très haute précision. On parle de SBRT"
i = s.index("<body")
s = remplacer(s[:i], ANC, NOUV) + remplacer(s[i:], ANC, NOUV.replace(" :", NB + ":"))  # données structurées, puis page
s = remplacer(s, "<em>Stereotactic Body Radiation Therapy</em>", "<em lang=en>Stereotactic Body Radiation Therapy</em>")
s = remplacer(s, "<em>Stereotactic Ablative Radiotherapy</em>", "<em lang=en>Stereotactic Ablative Radiotherapy</em>")
ecrire(F, s)
print("ok", F)
