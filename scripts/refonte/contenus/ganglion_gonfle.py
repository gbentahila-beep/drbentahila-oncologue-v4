# Modèle C — article symptôme (version arabe très consultée : « الولسيس »)
CONTENT = {
    "fichier": "ganglion-gonfle-cancer-casablanca.html",
    "fin": r"<div class=pnrow>",
    "sommaire": [],
    "description": "Ganglion gonflé : est-ce grave ? Les causes fréquentes, les signes qui doivent alerter et les "
                   "examens utiles. Dr Rita Bentahila, oncologue à Casablanca.",
    "reponse": (
        "<p style=\"margin:0;\"><strong>Un ganglion gonflé est presque toujours bénin.</strong> Le plus souvent, il "
        "réagit à une infection proche (angine, dent, plaie) ou à un virus, et disparaît en quelques semaines. Il faut "
        "en revanche consulter s'il <strong>dure plus de 3 à 4 semaines</strong>, s'il est <strong>dur et ne bouge "
        "pas</strong>, s'il se trouve <strong>au-dessus de la clavicule</strong>, ou s'il s'accompagne de fièvre, de "
        "sueurs la nuit ou d'une perte de poids.</p>"
    ),
    "sections": [
        {
            "id": "ganglion",
            "titre": "Qu'est-ce qu'un ganglion ?",
            "blocs": [
                ("html",
                 "<p>Les ganglions sont de petits organes en forme de haricot, situés notamment dans le cou, sous les "
                 "aisselles et au pli de l'aine. Ils font partie des défenses de l'organisme : ils filtrent la lymphe "
                 "et combattent les infections. Normalement, ils mesurent moins d'un centimètre et ne se sentent pas. "
                 "Quand ils gonflent, c'est qu'ils réagissent à quelque chose.</p>"),
            ],
        },
        {
            "id": "rassurant",
            "titre": "Rassurant ou inquiétant : comment faire la différence ?",
            "blocs": [
                ("table", (["Plutôt rassurant", "Doit faire consulter"], [
                    ["Petit (1 à 2 cm)", "Plus de 2 cm, ou qui grossit"],
                    ["Souple et mobile sous les doigts", "Dur et fixe"],
                    ["Douloureux (signe d'inflammation)", "Indolore"],
                    ["Infection récente à proximité", "Aucune cause évidente"],
                    ["Diminue en 2 à 6 semaines", "Persiste plus de 3 à 4 semaines"],
                    ["Dans le cou, l'aisselle ou l'aine", "Au-dessus de la clavicule (toujours à vérifier)"],
                ])),
                ("html",
                 '<div style="background:#fff7e6;border-left:4px solid #d97706;padding:.9rem 1.1rem;margin:1.2rem 0;'
                 'border-radius:6px;"><strong>Consultez aussi rapidement</strong> si le ganglion s\'accompagne de fièvre '
                 "qui dure, de sueurs abondantes la nuit, d'une perte de poids inexpliquée, d'une grande fatigue ou de "
                 "démangeaisons sur tout le corps, ou si plusieurs ganglions gonflent à différents endroits.</div>"),
            ],
        },
        {
            "id": "causes",
            "titre": "Les causes possibles",
            "blocs": [
                ("html",
                 "<ul>"
                 "<li><strong>Une infection proche</strong> (angine, otite, dent, plaie) : de loin la cause la plus "
                 "fréquente.</li>"
                 "<li><strong>Un virus</strong> : rhume, grippe, mononucléose…</li>"
                 "<li><strong>La tuberculose ganglionnaire</strong>, encore présente au Maroc.</li>"
                 "<li><strong>Certaines maladies inflammatoires</strong> ou certains médicaments.</li>"
                 "<li><strong>Plus rarement, un cancer</strong> : un lymphome (cancer des ganglions eux-mêmes) ou un "
                 "cancer d'un autre organe qui s'est étendu aux ganglions (sein, sphère ORL, poumon…).</li>"
                 "</ul>"),
            ],
        },
        {
            "id": "bilan",
            "titre": "Que faire et quels examens ?",
            "blocs": [
                ("html",
                 "<ol>"
                 "<li><strong>Consultez votre médecin traitant</strong>, sans paniquer. Il examine l'ensemble des "
                 "ganglions et cherche une infection.</li>"
                 "<li><strong>Une échographie du ganglion</strong> est souvent le premier examen : elle précise sa "
                 "taille et son aspect.</li>"
                 "<li><strong>Une prise de sang</strong> peut rechercher une infection ou une inflammation.</li>"
                 "<li><strong>Si le doute persiste, une biopsie</strong> (prélèvement du ganglion) donne la réponse "
                 "définitive.</li>"
                 "</ol>"
                 "<p>Si un lymphome ou un autre cancer est confirmé, une consultation d'oncologie est organisée "
                 "rapidement.</p>"),
                ("cta", {"titre": "Un examen a montré un ganglion suspect ?",
                         "texte": "Le Dr Rita Bentahila peut relire vos résultats en consultation à Casablanca et "
                                  "organiser la suite."}),
            ],
        },
        {
            "id": "prise-en-charge",
            "titre": "Le rôle du Dr Bentahila",
            "blocs": [
                ("medecin",
                 "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Face à un "
                 "ganglion suspect, elle peut aider à organiser le bilan, puis prendre en charge le traitement si un "
                 "cancer est confirmé, en lien avec les autres spécialistes concernés (hématologue, ORL…).</p>"
                 "<p>Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa (Casablanca) et à "
                 "l'Hôpital Général de Casablanca (Sidi Bernoussi). Prise en charge par l'AMO, la CNSS, la CNOPS et la plupart "
                 "des mutuelles.</p>"),
            ],
        },
    ],
    "faq_titre": "Questions fréquentes sur les ganglions",
    "faq": [
        ("Un ganglion gonflé est-il grave ?",
         "Presque jamais. Dans la grande majorité des cas, il réagit à une infection et disparaît en quelques semaines. "
         "Un avis médical est utile s'il persiste, s'il est dur et fixe ou s'il s'accompagne d'autres signes."),
        ("Combien de temps un ganglion peut-il rester gonflé ?",
         "Après une infection, un ganglion diminue en général en 2 à 6 semaines. S'il dure plus de 3 à 4 semaines sans "
         "diminuer, consultez votre médecin."),
        ("Pourquoi un ganglion au-dessus de la clavicule doit-il être vérifié ?",
         "À cet endroit, les ganglions gonflent rarement à cause d'une simple infection. Ils doivent donc toujours être "
         "examinés par un médecin."),
        ("Un ganglion douloureux est-il plus rassurant ?",
         "Plutôt, oui : la douleur traduit souvent une inflammation liée à une infection. Mais ce n'est pas une règle "
         "absolue : c'est l'ensemble des signes qui compte."),
        ("Quel examen permet d'être sûr ?",
         "L'échographie oriente le diagnostic. Quand le doute persiste, seule la biopsie du ganglion donne une réponse "
         "certaine."),
        ("Quels cancers peuvent donner des ganglions ?",
         "Les lymphomes, qui touchent les ganglions eux-mêmes, et certains cancers qui s'étendent aux ganglions voisins "
         "(sein, ORL, poumon, organes digestifs ou gynécologiques). Ces situations restent rares."),
    ],
    "sources": [
        "<strong>NICE</strong> — Suspected cancer: recognition and referral (ganglions inexpliqués de l'adulte).",
        "<strong>Haute Autorité de Santé (HAS)</strong> et sociétés savantes d'hématologie — conduite à tenir devant "
        "une adénopathie superficielle de l'adulte.",
    ],
}
