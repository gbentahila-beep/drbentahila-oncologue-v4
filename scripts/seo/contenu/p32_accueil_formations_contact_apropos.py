"""Demandes du 30/11/2026 :
1) Accueil, section « Votre accompagnement » : le paragraphe « Diplômée de la Sorbonne, formée aux Hôpitaux de Paris… »
   répétait les bulles. Remplacé par une phrase courte ; les bulles (avec coche) listent tous les établissements, sans
   « AP-HP » (Georges-Pompidou, Pitié-Salpêtrière et Saint-Louis en font partie).
2) Accueil, en-tête : « Formée à Paris : Sorbonne, Institut Curie, Gustave Roussy » -> liste complète ; Paris et Lausanne ;
   Bordeaux (Institut Bergonié) en tant que médecin.
3) Contact : la légende de la photo passe sur la photo (comme l'accueil et À propos).
4) À propos : 3e photo (radiothérapie stéréotaxique) sous les photos curiethérapie et validation d'un plan."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer  # noqa: E402

F = "index.html"
s = lire(F)
s = remplacer(s,
    "<p class=formations-t>Diplômée de la Sorbonne, formée aux Hôpitaux de Paris, à l'Institut Gustave Roussy, l'Institut Curie, "
    "l'Hôpital Européen Georges-Pompidou, l'Hôpital de la Pitié-Salpêtrière, le CHUV Lausanne et l'Institut Bergonié</p>\n"
    "<div class=formations><span>Sorbonne Université</span><span>Institut Curie</span><span>Gustave Roussy</span><span>AP-HP</span>"
    "<span>Institut Bergonié</span><span>CHUV Lausanne</span><span>Hôpital Saint-Louis</span></div>",
    "<p class=formations-t>Formation et expérience dans des centres de référence, en France et en Suisse :</p>\n"
    "<ul class=formations><li>Sorbonne Université</li><li>Institut Gustave Roussy</li><li>Institut Curie</li>"
    "<li>Hôpital Européen Georges-Pompidou</li><li>Pitié-Salpêtrière</li><li>Hôpital Saint-Louis</li><li>CHUV Lausanne</li>"
    "<li>Institut Bergonié</li></ul>")
s = remplacer(s, "Formée à Paris : Sorbonne, Institut Curie, Gustave Roussy</li>",
              "Formée à Paris et à Lausanne : Sorbonne, Gustave Roussy, Institut Curie, Georges-Pompidou, Pitié-Salpêtrière, "
              "Saint-Louis, CHUV ; puis médecin à l'Institut Bergonié (Bordeaux)</li>")
ecrire(F, s)

F = "contact.html"
s = lire(F)
s = remplacer(s, "<figcaption>Dr Rita Bentahila · Oncologue-radiothérapeute</figcaption></figure>",
              "<figcaption><b>Dr Rita Bentahila</b><span>Oncologue-radiothérapeute</span></figcaption></figure>")
ecrire(F, s)

F = "a-propos-casablanca.html"
s = lire(F)
s = remplacer(s, "<figcaption>Validation d'un plan de radiothérapie avant la première séance.</figcaption></figure>\n</div>",
              "<figcaption>Validation d'un plan de radiothérapie avant la première séance.</figcaption></figure>\n"
              "<figure class=ap-large><picture><source type=image/avif srcset=dr-bentahila-seance-radiotherapie.avif>"
              "<source type=image/webp srcset=dr-bentahila-seance-radiotherapie.webp><img src=dr-bentahila-seance-radiotherapie.jpg "
              "alt=\"Le Dr Rita Bentahila surveille une séance de radiothérapie stéréotaxique depuis le poste de commande\" "
              "width=1200 height=896 loading=lazy decoding=async></picture><figcaption>Surveillance d'une séance de radiothérapie "
              "stéréotaxique depuis le poste de commande.</figcaption></figure>\n</div>")
ecrire(F, s)
print("ok")
