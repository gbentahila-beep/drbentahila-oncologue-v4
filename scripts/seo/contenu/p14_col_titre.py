"""Étape 5 — page « Cancer du col de l'utérus » : titre validé (requête « cancer du col de l'utérus traitement », position 26)."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer, description  # noqa: E402

F = "cancer-col-uterus-casablanca.html"
s = lire(F)
A = "Cancer du col de l'utérus à Casablanca : guide | Dr Bentahila"
N = "Cancer du col de l'utérus : traitement à Casablanca"
s = remplacer(s, f"<title>{A}</title>", f"<title>{N}</title>")
s = remplacer(s, f'<meta content="{A}" property=og:title>', f'<meta content="{N}" property=og:title>')
s = remplacer(s, f'<meta content="{A}" name=twitter:title>', f'<meta content="{N}" name=twitter:title>')
s = description(s, "Cancer du col de l'utérus à Casablanca : traitement par chirurgie ou radio-chimiothérapie et curiethérapie, "
                   "examens, prise en charge CNSS, CNOPS.")
ecrire(F, s)
print("ok", F)
