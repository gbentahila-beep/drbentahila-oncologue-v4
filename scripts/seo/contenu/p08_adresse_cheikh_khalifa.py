"""Adresse officielle de l'Hôpital Cheikh Khalifa sur les 4 pages qui portaient encore l'ancienne forme (texte visible et FAQ structurée)."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer  # noqa: E402

OFF = "Casa Oum Rabii, Avenue Mohamed Taieb Naciri, Hay Hassani"
for f, remp in [
    ("contact.html", [("<span>Bd Mohamed Taïeb Naciri, <strong>Hay Hassani</strong></span>",
                       "<span>Casa Oum Rabii, Avenue Mohamed Taieb Naciri, <strong>Hay Hassani</strong></span>", 1)]),
    ("faq-casablanca.html", [("(boulevard Mohamed Taïeb Naciri, Hay Hassani)", f"({OFF})", 2)]),
    ("mentions-legales.html", [("Cheikh Khalifa Ibn Zaid, Bd Mohamed Taïeb Naciri, Hay Hassani, Casablanca",
                                f"Cheikh Khalifa Ibn Zaid, {OFF}, Casablanca", 1)]),
    ("radiotherapie-ou-se-faire-traiter-casablanca.html", [("(boulevard Mohamed Taïeb Naciri, Hay Hassani)", f"({OFF})", 1)]),
]:
    s = lire(f)
    for a, b, n in remp:
        s = remplacer(s, a, b, n)
    ecrire(f, s)
    print("ok", f)
