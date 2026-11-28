from _modele_a import page_a, FAQ_ALD

NOM = "le cancer du nasopharynx"
CONTENT = page_a(
    fichier="cancer-nasopharynx-casablanca.html",
    nom=NOM,
    nom_court="le cancer du nasopharynx (cavum)",
    essentiel=[
        "<strong>Est-ce grave ?</strong> C'est un cancer sérieux, mais qui répond généralement très bien à la "
        "radiothérapie, avec de bonnes chances de guérison.",
        "<strong>Quels traitements ?</strong> La radiothérapie est le traitement principal, le plus souvent associée à "
        "une chimiothérapie. La chirurgie a peu de place.",
        "<strong>Un cancer particulier</strong> : plus fréquent au Maghreb, lié à un virus courant (Epstein-Barr) plus "
        "qu'au tabac ou à l'alcool.",
        "<strong>Est-ce pris en charge ?</strong> Oui, en tant qu'affection de longue durée (ALD) : AMO, CNSS, CNOPS "
        "et mutuelles couvrent une grande partie des soins.",
        "<strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (biopsie, IRM, scanner) à "
        "Casablanca.",
    ],
    comprendre=(
        "<p>Le nasopharynx, aussi appelé <strong>cavum</strong>, est la partie située en arrière du nez, au-dessus du "
        "palais. C'est une zone profonde, difficile à opérer : c'est pourquoi la radiothérapie y joue le rôle "
        "principal.</p>"
        "<h3>Un cancer plus fréquent au Maghreb</h3>"
        "<p>Il est lié au virus Epstein-Barr, un virus très répandu et le plus souvent bénin, qui peut favoriser ce "
        "cancer chez certaines personnes. Des facteurs génétiques et alimentaires (aliments très salés ou conservés) "
        "jouent aussi un rôle. Il peut toucher des adultes jeunes.</p>"
        "<h3>Les signes</h3>"
        "<p>Souvent un <strong>ganglion dans le cou</strong>, qui ne fait pas mal. Mais aussi une oreille bouchée d'un "
        "seul côté, un nez bouché ou qui saigne, des maux de tête ou une vision double.</p>"
    ),
    examens=[
        ["Examen du nez avec une petite caméra (nasofibroscopie)", "Voir la tumeur au fond du nez"],
        ["Biopsie", "Confirmer le cancer"],
        ["IRM de la tête et du cou", "Mesurer la tumeur et voir si elle touche la base du crâne"],
        ["Scanner ou TEP-scanner", "Vérifier l'atteinte des ganglions et l'absence d'atteinte ailleurs"],
        ["Audiogramme et bilan dentaire", "Avoir une référence avant la radiothérapie et préparer la bouche"],
    ],
    traitements=(
        "<h3>La radiothérapie, traitement principal</h3>"
        "<p>Une <a href=\"radiotherapie-externe-casablanca\">radiothérapie de haute précision</a> (IMRT) traite la "
        "tumeur et les ganglions du cou, en protégeant au mieux les glandes salivaires, l'oreille interne et les nerfs "
        "voisins. Les séances ont lieu tous les jours de la semaine pendant environ 7 semaines, avec un masque sur "
        "mesure qui garantit la précision.</p>"
        "<h3>La chimiothérapie</h3>"
        "<p>Sauf pour les formes très débutantes, une <a href=\"chimiotherapie-casablanca\">chimiothérapie</a> est "
        "donnée en même temps que la radiothérapie pour la rendre plus efficace. Pour les formes plus étendues, une "
        "chimiothérapie est souvent donnée aussi avant la radiothérapie.</p>"
        "<h3>Quand le cancer s'est étendu ou en cas de récidive</h3>"
        "<p>La chimiothérapie, associée à une <a href=\"immunotherapie-casablanca\">immunothérapie</a>, permet de "
        "contrôler la maladie. Une nouvelle radiothérapie très précise ou une chirurgie peuvent être discutées pour une "
        "récidive limitée.</p>"
    ),
    quotidien=[
        ("Vais-je perdre l'audition ?",
         "La radiothérapie peut réduire l'audition ou provoquer une sensation d'oreille bouchée. Un audiogramme est fait "
         "avant le traitement puis répété ; des solutions existent si besoin."),
        ("Aurai-je la bouche sèche ?",
         "C'est l'effet à long terme le plus fréquent. Les techniques modernes protègent au mieux les glandes "
         "salivaires, et la salive revient en partie avec le temps."),
        ("Pourquoi un bilan dentaire avant ?",
         "La radiothérapie fragilise les dents et l'os de la mâchoire. Des dents soignées et des soins au fluor "
         "réguliers évitent des complications."),
        ("Pourrai-je manger pendant le traitement ?",
         "Une irritation de la bouche et de la gorge peut gêner l'alimentation vers la fin du traitement. Une "
         "alimentation adaptée et un suivi diététique vous aident à garder du poids."),
    ],
    faq=[
        ("Quels sont les premiers signes du cancer du cavum ?",
         "Souvent un ganglion dans le cou qui ne fait pas mal. Aussi : oreille bouchée d'un côté, nez bouché ou qui "
         "saigne, maux de tête. Ces signes doivent faire consulter un ORL."),
        ("Pourquoi ce cancer est-il plus fréquent au Maroc ?",
         "Il est plus fréquent au Maghreb et en Asie, en lien avec le virus Epstein-Barr, des facteurs génétiques et "
         "certaines habitudes alimentaires."),
        ("Faut-il opérer ?",
         "Rarement. La zone est difficile d'accès et le cancer répond bien à la radiothérapie, qui est le traitement "
         "principal."),
        ("Combien de temps dure le traitement ?",
         "La radiothérapie dure environ 7 semaines, du lundi au vendredi. Une chimiothérapie est souvent associée, "
         "parfois commencée avant la radiothérapie."),
        ("Les chances de guérison sont-elles bonnes ?",
         "Oui, surtout quand le cancer est découvert tôt. Ce cancer est particulièrement sensible à la radiothérapie."),
        FAQ_ALD(NOM),
    ],
    coordination="votre ORL, votre dentiste et les autres médecins qui vous suivent",
    description="Cancer du cavum (nasopharynx) à Casablanca : signes, examens, radiothérapie et chimiothérapie. Prise "
                "en charge AMO, CNSS, CNOPS. Dr Rita Bentahila.",
)
