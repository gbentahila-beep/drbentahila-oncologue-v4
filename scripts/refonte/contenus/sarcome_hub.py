# Modèle D — page carrefour.
from _modele_d import page_d

CONTENT = page_d(
    fichier="sarcome-casablanca.html",
    titre_grille="Choisissez votre type de sarcome",
    intro="Les <strong>sarcomes</strong> sont des cancers rares qui naissent des tissus de soutien : graisse, muscles, "
          "os, cartilage. Il en existe de nombreux types, chacun avec ses traitements. Choisissez ci-dessous celui qui "
          "vous concerne pour accéder au guide patient dédié.",
    cartes=[
        ("liposarcome-casablanca", "Liposarcome",
         "Le sarcome des tissus mous le plus fréquent, né de la graisse, souvent dans la cuisse ou le ventre."),
        ("osteosarcome-casablanca", "Ostéosarcome",
         "Cancer de l'os qui touche surtout l'adolescent et le jeune adulte."),
        ("chondrosarcome-casablanca", "Chondrosarcome",
         "Cancer du cartilage, surtout chez l'adulte, traité avant tout par chirurgie."),
        ("sarcome-ewing-casablanca", "Sarcome d'Ewing",
         "Touche surtout l'enfant et le jeune adulte. Il associe plusieurs traitements."),
        ("sarcome-uterin-casablanca", "Sarcome de l'utérus",
         "Une tumeur rare du muscle de l'utérus."),
    ],
    avant=[{"id": "signes", "titre": "Les signes qui doivent faire consulter", "blocs": [("html",
        "<ul>"
        "<li>une boule sous la peau ou dans un muscle qui grossit, surtout si elle mesure plus de 5 cm ou est "
        "profonde ;</li>"
        "<li>une douleur d'un os qui persiste ou réveille la nuit, parfois avec un gonflement.</li>"
        "</ul>"
        "<p>La plupart des boules sont bénignes (lipome par exemple). Mais en cas de doute, il est important de faire "
        "une IRM et une biopsie <strong>avant toute opération</strong>, dans une équipe habituée aux sarcomes : une "
        "première chirurgie mal adaptée peut compliquer la suite.</p>")]}],
    role="Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Pour les sarcomes, elle "
         "réalise la radiothérapie, avant ou après la chirurgie, et prescrit la chimiothérapie lorsqu'elle est "
         "indiquée, en lien avec votre chirurgien orthopédiste ou viscéral.",
    faq=[
        ("Qu'est-ce qu'un sarcome ?",
         "Un cancer rare qui naît des tissus de soutien : graisse, muscle, os ou cartilage."),
        ("Une boule sous la peau est-elle un sarcome ?",
         "Rarement : la plupart sont des lipomes, bénins. Une boule qui grossit, profonde ou de plus de 5 cm doit être "
         "explorée par IRM."),
        ("Pourquoi faire une biopsie avant l'opération ?",
         "Pour connaître le type de tumeur et planifier une chirurgie adaptée dès la première fois."),
        ("Quelle est la place de la radiothérapie ?",
         "Elle est souvent associée à la chirurgie, avant ou après, pour réduire le risque de récidive au même "
         "endroit."),
        ("Les sarcomes se soignent-ils ?",
         "Oui, surtout lorsqu'ils sont traités tôt par une équipe habituée à ces tumeurs."),
    ],
    description="Sarcomes à Casablanca : liposarcome, ostéosarcome, chondrosarcome, sarcome d'Ewing, sarcome utérin. "
                "Signes, guides patients, Dr Rita Bentahila.",
)


# Sections ajoutées avant « Le rôle du Dr Bentahila » (audit SEO technique, décembre 2026)
from _enrichissement_hubs import sections_fr  # noqa: E402

_i = next(i for i, s in enumerate(CONTENT["sections"]) if s["id"] == "role")
CONTENT["sections"][_i:_i] = sections_fr(CONTENT["fichier"])
