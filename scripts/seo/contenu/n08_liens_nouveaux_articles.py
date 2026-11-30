"""Ajout des 4 nouveaux articles (Google Ads, nov. 2026) à leurs hubs et liens dans le texte des pages proches.
- chimiotherapie-adjuvante-neoadjuvante-palliative : chimiothérapie (texte), hub traitements médicaux, hub Guides patients
- radiotherapie-palliative-casablanca : hub radiothérapie (carte), hub métastases (texte), métastases osseuses (texte)
- dose-radiotherapie-gray-seances : hub radiothérapie (En pratique), radiothérapie externe (texte)
- apres-radiotherapie-casablanca : hub radiothérapie (En pratique), effets secondaires radiothérapie (texte), hub Guides patients"""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer  # noqa: E402


def carte(href, titre, desc, cta, espaces):
    if espaces:
        return (f'<a class="subtype-card" href="{href}"> <span class="subtype-card-t">{titre}</span> '
                f'<span class="subtype-card-d">{desc}</span> <span class="subtype-card-cta">{cta}</span> </a>')
    return (f'<a class="subtype-card" href="{href}"><span class="subtype-card-t">{titre}</span>'
            f'<span class="subtype-card-d">{desc}</span><span class="subtype-card-cta">{cta}</span></a>')


# Chimiothérapie (texte)
F = "chimiotherapie-casablanca.html"
s = lire(F)
s = remplacer(s, "Le choix dépend du type de cancer, de son stade et de votre état de santé. Il vous est expliqué en consultation.</p>",
              "Le choix dépend du type de cancer, de son stade et de votre état de santé. Il vous est expliqué en consultation. "
              'Voir aussi <a href="chimiotherapie-adjuvante-neoadjuvante-palliative">chimiothérapie adjuvante, néoadjuvante, '
              "palliative : quelles différences ?</a></p>")
ecrire(F, s)

# Hub traitements médicaux (carte après Chimiothérapie)
F = "traitements-medicaux-cancer-casablanca.html"
s = lire(F)
a = carte("chimiotherapie-casablanca", "Chimiothérapie", "Des médicaments qui détruisent les cellules qui se multiplient vite.",
          "En savoir plus", False)
s = remplacer(s, a, a + carte("chimiotherapie-adjuvante-neoadjuvante-palliative", "Les types de chimiothérapie",
                              "Adjuvante, néoadjuvante, concomitante, palliative : le moment et le but.", "En savoir plus", False))
ecrire(F, s)

# Hub Guides patients (Traitements & vie du patient)
F = "articles-cancer-casablanca.html"
s = lire(F)
a = carte("radiotherapie-vs-chimiotherapie-casablanca", "Radiothérapie ou chimiothérapie ?",
          "Comprendre la différence entre ces deux traitements.", "Lire l'article", True)
s = remplacer(s, a, a
              + carte("chimiotherapie-adjuvante-neoadjuvante-palliative", "Chimiothérapie adjuvante, néoadjuvante, palliative",
                      "Le moment et le but de votre chimiothérapie, expliqués simplement.", "Lire l'article", True)
              + carte("dose-radiotherapie-gray-seances", "Dose de radiothérapie et nombre de séances",
                      "Le Gray, pourquoi des séances chaque jour, le boost.", "Lire l'article", True)
              + carte("apres-radiotherapie-casablanca", "Après une radiothérapie",
                      "Récupération, reprise des activités, suivi et signes d'alerte.", "Lire l'article", True))
ecrire(F, s)

# Hub radiothérapie : carte « Radiothérapie palliative » après la curiethérapie de prostate + liens « En pratique »
F = "radiotherapie-cancer-casablanca.html"
s = lire(F)
a = carte("curietherapie-prostate-casablanca", "Curiethérapie de la prostate",
          "Seule ou en complément de la radiothérapie externe, à haut débit.", "En savoir plus", False)
s = remplacer(s, a, a + carte("radiotherapie-palliative-casablanca", "Radiothérapie palliative",
                              "Soulager une douleur osseuse, un saignement ou une compression, en quelques séances.",
                              "En savoir plus", False))
s = remplacer(s, "<li><a href=\"radiotherapie-deroulement-seance-casablanca\">Le déroulement d'une séance</a>, de la consultation au suivi ;</li>",
              "<li><a href=\"radiotherapie-deroulement-seance-casablanca\">Le déroulement d'une séance</a>, de la consultation au suivi ;</li>"
              "<li><a href=\"dose-radiotherapie-gray-seances\">La dose et le nombre de séances</a> : le Gray, le boost ;</li>")
s = remplacer(s, "<li><a href=\"effets-secondaires-radiotherapie-casablanca\">Les effets secondaires</a> et comment les soulager ;</li>",
              "<li><a href=\"effets-secondaires-radiotherapie-casablanca\">Les effets secondaires</a> et comment les soulager ;</li>"
              "<li><a href=\"apres-radiotherapie-casablanca\">Après la radiothérapie</a> : récupération et suivi ;</li>")
ecrire(F, s)

# Hub métastases (texte)
F = "metastases-casablanca.html"
s = lire(F)
s = remplacer(s, "traite une métastase précise, pour la contrôler ou soulager une douleur. La <a href=\"radiotherapie-stereotaxique-sbrt-casablanca\">",
              "traite une métastase précise, pour la contrôler ou soulager une douleur (<a href=\"radiotherapie-palliative-casablanca\">"
              "radiothérapie palliative</a>). La <a href=\"radiotherapie-stereotaxique-sbrt-casablanca\">")
ecrire(F, s)

# Métastases osseuses (texte)
F = "metastases-osseuses-casablanca.html"
s = lire(F)
s = remplacer(s, "Elle peut être refaite si besoin.</p>",
              'Elle peut être refaite si besoin. Voir <a href="radiotherapie-palliative-casablanca">la radiothérapie palliative</a>.</p>')
ecrire(F, s)

# Radiothérapie externe (texte)
F = "radiotherapie-externe-casablanca.html"
s = lire(F)
s = remplacer(s, "c'est pourquoi le traitement est réparti en plusieurs séances.</p>",
              "c'est pourquoi le traitement est réparti en plusieurs séances (<a href=\"dose-radiotherapie-gray-seances\">la dose "
              "et le nombre de séances</a>).</p>")
ecrire(F, s)

# Effets secondaires de la radiothérapie (texte)
F = "effets-secondaires-radiotherapie-casablanca.html"
s = lire(F)
s = remplacer(s, "Des soins simples et un suivi régulier permettent de les prévenir et de les traiter. Ces risques vous sont expliqués avant de commencer.</p>",
              "Des soins simples et un suivi régulier permettent de les prévenir et de les traiter. Ces risques vous sont expliqués avant de commencer. "
              'Voir aussi <a href="apres-radiotherapie-casablanca">après une radiothérapie</a>.</p>')
ecrire(F, s)
print("ok")
