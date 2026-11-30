"""Pages hors section internationale qui ne parlaient que de l'Afrique : ouverture aux Marocains du monde (MRE).
- Accueil : carte « Vous venez d'un autre pays » -> « Vous vivez à l'étranger » (MRE ou patients d'autres pays) ;
- Deuxième avis : renvoi vers les deux guides ;
- Cancers gynécologiques : section « Vous venez d'un autre pays d'Afrique ? » -> « Vous venez de l'étranger ? »."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer  # noqa: E402

F = "index.html"
s = lire(F)
s = remplacer(s, "<h3>Vous venez d'un autre pays</h3><p>Patients d'Afrique et d'ailleurs : préparez votre venue et votre "
                 "consultation à Casablanca.</p>",
              "<h3>Vous vivez à l'étranger</h3><p>Marocains du monde ou patients d'autres pays : préparez votre venue et votre "
              "consultation à Casablanca.</p>")
ecrire(F, s)

F = "second-avis-cancer-maroc.html"
s = lire(F)
s = remplacer(s, "Les patients venant d'autres pays d'Afrique ou d'Europe sont reçus en consultation à Casablanca. Voir "
                 "<a href=\"patients-africains-cancer-maroc\">patients africains</a> et <a href=\"patients-internationaux\">patients "
                 "internationaux</a>.</p>",
              "Les patients qui vivent à l'étranger sont reçus en consultation à Casablanca. Voir le guide des "
              "<a href=\"marocains-du-monde-cancer-casablanca\">Marocains du monde (MRE)</a>, celui des "
              "<a href=\"patients-africains-cancer-maroc\">patients d'Afrique</a> et la page "
              "<a href=\"patients-internationaux\">patients internationaux</a>.</p>")
ecrire(F, s)

F = "cancers-gynecologiques-casablanca.html"
s = lire(F)
s = remplacer(s, "<h2 id=\"afrique\">Vous venez d'un autre pays d'Afrique ?</h2><p>Des patientes de toute l'Afrique viennent à "
                 "Casablanca pour la radiothérapie et la curiethérapie des cancers gynécologiques. La consultation a lieu à "
                 "Casablanca, et un compte rendu est remis pour votre médecin à votre retour. Voir <a href=\"patients-africains-"
                 "cancer-maroc\">patients africains : comment s'organiser</a>.</p>",
              "<h2 id=\"etranger\">Vous venez de l'étranger ?</h2><p>Des patientes vivant à l'étranger, Marocaines du monde ou "
              "patientes d'autres pays, notamment d'Afrique, viennent à Casablanca pour la radiothérapie et la curiethérapie des "
              "cancers gynécologiques. La consultation a lieu à Casablanca, et un compte rendu est remis pour votre médecin à "
              "votre retour. Voir le guide des <a href=\"marocains-du-monde-cancer-casablanca\">Marocains du monde (MRE)</a> "
              "ou celui des <a href=\"patients-africains-cancer-maroc\">patientes d'Afrique</a>.</p>")
s = remplacer(s, "<a href=\"#afrique\">Vous venez d'un autre pays d'Afrique ?</a>", "<a href=\"#etranger\">Vous venez de l'étranger ?</a>")
ecrire(F, s)
print("ok")
