# Modèle D — page carrefour.
from _modele_d import page_d

CONTENT = page_d(
    fichier="cancers-gynecologiques-casablanca.html",
    intro="Les <strong>cancers gynécologiques</strong> touchent le col de l'utérus, le corps de l'utérus (endomètre), "
          "l'ovaire, le vagin ou la vulve. Chacun a ses propres examens et traitements. Choisissez ci-dessous la "
          "localisation qui vous concerne pour accéder au guide patient dédié.",
    cartes=[
        ("cancer-col-uterus-casablanca", "Cancer du col de l'utérus",
         "Fréquent au Maroc et presque toujours lié au HPV. Le dépistage et le vaccin le préviennent."),
        ("cancer-endometre-casablanca", "Cancer de l'endomètre",
         "Le plus fréquent après la ménopause. Premier signe : un saignement, à ne jamais négliger."),
        ("cancer-ovaire-casablanca", "Cancer de l'ovaire",
         "Souvent découvert tard, car ses signes sont discrets : ballonnements, ventre qui gonfle."),
        ("sarcome-uterin-casablanca", "Sarcome de l'utérus",
         "Une tumeur rare du muscle de l'utérus, parfois découverte lors d'une opération pour fibrome."),
        ("cancer-vagin-casablanca", "Cancer du vagin",
         "Rare, souvent lié au HPV. La radiothérapie et la curiethérapie y tiennent une place centrale."),
        ("cancer-vulve-casablanca", "Cancer de la vulve",
         "Rare, surtout après 65 ans. Une démangeaison ou une plaie qui persiste doit faire consulter."),
    ],
    avant=[{"id": "signes", "titre": "Les signes qui doivent faire consulter", "blocs": [("html",
        "<ul>"
        "<li>des saignements en dehors des règles, après les rapports ou après la ménopause ;</li>"
        "<li>des pertes inhabituelles ;</li>"
        "<li>des douleurs du bas-ventre ou des ballonnements qui durent ;</li>"
        "<li>une démangeaison, une boule ou une plaie de la vulve qui persiste.</li>"
        "</ul>"
        "<p>Ces signes ont le plus souvent une autre cause, mais ils justifient un examen chez votre gynécologue.</p>")]}],
    role="Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Pour les cancers "
         "gynécologiques, elle prescrit les traitements médicaux (chimiothérapie, immunothérapie, hormonothérapie, "
         "thérapie ciblée) et réalise la radiothérapie et la <a href=\"curietherapie-casablanca\">curiethérapie</a>, en "
         "lien avec votre gynécologue et votre chirurgien.",
    apres=[{"id": "afrique", "titre": "Vous venez d'un autre pays d'Afrique ?", "blocs": [("html",
        "<p>Des patientes de toute l'Afrique viennent à Casablanca pour la radiothérapie et la curiethérapie des cancers "
        "gynécologiques. Votre dossier peut être étudié avant le voyage, et le suivi est organisé avec votre médecin "
        "à votre retour. Voir <a href=\"patients-africains-cancer-maroc\">patients africains : comment "
        "s'organiser</a>.</p>")]}],
    faq=[
        ("Quels signes doivent faire penser à un cancer gynécologique ?",
         "Des saignements anormaux, surtout après la ménopause, des pertes inhabituelles, des douleurs ou ballonnements "
         "du bas-ventre qui durent, ou une plaie de la vulve qui persiste."),
        ("Existe-t-il un dépistage ?",
         "Oui pour le col de l'utérus : frottis ou test HPV régulier à partir de 25 à 30 ans. Pour les autres, c'est la "
         "consultation devant un symptôme qui compte."),
        ("Le vaccin HPV protège-t-il de tous ces cancers ?",
         "Il protège contre la plupart des cancers du col, du vagin et de la vulve. Il ne protège pas contre les "
         "cancers de l'endomètre et de l'ovaire."),
        ("Ces cancers sont-ils héréditaires ?",
         "Parfois, surtout pour l'ovaire et l'endomètre. En cas de cancers du sein, de l'ovaire ou du côlon dans la "
         "famille, une consultation de génétique peut être proposée."),
        ("Le traitement aura-t-il un effet sur ma fertilité et ma vie intime ?",
         "C'est possible selon le traitement. Parlez-en avant de commencer : des solutions existent pour préserver la "
         "fertilité dans certains cas et pour accompagner la vie intime."),
    ],
    description="Cancers gynécologiques à Casablanca : col de l'utérus, endomètre, ovaire, vagin, vulve, sarcome. "
                "Guides patients et prise en charge par le Dr Rita Bentahila.",
)
