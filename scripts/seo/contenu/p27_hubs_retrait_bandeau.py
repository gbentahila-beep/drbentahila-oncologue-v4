"""Hubs « Cancers pris en charge » et « Guides patients » : retrait du bandeau « pg-cta » (téléphone, e-mail), sans aucun
style dans la feuille de style (texte brut sous la FAQ). Téléphone et e-mail restent dans le pied de page et l'encadré
rendez-vous. Une page par appel."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, fin_element  # noqa: E402

F = sys.argv[1]
s = lire(F)
assert s.count('<div class="pg-cta">') == 1
i = s.find('<div class="pg-cta">')
j = fin_element(s, i, "div")
assert s[i - len("</section>"):i] == "</section>"
s = s[:i] + s[j:]
assert "mailto:secretariat.drbentahila@gmail.com" in s and "tel:+212782426808" in s
ecrire(F, s)
print("ok", F)
