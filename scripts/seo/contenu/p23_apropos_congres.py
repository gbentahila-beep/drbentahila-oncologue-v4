"""À propos : les communications en congrès deviennent le 8e élément de la liste, après l'article 7 (DARIUS)."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer  # noqa: E402

F = "a-propos-casablanca.html"
s = lire(F)
s = remplacer(s,
    "lire l'article</a></span></li></ol><p>Communications en congrès&nbsp;: Société Française de Radiothérapie Oncologique "
    "(2020, 2022, 2023) et congrès américain de radiothérapie ASTRO (2021).</p>",
    "lire l'article</a></span></li><li><b>Communications en congrès</b><span>Société Française de Radiothérapie Oncologique "
    "(2020, 2022, 2023) et congrès américain de radiothérapie ASTRO (2021)</span></li></ol>")
ecrire(F, s)
print("ok", F)
