"""Répartition des nouveaux articles dans les hubs (demande de l'utilisateur, 30/11/2026) :
les articles ne figurent que dans le hub Guides patients ; les curiethérapies prostate et gynécologique restent dans la
page Curiethérapie (et leurs pages cancer), pas dans le hub Radiothérapie.
- traitements-medicaux : retrait de la carte « Les types de chimiothérapie »
- radiotherapie-cancer : retrait des cartes Curiethérapie gynécologique / de la prostate / Radiothérapie palliative
- articles-cancer : ajout de la carte « Radiothérapie palliative »
Fils d'Ariane des articles (radiothérapie palliative, dose, types de chimiothérapie) : Accueil › Articles (scripts n04-n06)."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer  # noqa: E402


def carte(href, titre, desc, cta, espaces):
    if espaces:
        return (f'<a class="subtype-card" href="{href}"> <span class="subtype-card-t">{titre}</span> '
                f'<span class="subtype-card-d">{desc}</span> <span class="subtype-card-cta">{cta}</span> </a>')
    return (f'<a class="subtype-card" href="{href}"><span class="subtype-card-t">{titre}</span>'
            f'<span class="subtype-card-d">{desc}</span><span class="subtype-card-cta">{cta}</span></a>')


F = "traitements-medicaux-cancer-casablanca.html"
s = lire(F)
s = remplacer(s, carte("chimiotherapie-adjuvante-neoadjuvante-palliative", "Les types de chimiothérapie",
                       "Adjuvante, néoadjuvante, concomitante, palliative : le moment et le but.", "En savoir plus", False), "")
ecrire(F, s)

F = "radiotherapie-cancer-casablanca.html"
s = lire(F)
for args in [("curietherapie-gynecologique-casablanca", "Curiethérapie gynécologique",
              "Pour les cancers du col de l'utérus et de l'endomètre, à haut débit."),
             ("curietherapie-prostate-casablanca", "Curiethérapie de la prostate",
              "Seule ou en complément de la radiothérapie externe, à haut débit."),
             ("radiotherapie-palliative-casablanca", "Radiothérapie palliative",
              "Soulager une douleur osseuse, un saignement ou une compression, en quelques séances.")]:
    s = remplacer(s, carte(*args, "En savoir plus", False), "")
ecrire(F, s)

F = "articles-cancer-casablanca.html"
s = lire(F)
a = carte("dose-radiotherapie-gray-seances", "Dose de radiothérapie et nombre de séances",
          "Le Gray, pourquoi des séances chaque jour, le boost.", "Lire l'article", True)
s = remplacer(s, a, a + carte("radiotherapie-palliative-casablanca", "Radiothérapie palliative",
                              "Soulager une douleur osseuse, un saignement ou une compression, en quelques séances.",
                              "Lire l'article", True))
ecrire(F, s)
print("ok")
