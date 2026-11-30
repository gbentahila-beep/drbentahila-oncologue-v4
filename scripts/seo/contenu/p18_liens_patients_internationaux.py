"""Étape 5 — liens dans le texte vers le hub « Patients internationaux » (2 liens entrants seulement)."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer  # noqa: E402

F = "traitement-cancer-maroc.html"
s = lire(F)
s = remplacer(s, "Pour les étapes du parcours médical, voir <a href=\"patients-africains-cancer-maroc\">patients d'Afrique francophone</a>.</p>",
              "Pour les étapes du parcours médical, voir <a href=\"patients-africains-cancer-maroc\">patients d'Afrique francophone</a>. "
              "Vous vivez en Europe ou au Canada ? Voir <a href=\"patients-internationaux\">patients internationaux et Marocains du monde</a>.</p>")
ecrire(F, s)

F = "patients-africains-cancer-maroc.html"
s = lire(F)
s = remplacer(s, "<li>les examens de contrôle peuvent souvent être faits dans votre pays, avec votre médecin.</li></ul></section>",
              "<li>les examens de contrôle peuvent souvent être faits dans votre pays, avec votre médecin.</li></ul>"
              "<p>Vous vivez en Europe ou au Canada ? Voir le guide <a href=\"patients-internationaux\">patients internationaux et "
              "Marocains du monde</a>.</p></section>")
ecrire(F, s)
print("ok")
