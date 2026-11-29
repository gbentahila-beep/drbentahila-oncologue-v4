# Modèle C — article.
H1_ANCIEN = "<h1 class=pg-h1>Effets secondaires de la radiothérapie : ce qu'il faut savoir au Maroc"
H1_NOUVEAU = "<h1 class=pg-h1>Effets secondaires de la radiothérapie : à quoi s'attendre et comment les soulager"

CONTENT = {
    "fichier": "effets-secondaires-radiotherapie-casablanca.html",
    "fin": r"<div class=pnrow>",
    "titre_page": "Effets secondaires de la radiothérapie : fatigue, peau, zone traitée | Dr Rita Bentahila",
    "remplacements": [(H1_ANCIEN, H1_NOUVEAU)],
    "headline": "Effets secondaires de la radiothérapie : à quoi s'attendre et comment les soulager",
    "fil": "Effets secondaires de la radiothérapie",
    "sommaire": [],
    "reponse": (
        "<p style=\"margin:0;\"><strong>Les effets secondaires de la radiothérapie concernent surtout la zone "
        "traitée.</strong> Les plus fréquents sont la fatigue et une rougeur de la peau. Ils apparaissent "
        "progressivement après quelques séances, sont le plus souvent modérés et disparaissent dans les semaines qui "
        "suivent la fin du traitement. Les séances elles-mêmes sont indolores.</p>"
    ),
    "sections": [
        {
            "id": "frequents",
            "titre": "Les deux effets les plus fréquents",
            "blocs": [
                ("html",
                 "<ul>"
                 "<li><strong>La fatigue</strong> s'installe progressivement, est plus marquée en fin de traitement et "
                 "dure encore quelques semaines après.</li>"
                 "<li><strong>La rougeur de la peau</strong> sur la zone traitée ressemble à un coup de soleil : peau "
                 "sensible, sèche, qui peut peler. Elle se soigne bien avec les crèmes prescrites.</li>"
                 "</ul>"
                 "<p>Ces effets n'apparaissent pas dès la première séance. Leur intensité dépend de la zone, de la dose et "
                 "de l'association éventuelle avec une chimiothérapie.</p>"),
            ],
        },
        {
            "id": "zones",
            "titre": "Les effets selon la zone traitée",
            "blocs": [
                ("table", (["Zone traitée", "Effets possibles pendant le traitement"], [
                    ["<a href=\"cancer-sein-casablanca\">Sein</a>", "Rougeur de la peau, sein sensible ou un peu gonflé"],
                    ["<a href=\"cancers-orl-casablanca\">Tête et cou</a>", "Aphtes et douleurs de la bouche, bouche "
                     "sèche, goût modifié, difficulté à avaler"],
                    ["Thorax (poumon, œsophage)", "Gêne pour avaler, toux sèche"],
                    ["Ventre et bassin (prostate, utérus, rectum, vessie)", "Envies fréquentes d'uriner, brûlures, "
                     "diarrhée, irritation du rectum"],
                    ["Cerveau", "Fatigue, chute des cheveux sur la zone traitée, maux de tête"],
                ])),
                ("html",
                 "<p>Avec la <a href=\"radiotherapie-stereotaxique-sbrt-casablanca\">radiothérapie stéréotaxique</a> ou "
                 "la <a href=\"curietherapie-casablanca\">curiethérapie</a>, très précises, les effets sont souvent "
                 "limités. La radiothérapie ne fait pas tomber les cheveux, sauf si la tête est traitée.</p>"),
            ],
        },
        {
            "id": "tardifs",
            "titre": "Les effets à long terme",
            "blocs": [
                ("html",
                 "<p>Ils sont devenus rares grâce aux techniques actuelles, qui protègent mieux les organes voisins. "
                 "Selon la zone, il peut s'agir d'une peau plus ferme ou plus foncée, d'une bouche sèche, de troubles "
                 "urinaires ou digestifs, ou d'une sécheresse vaginale. Des soins simples et un suivi régulier permettent "
                 "de les prévenir et de les traiter. Ces risques vous sont expliqués avant de commencer.</p>"),
            ],
        },
        {
            "id": "conseils",
            "titre": "Comment soulager les effets",
            "blocs": [
                ("acc", [
                    {"q": "Prendre soin de sa peau",
                     "a": "Toilette à l'eau tiède avec un savon doux, séchage en tamponnant sans frotter, crème prescrite "
                          "appliquée après la séance. Évitez parfum, déodorant et alcool sur la zone, portez des "
                          "vêtements amples en coton et protégez la zone du soleil pendant et après le traitement."},
                    {"q": "Lutter contre la fatigue",
                     "a": "Une activité physique douce chaque jour (la marche par exemple), un sommeil régulier, de "
                          "courtes siestes et une alimentation suffisante. Voir "
                          "<a href=\"fatigue-radiotherapie-conseils-casablanca\">nos conseils contre la fatigue</a>."},
                    {"q": "Bien manger et boire",
                     "a": "Les conseils dépendent de la zone traitée : alimentation molle pour la gorge, moins de "
                          "fibres en cas de diarrhée, bonne hydratation pour la vessie. Voir "
                          "<a href=\"radiotherapie-alimentation-casablanca\">l'alimentation pendant la "
                          "radiothérapie</a>."},
                    {"q": "Signaler les effets",
                     "a": "Une consultation régulière pendant le traitement permet d'adapter les soins. N'attendez pas : "
                          "signalez une douleur, une plaie de la peau, une fièvre ou une difficulté à manger."},
                ]),
            ],
        },
        {
            "id": "prise-en-charge",
            "titre": "Le rôle du Dr Bentahila",
            "blocs": [
                ("medecin",
                 "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle vous "
                 "explique avant le début les effets possibles selon votre zone de traitement, vous voit régulièrement "
                 "pendant la radiothérapie pour adapter les soins, puis assure le suivi après le traitement.</p>"
                 "<p>Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa (Casablanca) et à "
                 "l'Hôpital Général de Casablanca (Sidi Bernoussi). Prise en charge par l'AMO, la CNSS, la CNOPS et "
                 "la plupart des mutuelles.</p>"),
                ("cta", {"titre": "Vous allez commencer une radiothérapie ?",
                         "texte": "Le Dr Rita Bentahila vous explique en consultation à quoi vous attendre et comment "
                                  "vous préparer."}),
            ],
        },
    ],
    "description": "Effets secondaires de la radiothérapie : fatigue, peau, effets selon la zone traitée, conseils pour "
                   "les soulager. Dr Rita Bentahila, Casablanca.",
    "faq_titre": "Questions fréquentes sur les effets secondaires de la radiothérapie",
    "faq": [
        ("Quels sont les effets secondaires les plus fréquents ?",
         "La fatigue et une rougeur de la peau sur la zone traitée. Les autres effets dépendent de la zone : bouche, "
         "vessie, intestin…"),
        ("La radiothérapie fait-elle mal ?",
         "Non, les séances sont indolores. Les effets, comme la rougeur de la peau, apparaissent progressivement et se "
         "soignent."),
        ("Quand les effets apparaissent-ils ?",
         "En général après une à deux semaines de traitement. Ils sont plus marqués en fin de traitement puis "
         "s'atténuent dans les semaines qui suivent."),
        ("Est-ce que je deviens radioactif ?",
         "Non. Avec la radiothérapie externe, vous n'êtes pas radioactif : vous pouvez être en contact avec vos proches, "
         "y compris les enfants."),
        ("La radiothérapie fait-elle tomber les cheveux ?",
         "Seulement si la tête est traitée, et uniquement sur la zone irradiée."),
        ("Y a-t-il des effets à long terme ?",
         "Ils sont rares avec les techniques actuelles. Selon la zone, ils sont surveillés et traités lors du suivi."),
    ],
    "sources": [
        "<strong>Institut National du Cancer (INCa)</strong> — Comprendre la radiothérapie.",
        "<strong>SFRO</strong> — Société Française de Radiothérapie Oncologique, informations pour les patients.",
        "<strong>ESTRO</strong> — European Society for Radiotherapy and Oncology.",
    ],
}
