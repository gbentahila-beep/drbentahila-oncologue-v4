from _modele_a import page_a, FAQ_ALD

NOM = "le liposarcome"
CONTENT = page_a(
    fichier="liposarcome-casablanca.html",
    nom=NOM,
    essentiel=[
        "<strong>De quoi s'agit-il ?</strong> Un cancer rare qui naît du tissu graisseux, le plus souvent dans une "
        "cuisse ou au fond du ventre. C'est le sarcome des tissus mous le plus fréquent chez l'adulte.",
        "<strong>Est-ce grave ?</strong> Cela dépend beaucoup de son type : beaucoup évoluent lentement.",
        "<strong>Quels traitements ?</strong> La chirurgie est le traitement principal, souvent associée à une "
        "radiothérapie, avant ou après l'opération.",
        "<strong>Est-ce pris en charge ?</strong> Oui, en tant qu'affection de longue durée (ALD) : AMO, CNSS, CNOPS "
        "et mutuelles couvrent une grande partie des soins.",
        "<strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (IRM ou scanner, biopsie) à "
        "Casablanca.",
    ],
    comprendre=(
        "<p>Le liposarcome se manifeste le plus souvent par une <strong>masse qui grossit</strong>, souvent indolore, "
        "dans un membre ou au fond du ventre. Une « boule » de plus de 5 cm, profonde ou qui grossit doit faire "
        "consulter.</p>"
        "<h3>Plusieurs types</h3>"
        "<p>Il existe plusieurs sortes de liposarcomes, qui n'évoluent pas de la même façon. Certains grossissent "
        "lentement pendant des années ; d'autres sont plus agressifs. Certains sont très sensibles à la "
        "radiothérapie. Le type est précisé par la biopsie.</p>"
        "<h3>Une tumeur rare</h3>"
        "<p>La biopsie et l'opération doivent être faites par une équipe habituée aux sarcomes : une opération mal "
        "préparée augmente le risque de récidive.</p>"
    ),
    examens=[
        ["IRM (membre) ou scanner (ventre)", "Voir la tumeur et ses rapports avec les organes voisins"],
        ["Biopsie, planifiée avec le chirurgien", "Confirmer le diagnostic et préciser le type"],
        ["Scanner du thorax", "Vérifier l'absence d'atteinte des poumons"],
    ],
    traitements=(
        "<h3>La chirurgie</h3>"
        "<p>Elle retire la tumeur en un seul bloc, avec une marge de tissu sain, en conservant le membre chaque fois "
        "que possible. C'est le traitement principal.</p>"
        "<h3>La radiothérapie</h3>"
        "<p>Une <a href=\"radiotherapie-externe-casablanca\">radiothérapie</a> est souvent associée à la chirurgie :</p>"
        "<ul>"
        "<li><strong>avant l'opération</strong>, pour réduire la tumeur et faciliter une chirurgie qui conserve le "
        "membre ;</li>"
        "<li><strong>ou après</strong>, pour réduire le risque de récidive à cet endroit.</li>"
        "</ul>"
        "<p>Elle est particulièrement efficace pour certains types de liposarcome.</p>"
        "<h3>La chimiothérapie</h3>"
        "<p>Elle est réservée aux formes agressives ou étendues.</p>"
    ),
    quotidien=[
        ("Pourrai-je garder mon membre ?",
         "Dans la grande majorité des cas, oui, grâce à l'association de la chirurgie et de la radiothérapie."),
        ("La radiothérapie fait-elle mal ?",
         "Non. Les séances sont indolores. Une réaction de la peau ou un retard de cicatrisation sont possibles et "
         "surveillés."),
        ("Le liposarcome peut-il revenir ?",
         "C'est possible, surtout pour les tumeurs du ventre. Une surveillance régulière par imagerie est organisée "
         "pendant plusieurs années."),
    ],
    faq=[
        ("Le liposarcome est-il grave ?",
         "Cela dépend de son type. Beaucoup évoluent lentement et se traitent bien par la chirurgie, associée ou non à la "
         "radiothérapie."),
        ("Quelle différence avec un lipome ?",
         "Le lipome est une boule de graisse bénigne, très fréquente. Une masse de plus de 5 cm, profonde ou qui grossit "
         "doit être vérifiée par une IRM, pour ne pas méconnaître un liposarcome."),
        ("Radiothérapie avant ou après l'opération ?",
         "Les deux sont possibles. Avant l'opération, elle réduit souvent la tumeur ; après, elle réduit le risque de "
         "récidive. Le choix dépend de la situation."),
        ("Pourquoi consulter une équipe habituée aux sarcomes ?",
         "Parce que ces tumeurs sont rares, et que la qualité de la biopsie et de l'opération conditionne le résultat."),
        ("Comment se passe le suivi ?",
         "Par des examens et des imageries réguliers de la zone traitée et des poumons, pendant plusieurs années."),
        FAQ_ALD(NOM),
    ],
    coordination="votre chirurgien et les autres médecins qui vous suivent",
    apporter="IRM ou scanner (avec les images sur CD ou clé USB), comptes-rendus de biopsie et d'opération",
    description="Liposarcome à Casablanca : sarcome des tissus mous. Chirurgie, radiothérapie avant ou après "
                "l'opération, suivi. Prise en charge AMO, CNSS, CNOPS.",
)
