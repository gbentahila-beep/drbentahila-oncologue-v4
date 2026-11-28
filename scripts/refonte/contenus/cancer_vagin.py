from _modele_a import page_a, FAQ_ALD

NOM = "le cancer du vagin"
CONTENT = page_a(
    fichier="cancer-vagin-casablanca.html",
    nom=NOM,
    essentiel=[
        "<strong>Est-ce grave ?</strong> C'est un cancer rare. Découvert tôt, il est très bien contrôlé par la "
        "radiothérapie.",
        "<strong>Quels traitements ?</strong> La radiothérapie est le traitement principal : curiethérapie seule pour "
        "les petites lésions, associée à une radiothérapie externe et souvent à une chimiothérapie pour les formes "
        "plus étendues.",
        "<strong>Faudra-t-il une grosse opération ?</strong> Rarement : la radiothérapie permet le plus souvent "
        "d'éviter une chirurgie lourde.",
        "<strong>Est-ce pris en charge ?</strong> Oui, en tant qu'affection de longue durée (ALD) : AMO, CNSS, CNOPS "
        "et mutuelles couvrent une grande partie des soins.",
        "<strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (biopsie, IRM) à Casablanca.",
    ],
    comprendre=(
        "<p>Le cancer du vagin est rare. Il est souvent lié, comme le cancer du col, à une infection persistante par "
        "certains papillomavirus (HPV). Il se manifeste le plus souvent par des saignements ou des pertes "
        "inhabituelles.</p>"
        "<h3>Un vrai cancer du vagin, ou l'extension d'un autre cancer ?</h3>"
        "<p>Il est important de vérifier qu'il ne s'agit pas de l'extension au vagin d'un autre cancer (col de "
        "l'utérus, vulve), car le traitement serait alors celui du cancer d'origine. Vos antécédents médicaux sont "
        "donc essentiels.</p>"
    ),
    examens=[
        ["Examen gynécologique et colposcopie", "Repérer précisément la lésion"],
        ["Biopsie", "Confirmer le cancer et préciser son type"],
        ["IRM du bassin", "Mesurer la lésion et voir si elle s'étend aux organes voisins"],
        ["Scanner ou TEP-scanner", "Rechercher une atteinte des ganglions ou d'autres organes"],
    ],
    traitements=(
        "<h3>Les petites lésions</h3>"
        "<p>Une <a href=\"curietherapie-casablanca\">curiethérapie</a> seule peut suffire : la source de rayons est "
        "placée dans le vagin, au contact de la lésion, en quelques séances courtes, sans hospitalisation.</p>"
        "<h3>Les lésions plus étendues</h3>"
        "<p>Le traitement associe une <a href=\"radiotherapie-externe-casablanca\">radiothérapie externe</a> du "
        "bassin, souvent une <a href=\"chimiotherapie-casablanca\">chimiothérapie</a> donnée en même temps pour la "
        "rendre plus efficace, puis une curiethérapie pour renforcer le traitement de la lésion. Pour certaines "
        "lésions épaisses, la curiethérapie se fait par de fines aiguilles placées sous anesthésie.</p>"
        "<h3>La chirurgie</h3>"
        "<p>Elle est réservée à des situations particulières. Une chirurgie lourde n'est presque jamais proposée en "
        "premier.</p>"
    ),
    quotidien=[
        ("Vais-je devoir subir une grosse opération ?",
         "Rarement. Dans la grande majorité des cas, la radiothérapie traite la maladie en préservant l'anatomie."),
        ("Ma vie intime sera-t-elle changée ?",
         "La radiothérapie peut rendre le vagin plus sec et moins souple. Une rééducation précoce (dilatateurs, soins "
         "locaux) et un accompagnement sont proposés pour préserver votre vie intime."),
        ("Vais-je perdre mes cheveux ?",
         "Non avec la radiothérapie. La chimiothérapie utilisée en même temps fait rarement tomber les cheveux."),
        ("Pourrai-je continuer à travailler ?",
         "Souvent oui, en adaptant votre rythme. La fatigue augmente en fin de traitement puis diminue."),
    ],
    faq=[
        ("Quels sont les premiers signes du cancer du vagin ?",
         "Des saignements anormaux (après les rapports ou après la ménopause), des pertes inhabituelles ou une gêne. "
         "Tout symptôme qui persiste doit faire consulter un gynécologue."),
        ("Quelles en sont les causes ?",
         "Le plus souvent une infection persistante par certains papillomavirus (HPV). Le tabac et les antécédents de "
         "lésions du col augmentent aussi le risque."),
        ("Quel est le traitement principal ?",
         "La radiothérapie : curiethérapie seule pour les petites lésions, associée à une radiothérapie externe et "
         "souvent à une chimiothérapie pour les formes plus étendues."),
        ("Combien de temps dure le traitement ?",
         "Quelques séances pour une curiethérapie seule ; environ 6 à 8 semaines quand la radiothérapie externe et la "
         "curiethérapie sont associées."),
        ("Pourquoi vérifier qu'il ne s'agit pas d'un autre cancer ?",
         "Parce qu'un cancer du col ou de la vulve qui s'étend au vagin se traite selon le protocole de son cancer "
         "d'origine."),
        FAQ_ALD(NOM),
    ],
    coordination="votre gynécologue et les autres médecins qui vous suivent",
    description="Cancer du vagin à Casablanca : signes, examens et traitements (curiethérapie, radiothérapie, "
                "chimiothérapie). Prise en charge AMO, CNSS, CNOPS.",
)
