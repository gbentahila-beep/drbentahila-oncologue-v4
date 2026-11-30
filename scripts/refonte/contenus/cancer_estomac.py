from _modele_a import page_a, FAQ_ALD

NOM = "le cancer de l'estomac"
CONTENT = page_a(
    fichier="cancer-estomac-casablanca.html",
    nom=NOM,
    essentiel=[
        "<strong>Est-ce grave ?</strong> C'est un cancer sérieux, mais quand il est opérable, l'association de la "
        "chirurgie et de la chimiothérapie donne de bonnes chances de guérison.",
        "<strong>Quels traitements ?</strong> Le plus souvent une chimiothérapie avant et après la chirurgie. Aux "
        "stades avancés, des traitements médicaux plus récents ont amélioré le pronostic.",
        "<strong>Pourrai-je manger normalement ?</strong> Oui, en changeant ses habitudes : petits repas fractionnés, "
        "avec l'aide d'une diététicienne.",
        "<strong>Est-ce pris en charge ?</strong> Oui, en tant qu'affection de longue durée (ALD) : AMO, CNSS, CNOPS "
        "et mutuelles couvrent une grande partie des soins.",
        "<strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (gastroscopie, biopsies, "
        "scanner) à Casablanca.",
    ],
    comprendre=(
        "<p>L'estomac est la poche qui reçoit les aliments après l'œsophage. Le cancer de l'estomac reste fréquent au "
        "Maroc. Il est souvent favorisé par une bactérie de l'estomac, <em>Helicobacter pylori</em>, par une "
        "alimentation très salée ou fumée et par le tabac.</p>"
        "<h3>Des signes souvent discrets</h3>"
        "<p>Des douleurs ou brûlures de l'estomac qui persistent, une perte d'appétit, une sensation d'être vite "
        "rassasié, une perte de poids ou une anémie doivent faire consulter, surtout après 50 ans.</p>"
        "<h3>Le stade et le profil</h3>"
        "<p>Le stade décrit l'étendue de la maladie. Des analyses de la biopsie précisent aussi le profil de la "
        "tumeur, utile pour choisir les traitements des stades avancés.</p>"
    ),
    examens=[
        ["Gastroscopie et biopsies", "Voir la tumeur, la prélever et confirmer le cancer"],
        ["Scanner du thorax, de l'abdomen et du bassin", "Vérifier l'étendue de la maladie"],
        ["Écho-endoscopie", "Mesurer la profondeur de la tumeur dans la paroi de l'estomac"],
        ["Cœlioscopie", "Parfois, vérifier l'absence d'atteinte de la membrane du ventre avant l'opération"],
        ["Analyses de la tumeur", "Connaître son profil pour les traitements des stades avancés"],
    ],
    traitements=(
        "<h3>Les formes très débutantes</h3>"
        "<p>Une tumeur très superficielle peut parfois être retirée pendant une endoscopie, sans opération "
        "classique.</p>"
        "<h3>Les formes opérables</h3>"
        "<p>Le traitement de référence associe :</p>"
        "<ul>"
        "<li>une <a href=\"chimiotherapie-casablanca\">chimiothérapie</a> <strong>avant</strong> la chirurgie, pour "
        "réduire la tumeur ;</li>"
        "<li>la <strong>chirurgie</strong>, qui retire tout ou partie de l'estomac avec les ganglions voisins ;</li>"
        "<li>la suite de la chimiothérapie <strong>après</strong> l'opération.</li>"
        "</ul>"
        "<p>La <a href=\"radiotherapie-externe-casablanca\">radiothérapie</a> peut être proposée dans certaines "
        "situations, notamment pour les tumeurs situées à la jonction avec l'œsophage.</p>"
        "<h3>Quand le cancer s'est étendu</h3>"
        "<p>L'objectif est de contrôler la maladie et de préserver la qualité de vie. La chimiothérapie est associée, "
        "selon le profil de la tumeur, à une <a href=\"therapies-ciblees-casablanca\">thérapie ciblée</a> ou à une "
        "<a href=\"immunotherapie-casablanca\">immunothérapie</a>. Les soins de support (nutrition, douleur) sont "
        "essentiels.</p>"
    ),
    quotidien=[
        ("Pourrai-je manger normalement après l'opération ?",
         "L'alimentation change : on mange par petits repas fractionnés (5 à 6 par jour), en limitant les sucres "
         "rapides pour éviter les malaises après les repas. Une diététicienne vous accompagne pendant plusieurs mois."),
        ("Vais-je perdre du poids ?",
         "Une perte de poids est fréquente au début. Elle se stabilise le plus souvent avec une alimentation adaptée."),
        ("Aurai-je un traitement à vie ?",
         "Après l'ablation de tout l'estomac, une injection régulière de vitamine B12 est nécessaire à vie, car "
         "l'estomac est indispensable à son absorption."),
        ("Vais-je perdre mes cheveux ?",
         "Certaines chimiothérapies utilisées peuvent faire tomber les cheveux, de façon temporaire."),
    ],
    faq=[
        ("Quels sont les signes du cancer de l'estomac ?",
         "Des douleurs ou brûlures de l'estomac qui persistent, une perte d'appétit, une sensation d'être vite "
         "rassasié, des vomissements, une perte de poids ou une anémie. Ces signes justifient une gastroscopie."),
        ("Quel est le lien avec Helicobacter pylori ?",
         "Cette bactérie, fréquente au Maroc, provoque une inflammation chronique de l'estomac qui favorise le cancer. "
         "Son traitement par antibiotiques réduit le risque."),
        ("Pourquoi une chimiothérapie avant l'opération ?",
         "Pour réduire la tumeur, faciliter une chirurgie complète et traiter tôt d'éventuelles cellules cancéreuses "
         "invisibles."),
        ("Faut-il retirer tout l'estomac ?",
         "Pas toujours : cela dépend de la position de la tumeur. Une partie seulement de l'estomac est retirée quand "
         "c'est possible."),
        ("Comment se passe le suivi après le traitement ?",
         "Par des consultations régulières, des examens d'imagerie et un suivi nutritionnel pour adapter "
         "l'alimentation."),
        FAQ_ALD(NOM),
    ],
    coordination="votre gastro-entérologue, votre chirurgien digestif et les autres médecins qui vous suivent",
    description="Cancer de l'estomac à Casablanca : signes, examens, chimiothérapie et chirurgie, alimentation après "
                "l'opération. Prise en charge AMO, CNSS, CNOPS.",
    apporter="comptes-rendus de gastroscopie, de biopsie et d'opération si elle a eu lieu, scanner sur CD ou clé USB, "
             "derniers bilans sanguins",
)
