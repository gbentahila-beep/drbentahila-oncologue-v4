from _modele_a import page_a, FAQ_ALD

NOM = "le cancer de l'endomètre"
CONTENT = page_a(
    fichier="cancer-endometre-casablanca.html",
    nom=NOM,
    essentiel=[
        "<strong>Est-ce grave ?</strong> Le plus souvent, il est découvert tôt grâce à un signe d'alerte clair : des "
        "saignements après la ménopause. À ce stade, il se guérit très bien.",
        "<strong>Quels traitements ?</strong> La chirurgie d'abord, parfois complétée par une curiethérapie, une "
        "radiothérapie ou un traitement médical selon le risque de récidive.",
        "<strong>Pourquoi chaque patiente est différente ?</strong> Le traitement dépend du stade et du « profil » de "
        "la tumeur, connu grâce à la biopsie.",
        "<strong>Est-ce pris en charge ?</strong> Oui, en tant qu'affection de longue durée (ALD) : AMO, CNSS, CNOPS "
        "et mutuelles couvrent une grande partie des soins.",
        "<strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (biopsie, IRM) à Casablanca.",
    ],
    comprendre=(
        "<p>L'endomètre est la muqueuse qui tapisse l'intérieur de l'utérus. Le cancer de l'endomètre (aussi appelé "
        "cancer du corps de l'utérus) touche surtout les femmes après la ménopause. C'est le cancer gynécologique le "
        "plus fréquent dans de nombreux pays.</p>"
        "<h3>Le signe qui doit alerter</h3>"
        "<p>Tout <strong>saignement après la ménopause</strong> doit faire consulter. Avant la ménopause, des règles "
        "très abondantes ou des saignements entre les règles doivent aussi être signalés. Ces signes ont souvent une "
        "cause bénigne, mais ils permettent de découvrir ce cancer tôt.</p>"
        "<h3>Le profil de la tumeur</h3>"
        "<p>Depuis quelques années, l'analyse de la biopsie permet de classer les cancers de l'endomètre en plusieurs "
        "groupes. Certains ont un très bon pronostic et peuvent être traités de façon plus légère ; d'autres demandent "
        "un traitement plus complet. Votre médecin vous explique ce que signifie le profil de votre tumeur.</p>"
    ),
    examens=[
        ["Échographie par voie vaginale", "Mesurer l'épaisseur de l'endomètre"],
        ["Biopsie de l'endomètre", "Confirmer le cancer et connaître son type et son profil"],
        ["IRM du bassin", "Voir jusqu'où la tumeur s'étend dans l'utérus et vers les ganglions"],
        ["Scanner", "Vérifier l'absence d'atteinte ailleurs dans le corps"],
    ],
    traitements=(
        "<h3>La chirurgie, première étape</h3>"
        "<p>Elle retire l'utérus et les ovaires, le plus souvent par cœlioscopie (petites incisions), avec un "
        "prélèvement des ganglions les plus proches. L'hospitalisation est courte. L'analyse de ce qui a été retiré "
        "permet de décider si un traitement complémentaire est utile.</p>"
        "<h3>Les traitements complémentaires, selon le risque</h3>"
        "<ul>"
        "<li><strong>Aucun</strong> pour les formes débutantes à faible risque : une simple surveillance suffit.</li>"
        "<li><strong>Une <a href=\"curietherapie-casablanca\">curiethérapie</a> vaginale</strong> : quelques séances "
        "courtes, sans hospitalisation, pour réduire le risque de récidive au fond du vagin.</li>"
        "<li><strong>Une <a href=\"radiotherapie-externe-casablanca\">radiothérapie externe</a> du bassin</strong>, sur "
        "quelques semaines, si les ganglions sont touchés ou si le risque est plus élevé.</li>"
        "<li><strong>Une <a href=\"chimiotherapie-casablanca\">chimiothérapie</a></strong> pour certaines formes plus "
        "agressives ou plus étendues.</li>"
        "</ul>"
        "<h3>Quand le cancer s'est étendu</h3>"
        "<p>L'objectif est de contrôler la maladie le plus longtemps possible. Selon le profil de la tumeur, le "
        "traitement associe chimiothérapie, <a href=\"immunotherapie-casablanca\">immunothérapie</a> ou "
        "<a href=\"hormonotherapie-casablanca\">hormonothérapie</a>. La radiothérapie peut soulager un symptôme.</p>"
    ),
    quotidien=[
        ("La curiethérapie vaginale est-elle douloureuse ?",
         "La mise en place de l'applicateur peut être un peu inconfortable, mais les séances sont courtes et se font "
         "sans hospitalisation."),
        ("Vais-je perdre mes cheveux ?",
         "Non avec la chirurgie, la curiethérapie ou la radiothérapie. Seule la chimiothérapie, quand elle est "
         "nécessaire, peut faire tomber les cheveux, de façon temporaire."),
        ("Ma vie intime sera-t-elle changée ?",
         "La radiothérapie peut rendre le vagin plus sec et moins souple. Des soins locaux et des exercices simples "
         "aident à préserver une vie intime de qualité. N'hésitez pas à en parler."),
        ("Pourrai-je continuer à travailler ?",
         "Souvent oui après la convalescence de la chirurgie. La curiethérapie se fait sans hospitalisation ; une "
         "radiothérapie ou une chimiothérapie demandent d'adapter votre rythme quelques semaines ou quelques mois."),
    ],
    faq=[
        ("Quels sont les premiers signes du cancer de l'endomètre ?",
         "Le plus fréquent est un saignement après la ménopause. Avant la ménopause, des règles très abondantes ou des "
         "saignements entre les règles doivent faire consulter."),
        ("Comment confirme-t-on le diagnostic ?",
         "Par une échographie par voie vaginale, puis une biopsie de l'endomètre, souvent réalisée en consultation."),
        ("La chirurgie suffit-elle toujours ?",
         "Pour les formes débutantes à faible risque, oui. Dans les autres cas, une curiethérapie vaginale, une "
         "radiothérapie du bassin ou une chimiothérapie peuvent être ajoutées."),
        ("Combien de temps dure le traitement ?",
         "La chirurgie demande une hospitalisation courte. La curiethérapie se fait en quelques séances sans "
         "hospitalisation. Une radiothérapie du bassin dure quelques semaines, une chimiothérapie quelques mois."),
        ("Que veut dire le « profil moléculaire » de la tumeur ?",
         "C'est une analyse de la biopsie qui classe la tumeur dans un groupe. Ce groupe aide à savoir si un traitement "
         "complémentaire est utile ou non, et lequel."),
        FAQ_ALD(NOM),
    ],
    coordination="votre gynécologue, votre chirurgien et les autres médecins qui vous suivent",
    description="Cancer de l'endomètre à Casablanca : signes d'alerte, examens, chirurgie, curiethérapie et autres "
                "traitements. Prise en charge AMO, CNSS, CNOPS.",
)
