# Modèle D — page carrefour.
from _modele_d import page_d

CONTENT = page_d(
    fichier="tumeurs-cerebrales-casablanca.html",
    titre_grille="Choisissez votre type de tumeur",
    intro="Les <strong>tumeurs cérébrales</strong> regroupent des maladies très différentes : certaines sont "
          "cancéreuses, beaucoup sont bénignes, d'autres sont des métastases d'un cancer situé ailleurs. Choisissez "
          "ci-dessous la situation qui vous concerne pour accéder au guide patient dédié.",
    cartes=[
        ("glioblastome-casablanca", "Glioblastome",
         "La tumeur maligne du cerveau la plus fréquente chez l'adulte."),
        ("gliomes-bas-grade-casablanca", "Gliomes de bas grade",
         "Des tumeurs d'évolution plus lente, souvent chez l'adulte jeune."),
        ("meningiome-casablanca", "Méningiome",
         "Le plus souvent bénin, né de l'enveloppe du cerveau. Parfois simplement surveillé."),
        ("schwannome-casablanca", "Schwannome",
         "Tumeur bénigne d'un nerf, le plus souvent le nerf de l'audition."),
        ("adenome-hypophyse-casablanca", "Adénome de l'hypophyse",
         "Tumeur bénigne de la glande qui règle les hormones."),
        ("craniopharyngiome-casablanca", "Craniopharyngiome",
         "Tumeur bénigne rare, proche de l'hypophyse et des nerfs de la vue."),
        ("metastases-cerebrales-casablanca", "Métastases cérébrales",
         "Tumeurs venant d'un cancer situé ailleurs dans le corps."),
    ],
    avant=[{"id": "signes", "titre": "Les signes qui doivent faire consulter", "blocs": [("html",
        "<ul>"
        "<li>des maux de tête nouveaux, qui s'aggravent ou réveillent la nuit, surtout avec des vomissements ;</li>"
        "<li>une crise d'épilepsie ;</li>"
        "<li>une faiblesse d'un côté du corps, des troubles de la parole ou de la vue ;</li>"
        "<li>des changements de comportement ou de mémoire.</li>"
        "</ul>"
        "<p>En cas de signe brutal (paralysie, trouble de la parole, crise), rendez-vous aux urgences sans attendre.</p>")]}],
    role="Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Pour les tumeurs "
         "cérébrales, elle réalise la radiothérapie, dont la radiothérapie stéréotaxique, et prescrit la chimiothérapie "
         "lorsqu'elle est indiquée, en lien avec votre neurochirurgien et votre neurologue.",
    faq=[
        ("Une tumeur au cerveau est-elle toujours un cancer ?",
         "Non. Beaucoup sont bénignes, comme la plupart des méningiomes, des schwannomes ou des adénomes de "
         "l'hypophyse."),
        ("Quels signes doivent faire consulter ?",
         "Des maux de tête nouveaux qui s'aggravent, une crise d'épilepsie, une faiblesse d'un côté, des troubles de la "
         "parole, de la vue ou de la mémoire."),
        ("La radiothérapie du cerveau fait-elle tomber les cheveux ?",
         "Sur la zone traitée, souvent de façon temporaire. Avec la radiothérapie stéréotaxique, la zone est très "
         "limitée."),
        ("Une tumeur bénigne doit-elle toujours être traitée ?",
         "Pas toujours. Certaines sont simplement surveillées par IRM, surtout si elles sont petites et ne donnent pas "
         "de symptôme."),
        ("Ces traitements sont-ils pris en charge ?",
         "Oui. Pour les tumeurs malignes, dans le cadre de l'ALD ; pour les tumeurs bénignes, selon votre couverture."),
    ],
    description="Tumeurs cérébrales à Casablanca : glioblastome, gliomes, méningiome, schwannome, adénome de "
                "l'hypophyse, métastases. Guides patients, Dr Rita Bentahila.",
)

# Sections ajoutées avant « Le rôle du Dr Bentahila » (audit contenu, décembre 2026) ; l'ordre publié est
# fixé par scripts/seo/contenu/p46_ordre_sections_hubs.py
from _enrichissement_hubs import sections_fr  # noqa: E402

_i = next(i for i, s in enumerate(CONTENT["sections"]) if s["id"] == "role")
CONTENT["sections"][_i:_i] = sections_fr(CONTENT["fichier"])
