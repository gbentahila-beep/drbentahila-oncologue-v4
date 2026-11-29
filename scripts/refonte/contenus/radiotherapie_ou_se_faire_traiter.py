# Modèle C — titre et H1 conservés (requêtes « où se faire traiter », « meilleur centre »).
# Le contenu reste neutre : critères de choix, sans comparaison ni superlatif sur la praticienne.
CONTENT = {
    "fichier": "radiotherapie-ou-se-faire-traiter-casablanca.html",
    "fin": r"<div class=pnrow>",
    "sommaire": [],
    "description": "Où se faire traiter pour un cancer à Casablanca ? Les critères concrets pour choisir son centre "
                   "d'oncologie et de radiothérapie. Dr Rita Bentahila.",
    "reponse": (
        "<p style=\"margin:0;\"><strong>Il n'existe pas de « meilleur centre » dans l'absolu</strong> : le bon "
        "centre est celui qui réunit, pour votre situation, un médecin expérimenté dans votre type de cancer, des "
        "équipements adaptés, un parcours coordonné, une information claire sur la prise en charge et un accès "
        "facile pendant toute la durée du traitement.</p>"
    ),
    "sections": [
        {
            "id": "criteres",
            "titre": "Les critères qui comptent vraiment",
            "blocs": [
                ("html",
                 "<ul>"
                 "<li><strong>Le médecin référent</strong> : sa formation, son expérience dans votre type de cancer, "
                 "le temps qu'il prend pour vous expliquer la situation.</li>"
                 "<li><strong>Les équipements</strong> : pour la radiothérapie, les techniques de haute précision "
                 "(voir ci-dessous) ; pour les traitements médicaux, un hôpital de jour adapté.</li>"
                 "<li><strong>La coordination du parcours</strong> : idéalement, un médecin suit l'ensemble de votre "
                 "traitement, du diagnostic au suivi, même si plusieurs traitements se succèdent.</li>"
                 "<li><strong>La transparence financière</strong> : une information claire sur l'ALD, l'accord "
                 "préalable et un éventuel complément pour certaines techniques.</li>"
                 "<li><strong>La proximité</strong> : une radiothérapie dure souvent plusieurs semaines, avec des "
                 "séances quotidiennes. Un centre facile d'accès simplifie beaucoup la vie.</li>"
                 "<li><strong>L'accompagnement</strong> : disponibilité du secrétariat, prise en charge des effets "
                 "secondaires, soins de support.</li>"
                 "</ul>"),
            ],
        },
        {
            "id": "equipements",
            "titre": "Les équipements de radiothérapie à connaître",
            "blocs": [
                ("table", (["Technique", "À quoi elle sert"], [
                    ["IMRT", "Adapter précisément la dose à la forme de la tumeur : c'est le standard moderne"],
                    ["VMAT", "Une forme plus rapide de l'IMRT, délivrée en tournant autour du patient"],
                    ["IGRT", "Contrôler la position par imagerie avant chaque séance, pour plus de précision"],
                    ["SBRT (stéréotaxie)", "Traiter de petites lésions avec une très grande précision, en peu de séances"],
                    ["Curiethérapie", "Placer la source de rayons au contact de la tumeur (col de l'utérus, prostate…)"],
                ])),
                ("html",
                 "<p>N'hésitez pas à demander au centre quelles techniques il propose pour votre situation. Pour en "
                 "savoir plus : <a href=\"radiotherapie-externe-casablanca\">radiothérapie externe</a>, "
                 "<a href=\"radiotherapie-stereotaxique-sbrt-casablanca\">SBRT</a>, "
                 "<a href=\"curietherapie-casablanca\">curiethérapie</a>.</p>"),
            ],
        },
        {
            "id": "choisir",
            "titre": "Comment décider, concrètement ?",
            "blocs": [
                ("html",
                 "<ol>"
                 "<li><strong>Clarifiez votre besoin</strong> : quel cancer, quel stade, quels traitements sont "
                 "envisagés.</li>"
                 "<li><strong>Prenez un premier rendez-vous</strong> avec votre dossier complet : c'est le meilleur "
                 "moyen de juger la qualité des explications et la cohérence du projet proposé.</li>"
                 "<li><strong>Posez vos questions</strong> sur les techniques disponibles, les délais et la prise en "
                 "charge financière.</li>"
                 "<li><strong>Tenez compte des trajets</strong> et du calendrier proposé.</li>"
                 "<li><strong>En cas de doute</strong>, un <a href=\"second-avis-cancer-maroc\">deuxième avis</a> est "
                 "toujours possible.</li>"
                 "</ol>"),
                ("cta", {"titre": "Vous cherchez où vous faire soigner ?",
                         "texte": "Le Dr Rita Bentahila peut étudier votre dossier en consultation et vous expliquer "
                                  "les options de traitement."}),
            ],
        },
        {
            "id": "hopitaux",
            "titre": "Où consulte le Dr Bentahila",
            "blocs": [
                ("medecin",
                 "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute. Elle prend en charge les "
                 "traitements médicaux du cancer (chimiothérapie, immunothérapie, thérapie ciblée, hormonothérapie) et "
                 "la radiothérapie, ce qui permet un suivi coordonné de l'ensemble du parcours. Elle consulte et traite dans deux "
                 "établissements :</p>"
                 "<ul>"
                 "<li><strong>Hôpital Universitaire International Cheikh Khalifa Ibn Zaid</strong> (boulevard Mohamed Taïeb "
                 "Naciri, Hay Hassani) : oncologie et radiothérapie.</li>"
                 "<li><strong>Hôpital Général de Casablanca</strong> (boulevard du Maghreb Arabe, Sidi Bernoussi) : clinique pluridisciplinaire, "
                 "oncologie et radiothérapie.</li>"
                 "</ul>"
                 "<div style=\"display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:1rem;margin:.4rem 0 1.2rem;\"><figure style=\"margin:0;\"><picture><source srcset=hopital-cheikh-khalifa-casablanca.avif type=image/avif><source srcset=hopital-cheikh-khalifa-casablanca.webp type=image/webp><img src=hopital-cheikh-khalifa-casablanca.jpg alt=\"Hôpital Universitaire International Cheikh Khalifa Ibn Zaid, Hay Hassani\" width=1000 height=500 loading=lazy decoding=async style=\"width:100%;height:auto;aspect-ratio:2/1;object-fit:cover;border-radius:10px;display:block;\"></picture><figcaption style=\"font-size:.85rem;color:#5e6e82;margin-top:.3rem;\">Hôpital Universitaire International Cheikh Khalifa Ibn Zaid</figcaption></figure><figure style=\"margin:0;\"><picture><source srcset=hopital-general-casablanca-sidi-bernoussi.avif type=image/avif><source srcset=hopital-general-casablanca-sidi-bernoussi.webp type=image/webp><img src=hopital-general-casablanca-sidi-bernoussi.jpg alt=\"Hôpital Général de Casablanca, Sidi Bernoussi\" width=1000 height=500 loading=lazy decoding=async style=\"width:100%;height:auto;aspect-ratio:2/1;object-fit:cover;border-radius:10px;display:block;\"></picture><figcaption style=\"font-size:.85rem;color:#5e6e82;margin-top:.3rem;\">Hôpital Général de Casablanca</figcaption></figure></div>"
                 "<p>Le choix entre les deux dépend surtout de votre lieu de résidence et du calendrier. Prise en "
                 "charge par l'AMO, la CNSS, la CNOPS et la plupart des mutuelles.</p>"),
            ],
        },
    ],
    "faq_titre": "Questions fréquentes sur le choix du centre",
    "faq": [
        ("Comment choisir son centre d'oncologie à Casablanca ?",
         "Regardez l'expérience du médecin dans votre type de cancer, les techniques disponibles, la coordination du "
         "parcours, la clarté de l'information sur la prise en charge et la facilité d'accès. Une première consultation "
         "permet de vous faire votre propre avis."),
        ("Où consulte le Dr Rita Bentahila ?",
         "À l'Hôpital Universitaire International Cheikh Khalifa Ibn Zaid (Hay Hassani, Casablanca) et à l'Hôpital "
         "Général de Casablanca (Sidi Bernoussi). Le secrétariat est joignable au +212 6 94 15 31 90."),
        ("Public ou privé : que choisir ?",
         "Les deux secteurs ont leurs atouts. L'essentiel reste la qualité de la prise en charge, la coordination du "
         "parcours et la proximité, plus que le statut de l'établissement."),
        ("Un même centre peut-il assurer tout mon traitement ?",
         "C'est l'idéal : un suivi coordonné, de la consultation au suivi après traitement, évite les ruptures dans le "
         "parcours, surtout quand plusieurs traitements se succèdent."),
        ("Le traitement est-il pris en charge quel que soit le centre ?",
         "Le cancer étant une affection de longue durée (ALD), l'AMO, la CNSS, la CNOPS et les mutuelles prennent en "
         "charge le traitement avec accord préalable, dans les centres conventionnés. Renseignez-vous sur un éventuel "
         "complément pour certaines techniques."),
    ],
    "sources": [
        "<strong>ESTRO</strong> (European Society for Radiotherapy and Oncology) — recommandations sur la qualité et "
        "les techniques en radiothérapie.",
        "<strong>Institut National du Cancer (INCa)</strong> — critères de qualité de la prise en charge en cancérologie.",
    ],
}
