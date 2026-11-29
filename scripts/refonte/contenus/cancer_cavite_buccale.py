from _modele_a import page_a, FAQ_ALD

NOM = "le cancer de la cavité buccale"
CONTENT = page_a(
    fichier="cancer-cavite-buccale-casablanca.html",
    nom=NOM,
    nom_court="le cancer de la bouche",
    essentiel=[
        "<strong>Est-ce grave ?</strong> Découvert tôt, il se guérit très bien par la chirurgie. Les formes plus "
        "étendues demandent plusieurs traitements associés.",
        "<strong>Quels traitements ?</strong> La chirurgie est le traitement principal, souvent suivie d'une "
        "radiothérapie, parfois associée à une chimiothérapie.",
        "<strong>Pourrai-je parler et manger ?</strong> Préserver ces fonctions est un objectif central : chirurgie "
        "réparatrice et rééducation y contribuent.",
        "<strong>Est-ce pris en charge ?</strong> Oui, en tant qu'affection de longue durée (ALD) : AMO, CNSS, CNOPS "
        "et mutuelles couvrent une grande partie des soins.",
        "<strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (biopsie, IRM ou scanner) à "
        "Casablanca.",
    ],
    comprendre=(
        "<p>Le cancer de la cavité buccale touche la langue, le plancher de la bouche (sous la langue), les gencives, "
        "l'intérieur des joues, le palais ou les lèvres. La langue et le plancher de la bouche sont les plus "
        "souvent atteints.</p>"
        "<h3>Les causes</h3>"
        "<p>Le tabac (fumé ou chiqué) et l'alcool sont les principaux facteurs de risque, surtout quand ils sont "
        "associés. Une mauvaise hygiène dentaire et certaines lésions blanches de la bouche y contribuent aussi.</p>"
        "<h3>Les signes qui doivent faire consulter</h3>"
        "<p>Une plaie de la bouche qui ne guérit pas en deux à trois semaines, une tache blanche ou rouge, une boule, "
        "une douleur persistante, un saignement, une dent qui bouge sans raison ou un ganglion dans le cou.</p>"
    ),
    examens=[
        ["Examen de la bouche et du cou par un ORL", "Repérer la lésion et les ganglions"],
        ["Biopsie", "Confirmer le cancer"],
        ["IRM et scanner du cou", "Mesurer la tumeur, voir si elle touche l'os de la mâchoire et les ganglions"],
        ["Scanner du thorax ou TEP-scanner", "Vérifier l'absence d'atteinte ailleurs"],
        ["Bilan dentaire", "Soigner les dents avant une éventuelle radiothérapie"],
    ],
    traitements=(
        "<h3>La chirurgie</h3>"
        "<p>Elle retire la tumeur avec une marge de tissu sain, ainsi que les ganglions du cou. Quand la zone retirée "
        "est importante, une <strong>chirurgie réparatrice</strong> (avec un tissu prélevé ailleurs dans le corps) "
        "permet de restaurer la forme et la fonction.</p>"
        "<h3>La radiothérapie après la chirurgie</h3>"
        "<p>Une <a href=\"radiotherapie-apres-chirurgie-casablanca\">radiothérapie</a> du cou est ajoutée quand le "
        "risque de récidive est élevé (marges limites, ganglions touchés…). Elle est souvent associée à une "
        "<a href=\"chimiotherapie-casablanca\">chimiothérapie</a> quand le risque est le plus élevé. Les techniques "
        "modernes de <a href=\"radiotherapie-externe-casablanca\">radiothérapie</a> protègent au mieux les glandes salivaires.</p>"
        "<h3>Quand la chirurgie n'est pas possible</h3>"
        "<p>Une radiothérapie associée à une chimiothérapie peut être proposée. Pour certaines petites lésions, une "
        "<a href=\"curietherapie-casablanca\">curiethérapie</a> est parfois possible. Aux stades avancés, "
        "l'<a href=\"immunotherapie-casablanca\">immunothérapie</a> a aussi une place.</p>"
    ),
    quotidien=[
        ("Pourrai-je parler et manger normalement ?",
         "C'est un objectif central. La chirurgie réparatrice et une rééducation précoce (orthophonie, exercices "
         "d'ouverture de la bouche) permettent le plus souvent une récupération satisfaisante."),
        ("Aurai-je la bouche sèche ?",
         "La radiothérapie peut réduire la salive. Les techniques modernes protègent au mieux les glandes salivaires. "
         "Boire souvent et des produits adaptés soulagent cette gêne."),
        ("Pourquoi soigner mes dents avant la radiothérapie ?",
         "Parce que la radiothérapie fragilise l'os de la mâchoire. Des dents en bon état et des soins de fluor "
         "réguliers évitent des complications."),
        ("Faut-il arrêter de fumer et de boire ?",
         "Oui : l'arrêt améliore l'efficacité du traitement, la cicatrisation et réduit le risque d'un nouveau cancer. "
         "Un accompagnement vous est proposé."),
    ],
    faq=[
        ("Quels sont les premiers signes du cancer de la bouche ?",
         "Une plaie qui ne guérit pas en deux à trois semaines, une tache blanche ou rouge, une boule, une douleur, un "
         "saignement ou un ganglion dans le cou. Ces signes doivent faire consulter un ORL ou un dentiste."),
        ("Quel est le traitement principal ?",
         "La chirurgie, qui retire la tumeur et les ganglions du cou. Une radiothérapie est ajoutée si le risque de "
         "récidive est élevé."),
        ("Combien de temps dure la radiothérapie ?",
         "Généralement 6 à 7 semaines, avec des séances du lundi au vendredi."),
        ("Le goût reviendra-t-il ?",
         "Oui, le plus souvent progressivement, dans les mois qui suivent la fin de la radiothérapie."),
        ("Le cancer de la bouche peut-il être évité ?",
         "En grande partie : ne pas fumer ni chiquer, limiter l'alcool et faire examiner sa bouche régulièrement, "
         "surtout en cas de lésion qui persiste."),
        FAQ_ALD(NOM),
    ],
    coordination="votre chirurgien ORL, votre dentiste et les autres médecins qui vous suivent",
    description="Cancer de la bouche (langue, plancher buccal, gencive) à Casablanca : signes, chirurgie, radiothérapie. "
                "Prise en charge AMO, CNSS, CNOPS.",
)
