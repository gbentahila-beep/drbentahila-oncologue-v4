# Modèle D — page carrefour.
from _modele_d import page_d

CONTENT = page_d(
    fichier="cancers-urologiques-casablanca.html",
    intro="Les <strong>cancers urologiques</strong> touchent la prostate, la vessie, le rein ou le testicule. Chacun a "
          "ses propres examens et traitements. Choisissez ci-dessous la localisation qui vous concerne pour accéder au "
          "guide patient dédié.",
    cartes=[
        ("cancer-prostate-casablanca", "Cancer de la prostate",
         "Le plus fréquent chez l'homme. Découvert tôt, il se traite très bien ; certaines formes sont seulement "
         "surveillées."),
        ("cancer-vessie-casablanca", "Cancer de la vessie",
         "Souvent lié au tabac. Premier signe : du sang dans les urines."),
        ("cancer-rein-casablanca", "Cancer du rein",
         "Souvent découvert par hasard lors d'une échographie ou d'un scanner."),
        ("cancer-testicule-casablanca", "Cancer du testicule",
         "Touche surtout l'homme jeune. Il se guérit dans la grande majorité des cas."),
    ],
    avant=[{"id": "signes", "titre": "Les signes qui doivent faire consulter", "blocs": [("html",
        "<ul>"
        "<li>du sang dans les urines, même une seule fois ;</li>"
        "<li>des troubles urinaires qui s'installent : jet faible, envies fréquentes, surtout la nuit ;</li>"
        "<li>une douleur du flanc qui persiste ;</li>"
        "<li>une boule ou une augmentation de volume d'un testicule.</li>"
        "</ul>"
        "<p>Ces signes ont le plus souvent une cause bénigne, mais ils justifient de consulter un urologue. Voir "
        "aussi <a href=\"cancer-prostate-symptomes-casablanca\">les symptômes du cancer de la prostate</a>.</p>")]}],
    role="Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Pour les cancers "
         "urologiques, elle réalise la radiothérapie et la curiethérapie, et prescrit les traitements médicaux "
         "(hormonothérapie, chimiothérapie, immunothérapie, thérapie ciblée), en lien avec votre urologue.",
    faq=[
        ("Du sang dans les urines, est-ce grave ?",
         "Pas forcément, mais il faut toujours consulter, même si cela n'arrive qu'une fois, pour en trouver la cause."),
        ("Faut-il faire un dépistage du cancer de la prostate ?",
         "Il se discute avec votre médecin à partir de 50 ans, ou 45 ans en cas d'antécédent familial ou d'origine "
         "africaine subsaharienne."),
        ("Le tabac augmente-t-il le risque ?",
         "Oui, surtout pour la vessie et le rein. Arrêter de fumer réduit le risque."),
        ("La radiothérapie de la prostate a-t-elle des effets sur la vie intime ?",
         "Elle peut en avoir, de façon variable. Parlez-en avant le traitement : des solutions existent."),
        ("Le cancer du testicule se guérit-il ?",
         "Oui, dans la grande majorité des cas, même quand il s'est étendu."),
    ],
    description="Cancers urologiques à Casablanca : prostate, vessie, rein, testicule. Signes d'alerte, guides "
                "patients et prise en charge par le Dr Rita Bentahila.",
)

# Sections ajoutées avant « Le rôle du Dr Bentahila » (audit contenu, décembre 2026) ; l'ordre publié est
# fixé par scripts/seo/contenu/p46_ordre_sections_hubs.py
from _enrichissement_hubs import sections_fr  # noqa: E402

_i = next(i for i, s in enumerate(CONTENT["sections"]) if s["id"] == "role")
CONTENT["sections"][_i:_i] = sections_fr(CONTENT["fichier"])
