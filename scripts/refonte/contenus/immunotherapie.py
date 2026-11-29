from _modele_a import page_b

CONTENT = page_b(
    fichier="immunotherapie-casablanca.html",
    sommaire=[("comment", "Comment ça marche"), ("pourquoi", "Pour quels cancers"), ("deroulement", "Déroulement"),
              ("effets", "Effets secondaires"), ("prise-en-charge", "Prise en charge"), ("faq", "FAQ")],
    essentiel=[
        "<strong>Qu'est-ce que c'est ?</strong> Un traitement qui aide votre propre système immunitaire à reconnaître et "
        "à attaquer les cellules cancéreuses.",
        "<strong>Pour quels cancers ?</strong> De plus en plus nombreux : poumon, rein, vessie, mélanome, ORL, "
        "certains cancers digestifs, du sein ou de l'utérus…",
        "<strong>Comment ça se passe ?</strong> Des perfusions en hôpital de jour, toutes les 3 à 6 semaines.",
        "<strong>Les effets secondaires ?</strong> Souvent bien tolérée, mais elle peut provoquer des inflammations de "
        "différents organes, à signaler rapidement.",
        "<strong>Est-ce pris en charge ?</strong> Oui, mais après une démarche spécifique auprès de l'ANAM.",
    ],
    sections=[
        {"id": "comment", "titre": "Comment fonctionne l'immunothérapie", "blocs": [("html",
            "<p>Les cellules cancéreuses savent souvent « se cacher » du système immunitaire, en activant des freins "
            "naturels de nos défenses. L'immunothérapie lève ces freins : les globules blancs peuvent alors reconnaître "
            "et attaquer la tumeur.</p>"
            "<p>Contrairement à la chimiothérapie, elle n'attaque pas directement les cellules cancéreuses. Son effet "
            "peut être plus lent à apparaître, mais aussi durable chez certains patients.</p>")]},
        {"id": "pourquoi", "titre": "Pour quels cancers ?", "blocs": [("html",
            "<p>L'immunothérapie est aujourd'hui utilisée dans de nombreux cancers, notamment le "
            "<a href=\"cancer-poumon-casablanca\">poumon</a>, le <a href=\"cancer-rein-casablanca\">rein</a>, la "
            "<a href=\"cancer-vessie-casablanca\">vessie</a>, les <a href=\"cancers-orl-casablanca\">cancers ORL</a>, "
            "certains cancers digestifs, du <a href=\"cancer-sein-casablanca\">sein</a> ou de l'utérus. Selon la "
            "situation, elle est donnée :</p>"
            "<ul>"
            "<li>seule ou associée à une <a href=\"chimiotherapie-casablanca\">chimiothérapie</a> ;</li>"
            "<li>après une radiothérapie associée à une chimiothérapie (par exemple dans le cancer du poumon) ;</li>"
            "<li>avant ou après une chirurgie, dans certains cancers.</li>"
            "</ul>"
            "<p>Des analyses de la tumeur aident à prévoir son efficacité. Elle n'est pas efficace pour tous les "
            "patients ni pour tous les cancers.</p>")]},
        {"id": "deroulement", "titre": "Le déroulement", "blocs": [("html",
            "<ol>"
            "<li><strong>Le bilan de départ</strong> : prise de sang (dont le fonctionnement de la thyroïde, du foie et "
            "des reins) et imagerie de référence.</li>"
            "<li><strong>Les perfusions</strong> : en hôpital de jour, d'une durée de 30 à 60 minutes, toutes les 3 à 6 "
            "semaines.</li>"
            "<li><strong>Le suivi</strong> : une prise de sang avant chaque perfusion et une imagerie tous les 2 à 3 "
            "mois.</li>"
            "</ol>"
            "<p>Le traitement est souvent poursuivi plusieurs mois, parfois jusqu'à deux ans, tant qu'il est efficace et "
            "bien toléré.</p>")]},
        {"id": "effets", "titre": "Les effets secondaires et comment les gérer", "blocs": [
            ("html", "<p>L'immunothérapie est souvent mieux tolérée qu'une chimiothérapie. Mais en stimulant le "
                     "système immunitaire, elle peut provoquer une inflammation de certains organes, parfois des mois "
                     "après le début du traitement :</p>"),
            ("table", (["Organe", "Signes à signaler"], [
                ["Peau", "Démangeaisons, éruption"],
                ["Intestin", "Diarrhée qui dure, sang dans les selles, douleurs du ventre"],
                ["Thyroïde", "Fatigue inhabituelle, palpitations, frilosité ou bouffées de chaleur"],
                ["Poumons", "Toux ou essoufflement nouveaux"],
                ["Foie", "Jaunisse, urines foncées"],
            ])),
            ("html", "<p>Ces effets se traitent bien s'ils sont pris en charge tôt. Signalez rapidement tout symptôme "
                     "nouveau, même des mois après le début du traitement, et dites à tout médecin consulté que vous "
                     "recevez une immunothérapie.</p>"),
        ]},
    ],
    cta={"titre": "Une immunothérapie vous a été proposée ?",
         "texte": "Le Dr Rita Bentahila vous explique le traitement et organise son suivi."},
    texte_medecin="Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle prescrit et "
                  "suit l'immunothérapie, l'associe si besoin à la radiothérapie, et son secrétariat prépare le dossier "
                  "de prise en charge auprès de l'ANAM.",
    faq=[
        ("Qu'est-ce que l'immunothérapie contre le cancer ?",
         "Un traitement qui aide le système immunitaire à reconnaître et à attaquer les cellules cancéreuses."),
        ("L'immunothérapie fait-elle tomber les cheveux ?",
         "Non, en général. Si elle est associée à une chimiothérapie, c'est cette dernière qui peut les faire tomber."),
        ("Est-elle efficace pour tous les cancers ?",
         "Non. Elle est efficace dans de nombreux cancers, mais pas chez tous les patients. Des analyses de la tumeur "
         "aident à prévoir son intérêt."),
        ("Quels effets doivent me faire consulter ?",
         "Une diarrhée qui dure, une toux ou un essoufflement nouveaux, une fatigue inhabituelle, une jaunisse ou une "
         "éruption étendue. Signalez-les rapidement."),
        ("Combien de temps dure le traitement ?",
         "Souvent plusieurs mois, parfois jusqu'à deux ans, tant qu'il est efficace et bien toléré."),
        ("L'immunothérapie est-elle remboursée au Maroc ?",
         "Elle nécessite une demande auprès de l'ANAM, dont la réponse prend plusieurs mois. Voir <a href=\""
         "prix-chimiotherapie-casablanca-maroc\">la prise en charge des traitements</a>."),
    ],
    description="Immunothérapie à Casablanca : comment elle agit, pour quels cancers, déroulement, effets secondaires "
                "et démarche ANAM. Dr Rita Bentahila.",
)
