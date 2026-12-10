# Modèle D — pages carrefour des traitements (3 pages dans ce fichier : voir CONTENTS).
from _modele_d import page_d

TRAITEMENTS = page_d(
    fichier="traitements-cancer-casablanca.html",
    titre_grille="Choisissez une famille de traitement",
    retirer_grille_haut=True,
    titre_page="Traitements du cancer à Casablanca | Dr Rita Bentahila",
    intro="Le traitement d'un cancer repose sur trois grandes familles : <strong>la chirurgie</strong>, <strong>la "
          "radiothérapie</strong>, qui agissent sur une zone précise, et <strong>les traitements médicaux</strong>, "
          "qui agissent dans tout le corps. Ils sont souvent associés. Choisissez ci-dessous la famille qui vous "
          "intéresse.",
    cartes=[
        ("radiotherapie-cancer-casablanca", "Radiothérapie",
         "Des rayons dirigés sur la tumeur, en séances courtes et indolores."),
        ("traitements-medicaux-cancer-casablanca", "Traitements médicaux",
         "Chimiothérapie, immunothérapie, thérapies ciblées, hormonothérapie : ils agissent dans tout le corps."),
        ("radiotherapie-vs-chimiotherapie-casablanca", "Radiothérapie ou chimiothérapie ?",
         "Comprendre la différence entre les deux et pourquoi on les associe."),
        ("second-avis-cancer-maroc", "Deuxième avis",
         "Faire relire son dossier avant de commencer un traitement."),
    ],
    avant=[{"id": "decision", "titre": "Comment le traitement est-il choisi ?", "blocs": [("html",
        "<p>Le traitement est adapté à chaque patient. Il dépend :</p>"
        "<ul>"
        "<li>du type de cancer, précisé par la biopsie ;</li>"
        "<li>de son étendue (le stade) ;</li>"
        "<li>parfois des analyses de la tumeur ;</li>"
        "<li>de votre état de santé et de vos souhaits.</li>"
        "</ul>"
        "<p>Il suit les recommandations internationales et vous est expliqué en consultation, avec le temps de poser "
        "vos questions.</p>")]}],
    apres=[{"id": "cout", "titre": "La prise en charge", "blocs": [("html",
        "<p>Pour comprendre la prise en charge par l'AMO, la CNSS, la CNOPS et les mutuelles : "
        "<a href=\"radiotherapie-prix-maroc-casablanca\">coût de la radiothérapie</a> et "
        "<a href=\"prix-chimiotherapie-casablanca-maroc\">coût de la chimiothérapie</a>.</p>")]}],
    role="Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle prescrit à la fois la "
         "radiothérapie et les traitements médicaux, ce qui permet un parcours cohérent avec un même médecin, en lien "
         "avec votre chirurgien.",
    faq=[
        ("Quels sont les principaux traitements du cancer ?",
         "La chirurgie, la radiothérapie et les traitements médicaux (chimiothérapie, immunothérapie, thérapies "
         "ciblées, hormonothérapie). Ils sont souvent associés."),
        ("Comment le traitement est-il choisi ?",
         "Selon le type de cancer, son stade, parfois les analyses de la tumeur, votre état de santé et vos souhaits, "
         "en suivant les recommandations internationales."),
        ("Peut-on faire plusieurs traitements en même temps ?",
         "Oui. Par exemple, une chimiothérapie est souvent donnée pendant la radiothérapie dans certains cancers."),
        ("Les traitements sont-ils pris en charge ?",
         "Oui, le cancer est reconnu comme affection de longue durée (ALD) : l'essentiel des soins est couvert après "
         "accord préalable."),
    ],
    description="Traitements du cancer à Casablanca : chirurgie, radiothérapie, chimiothérapie, immunothérapie, "
                "thérapies ciblées. Comment ils sont choisis. Dr Rita Bentahila.",
)

MEDICAUX = page_d(
    fichier="traitements-medicaux-cancer-casablanca.html",
    titre_grille="Choisissez un traitement",
    retirer_grille_haut=True,
    titre_page="Chimiothérapie, immunothérapie : traitements médicaux du cancer",
    intro="Les <strong>traitements médicaux du cancer</strong> se donnent en perfusion, en comprimés ou en injection. "
          "Contrairement à la chirurgie et à la radiothérapie, ils agissent <strong>dans tout le corps</strong>. Ils "
          "sont souvent associés aux autres traitements. Choisissez ci-dessous celui qui vous concerne.",
    cartes=[
        ("chimiotherapie-casablanca", "Chimiothérapie",
         "Des médicaments qui détruisent les cellules qui se multiplient vite."),
        ("immunotherapie-casablanca", "Immunothérapie",
         "Elle aide votre système immunitaire à reconnaître et attaquer le cancer."),
        ("therapies-ciblees-casablanca", "Thérapies ciblées",
         "Elles bloquent une anomalie précise de la tumeur, identifiée par ses analyses."),
        ("hormonotherapie-casablanca", "Hormonothérapie",
         "Elle empêche les hormones de stimuler certains cancers, comme ceux du sein ou de la prostate."),
    ],
    avant=[{"id": "deroulement", "titre": "Comment se passent-ils ?", "blocs": [("html",
        "<ul>"
        "<li><strong>En perfusion</strong>, en hôpital de jour, sans dormir à l'hôpital. Un petit boîtier sous la peau "
        "(chambre implantable) est parfois posé pour faciliter les perfusions.</li>"
        "<li><strong>En comprimés</strong>, à la maison, avec un suivi régulier.</li>"
        "<li><strong>Le suivi</strong> comprend des consultations, des prises de sang et des imageries de "
        "contrôle.</li>"
        "</ul>"
        "<p>Voir aussi <a href=\"effets-secondaires-chimiotherapie-casablanca\">les effets secondaires de la "
        "chimiothérapie</a> et <a href=\"travailler-pendant-chimiotherapie-casablanca\">travailler pendant le "
        "traitement</a>.</p>")]}],
    apres=[{"id": "cout", "titre": "La prise en charge", "blocs": [("html",
        "<p>La chimiothérapie et l'hormonothérapie sont prises en charge dans le cadre de l'ALD. Certains traitements "
        "récents (immunothérapie, certaines thérapies ciblées) demandent une démarche auprès de l'ANAM. Voir "
        "<a href=\"prix-chimiotherapie-casablanca-maroc\">le coût et la prise en charge des traitements</a>.</p>")]}],
    role="Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle prescrit et suit "
         "chimiothérapie, immunothérapie, thérapies ciblées et hormonothérapie, et les associe si besoin à la "
         "radiothérapie. Son secrétariat prépare les dossiers de prise en charge.",
    faq=[
        ("Quelle différence entre chimiothérapie et immunothérapie ?",
         "La chimiothérapie détruit directement les cellules qui se multiplient vite. L'immunothérapie aide le système "
         "immunitaire à attaquer le cancer. Leurs effets secondaires sont différents."),
        ("Faut-il être hospitalisé ?",
         "Rarement. Les perfusions se font en hôpital de jour, et certains traitements se prennent en comprimés à la "
         "maison."),
        ("Combien de temps dure un traitement médical ?",
         "De quelques mois pour une chimiothérapie à plusieurs années pour une hormonothérapie, selon le cancer."),
        ("Ces traitements sont-ils remboursés ?",
         "Oui, dans le cadre de l'ALD. Les traitements les plus récents demandent souvent une démarche auprès de "
         "l'ANAM."),
    ],
    description="Traitements médicaux du cancer à Casablanca : chimiothérapie, immunothérapie, thérapies ciblées, "
                "hormonothérapie. Déroulement et prise en charge.",
)

RADIOTHERAPIE = page_d(
    fichier="radiotherapie-cancer-casablanca.html",
    titre_grille="Choisissez une technique",
    retirer_grille_haut=True,
    titre_page="Radiothérapie du cancer à Casablanca | Dr Rita Bentahila",
    intro="La <strong>radiothérapie</strong> utilise des rayons dirigés avec précision sur la tumeur pour détruire les "
          "cellules cancéreuses, en protégeant au mieux les organes voisins. Elle est utilisée dans plus de la moitié "
          "des cancers, seule ou avec d'autres traitements. Les séances sont courtes et indolores.",
    cartes=[
        ("radiotherapie-externe-casablanca", "Radiothérapie externe",
         "La technique la plus courante : un appareil envoie les rayons depuis l'extérieur du corps."),
        ("radiotherapie-stereotaxique-sbrt-casablanca", "Radiothérapie stéréotaxique",
         "Une dose très précise sur une petite tumeur ou une métastase, en quelques séances."),
        ("radiotherapie-igrt-casablanca", "Radiothérapie guidée par l'image",
         "Une image de contrôle avant chaque séance pour une précision au millimètre."),
        ("curietherapie-casablanca", "Curiethérapie",
         "La source de rayons est placée au contact de la tumeur, notamment pour l'utérus et la prostate."),
    ],
    avant=[{"id": "pratique", "titre": "En pratique", "blocs": [("html",
        "<ul>"
        "<li><a href=\"radiotherapie-deroulement-seance-casablanca\">Le déroulement d'une séance</a>, de la "
        "consultation au suivi ;</li>"
        "<li><a href=\"effets-secondaires-radiotherapie-casablanca\">Les effets secondaires</a> et comment les "
        "soulager ;</li>"
        "<li><a href=\"radiotherapie-apres-chirurgie-casablanca\">La radiothérapie après une opération</a> ;</li>"
        "<li><a href=\"radiotherapie-alimentation-casablanca\">L'alimentation</a> et "
        "<a href=\"fatigue-radiotherapie-conseils-casablanca\">la fatigue</a> pendant le traitement ;</li>"
        "<li><a href=\"radiotherapie-ou-se-faire-traiter-casablanca\">Où se faire traiter à Casablanca</a> et "
        "<a href=\"radiotherapie-prix-maroc-casablanca\">la prise en charge</a>.</li>"
        "</ul>")]}],
    role="Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle pose l'indication de "
         "la radiothérapie, définit avec le physicien la zone à traiter et les organes à protéger, et vous suit "
         "pendant et après le traitement.",
    faq=[
        ("La radiothérapie fait-elle mal ?",
         "Non. Les séances sont indolores et durent en général 15 à 30 minutes."),
        ("Combien de séances faut-il ?",
         "De quelques séances à plusieurs semaines, selon le cancer et la technique."),
        ("Suis-je radioactif après une séance ?",
         "Non, avec la radiothérapie externe. Vous pouvez être en contact avec vos proches."),
        ("Quelle différence entre radiothérapie externe et curiethérapie ?",
         "En radiothérapie externe, les rayons viennent d'un appareil à distance. En curiethérapie, la source est "
         "placée au contact de la tumeur."),
        ("Est-elle prise en charge ?",
         "Oui, dans le cadre de l'ALD, après accord préalable."),
    ],
    description="Radiothérapie du cancer à Casablanca : radiothérapie externe, stéréotaxique, guidée par l'image, "
                "curiethérapie. Déroulement et prise en charge.",
)

CONTENTS = [TRAITEMENTS, MEDICAUX, RADIOTHERAPIE]
CONTENT = TRAITEMENTS


# Sections ajoutées avant « Le rôle du Dr Bentahila » (audit SEO technique, décembre 2026)
from _enrichissement_hubs import sections_fr  # noqa: E402

_i = next(i for i, s in enumerate(TRAITEMENTS["sections"]) if s["id"] == "role")
TRAITEMENTS["sections"][_i:_i] = sections_fr(TRAITEMENTS["fichier"])

_i = next(i for i, s in enumerate(MEDICAUX["sections"]) if s["id"] == "role")
MEDICAUX["sections"][_i:_i] = sections_fr(MEDICAUX["fichier"])
