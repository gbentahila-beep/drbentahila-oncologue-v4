from _modele_a import page_a, FAQ_ALD

NOM = "le cancer de l'oropharynx"
CONTENT = page_a(
    fichier="cancer-oropharynx-casablanca.html",
    nom=NOM,
    nom_court="le cancer de l'oropharynx (amygdale, base de la langue)",
    essentiel=[
        "<strong>Est-ce grave ?</strong> Cela dépend surtout de sa cause. Les formes liées au papillomavirus (HPV) ont "
        "en général un bon pronostic ; celles liées au tabac et à l'alcool demandent un traitement plus soutenu.",
        "<strong>Quels traitements ?</strong> Le plus souvent une radiothérapie, associée ou non à une chimiothérapie ; "
        "parfois une chirurgie.",
        "<strong>Avaler et parler ?</strong> Préserver ces fonctions est un objectif central du traitement.",
        "<strong>Est-ce pris en charge ?</strong> Oui, en tant qu'affection de longue durée (ALD) : AMO, CNSS, CNOPS "
        "et mutuelles couvrent une grande partie des soins.",
        "<strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (biopsie, IRM, scanner) à "
        "Casablanca.",
    ],
    comprendre=(
        "<p>L'oropharynx est la partie de la gorge située juste derrière la bouche : les amygdales, la base de la "
        "langue, le voile du palais et le fond de la gorge.</p>"
        "<h3>Deux causes, deux profils</h3>"
        "<ul>"
        "<li><strong>Le papillomavirus (HPV)</strong> : de plus en plus fréquent, souvent chez des personnes plus "
        "jeunes et non fumeuses. Ces cancers répondent généralement très bien au traitement.</li>"
        "<li><strong>Le tabac et l'alcool</strong> : ces cancers sont souvent plus difficiles à traiter.</li>"
        "</ul>"
        "<p>Un examen de la biopsie permet de savoir si le cancer est lié au virus : ce résultat oriente le "
        "traitement.</p>"
        "<h3>Les signes</h3>"
        "<p>Souvent un ganglion dans le cou, mais aussi une gêne ou une douleur pour avaler, une douleur d'oreille, "
        "une angine qui ne guérit pas ou un changement de la voix.</p>"
    ),
    examens=[
        ["Examen ORL et biopsie", "Voir la tumeur et confirmer le cancer"],
        ["Recherche du papillomavirus sur la biopsie", "Connaître la cause, qui oriente le traitement"],
        ["IRM et scanner du cou", "Mesurer la tumeur et l'atteinte des ganglions"],
        ["TEP-scanner", "Vérifier l'absence d'atteinte ailleurs, selon le stade"],
        ["Bilan dentaire", "Préparer la bouche avant la radiothérapie"],
    ],
    traitements=(
        "<h3>Quand le cancer est débutant</h3>"
        "<p>Plusieurs options sont possibles : une <a href=\"radiotherapie-externe-casablanca\">radiothérapie</a> "
        "seule, ou une chirurgie peu invasive par la bouche (parfois assistée par robot), éventuellement suivie d'une "
        "radiothérapie selon l'analyse. Le choix tient compte de la taille de la tumeur, de votre état de santé et "
        "des fonctions à préserver.</p>"
        "<h3>Quand le cancer est plus étendu</h3>"
        "<p>Le traitement de référence associe une radiothérapie et une <a href=\"chimiotherapie-casablanca\">"
        "chimiothérapie</a> données en même temps, pendant environ 7 semaines. Les techniques modernes protègent au "
        "mieux les glandes salivaires et les muscles de la déglutition.</p>"
        "<h3>Quand le cancer s'est étendu à distance</h3>"
        "<p>Les traitements médicaux, dont l'<a href=\"immunotherapie-casablanca\">immunothérapie</a>, visent à "
        "contrôler la maladie et à préserver la qualité de vie.</p>"
    ),
    quotidien=[
        ("Pourrai-je avaler et parler normalement ?",
         "C'est l'objectif de tout le traitement. Une rééducation avec un orthophoniste, commencée tôt, aide à "
         "retrouver une déglutition et une voix aussi normales que possible."),
        ("Le papillomavirus, qu'est-ce que ça change pour mes proches ?",
         "Pour vous, c'est plutôt un élément favorable. Pour vos proches, ce n'est pas une source d'inquiétude "
         "particulière ; la vaccination des jeunes contre le papillomavirus protège contre ce risque."),
        ("Aurai-je la bouche sèche ?",
         "C'est possible après la radiothérapie. Les techniques modernes protègent au mieux les glandes salivaires et "
         "la gêne diminue souvent avec le temps."),
        ("Pourrai-je manger pendant le traitement ?",
         "Une irritation de la gorge peut gêner l'alimentation en fin de traitement. Un suivi diététique vous aide à "
         "garder du poids ; une sonde d'alimentation temporaire est parfois proposée."),
    ],
    faq=[
        ("Quels sont les signes du cancer de l'oropharynx ?",
         "Un ganglion dans le cou, une gêne ou une douleur pour avaler, une douleur d'oreille, une angine qui ne guérit "
         "pas. Ces signes doivent faire consulter un ORL."),
        ("Pourquoi rechercher le papillomavirus ?",
         "Parce que les cancers liés au virus répondent mieux au traitement. Ce résultat aide à choisir la stratégie la "
         "plus adaptée."),
        ("Faut-il opérer ?",
         "Pas toujours. Pour les formes débutantes, une chirurgie peu invasive est une option ; pour les formes plus "
         "étendues, la radiothérapie associée à la chimiothérapie est le plus souvent préférée."),
        ("Combien de temps dure la radiothérapie ?",
         "Environ 6 à 7 semaines, avec des séances du lundi au vendredi."),
        ("Faut-il arrêter de fumer ?",
         "Oui. L'arrêt du tabac améliore l'efficacité du traitement, même pour les cancers liés au papillomavirus."),
        FAQ_ALD(NOM),
    ],
    coordination="votre chirurgien ORL, votre orthophoniste et les autres médecins qui vous suivent",
    description="Cancer de l'oropharynx (amygdale, base de langue) à Casablanca : rôle du papillomavirus, radiothérapie, "
                "chimiothérapie, chirurgie. Prise en charge ALD.",
)
