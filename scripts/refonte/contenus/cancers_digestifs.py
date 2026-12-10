# Page pilote — Modèle D (page carrefour)
def carte(href, titre, texte):
    return (f'<a class=subtype-card href={href}><span class=subtype-card-t>{titre}</span>'
            f'<span class=subtype-card-d>{texte}</span><span class=subtype-card-cta>En savoir plus</span></a>')


CONTENT = {
    "fichier": "cancers-digestifs-casablanca.html",
    "fin": r"<div class=pnrow>",
    "sommaire": [],
    "reponse": (
        "<p style=\"margin:0;\">Les <strong>cancers digestifs</strong> touchent le côlon, le rectum, l'estomac, "
        "l'œsophage, le foie ou le pancréas. Chacun a ses propres examens et traitements. Choisissez ci-dessous la "
        "localisation qui vous concerne pour accéder au guide patient dédié.</p>"
    ),
    "sections": [
        {
            "id": "localisations",
            "titre": "Choisissez votre localisation",
            "blocs": [
                ("html",
                 "<div class=subtype-grid>"
                 + carte("cancer-colon-casablanca", "Cancer du côlon",
                         "Le plus fréquent des cancers digestifs. Il se soigne d'autant mieux qu'il est découvert tôt.")
                 + carte("cancer-rectum-casablanca", "Cancer du rectum",
                         "La radiothérapie y tient souvent une place importante, avant la chirurgie.")
                 + carte("cancer-estomac-casablanca", "Cancer de l'estomac",
                         "Encore fréquent au Maroc, souvent favorisé par une bactérie de l'estomac (Helicobacter pylori).")
                 + carte("cancer-oesophage-casablanca", "Cancer de l'œsophage",
                         "Favorisé par le tabac, l'alcool ou un reflux ancien. Premier signe : une gêne pour avaler.")
                 + carte("cancer-foie-casablanca", "Cancer du foie",
                         "Souvent lié à une hépatite B ou C, ou à une cirrhose. Plusieurs traitements possibles.")
                 + carte("cancer-pancreas-casablanca", "Cancer du pancréas",
                         "Plus rare, souvent découvert tardivement. Il demande une prise en charge rapide.")
                 + "</div>"),
                ("cta", {"titre": "Vous ne savez pas par où commencer ?",
                         "texte": "Le Dr Rita Bentahila peut relire votre dossier en consultation à Casablanca et vous "
                                  "orienter."}),
            ],
        },
        {
            "id": "role",
            "titre": "Le rôle du Dr Bentahila",
            "blocs": [
                ("html",
                 "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Pour les cancers "
                 "digestifs, elle prescrit les traitements médicaux (chimiothérapie, immunothérapie, thérapie ciblée) et "
                 "la radiothérapie lorsqu'elle est utile. Elle travaille en lien avec votre gastro-entérologue, votre "
                 "chirurgien et votre hépatologue. <a href=\"a-propos-casablanca\">En savoir plus sur son "
                 "parcours →</a></p>"
                 "<p>Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa (Casablanca) et à "
                 "l'Hôpital Général de Casablanca (Sidi Bernoussi). Le cancer est reconnu comme affection de longue "
                 "durée (ALD) : AMO, CNSS, CNOPS et mutuelles couvrent une grande partie des soins.</p>"),
            ],
        },
    ],
    "description": "Cancers digestifs à Casablanca : côlon, rectum, estomac, œsophage, foie, pancréas. Guides patients "
                   "et prise en charge par le Dr Rita Bentahila.",
    "valide_le": ("novembre 2026", "2026-11-28"),
    "faq_titre": "Questions fréquentes",
    "faq": [
        ("Quels signes doivent faire penser à un cancer digestif ?",
         "Du sang dans les selles, un changement durable du transit, des douleurs du ventre qui persistent, une gêne "
         "pour avaler, une perte de poids inexpliquée ou une jaunisse. Ces signes ont souvent une autre cause, mais ils "
         "justifient de consulter un gastro-entérologue."),
        ("Existe-t-il un dépistage du cancer du côlon ?",
         "Oui. À partir de 50 ans, un test de recherche de sang dans les selles est recommandé. En cas de test positif "
         "ou d'antécédents familiaux, une coloscopie est proposée. Parlez-en à votre médecin traitant."),
        ("Les cancers digestifs sont-ils héréditaires ?",
         "Rarement. Une petite partie des cancers du côlon et du rectum est liée à une prédisposition familiale. En cas "
         "de plusieurs cancers dans la famille, une consultation de génétique peut être proposée."),
        ("Vais-je avoir une poche (stomie) ?",
         "Pas forcément. La plupart des patients n'en ont pas, ou seulement de façon temporaire. Cela dépend surtout de "
         "la position de la tumeur dans le rectum."),
        ("Comment se faire soigner à Casablanca ?",
         "Prenez rendez-vous avec votre dossier complet : comptes-rendus d'endoscopie et de biopsie, imageries, bilans "
         "sanguins. Le traitement vous est ensuite expliqué et organisé avec vous."),
    ],
}


# Sections ajoutées avant « Le rôle du Dr Bentahila » (audit SEO technique, décembre 2026)
from _enrichissement_hubs import sections_fr  # noqa: E402

_i = next(i for i, s in enumerate(CONTENT["sections"]) if s["id"] == "role")
CONTENT["sections"][_i:_i] = sections_fr(CONTENT["fichier"])
