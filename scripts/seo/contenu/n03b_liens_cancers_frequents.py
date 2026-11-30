"""Nouvelle page « Cancers les plus fréquents au Maroc » : ajout à ses hubs (Guides patients, Cancers pris en charge)
et lien dans le texte de l'accueil."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer  # noqa: E402

F = "articles-cancer-casablanca.html"
s = lire(F)
s = remplacer(s, '<a class="subtype-card" href="prevention-cancer-casablanca"> <span class="subtype-card-t">Prévention et dépistage du cancer</span>',
              '<a class="subtype-card" href="cancers-plus-frequents-maroc"> <span class="subtype-card-t">Les cancers les plus fréquents au Maroc</span> '
              '<span class="subtype-card-d">Les chiffres 2024 du CIRC : cancers les plus fréquents et les plus mortels.</span> '
              '<span class="subtype-card-cta">Lire l\'article</span> </a>'
              '<a class="subtype-card" href="prevention-cancer-casablanca"> <span class="subtype-card-t">Prévention et dépistage du cancer</span>')
ecrire(F, s)

F = "cancers-casablanca.html"
s = lire(F)
s = remplacer(s, '<a class="subtype-card" href="prevention-cancer-casablanca"> <span class="subtype-card-t">Prévention du cancer</span>',
              '<a class="subtype-card" href="cancers-plus-frequents-maroc"> <span class="subtype-card-t">Les cancers les plus fréquents au Maroc</span> '
              '<span class="subtype-card-d">Sein, poumon, côlon-rectum, prostate : les chiffres 2024.</span> '
              '<span class="subtype-card-cta">En savoir plus</span> </a>'
              '<a class="subtype-card" href="prevention-cancer-casablanca"> <span class="subtype-card-t">Prévention du cancer</span>')
ecrire(F, s)

F = "index.html"
s = lire(F)
s = remplacer(s, "Choisissez votre cancer pour découvrir les examens, les traitements et le déroulement de la prise en charge.</p>",
              "Choisissez votre cancer pour découvrir les examens, les traitements et le déroulement de la prise en charge. "
              'Voir aussi <a href="cancers-plus-frequents-maroc">les cancers les plus fréquents au Maroc</a>.</p>')
ecrire(F, s)
print("ok")
