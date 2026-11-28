from _modele_a import page_a, FAQ_ALD

NOM = "le cancer du poumon à petites cellules"
CONTENT = page_a(
    fichier="cancer-poumon-sclc-casablanca.html",
    nom=NOM,
    essentiel=[
        "<strong>Est-ce grave ?</strong> C'est une forme qui évolue vite, mais qui répond souvent très bien au "
        "traitement au début.",
        "<strong>Quels traitements ?</strong> Chimiothérapie, associée à la radiothérapie quand la maladie est limitée "
        "au thorax, ou à l'immunothérapie quand elle est plus étendue.",
        "<strong>Faut-il agir vite ?</strong> Oui : le bilan et le début du traitement doivent s'enchaîner en une à "
        "deux semaines.",
        "<strong>Est-ce pris en charge ?</strong> Oui, en tant qu'affection de longue durée (ALD) : AMO, CNSS, CNOPS "
        "et mutuelles couvrent une grande partie des soins.",
        "<strong>Par où commencer ?</strong> Une consultation rapide avec votre dossier (scanner, biopsie) à "
        "Casablanca.",
    ],
    comprendre=(
        "<p>Le cancer du poumon à petites cellules représente environ 15 % des cancers du poumon. Il est presque "
        "toujours lié au tabac. Il grossit vite, mais il est aussi très sensible à la chimiothérapie et à la "
        "radiothérapie.</p>"
        "<h3>Deux situations</h3>"
        "<ul>"
        "<li><strong>Stade limité</strong> : la maladie reste dans une partie du thorax qui peut être traitée par "
        "radiothérapie.</li>"
        "<li><strong>Stade étendu</strong> : la maladie s'est étendue plus loin.</li>"
        "</ul>"
        "<p>Ce classement simple guide tout le traitement.</p>"
    ),
    examens=[
        ["Scanner du thorax et de l'abdomen", "Mesurer l'étendue de la maladie"],
        ["Biopsie", "Confirmer le type de cancer"],
        ["IRM du cerveau", "Rechercher une atteinte du cerveau, fréquente dans ce cancer"],
        ["TEP-scanner", "Préciser l'étendue de la maladie, selon la situation"],
    ],
    traitements=(
        "<h3>Stade limité</h3>"
        "<p>Le traitement associe une <a href=\"chimiotherapie-casablanca\">chimiothérapie</a> et une "
        "<a href=\"radiotherapie-externe-casablanca\">radiothérapie</a> du thorax, données en même temps, sur quelques "
        "semaines. Le but est la guérison.</p>"
        "<h3>Stade étendu</h3>"
        "<p>Le traitement associe une chimiothérapie et une <a href=\"immunotherapie-casablanca\">immunothérapie</a>, "
        "puis l'immunothérapie est poursuivie seule. Une radiothérapie du thorax peut être ajoutée chez certains "
        "patients.</p>"
        "<h3>La radiothérapie préventive du cerveau</h3>"
        "<p>Ce cancer touche souvent le cerveau. Après une bonne réponse au traitement, une radiothérapie préventive du "
        "cerveau, ou une surveillance par IRM régulière, est discutée avec vous.</p>"
        "<h3>En cas de récidive</h3>"
        "<p>D'autres traitements médicaux sont possibles, choisis selon le délai écoulé et votre état de santé. La "
        "radiothérapie peut soulager un symptôme.</p>"
    ),
    quotidien=[
        ("Pourquoi faut-il commencer si vite ?",
         "Parce que ce cancer évolue rapidement. Commencer tôt permet de profiter de sa bonne sensibilité au "
         "traitement."),
        ("Vais-je perdre mes cheveux ?",
         "Oui, avec la chimiothérapie utilisée. La chute est le plus souvent complète, mais les cheveux repoussent "
         "quelques mois après la fin du traitement."),
        ("La radiothérapie du cerveau affecte-t-elle la mémoire ?",
         "Une fatigue et de légers troubles de la mémoire sont possibles. Les techniques modernes réduisent ces effets. "
         "Le bénéfice et les risques sont discutés avec vous."),
        ("Faut-il arrêter de fumer ?",
         "Oui : l'arrêt améliore la tolérance et l'efficacité des traitements. Un accompagnement vous est proposé."),
    ],
    faq=[
        ("Le cancer du poumon à petites cellules est-il grave ?",
         "C'est une forme agressive, mais très sensible au traitement au début. Au stade limité, l'association "
         "chimiothérapie et radiothérapie vise la guérison."),
        ("Quelle est la différence avec l'autre cancer du poumon ?",
         "Il évolue plus vite, se traite surtout par chimiothérapie, radiothérapie et immunothérapie, et rarement par "
         "chirurgie."),
        ("Pourquoi une IRM du cerveau ?",
         "Parce que ce cancer atteint souvent le cerveau, parfois sans symptôme. L'IRM permet de le savoir et "
         "d'adapter le traitement."),
        ("Qu'est-ce que la radiothérapie préventive du cerveau ?",
         "Une radiothérapie à faible dose du cerveau, proposée après une bonne réponse, pour réduire le risque de "
         "métastases cérébrales. Une surveillance par IRM est une alternative."),
        ("La chirurgie est-elle possible ?",
         "Rarement, seulement pour de très petites tumeurs sans atteinte des ganglions."),
        FAQ_ALD(NOM),
    ],
    coordination="votre pneumologue et les autres médecins qui vous suivent",
    apporter="comptes-rendus de scanner, d'IRM et de biopsie (avec les images sur CD ou clé USB), derniers bilans "
             "sanguins",
    description="Cancer du poumon à petites cellules à Casablanca : stade limité ou étendu, chimiothérapie, "
                "radiothérapie, immunothérapie. Prise en charge AMO, CNSS, CNOPS.",
)
