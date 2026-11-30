# Modèle F — page FAQ : questions regroupées par rubrique, réponses courtes renvoyant vers les pages détaillées.
CONTENT = {
    "fichier": "faq-casablanca.html",
    "fin": r"<h2 class=related-h>",
    "titre_page": "FAQ oncologie et radiothérapie à Casablanca | Dr Rita Bentahila",
    "remplacements": [("<h1 class=pg-h1>FAQ — Questions fréquentes en oncologie radiothérapie à Casablanca</h1>",
                       "<h1 class=pg-h1>Questions fréquentes en oncologie et radiothérapie</h1>")],
    "sommaire": [("consultation", "Consultation"), ("radiotherapie", "Radiothérapie"),
                 ("traitements-medicaux", "Traitements médicaux"), ("vie-quotidienne", "Vie quotidienne"),
                 ("prise-en-charge", "Prise en charge"), ("urgences", "Urgences")],
    "reponse": (
        "<p style=\"margin:0;\">Cette page rassemble les questions les plus souvent posées en consultation. Les réponses "
        "sont volontairement courtes : chaque sujet est détaillé dans une page dédiée. Elles ne remplacent pas l'avis "
        "de votre médecin, qui tient compte de votre situation.</p>"
    ),
    "sections": [
        {"id": "role-oncologue", "titre": "Le médecin qui répond à ces questions", "blocs": [("medecin",
            "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle prescrit et suit "
            "la radiothérapie et les traitements médicaux du cancer (chimiothérapie, immunothérapie, thérapies ciblées, "
            "hormonothérapie), à l'Hôpital Universitaire International Cheikh Khalifa et à l'Hôpital Général de "
            "Casablanca (Sidi Bernoussi).</p>")]},
    ],
    "faq_groupes": [
        ("consultation", "La consultation", [
            ("Qu'est-ce qu'un oncologue-radiothérapeute ?",
             "Un médecin spécialiste du cancer. Le Dr Bentahila prescrit et suit à la fois la radiothérapie et les "
             "traitements médicaux du cancer, en lien avec votre chirurgien et vos autres médecins."),
            ("Quels cancers sont pris en charge ?",
             "Les cancers de l'adulte : sein, gynécologiques, prostate et urologiques, poumon, ORL, digestifs, tumeurs "
             "cérébrales, sarcomes et métastases. Voir <a href=\"cancers-casablanca\">tous les cancers</a>."),
            ("Les enfants sont-ils pris en charge ?",
             "Non. Les consultations concernent les adultes ; les enfants sont orientés vers des centres "
             "pédiatriques."),
            ("Comment prendre rendez-vous ?",
             "Par téléphone ou WhatsApp au +212 6 94 15 31 90, par e-mail ou via la <a href=\"contact\">page "
             "contact</a>. Une consultation rapide est proposée en cas de diagnostic récent."),
            ("Que faut-il apporter à la première consultation ?",
             "Les comptes rendus de biopsie (anatomopathologie), d'opération et d'imagerie, les images sur CD ou clé "
             "USB, les prises de sang récentes, vos ordonnances, votre carte d'assurance et une pièce d'identité."),
            ("Combien de temps dure la première consultation ?",
             "Environ 30 minutes, parfois plus, pour relire le dossier, vous examiner et répondre à vos questions."),
            ("Une téléconsultation est-elle possible ?",
             "Un premier échange à distance peut aider à préparer la venue, mais aucun traitement n'est prescrit sans "
             "consultation."),
            ("Peut-on demander un deuxième avis ?",
             "Oui, c'est un droit. Voir <a href=\"second-avis-cancer-maroc\">le deuxième avis</a>."),
        ]),
        ("radiotherapie", "La radiothérapie", [
            ("Qu'est-ce que la radiothérapie ?",
             "Un traitement qui utilise des rayons dirigés avec précision sur la tumeur, en protégeant au mieux les "
             "organes voisins. Voir <a href=\"radiotherapie-cancer-casablanca\">la radiothérapie</a>."),
            ("Est-ce douloureux ?",
             "Non. Les séances sont indolores et durent en général 15 à 30 minutes."),
            ("Suis-je radioactif après une séance ?",
             "Non, avec la radiothérapie externe : vous pouvez être en contact avec vos proches, y compris les enfants "
             "et les femmes enceintes. Des consignes simples sont données seulement après une curiethérapie par grains "
             "permanents de la prostate."),
            ("Quelles techniques existent ?",
             "La <a href=\"radiotherapie-externe-casablanca\">radiothérapie externe</a>, la "
             "<a href=\"radiotherapie-stereotaxique-sbrt-casablanca\">radiothérapie stéréotaxique</a>, la "
             "<a href=\"radiotherapie-igrt-casablanca\">radiothérapie guidée par l'image</a> et la "
             "<a href=\"curietherapie-casablanca\">curiethérapie</a>. Le choix dépend du cancer."),
            ("Combien de temps entre la consultation et le début ?",
             "En général quelques jours à une ou deux semaines, le temps du scanner de préparation, du calcul du "
             "traitement et de l'accord de prise en charge. En cas d'urgence, le traitement peut commencer plus vite."),
            ("La radiothérapie fait-elle tomber les cheveux ?",
             "Seulement si la tête est traitée, et sur la zone traitée."),
            ("Quels sont les effets secondaires ?",
             "Surtout de la fatigue et une rougeur de la peau, selon la zone. Voir <a href=\"effets-secondaires-"
             "radiotherapie-casablanca\">les effets secondaires de la radiothérapie</a>."),
            ("La radiothérapie peut-elle soulager ?",
             "Oui. Elle soulage souvent une douleur liée à une métastase osseuse, ou un saignement, en peu de "
             "séances."),
        ]),
        ("traitements-medicaux", "Chimiothérapie et autres traitements médicaux", [
            ("Quelle différence entre chimiothérapie, immunothérapie, thérapie ciblée et hormonothérapie ?",
             "La chimiothérapie détruit les cellules qui se multiplient vite ; l'immunothérapie aide le système "
             "immunitaire à attaquer le cancer ; la thérapie ciblée bloque une anomalie précise de la tumeur ; "
             "l'hormonothérapie bloque les hormones qui stimulent certains cancers. Voir "
             "<a href=\"traitements-medicaux-cancer-casablanca\">les traitements médicaux</a>."),
            ("Comment se passe une chimiothérapie ?",
             "Le plus souvent en perfusion en hôpital de jour, sans dormir à l'hôpital, parfois en comprimés. Voir "
             "<a href=\"chimiotherapie-casablanca\">la chimiothérapie</a>."),
            ("Vais-je perdre mes cheveux ?",
             "Cela dépend des médicaments. Quand ils tombent, ils repoussent quelques mois après la fin du "
             "traitement."),
            ("Quels sont les effets secondaires ?",
             "Ils dépendent du traitement : fatigue, nausées, baisse des globules pour la chimiothérapie, effets "
             "différents pour les autres. Voir <a href=\"effets-secondaires-chimiotherapie-casablanca\">les effets "
             "secondaires de la chimiothérapie</a>."),
            ("Radiothérapie ou chimiothérapie : quelle différence ?",
             "La radiothérapie traite une zone précise ; la chimiothérapie agit dans tout le corps. Voir "
             "<a href=\"radiotherapie-vs-chimiotherapie-casablanca\">la différence entre les deux</a>."),
        ]),
        ("vie-quotidienne", "La vie pendant le traitement", [
            ("Puis-je continuer à travailler ?",
             "Souvent oui, avec des aménagements. Voir <a href=\"travailler-pendant-radiotherapie-casablanca\">pendant "
             "la radiothérapie</a> et <a href=\"travailler-pendant-chimiotherapie-casablanca\">pendant la "
             "chimiothérapie</a>."),
            ("Puis-je faire du sport ?",
             "Oui, une activité physique douce et régulière est recommandée : elle réduit la fatigue."),
            ("Faut-il suivre un régime ?",
             "Non, sauf adaptations selon la zone traitée. Voir <a href=\"radiotherapie-alimentation-casablanca\">"
             "l'alimentation pendant les traitements</a>."),
            ("Et la vie intime ?",
             "Elle est le plus souvent possible. Une contraception est nécessaire pendant les traitements. Parlez de "
             "vos questions en consultation : des solutions existent."),
            ("Puis-je voyager ?",
             "Les courts déplacements sont souvent possibles, mais il ne faut pas interrompre la radiothérapie. "
             "Parlez-en avant."),
            ("Comment gérer la fatigue ?",
             "Bouger un peu chaque jour, dormir régulièrement et bien manger. Voir <a href=\"fatigue-radiotherapie-"
             "conseils-casablanca\">nos conseils contre la fatigue</a>."),
        ]),
        ("prise-en-charge", "La prise en charge financière", [
            ("Le cancer est-il reconnu en ALD au Maroc ?",
             "Oui. Le cancer est une affection de longue durée : l'essentiel des soins est couvert après accord "
             "préalable. Le secrétariat vous aide dans les démarches."),
            ("Que couvrent l'AMO, la CNSS et la CNOPS ?",
             "Dans le cadre de l'ALD, la consultation, la préparation et les séances de radiothérapie, la "
             "chimiothérapie et le suivi. Voir <a href=\"radiotherapie-prix-maroc-casablanca\">la radiothérapie</a> et "
             "<a href=\"prix-chimiotherapie-casablanca-maroc\">la chimiothérapie</a>."),
            ("Et les mutuelles et assurances privées ?",
             "Elles prennent aussi en charge les soins, avec un reste à charge qui dépend de votre contrat. Vérifiez "
             "auprès de votre assureur."),
            ("L'immunothérapie est-elle prise en charge ?",
             "Elle demande une démarche auprès de l'ANAM, dont la réponse peut prendre plusieurs mois. Un autre "
             "traitement peut être commencé en attendant."),
            ("Y a-t-il des frais en plus ?",
             "Selon l'établissement, un complément peut être demandé pour certaines techniques de radiothérapie. Il "
             "vous est indiqué avant le début du traitement."),
        ]),
        ("urgences", "Urgences", [
            ("Quand consulter en urgence ?",
             "En cas de fièvre à 38 °C ou plus pendant une chimiothérapie ou une immunothérapie, de douleur intense, de "
             "saignement important, d'essoufflement nouveau, de faiblesse ou d'engourdissement des jambes, de troubles "
             "de la parole ou de la vue. Rendez-vous aux urgences sans attendre."),
            ("Comment joindre le secrétariat en dehors des heures d'ouverture ?",
             "Par e-mail ou via le formulaire de contact : la réponse arrive dès la réouverture. Pour une urgence, "
             "rendez-vous aux urgences de l'hôpital le plus proche."),
            ("Où consulter à Casablanca ?",
             "À l'Hôpital Universitaire International Cheikh Khalifa (boulevard Mohamed Taïeb Naciri, Hay Hassani) et à "
             "l'Hôpital Général de Casablanca (boulevard du Maghreb Arabe, Sidi Bernoussi). Voir la <a href=\"contact\">page contact</a>."),
        ]),
    ],
    "faq": [],
    "description": "Questions fréquentes en oncologie à Casablanca : consultation, radiothérapie, chimiothérapie, vie "
                   "quotidienne, prise en charge AMO et ALD, urgences.",
}
