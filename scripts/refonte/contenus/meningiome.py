from _modele_a import page_a, ALD_BENIN, FAQ_BENIN

CONTENT = page_a(
    fichier="meningiome-casablanca.html",
    nom="le méningiome",
    essentiel=[
        "<strong>Est-ce un cancer ?</strong> Non, dans la grande majorité des cas : environ 95 % des méningiomes sont "
        "bénins et grossissent lentement.",
        "<strong>Faut-il toujours traiter ?</strong> Non. Un petit méningiome sans symptôme est souvent simplement "
        "surveillé par IRM.",
        "<strong>Quels traitements ?</strong> Quand c'est nécessaire : la chirurgie, ou une radiothérapie très précise "
        "(stéréotaxie) qui stoppe la croissance de la tumeur.",
        "<strong>Est-ce pris en charge ?</strong> Oui, par l'AMO, la CNSS, la CNOPS et la plupart des mutuelles, selon "
        "votre couverture.",
        "<strong>Par où commencer ?</strong> Une consultation avec vos IRM (et les comptes-rendus) à Casablanca.",
    ],
    comprendre=(
        "<p>Le méningiome naît des méninges, les membranes qui enveloppent le cerveau et la moelle épinière. Il pousse "
        "<strong>à l'extérieur du cerveau</strong> et peut, en grossissant, appuyer sur les structures voisines. C'est "
        "la tumeur la plus fréquente à l'intérieur du crâne ; il touche plus souvent les femmes.</p>"
        "<h3>Souvent découvert par hasard</h3>"
        "<p>Beaucoup de méningiomes sont découverts lors d'une IRM faite pour une autre raison. D'autres se manifestent "
        "par des maux de tête, une crise d'épilepsie, des troubles de la vision ou une faiblesse, selon leur position.</p>"
        "<h3>Le grade</h3>"
        "<p>La grande majorité sont de grade 1 (bénins). Les formes de grade 2 ou 3, plus rares, ont tendance à "
        "récidiver et demandent un suivi plus attentif.</p>"
    ),
    examens=[
        ["IRM du cerveau", "Voir la tumeur, sa taille, sa position et ses rapports avec les structures voisines"],
        ["IRM de contrôle", "Surveiller son évolution dans le temps"],
        ["Examen de la vision", "Si la tumeur est proche des nerfs optiques"],
        ["Analyse de la tumeur", "Après une opération, préciser son grade"],
    ],
    examens_note="Ces examens sont demandés selon la taille et la position du méningiome.",
    traitements=(
        "<h3>La surveillance</h3>"
        "<p>Pour un petit méningiome sans symptôme, une IRM de contrôle est faite après quelques mois, puis de façon "
        "plus espacée si la tumeur ne bouge pas. Un traitement n'est proposé que si elle grossit ou donne des "
        "symptômes.</p>"
        "<h3>La chirurgie</h3>"
        "<p>Elle est proposée pour les méningiomes qui grossissent, donnent des symptômes ou appuient sur le cerveau, "
        "quand ils sont accessibles. Une ablation complète permet souvent la guérison.</p>"
        "<h3>La radiothérapie</h3>"
        "<ul>"
        "<li><strong>La <a href=\"radiotherapie-stereotaxique-sbrt-casablanca\">radiothérapie stéréotaxique</a></strong> "
        "traite les petits méningiomes difficiles à opérer, avec une très grande précision et en peu de séances. Elle "
        "stoppe la croissance de la tumeur dans la grande majorité des cas.</li>"
        "<li><strong>Une <a href=\"radiotherapie-externe-casablanca\">radiothérapie</a> après la chirurgie</strong> est "
        "proposée quand une partie de la tumeur n'a pas pu être retirée ou pour les formes de grade 2 ou 3.</li>"
        "</ul>"
    ),
    quotidien=[
        ("Faut-il vraiment opérer un méningiome découvert par hasard ?",
         "Pas toujours. Un petit méningiome sans symptôme est souvent simplement surveillé par IRM, ce qui évite un "
         "traitement inutile."),
        ("La radiothérapie stéréotaxique est-elle douloureuse ?",
         "Non. Les séances sont indolores et se font sans hospitalisation, avec un masque sur mesure qui garantit la "
         "précision."),
        ("Le méningiome peut-il revenir ?",
         "Après une ablation complète d'un méningiome bénin, c'est rare. Une surveillance par IRM permet de le vérifier."),
        ("Puis-je conduire ?",
         "Oui, en l'absence de crise d'épilepsie ou de trouble de la vision. Parlez-en avec votre médecin."),
    ],
    faq=[
        ("Le méningiome est-il un cancer ?",
         "Non, dans la grande majorité des cas. C'est une tumeur bénigne des membranes qui entourent le cerveau, qui "
         "grossit lentement."),
        ("Quels sont les symptômes d'un méningiome ?",
         "Souvent aucun. Selon sa taille et sa position : maux de tête, crise d'épilepsie, troubles de la vision, "
         "faiblesse d'un membre, troubles de la mémoire."),
        ("Chirurgie ou radiothérapie : que choisir ?",
         "La chirurgie est souvent préférée pour les méningiomes volumineux et accessibles ; la radiothérapie "
         "stéréotaxique pour les petits méningiomes difficiles à opérer. Le choix se fait avec vous."),
        ("À quel rythme faire les IRM de surveillance ?",
         "Généralement après quelques mois, puis chaque année, puis de façon plus espacée si la tumeur reste stable."),
        ("Le méningiome est-il héréditaire ?",
         "Très rarement. La plupart des méningiomes ne sont pas héréditaires."),
        FAQ_BENIN,
    ],
    coordination="votre neurochirurgien et les autres médecins qui vous suivent",
    ald=ALD_BENIN,
    apporter="IRM (avec les images sur CD ou clé USB) et leurs comptes-rendus, compte-rendu d'opération et d'analyse "
             "si elle a eu lieu",
    cta_titre="On vous a découvert un méningiome ?",
    description="Méningiome à Casablanca : tumeur le plus souvent bénigne. Surveillance, chirurgie ou radiothérapie "
                "stéréotaxique. Dr Rita Bentahila, oncologue-radiothérapeute.",
)
