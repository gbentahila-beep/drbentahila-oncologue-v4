from _modele_a import page_b

CONTENT = page_b(
    fichier="radiotherapie-stereotaxique-sbrt-casablanca.html",
    sommaire=[("comment", "Comment ça marche"), ("pourquoi", "Pour qui"), ("metastases", "Métastases"),
              ("deroulement", "Déroulement"), ("effets", "Effets secondaires"), ("prise-en-charge", "Prise en charge"),
              ("faq", "FAQ")],
    essentiel=[
        "<strong>Qu'est-ce que c'est ?</strong> Une radiothérapie de très haute précision qui délivre une dose élevée "
        "sur une petite tumeur, en quelques séances seulement.",
        "<strong>Pour qui ?</strong> Petites tumeurs du poumon, du foie, du rein ou de la prostate, métastases peu "
        "nombreuses (os, colonne, cerveau, poumon, foie), certaines tumeurs bénignes du cerveau.",
        "<strong>Comment ça se passe ?</strong> 1 à 5 séances en général, sans incision, sans anesthésie et sans "
        "hospitalisation.",
        "<strong>Est-ce bien toléré ?</strong> Oui, le plus souvent, car les tissus sains voisins sont très bien "
        "épargnés.",
        "<strong>Est-ce pris en charge ?</strong> Oui, comme la radiothérapie classique, avec accord préalable.",
    ],
    sections=[
        {"id": "comment", "titre": "Comment fonctionne la radiothérapie stéréotaxique", "blocs": [("html",
            "<p>La radiothérapie stéréotaxique (on parle aussi de SBRT pour le corps, et de radiochirurgie pour le "
            "cerveau) converge de nombreux faisceaux de rayons vers la tumeur, depuis différents angles. Au centre, la "
            "dose est très élevée ; autour, elle diminue très vite, ce qui protège les organes voisins.</p>"
            "<p>Cette précision repose sur une contention sur mesure, une planification minutieuse et une image de "
            "contrôle avant chaque séance (<a href=\"radiotherapie-igrt-casablanca\">IGRT</a>). Pour les tumeurs qui "
            "bougent avec la respiration, comme dans le poumon ou le foie, ce mouvement est pris en compte.</p>")]},
        {"id": "pourquoi", "titre": "Pour qui ?", "blocs": [
            ("table", (["Situation", "Exemples"], [
                ["Petite tumeur inopérable ou si vous préférez éviter la chirurgie",
                 "<a href=\"cancer-poumon-nsclc-casablanca\">Poumon</a> à un stade précoce, "
                 "<a href=\"cancer-foie-casablanca\">foie</a>, <a href=\"cancer-rein-casablanca\">rein</a>"],
                ["Cancer de la prostate localisé", "Pour certains profils, en quelques séances au lieu de plusieurs semaines"],
                ["Métastases peu nombreuses", "Os, colonne, cerveau, poumon, foie, ganglions"],
                ["Tumeurs bénignes du cerveau", "<a href=\"meningiome-casablanca\">Méningiome</a>, "
                 "<a href=\"schwannome-casablanca\">schwannome</a>, <a href=\"adenome-hypophyse-casablanca\">adénome "
                 "de l'hypophyse</a>"],
            ])),
        ]},
        {"id": "metastases", "titre": "Traiter des métastases par stéréotaxie", "blocs": [("html",
            "<p>Quand un cancer s'est étendu à un petit nombre d'endroits (on parle d'<a href=\"oligometastases-casablanca"
            "\">oligométastases</a>), traiter chaque métastase par stéréotaxie peut permettre un contrôle durable de la "
            "maladie, en complément des traitements médicaux. Elle est aussi utilisée pour les "
            "<a href=\"metastases-cerebrales-casablanca\">métastases cérébrales</a> et les "
            "<a href=\"metastases-vertebrales-casablanca\">métastases de la colonne</a>, en protégeant le cerveau et la "
            "moelle épinière. Elle peut être répétée si une nouvelle métastase apparaît.</p>")]},
        {"id": "deroulement", "titre": "Le déroulement", "blocs": [("html",
            "<ol>"
            "<li><strong>La consultation</strong> : le médecin vérifie que la stéréotaxie est adaptée à votre "
            "situation.</li>"
            "<li><strong>La préparation</strong> : scanner dans la position de traitement, avec un masque ou un matelas "
            "sur mesure ; parfois une IRM ou un TEP-scanner pour délimiter précisément la tumeur.</li>"
            "<li><strong>La planification</strong> : quelques jours de calcul par le médecin et le physicien.</li>"
            "<li><strong>Les séances</strong> : en général 1 à 5, souvent un jour sur deux, de 20 à 45 minutes avec "
            "l'installation. Elles sont indolores.</li>"
            "<li><strong>Le suivi</strong> : une imagerie de contrôle quelques semaines à quelques mois plus tard.</li>"
            "</ol>")]},
        {"id": "effets", "titre": "Les effets secondaires", "blocs": [("html",
            "<p>Ils sont le plus souvent légers et dépendent de la zone traitée : fatigue passagère, irritation locale, "
            "toux pour le poumon, douleur passagère pour un os. Les complications plus importantes sont rares grâce à la "
            "précision du traitement ; elles vous sont expliquées avant de commencer.</p>")]},
    ],
    cta={"titre": "Une radiothérapie stéréotaxique vous a été proposée ?",
         "texte": "Le Dr Rita Bentahila peut étudier votre dossier en consultation à Casablanca et vous dire si cette "
                  "technique est adaptée."},
    texte_medecin="Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle pose "
                  "l'indication de la radiothérapie stéréotaxique, définit avec le physicien la zone à traiter et les "
                  "organes à protéger, et assure le suivi après le traitement.",
    apporter="imageries récentes (scanner, IRM, TEP-scanner sur CD ou clé USB), comptes-rendus du cancer et des "
             "traitements en cours",
    faq=[
        ("Qu'est-ce que la SBRT ?",
         "Une radiothérapie stéréotaxique : une dose élevée et très précise sur une petite tumeur, en quelques séances."),
        ("Combien de séances faut-il ?",
         "En général 1 à 5 séances, souvent sur une à deux semaines."),
        ("Est-ce douloureux ?",
         "Non. Les séances sont indolores, sans incision ni anesthésie."),
        ("La stéréotaxie peut-elle remplacer la chirurgie ?",
         "Pour certaines petites tumeurs (poumon, foie, rein) chez des patients qui ne peuvent pas ou ne souhaitent pas "
         "être opérés, elle offre un très bon contrôle. Le choix se fait avec vous et le chirurgien."),
        ("Peut-on traiter plusieurs métastases ?",
         "Oui, quand elles sont peu nombreuses. Le traitement peut aussi être répété si une nouvelle métastase "
         "apparaît."),
        ("Est-elle prise en charge ?",
         "Oui, comme la radiothérapie classique, dans le cadre de l'ALD et après accord préalable."),
    ],
    description="Radiothérapie stéréotaxique (SBRT) à Casablanca : traitement très précis en quelques séances pour "
                "petites tumeurs et métastases. Dr Rita Bentahila.",
)
