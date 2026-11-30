from _modele_a import page_b

CONTENT = page_b(
    fichier="therapies-ciblees-casablanca.html",
    sommaire=[("comment", "Comment ça marche"), ("pourquoi", "Pour quels cancers"), ("deroulement", "Déroulement"),
              ("effets", "Effets secondaires"), ("prise-en-charge", "Prise en charge"), ("faq", "FAQ")],
    essentiel=[
        "<strong>Qu'est-ce que c'est ?</strong> Des médicaments qui visent une anomalie précise des cellules "
        "cancéreuses, identifiée par l'analyse de la tumeur.",
        "<strong>Pour qui ?</strong> Seulement les patients dont la tumeur présente cette anomalie : c'est un "
        "traitement « sur mesure ».",
        "<strong>Comment ça se passe ?</strong> Souvent des comprimés à la maison, parfois des perfusions en hôpital de "
        "jour.",
        "<strong>Les effets secondaires ?</strong> Différents de ceux de la chimiothérapie : peau, digestion, tension… "
        "Ils se gèrent avec un suivi régulier.",
        "<strong>Est-ce pris en charge ?</strong> Selon le traitement : avec accord préalable, ou après une démarche "
        "auprès de l'ANAM.",
    ],
    sections=[
        {"id": "comment", "titre": "Comment fonctionnent les thérapies ciblées", "blocs": [("html",
            "<p>Certaines tumeurs portent une anomalie particulière (une mutation, une protéine en excès) qui les fait "
            "grossir. Les thérapies ciblées bloquent spécifiquement cette anomalie. Elles épargnent davantage les "
            "cellules saines qu'une chimiothérapie classique.</p>"
            "<p>Pour savoir si une thérapie ciblée est possible, des <strong>analyses de la tumeur</strong> sont "
            "réalisées sur la biopsie ou la pièce opérée. Elles prennent quelques jours à quelques semaines : ce délai "
            "permet de choisir le bon traitement.</p>")]},
        {"id": "pourquoi", "titre": "Pour quels cancers ?", "blocs": [
            ("table", (["Cancer", "Exemples de situations"], [
                ["<a href=\"cancer-sein-casablanca\">Sein</a>",
                 "Tumeurs HER2 positives ; association à l'hormonothérapie au stade avancé"],
                ["<a href=\"cancer-poumon-nsclc-casablanca\">Poumon</a>",
                 "Tumeurs porteuses d'une anomalie particulière : souvent des comprimés très efficaces"],
                ["<a href=\"cancer-colon-casablanca\">Côlon</a>, <a href=\"cancer-rectum-casablanca\">rectum</a>",
                 "Au stade avancé, selon le profil de la tumeur"],
                ["<a href=\"cancer-rein-casablanca\">Rein</a>, <a href=\"cancer-foie-casablanca\">foie</a>",
                 "Souvent associées à l'immunothérapie"],
                ["<a href=\"cancer-ovaire-casablanca\">Ovaire</a>", "Traitement d'entretien selon le test génétique"],
            ])),
        ]},
        {"id": "deroulement", "titre": "Le déroulement", "blocs": [("html",
            "<ul>"
            "<li><strong>Les comprimés</strong> se prennent à la maison, à heure fixe. Il est important de respecter la "
            "dose et de signaler tout autre médicament ou plante, car des interactions sont possibles.</li>"
            "<li><strong>Les perfusions</strong> se font en hôpital de jour, parfois avec une chimiothérapie.</li>"
            "<li><strong>Le suivi</strong> comprend des consultations, des prises de sang et des imageries régulières. "
            "Le traitement est poursuivi tant qu'il est efficace et bien toléré.</li>"
            "</ul>")]},
        {"id": "effets", "titre": "Les effets secondaires et comment les gérer", "blocs": [
            ("table", (["Effet possible", "Ce qui aide"], [
                ["Éruption de la peau, peau sèche", "Crème hydratante, protection solaire, traitement adapté"],
                ["Diarrhée", "Alimentation adaptée, médicament, hydratation"],
                ["Fatigue", "Activité physique douce, repos"],
                ["Hypertension", "Mesure régulière de la tension, traitement si besoin"],
                ["Plaies autour des ongles, mains et pieds sensibles", "Soins locaux, chaussures confortables"],
            ])),
            ("html", "<p>Les effets dépendent du médicament. La dose peut être ajustée pour améliorer la tolérance, sans "
                     "perdre l'efficacité. Signalez rapidement tout effet gênant.</p>"),
        ]},
    ],
    cta={"titre": "Une thérapie ciblée vous a été proposée ?",
         "texte": "Le Dr Rita Bentahila vous explique le traitement et organise son suivi."},
    texte_medecin="Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle demande les "
                  "analyses de la tumeur, prescrit et suit les thérapies ciblées, et son secrétariat prépare les dossiers "
                  "de prise en charge.",
    faq=[
        ("Qu'est-ce qu'une thérapie ciblée ?",
         "Un médicament qui bloque une anomalie précise des cellules cancéreuses, identifiée par l'analyse de la tumeur."),
        ("Est-ce une chimiothérapie ?",
         "Non. Elle agit de façon plus ciblée et ses effets secondaires sont différents. Elle peut être associée à une "
         "chimiothérapie."),
        ("Pourquoi attendre les analyses de la tumeur ?",
         "Parce qu'une thérapie ciblée n'est efficace que si la tumeur présente l'anomalie visée. Ces analyses "
         "permettent de choisir le bon traitement."),
        ("Les thérapies ciblées font-elles tomber les cheveux ?",
         "Rarement. Certaines peuvent modifier les cheveux ou la peau."),
        ("Combien de temps dure le traitement ?",
         "Tant qu'il est efficace et bien toléré : souvent plusieurs mois, parfois plusieurs années."),
        ("Sont-elles prises en charge ?",
         "Certaines avec accord préalable dans le cadre de l'ALD, d'autres après une démarche auprès de l'ANAM. Le "
         "secrétariat vous accompagne."),
    ],
    description="Thérapies ciblées à Casablanca : comment elles agissent, pour quels cancers, déroulement et effets "
                "secondaires. Dr Rita Bentahila.",
)
