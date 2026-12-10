# Modèle D — page carrefour.
from _modele_d import page_d

CONTENT = page_d(
    fichier="cancers-orl-casablanca.html",
    intro="Les <strong>cancers ORL</strong>, ou cancers de la tête et du cou, touchent la bouche, la gorge, le larynx, "
          "le cavum (arrière du nez) ou la thyroïde. Chacun a ses propres examens et traitements. Choisissez ci-dessous "
          "la localisation qui vous concerne pour accéder au guide patient dédié.",
    cartes=[
        ("cancer-cavite-buccale-casablanca", "Cancer de la bouche",
         "Langue, gencive, joue, plancher de la bouche. Une plaie qui ne guérit pas doit faire consulter."),
        ("cancer-oropharynx-casablanca", "Cancer de l'oropharynx",
         "Amygdale, base de la langue. De plus en plus souvent lié au HPV."),
        ("cancer-larynx-casablanca", "Cancer du larynx",
         "Premier signe fréquent : une voix enrouée qui dure. La voix peut souvent être préservée."),
        ("cancer-nasopharynx-casablanca", "Cancer du cavum",
         "Fréquent au Maghreb, lié au virus EBV. La radiothérapie est le traitement principal."),
        ("cancer-thyroide-casablanca", "Cancer de la thyroïde",
         "Le plus souvent de très bon pronostic, traité par chirurgie et parfois iode radioactif."),
    ],
    avant=[{"id": "signes", "titre": "Les signes qui doivent faire consulter", "blocs": [("html",
        "<p>Consultez un médecin ORL si l'un de ces signes dure plus de 3 semaines :</p>"
        "<ul>"
        "<li>une plaie ou une tache dans la bouche qui ne guérit pas ;</li>"
        "<li>une voix enrouée ;</li>"
        "<li>une gêne ou une douleur pour avaler, une douleur d'oreille d'un seul côté ;</li>"
        "<li>une <a href=\"ganglion-gonfle-cancer-casablanca\">boule dans le cou</a> ;</li>"
        "<li>un nez bouché d'un seul côté ou des saignements de nez répétés.</li>"
        "</ul>"
        "<p>Le tabac et l'alcool sont les principaux facteurs de risque, surtout associés.</p>")]}],
    role="Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Pour les cancers ORL, elle "
         "réalise la radiothérapie et prescrit les traitements médicaux (chimiothérapie, immunothérapie, thérapie "
         "ciblée), en lien avec votre chirurgien ORL. Elle organise avec vous le suivi dentaire et nutritionnel, "
         "essentiel pendant le traitement.",
    faq=[
        ("Quels signes doivent faire penser à un cancer ORL ?",
         "Une plaie de la bouche qui ne guérit pas, une voix enrouée, une gêne pour avaler ou une boule dans le cou qui "
         "durent plus de 3 semaines."),
        ("Le tabac et l'alcool sont-ils en cause ?",
         "Oui, ce sont les principaux facteurs de risque, et leur association multiplie le risque. Le HPV et le virus "
         "EBV sont en cause dans certains cancers de la gorge et du cavum."),
        ("Pourquoi voir le dentiste avant la radiothérapie ?",
         "Pour soigner les dents abîmées avant le traitement et limiter les complications, car la radiothérapie peut "
         "rendre la bouche plus sèche et fragile."),
        ("Vais-je pouvoir manger et parler normalement ?",
         "Le plus souvent oui après le traitement. Pendant le traitement, l'alimentation peut être difficile : un suivi nutritionnel "
         "est organisé."),
        ("Le cancer de la thyroïde est-il grave ?",
         "Dans la grande majorité des cas, il est de très bon pronostic."),
    ],
    description="Cancers ORL à Casablanca : bouche, oropharynx, larynx, cavum, thyroïde. Signes d'alerte, guides "
                "patients et prise en charge par le Dr Rita Bentahila.",
)

# Sections ajoutées avant « Le rôle du Dr Bentahila » (audit contenu, décembre 2026) ; l'ordre publié est
# fixé par scripts/seo/contenu/p46_ordre_sections_hubs.py
from _enrichissement_hubs import sections_fr  # noqa: E402

_i = next(i for i, s in enumerate(CONTENT["sections"]) if s["id"] == "role")
CONTENT["sections"][_i:_i] = sections_fr(CONTENT["fichier"])
