"""Hub Patients internationaux : la carte « Patients d'Afrique et d'autres pays » mène à une page consacrée à l'Afrique ;
titre aligné sur son contenu. Les patients d'autres pays ont le tronc commun du hub et le guide pratique du voyage."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer  # noqa: E402

F = "patients-internationaux.html"
s = lire(F)
s = remplacer(s, '<span class="subtype-card-t">Patients d\'Afrique et d\'autres pays</span> <span class="subtype-card-d">Vous venez '
                 "du Sénégal, de Côte d'Ivoire, du Cameroun ou d'ailleurs : les étapes, du rendez-vous au retour.</span>",
              '<span class="subtype-card-t">Patients d\'Afrique francophone</span> <span class="subtype-card-d">Vous venez du '
              "Sénégal, de Côte d'Ivoire, du Cameroun, du Mali, du Gabon… : les étapes, du rendez-vous au retour.</span>")
ecrire(F, s)
print("ok", F)
