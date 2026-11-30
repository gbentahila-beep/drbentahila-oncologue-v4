from _modele_a import page_a, FAQ_ALD

NOM = "le chondrosarcome"
CONTENT = page_a(
    fichier="chondrosarcome-casablanca.html",
    nom=NOM,
    essentiel=[
        "<strong>De quoi s'agit-il ?</strong> Un cancer rare de l'os, qui naît des cellules du cartilage. Il touche "
        "surtout l'adulte entre 40 et 70 ans.",
        "<strong>Est-ce grave ?</strong> La plupart évoluent lentement. Le pronostic dépend surtout de son agressivité "
        "(grade) et de la qualité de l'opération.",
        "<strong>Quels traitements ?</strong> La chirurgie est le traitement principal. La radiothérapie a une place "
        "dans certaines situations.",
        "<strong>Est-ce pris en charge ?</strong> Oui, en tant qu'affection de longue durée (ALD) : AMO, CNSS, CNOPS "
        "et mutuelles couvrent une grande partie des soins.",
        "<strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (IRM, scanner, biopsie) à "
        "Casablanca.",
    ],
    comprendre=(
        "<p>Le chondrosarcome se développe le plus souvent dans le bassin, le fémur, l'humérus ou l'omoplate, plus "
        "rarement à la base du crâne ou dans la colonne. Il se manifeste par une douleur osseuse persistante ou une "
        "masse.</p>"
        "<h3>Le grade</h3>"
        "<p>L'analyse de la tumeur donne son grade, de 1 (peu agressif, évolution lente) à 3 (plus agressif). La "
        "plupart des chondrosarcomes sont de bas grade.</p>"
        "<h3>Une tumeur rare</h3>"
        "<p>Les sarcomes sont rares : la biopsie et l'opération doivent être faites par une équipe habituée à ces "
        "tumeurs. Une biopsie mal placée peut compliquer l'opération ensuite.</p>"
    ),
    examens=[
        ["Radiographie et IRM de l'os", "Voir la tumeur et son étendue"],
        ["Scanner de l'os et du thorax", "Préciser l'atteinte de l'os et vérifier les poumons"],
        ["Biopsie, planifiée avec le chirurgien", "Confirmer le diagnostic et préciser le grade"],
    ],
    traitements=(
        "<h3>La chirurgie</h3>"
        "<p>Elle retire la tumeur en un seul bloc, avec une marge de tissu sain. C'est le traitement principal, et "
        "souvent le seul nécessaire. Le membre est conservé chaque fois que possible, avec une reconstruction "
        "(prothèse, greffe).</p>"
        "<h3>La radiothérapie</h3>"
        "<p>Le chondrosarcome est peu sensible aux rayons : la <a href=\"radiotherapie-externe-casablanca\">"
        "radiothérapie</a> est proposée dans des situations précises, par exemple quand la tumeur n'a pas pu être "
        "retirée avec une marge suffisante, ou quand elle est située à un endroit inopérable (base du crâne, "
        "colonne). Des doses élevées et une grande précision sont alors nécessaires.</p>"
        "<h3>La chimiothérapie</h3>"
        "<p>Elle n'est utile que pour certaines formes rares et plus agressives.</p>"
    ),
    quotidien=[
        ("Pourrai-je garder mon membre ?",
         "Dans la majorité des cas, oui. La chirurgie moderne retire la tumeur en conservant le membre, avec une "
         "reconstruction si nécessaire."),
        ("Combien de temps dure la récupération ?",
         "Elle dépend de l'os opéré et de la reconstruction. Une rééducation est le plus souvent nécessaire pendant "
         "plusieurs semaines à plusieurs mois."),
        ("Le chondrosarcome peut-il revenir ?",
         "C'est possible, parfois plusieurs années après. C'est pourquoi une surveillance régulière par imagerie est "
         "organisée sur le long terme."),
    ],
    faq=[
        ("Le chondrosarcome est-il grave ?",
         "La plupart sont de bas grade et évoluent lentement. Retirés complètement, ils ont un bon pronostic."),
        ("Pourquoi la chirurgie est-elle si importante ?",
         "Parce que c'est le seul traitement qui peut guérir la plupart des chondrosarcomes, à condition de retirer la "
         "tumeur en un seul bloc avec une marge de sécurité."),
        ("Quand la radiothérapie est-elle utile ?",
         "Quand la marge est insuffisante après l'opération, ou quand la tumeur est inopérable, notamment à la base du "
         "crâne ou dans la colonne."),
        ("Pourquoi consulter une équipe habituée aux sarcomes ?",
         "Parce que ces tumeurs sont rares et que la qualité de la biopsie et de l'opération conditionne le résultat."),
        ("Comment se passe le suivi ?",
         "Par un examen et des imageries régulières de la zone opérée et des poumons, pendant de nombreuses années."),
        FAQ_ALD(NOM),
    ],
    coordination="votre chirurgien orthopédiste et les autres médecins qui vous suivent",
    apporter="radiographies, IRM et scanner (avec les images sur CD ou clé USB), comptes-rendus de biopsie et "
             "d'opération",
    description="Chondrosarcome à Casablanca : cancer rare de l'os. Chirurgie, radiothérapie dans certaines situations, "
                "suivi. Prise en charge AMO, CNSS, CNOPS.",
)
