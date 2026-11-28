from _modele_a import page_a, FAQ_ALD

NOM = "le cancer du rectum"
CONTENT = page_a(
    fichier="cancer-rectum-casablanca.html",
    nom=NOM,
    essentiel=[
        "<strong>Est-ce grave ?</strong> Découvert tôt, il se guérit très bien. Les formes plus étendues se traitent "
        "aussi avec de bons résultats grâce à l'association de plusieurs traitements.",
        "<strong>Quels traitements ?</strong> La chirurgie, souvent précédée d'une radiothérapie et d'une "
        "chimiothérapie pour réduire la tumeur.",
        "<strong>Vais-je avoir une poche ?</strong> Tout est fait pour l'éviter. Quand elle est nécessaire, elle est "
        "souvent temporaire.",
        "<strong>Est-ce pris en charge ?</strong> Oui, en tant qu'affection de longue durée (ALD) : AMO, CNSS, CNOPS "
        "et mutuelles couvrent une grande partie des soins.",
        "<strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (endoscopie, biopsies, IRM) à "
        "Casablanca.",
    ],
    comprendre=(
        "<p>Le rectum est la dernière partie du gros intestin, juste avant l'anus. Le cancer du rectum se manifeste "
        "souvent par du sang dans les selles ou un changement du transit.</p>"
        "<h3>Pourquoi la hauteur de la tumeur compte</h3>"
        "<p>La distance entre la tumeur et l'anus (le sphincter) est un élément clé. Elle guide le traitement et "
        "détermine la possibilité de conserver le sphincter, et donc d'éviter une poche définitive.</p>"
        "<h3>L'IRM, examen central</h3>"
        "<p>L'IRM du bassin mesure précisément la tumeur, sa profondeur et l'atteinte des ganglions voisins. C'est elle "
        "qui permet de savoir si un traitement avant la chirurgie est nécessaire.</p>"
    ),
    examens=[
        ["Toucher rectal", "Un examen simple qui permet souvent de sentir une tumeur basse"],
        ["Endoscopie (rectoscopie ou coloscopie) et biopsies", "Voir la tumeur, mesurer sa hauteur, confirmer le cancer"],
        ["IRM du bassin", "Mesurer la tumeur et voir si elle touche les ganglions voisins"],
        ["Scanner du thorax, de l'abdomen et du bassin", "Vérifier l'absence d'atteinte du foie ou des poumons"],
        ["Prise de sang (marqueur ACE)", "Servir de référence pour la surveillance"],
    ],
    traitements=(
        "<h3>Quand la tumeur est petite</h3>"
        "<p>La <strong>chirurgie</strong> seule suffit souvent. Elle retire la partie du rectum atteinte avec la graisse "
        "qui l'entoure et contient les ganglions, ce qui réduit fortement le risque de récidive.</p>"
        "<h3>Quand la tumeur est plus étendue</h3>"
        "<p>Un traitement est donné <strong>avant la chirurgie</strong> pour réduire la tumeur, diminuer le risque de "
        "récidive et augmenter les chances de conserver le sphincter :</p>"
        "<ul>"
        "<li>une <a href=\"radiotherapie-externe-casablanca\">radiothérapie</a> du bassin, associée à une "
        "<a href=\"chimiotherapie-casablanca\">chimiothérapie</a> en comprimés qui la rend plus efficace ;</li>"
        "<li>parfois une chimiothérapie plus complète, avant ou après la radiothérapie.</li>"
        "</ul>"
        "<p>La chirurgie a lieu ensuite. Quand la tumeur a complètement disparu après le traitement, une simple "
        "surveillance rapprochée peut, dans certains cas, être proposée à la place de l'opération.</p>"
        "<h3>Quand le cancer s'est étendu</h3>"
        "<p>Les traitements médicaux (chimiothérapie, <a href=\"therapies-ciblees-casablanca\">thérapie ciblée</a>, "
        "<a href=\"immunotherapie-casablanca\">immunothérapie</a> selon le profil de la tumeur) visent à contrôler la "
        "maladie le plus longtemps possible. Des métastases peu nombreuses peuvent parfois être retirées ou traitées "
        "par <a href=\"radiotherapie-stereotaxique-sbrt-casablanca\">radiothérapie stéréotaxique</a>.</p>"
    ),
    quotidien=[
        ("Vais-je avoir une poche (stomie) ?",
         "Tout le traitement est pensé pour conserver le sphincter. Une poche temporaire est parfois posée pour "
         "protéger la cicatrice, puis refermée. Une poche définitive n'est nécessaire que si la tumeur est très proche "
         "de l'anus. Une infirmière spécialisée vous accompagne si besoin."),
        ("La radiothérapie du bassin est-elle difficile ?",
         "Les séances sont courtes et indolores. En fin de traitement, des envies plus fréquentes d'aller à la selle ou "
         "d'uriner et une irritation locale sont possibles ; elles sont traitées et passagères."),
        ("Comment fonctionnera mon intestin après ?",
         "Les selles peuvent être plus fréquentes ou plus urgentes pendant plusieurs mois. Une alimentation adaptée et "
         "une rééducation aident à retrouver un rythme confortable."),
        ("Ma vie intime et ma fertilité seront-elles touchées ?",
         "Les traitements du bassin peuvent avoir un impact. Parlez-en avant de commencer : une préservation de la "
         "fertilité peut être organisée et des solutions existent pour la vie intime."),
    ],
    faq=[
        ("Quels sont les signes du cancer du rectum ?",
         "Du sang dans les selles, un changement du transit, des envies fréquentes et pressantes d'aller à la selle ou "
         "une sensation d'évacuation incomplète. Ces signes ont souvent une cause bénigne mais doivent faire "
         "consulter."),
        ("Pourquoi faire une radiothérapie avant l'opération ?",
         "Pour réduire la tumeur, diminuer le risque qu'elle revienne au même endroit et augmenter les chances de "
         "conserver le sphincter."),
        ("Combien de temps dure le traitement avant la chirurgie ?",
         "La radiothérapie dure de 1 à 5 semaines selon le protocole. La chirurgie a lieu quelques semaines après, le "
         "temps que la tumeur réponde au traitement."),
        ("Peut-on éviter l'opération ?",
         "Parfois. Si la tumeur a complètement disparu après le traitement, une surveillance rapprochée peut être "
         "proposée dans certains cas, avec une chirurgie seulement si elle réapparaît."),
        ("Vais-je perdre mes cheveux ?",
         "Non avec la radiothérapie et la chimiothérapie en comprimés. Certaines chimiothérapies plus complètes peuvent "
         "les éclaircir, temporairement."),
        FAQ_ALD(NOM),
    ],
    coordination="votre gastro-entérologue, votre chirurgien digestif et les autres médecins qui vous suivent",
    description="Cancer du rectum à Casablanca : signes, IRM, radiothérapie et chimiothérapie avant la chirurgie, "
                "préservation du sphincter. Prise en charge AMO, CNSS, CNOPS.",
    apporter="comptes-rendus d'endoscopie et de biopsie, IRM et scanner sur CD ou clé USB, derniers bilans sanguins",
)
