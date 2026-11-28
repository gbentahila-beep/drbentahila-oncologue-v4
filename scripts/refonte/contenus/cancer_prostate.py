from _modele_a import page_a, FAQ_ALD

NOM = "le cancer de la prostate"
CONTENT = page_a(
    fichier="cancer-prostate-casablanca.html",
    nom=NOM,
    essentiel=[
        "<strong>Est-ce grave ?</strong> Le plus souvent, non : la plupart des cancers de la prostate évoluent "
        "lentement et se guérissent très bien quand ils sont localisés.",
        "<strong>Quels traitements ?</strong> Selon votre situation : simple surveillance, chirurgie, radiothérapie "
        "ou curiethérapie, parfois associées à une hormonothérapie.",
        "<strong>Faut-il toujours traiter ?</strong> Non. Les formes peu agressives peuvent être simplement "
        "surveillées, pour éviter les effets secondaires d'un traitement inutile.",
        "<strong>Est-ce pris en charge ?</strong> Oui, en tant qu'affection de longue durée (ALD) : AMO, CNSS, CNOPS "
        "et mutuelles couvrent une grande partie des soins.",
        "<strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (PSA, IRM, biopsies) à "
        "Casablanca.",
    ],
    comprendre=(
        "<p>La prostate est une glande de l'homme, située sous la vessie. Le cancer de la prostate est le plus "
        "fréquent chez l'homme après 50 ans.</p>"
        "<h3>Le PSA</h3>"
        "<p>Le PSA est une protéine mesurée dans le sang. Un PSA élevé peut faire suspecter un cancer, mais il peut "
        "aussi être dû à une augmentation bénigne du volume de la prostate ou à une infection. Seule la biopsie "
        "confirme le diagnostic.</p>"
        "<h3>L'agressivité du cancer</h3>"
        "<p>L'analyse des biopsies donne un <strong>score</strong> (Gleason ou ISUP) qui mesure l'agressivité du "
        "cancer. Avec le PSA et l'IRM, il permet de classer le cancer en risque <strong>faible</strong>, "
        "<strong>intermédiaire</strong> ou <strong>élevé</strong>. C'est ce classement qui guide le choix du "
        "traitement.</p>"
    ),
    examens=[
        ["Dosage du PSA", "Faire suspecter un cancer, puis suivre l'efficacité du traitement"],
        ["IRM de la prostate", "Repérer les zones suspectes et guider les biopsies"],
        ["Biopsies de la prostate", "Confirmer le cancer et mesurer son agressivité"],
        ["Scintigraphie osseuse ou TEP-scanner", "Vérifier l'absence d'atteinte ailleurs, pour les risques intermédiaire et élevé"],
    ],
    traitements=(
        "<h3>Quand le cancer est peu agressif (risque faible)</h3>"
        "<p>La <strong>surveillance active</strong> est souvent proposée : PSA, IRM et biopsies de contrôle "
        "réguliers, sans traitement immédiat. Un traitement est commencé seulement si le cancer évolue.</p>"
        "<h3>Quand un traitement est nécessaire</h3>"
        "<p>Plusieurs options ont une efficacité comparable. Le choix tient compte de votre âge, de votre état de "
        "santé, des effets secondaires possibles et de vos préférences :</p>"
        "<ul>"
        "<li><strong>la chirurgie</strong>, qui retire la prostate ;</li>"
        "<li><strong>la <a href=\"radiotherapie-externe-casablanca\">radiothérapie externe</a></strong>, en séances "
        "quotidiennes, ou en quelques séances seulement avec la <a href=\"radiotherapie-stereotaxique-sbrt-casablanca\">"
        "radiothérapie stéréotaxique</a> pour certains profils ;</li>"
        "<li><strong>la <a href=\"curietherapie-casablanca\">curiethérapie</a></strong>, qui place la source de rayons "
        "dans la prostate, pour des profils sélectionnés.</li>"
        "</ul>"
        "<p>Pour les risques intermédiaire et élevé, une <a href=\"hormonotherapie-casablanca\">hormonothérapie</a> de "
        "quelques mois à quelques années est souvent associée à la radiothérapie.</p>"
        "<h3>Quand le cancer s'est étendu</h3>"
        "<p>L'hormonothérapie est le traitement de base, souvent renforcée par d'autres traitements médicaux. "
        "L'objectif est de contrôler la maladie pendant de longues années. La radiothérapie peut traiter un petit "
        "nombre de <a href=\"metastases-osseuses-casablanca\">métastases</a> ou soulager une douleur osseuse.</p>"
    ),
    quotidien=[
        ("Ma vie sexuelle sera-t-elle touchée ?",
         "C'est possible, selon le traitement : la chirurgie et la radiothérapie peuvent diminuer les érections, et "
         "l'hormonothérapie diminue le désir (de façon généralement réversible à l'arrêt). Des solutions efficaces "
         "existent : n'hésitez pas à en parler."),
        ("Aurai-je des fuites urinaires ?",
         "Après la chirurgie, des fuites sont fréquentes au début et s'améliorent le plus souvent en quelques mois, "
         "avec une rééducation. Après la radiothérapie, des envies plus fréquentes d'uriner sont possibles, en général "
         "passagères."),
        ("La radiothérapie est-elle douloureuse ?",
         "Non. Les séances sont indolores. Une fatigue modérée et des troubles urinaires passagers peuvent apparaître."),
        ("Pourrai-je continuer à travailler ?",
         "Le plus souvent oui, notamment pendant la radiothérapie, dont les séances sont courtes."),
    ],
    faq=[
        ("Le cancer de la prostate est-il toujours grave ?",
         "Non. La plupart évoluent lentement et se guérissent très bien quand ils sont localisés. Certaines formes "
         "peu agressives sont simplement surveillées."),
        ("Qu'est-ce que la surveillance active ?",
         "Un suivi régulier par PSA, IRM et biopsies, sans traitement immédiat, pour les cancers peu agressifs. Un "
         "traitement est commencé seulement si le cancer évolue."),
        ("Chirurgie ou radiothérapie : que choisir ?",
         "Pour les cancers localisés, les deux ont des résultats comparables. Le choix dépend de votre âge, de votre "
         "santé, des effets secondaires possibles et de vos préférences, après une information complète."),
        ("Pourquoi une hormonothérapie avec la radiothérapie ?",
         "Pour les cancers de risque intermédiaire ou élevé, elle renforce l'efficacité de la radiothérapie. Sa durée "
         "va de quelques mois à quelques années."),
        ("Un PSA élevé veut-il dire que j'ai un cancer ?",
         "Non. Le PSA peut augmenter pour d'autres raisons (prostate plus volumineuse, infection). Une IRM et, si besoin, "
         "des biopsies permettent de conclure."),
        FAQ_ALD(NOM),
    ],
    coordination="votre urologue et les autres médecins qui vous suivent",
    apporter="résultats de PSA (récents et anciens), compte-rendu d'IRM et de biopsies, imageries sur CD ou clé USB",
    description="Cancer de la prostate à Casablanca : PSA, IRM, surveillance active, chirurgie, radiothérapie, "
                "curiethérapie. Prise en charge AMO, CNSS, CNOPS.",
)
