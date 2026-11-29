from _modele_a import page_b

CONTENT = page_b(
    fichier="radiotherapie-externe-casablanca.html",
    sommaire=[("comment", "Comment ça marche"), ("pourquoi", "Pour quels cancers"), ("deroulement", "Déroulement"),
              ("effets", "Effets secondaires"), ("prise-en-charge", "Prise en charge"), ("faq", "FAQ")],
    essentiel=[
        "<strong>Qu'est-ce que c'est ?</strong> Un traitement par rayons, dirigés avec précision sur la tumeur depuis "
        "une machine placée à l'extérieur du corps.",
        "<strong>Est-ce douloureux ?</strong> Non. On ne sent rien pendant la séance, qui dure quelques minutes.",
        "<strong>Comment ça se passe ?</strong> Des séances du lundi au vendredi, pendant quelques jours à quelques "
        "semaines selon le cancer, sans hospitalisation.",
        "<strong>Les effets secondaires ?</strong> Ils dépendent de la zone traitée. Les techniques modernes (IMRT, "
        "VMAT) les réduisent nettement.",
        "<strong>Est-ce pris en charge ?</strong> Oui, dans le cadre de l'affection de longue durée (ALD).",
    ],
    sections=[
        {"id": "comment", "titre": "Comment fonctionne la radiothérapie externe", "blocs": [("html",
            "<p>Des rayons de haute énergie, produits par une machine appelée accélérateur, traversent le corps et "
            "détruisent les cellules cancéreuses dans la zone visée. Les cellules saines voisines, elles, se réparent "
            "mieux entre les séances : c'est pourquoi le traitement est réparti en plusieurs séances.</p>"
            "<h3>Les techniques modernes</h3>"
            "<ul>"
            "<li><strong>IMRT</strong> : la dose épouse précisément la forme de la tumeur, pour mieux protéger les "
            "organes voisins.</li>"
            "<li><strong>VMAT</strong> : une forme plus rapide de l'IMRT, délivrée en tournant autour de vous.</li>"
            "<li><strong><a href=\"radiotherapie-igrt-casablanca\">IGRT</a></strong> : une image de contrôle avant "
            "chaque séance vérifie la position, au millimètre près.</li>"
            "<li><strong><a href=\"radiotherapie-stereotaxique-sbrt-casablanca\">Stéréotaxie</a></strong> : une dose "
            "très élevée et très précise, en quelques séances, pour de petites tumeurs.</li>"
            "</ul>"
            "<p>Vous n'êtes pas radioactif après une séance : vous pouvez approcher vos proches, y compris les "
            "enfants.</p>")]},
        {"id": "pourquoi", "titre": "Pour quels cancers et dans quel but", "blocs": [
            ("html", "<p>Environ un patient atteint de cancer sur deux reçoit une radiothérapie à un moment de son "
                     "traitement. Selon la situation, elle peut être utilisée :</p>"),
            ("table", (["Objectif", "Exemples"], [
                ["Seule, pour guérir", "Certains cancers de la prostate, du larynx, du poumon à un stade précoce"],
                ["Après une chirurgie", "Cancer du sein, cancers ORL, cancers gynécologiques"],
                ["Avec une chimiothérapie", "Cancers du col de l'utérus, du rectum, de l'œsophage, ORL"],
                ["Avant une chirurgie", "Cancer du rectum, certains sarcomes"],
                ["Pour soulager", "Douleur d'une métastase osseuse, saignement, compression"],
            ])),
        ]},
        {"id": "deroulement", "titre": "Le déroulement, étape par étape", "blocs": [("html",
            "<ol>"
            "<li><strong>La consultation</strong> : le médecin explique le traitement, ses bénéfices et ses effets "
            "possibles.</li>"
            "<li><strong>Le scanner de préparation</strong> : réalisé dans la position du traitement, parfois avec un "
            "masque ou un coussin sur mesure. De petits repères sont dessinés ou tatoués sur la peau.</li>"
            "<li><strong>La préparation du plan</strong> : pendant quelques jours, le médecin et le physicien calculent "
            "précisément le traitement.</li>"
            "<li><strong>Les séances</strong> : du lundi au vendredi, quelques minutes chacune. Vous êtes seul dans la "
            "salle, mais l'équipe vous voit et vous entend en permanence.</li>"
            "<li><strong>Le suivi</strong> : une consultation chaque semaine pendant le traitement, puis des "
            "consultations régulières après.</li>"
            "</ol>"
            "<p>Pour plus de détails : <a href=\"radiotherapie-deroulement-seance-casablanca\">le déroulement d'une "
            "séance</a>.</p>")]},
        {"id": "effets", "titre": "Les effets secondaires et comment les gérer", "blocs": [
            ("html", "<p>La radiothérapie agit seulement sur la zone traitée : les effets dépendent donc de cette zone. "
                     "Ils apparaissent en général après une à deux semaines et diminuent quelques semaines après la fin "
                     "du traitement.</p>"),
            ("table", (["Zone traitée", "Effets possibles"], [
                ["Toutes", "Fatigue, rougeur de la peau dans la zone traitée"],
                ["Sein", "Rougeur et sensibilité de la peau du sein"],
                ["Gorge, bouche", "Douleur pour avaler, bouche sèche, goût modifié"],
                ["Thorax", "Gêne pour avaler, toux"],
                ["Bassin", "Envies fréquentes d'uriner, selles plus fréquentes"],
                ["Cerveau", "Fatigue, chute des cheveux dans la zone traitée"],
            ])),
            ("html", "<p>Pour en savoir plus : <a href=\"effets-secondaires-radiotherapie-casablanca\">effets "
                     "secondaires de la radiothérapie</a>, <a href=\"fatigue-radiotherapie-conseils-casablanca\">gérer "
                     "la fatigue</a>, <a href=\"radiotherapie-alimentation-casablanca\">alimentation pendant la "
                     "radiothérapie</a>.</p>"),
        ]},
    ],
    cta={"titre": "Une radiothérapie vous a été proposée ?",
         "texte": "Le Dr Rita Bentahila peut relire votre dossier en consultation à Casablanca et vous expliquer chaque "
                  "étape."},
    texte_medecin="Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle définit "
                  "votre plan de radiothérapie, en supervise la préparation avec le physicien et vous suit chaque "
                  "semaine pendant le traitement, puis après.",
    faq=[
        ("La radiothérapie est-elle douloureuse ?",
         "Non. On ne sent rien pendant la séance. Les effets secondaires éventuels apparaissent progressivement et sont "
         "traités."),
        ("Combien de séances faut-il ?",
         "Cela dépend du cancer et du but du traitement : d'une seule séance à plusieurs semaines de séances du lundi au "
         "vendredi."),
        ("Combien de temps dure une séance ?",
         "Quelques minutes pour l'irradiation elle-même ; comptez 15 à 30 minutes au centre avec l'installation."),
        ("Suis-je radioactif après une séance ?",
         "Non. Vous pouvez être en contact avec vos proches, y compris les enfants et les femmes enceintes."),
        ("La radiothérapie fait-elle tomber les cheveux ?",
         "Seulement si la tête est dans la zone traitée. Ailleurs, les cheveux ne tombent pas."),
        ("Puis-je travailler pendant la radiothérapie ?",
         "Souvent oui, en adaptant votre rythme. Voir <a href=\"travailler-pendant-radiotherapie-casablanca\">"
         "travailler pendant une radiothérapie</a>."),
    ],
    description="Radiothérapie externe à Casablanca : comment elle fonctionne, techniques IMRT et VMAT, déroulement "
                "des séances, effets secondaires. Dr Rita Bentahila.",
)
