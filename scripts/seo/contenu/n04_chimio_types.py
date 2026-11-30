"""Nouvelle page (Google Ads, nov. 2026) : les types de chimiothérapie selon le moment et le but.
Requêtes couvertes : chimiothérapie adjuvante, néo adjuvante, palliative, de confort, d'entretien, préventive, curative,
d'induction, concomitante, « la chimiothérapie est-elle obligatoire ». Aucun nom de molécule.
Place : hub Guides patients seulement (demande de l'utilisateur, 30/11/2026)."""
import sys
sys.path.insert(0, "scripts/seo")
from nouvelle_page import ecrire_page  # noqa: E402

TABLEAU = (
    '<div class="tbl-wrap"><table class="empile"><thead><tr><th>Nom</th><th>Quand ?</th><th>Dans quel but ?</th></tr></thead><tbody>'
    '<tr><td data-label="Nom">Néoadjuvante</td><td data-label="Quand ?">Avant l\'opération</td>'
    '<td data-label="Dans quel but ?">Réduire la tumeur pour mieux l\'opérer</td></tr>'
    '<tr><td data-label="Nom">Adjuvante («\u00a0préventive\u00a0»)</td><td data-label="Quand ?">Après l\'opération</td>'
    '<td data-label="Dans quel but ?">Diminuer le risque de récidive</td></tr>'
    '<tr><td data-label="Nom">Concomitante</td><td data-label="Quand ?">En même temps que la radiothérapie</td>'
    '<td data-label="Dans quel but ?">Rendre la radiothérapie plus efficace</td></tr>'
    '<tr><td data-label="Nom">Palliative</td><td data-label="Quand ?">Quand le cancer s\'est étendu</td>'
    '<td data-label="Dans quel but ?">Contrôler la maladie, soulager, préserver la qualité de vie</td></tr>'
    '<tr><td data-label="Nom">D\'entretien</td><td data-label="Quand ?">Après une première phase de traitement</td>'
    '<td data-label="Dans quel but ?">Garder le bénéfice obtenu le plus longtemps possible</td></tr>'
    "</tbody></table></div>")

P = {
    "slug": "chimiotherapie-adjuvante-neoadjuvante-palliative",
    "date": "2026-11-30",
    "titre": "Chimiothérapie adjuvante, néoadjuvante ou palliative ?",
    "description": "Chimiothérapie adjuvante, néoadjuvante, concomitante, palliative, d'entretien : à quel moment, dans quel but, "
                   "et ce que cela change pour vous.",
    "ariane": [("Accueil", "/"), ("Articles", "articles-cancer-casablanca")],
    "ariane_courant": "Les types de chimiothérapie",
    "surtitre": "Chimiothérapie",
    "h1": "Chimiothérapie adjuvante, néoadjuvante, palliative : quelles différences ?",
    "chapo": "<strong>Ces mots ne désignent pas des médicaments différents, mais le moment et le but du traitement.</strong> "
             "Une chimiothérapie peut être donnée avant une opération, après, en même temps qu'une radiothérapie, ou pour contrôler "
             "un cancer étendu. Savoir lequel vous concerne aide à comprendre ce que l'on attend de votre traitement.",
    "image": {"base": "traitement-medicaux-casablanca", "avif": True, "alt": "Les différents types de chimiothérapie expliqués"},
    "blocs": [
        {"id": "essentiel", "court": "L'essentiel en 30 secondes", "titre": "L'essentiel en 30 secondes", "html":
            '<div class="cp-intro"><ul>'
            "<li><strong>Néoadjuvante</strong> : avant l'opération, pour réduire la tumeur.</li>"
            "<li><strong>Adjuvante</strong>, parfois appelée « préventive » : après l'opération, pour diminuer le risque que le cancer "
            "revienne.</li>"
            "<li><strong>Concomitante</strong> : en même temps que la radiothérapie, pour la rendre plus efficace.</li>"
            "<li><strong>Palliative</strong> : quand le cancer s'est étendu, pour le contrôler et vivre mieux, parfois pendant des "
            "années. Ce n'est pas un traitement de fin de vie.</li>"
            "<li><strong>D'entretien</strong> : un traitement plus léger, pour garder le bénéfice obtenu.</li></ul></div>"},
        {"id": "tableau", "court": "En un coup d'œil", "titre": "Les cinq types en un coup d'œil", "html": TABLEAU},
        {"id": "neoadjuvante", "court": "Néoadjuvante", "titre": "La chimiothérapie néoadjuvante : avant l'opération", "html":
            "<p>Elle est donnée <strong>avant la chirurgie</strong>. Elle a plusieurs avantages :</p><ul>"
            "<li>réduire la taille de la tumeur, pour rendre l'opération possible ou moins étendue : par exemple, garder le sein au lieu "
            "de l'enlever ;</li>"
            "<li>traiter tôt les cellules qui auraient pu quitter la tumeur ;</li>"
            "<li>vérifier que le cancer répond au traitement : ce que montre l'analyse de la tumeur après l'opération aide à décider "
            "de la suite.</li></ul>"
            "<p>Elle est utilisée dans certains cancers du sein, de l'estomac, de l'œsophage, du rectum ou de la vessie. Pour "
            "l'estomac et l'œsophage, elle est souvent donnée avant <strong>et</strong> après l'opération : on parle de "
            "chimiothérapie périopératoire.</p>"},
        {"id": "adjuvante", "court": "Adjuvante", "titre": "La chimiothérapie adjuvante : après l'opération", "html":
            "<p>Même quand la tumeur a été entièrement enlevée, des cellules cancéreuses invisibles aux examens peuvent rester dans le "
            "corps. La chimiothérapie <strong>adjuvante</strong>, donnée après l'opération, a pour but de les détruire et de "
            "<strong>diminuer le risque de récidive</strong>. C'est ce que l'on appelle couramment la « chimio préventive ».</p>"
            "<p>Elle est proposée quand ce risque est suffisant : selon la taille de la tumeur, l'atteinte des ganglions et les "
            "caractéristiques du cancer. Elle concerne par exemple certains cancers du côlon, du sein, du poumon, de l'estomac, du "
            "pancréas ou de l'ovaire. Elle dure le plus souvent <strong>trois à six mois</strong> et commence en général quelques "
            "semaines après l'opération, une fois la cicatrisation faite.</p>"
            "<p>Quand le bénéfice attendu est faible, elle n'est pas proposée : la surveillance seule est alors le bon choix.</p>"},
        {"id": "concomitante", "court": "Avec la radiothérapie", "titre": "La chimiothérapie concomitante : avec la radiothérapie",
         "html":
            "<p>Donnée <strong>pendant</strong> la radiothérapie, souvent à dose plus faible, elle rend les cellules cancéreuses plus "
            "sensibles aux rayons. On parle de radio-chimiothérapie. C'est le traitement de référence de nombreux cancers du col de "
            "l'utérus, de la tête et du cou (ORL), du rectum, de l'œsophage, de certains cancers du poumon et du glioblastome.</p>"
            "<p>Le rythme dépend du protocole : par exemple une perfusion par semaine, ou toutes les trois semaines, pendant les "
            "semaines de radiothérapie. Les effets secondaires des deux traitements peuvent s'additionner : ils sont surveillés chaque "
            'semaine. Voir aussi <a href="radiotherapie-vs-chimiotherapie-casablanca">radiothérapie ou chimiothérapie : quelle '
            "différence ?</a></p>"
            "<p>Dans certains cancers ORL, dont le cancer du cavum, une chimiothérapie dite <strong>d'induction</strong> peut être "
            "donnée avant la radio-chimiothérapie, pour réduire la tumeur dès le départ.</p>"},
        {"id": "palliative", "court": "Palliative", "titre": "La chimiothérapie palliative : contrôler la maladie et vivre mieux",
         "html":
            "<p>Quand le cancer s'est étendu à d'autres organes et qu'il ne peut pas être guéri, la chimiothérapie a pour but de "
            "<strong>le contrôler</strong> : ralentir ou faire régresser la maladie, soulager les symptômes et prolonger la vie, en "
            "préservant au mieux sa qualité.</p>"
            "<p><strong>Palliative ne veut pas dire fin de vie.</strong> Certaines personnes vivent des mois ou des années avec ce "
            "traitement, en gardant leurs activités. Il est adapté à votre forme : la dose, le rythme et les pauses sont discutés pour "
            "que le traitement reste supportable.</p>"
            "<p>L'expression « chimiothérapie de confort » est parfois utilisée pour un traitement plus léger, dont le but principal "
            "est de soulager. Quand un traitement n'apporte plus de bénéfice, l'arrêter peut aussi être la meilleure décision : les "
            "soins de support (douleur, nutrition, soutien) continuent toujours.</p>"},
        {"id": "entretien", "court": "D'entretien", "titre": "La chimiothérapie d'entretien", "html":
            "<p>Après une première phase de traitement qui a bien fonctionné, un traitement <strong>plus léger</strong> peut être "
            "poursuivi pour garder ce résultat le plus longtemps possible. C'est le cas dans certains cancers du poumon, de l'ovaire "
            "ou du côlon. Il peut s'agir d'une chimiothérapie allégée ou d'une "
            '<a href="therapies-ciblees-casablanca">thérapie ciblée</a>. Il se poursuit tant qu\'il est efficace et bien toléré.</p>'},
        {"id": "obligatoire", "court": "Est-elle obligatoire ?", "titre": "La chimiothérapie est-elle obligatoire ?", "html":
            "<p>Non. Aucun traitement n'est imposé : il vous est <strong>proposé</strong>, après une discussion entre les médecins "
            "qui vous suivent (chirurgien, oncologue, radiothérapeute). Pour décider, on met en balance le bénéfice attendu, qui "
            "dépend de votre cancer, et les effets secondaires possibles, qui dépendent aussi de votre âge et de votre santé.</p>"
            "<p>Posez toutes vos questions : que gagne-t-on avec ce traitement ? Que se passe-t-il sans lui ? Combien de temps "
            'dure-t-il ? Vous pouvez aussi demander un <a href="second-avis-cancer-maroc">deuxième avis</a> avant de décider.</p>'
            '<div class="cta-medical"><div><div>Une chimiothérapie vous a été proposée ?</div><div>Le Dr Rita Bentahila vous explique '
            'son but, son déroulement et ses alternatives, en consultation à Casablanca.</div></div><a href="contact">Prendre '
            "rendez-vous →</a></div>"},
    ],
    "prise_en_charge":
        "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle prescrit et suit les traitements "
        "médicaux du cancer, dont la chimiothérapie, et réalise la radiothérapie : quand les deux sont associés, vous gardez le même "
        "médecin.</p><ul>"
        "<li><strong>Où :</strong> à l'Hôpital Universitaire International Cheikh Khalifa (Hay Hassani) et à l'Hôpital Général de "
        "Casablanca (Sidi Bernoussi).</li>"
        "<li><strong>Prise en charge :</strong> une demande d'accord préalable est envoyée à votre caisse (CNSS qui gère l'AMO, "
        "CNOPS, FAR ou mutuelle privée) avant le début de la chimiothérapie. La reconnaissance en affection de longue durée (ALD) "
        'réduit fortement la part restant à votre charge. Voir <a href="prix-chimiotherapie-casablanca-maroc">le coût de la '
        "chimiothérapie</a>.</li>"
        "<li><strong>À apporter :</strong> comptes rendus d'opération et d'anatomopathologie, imagerie, prises de sang récentes.</li></ul>",
    "faq": [
        ("Quelle est la différence entre chimiothérapie adjuvante et néoadjuvante ?",
         "La néoadjuvante est donnée avant l'opération, pour réduire la tumeur. L'adjuvante est donnée après, pour diminuer le "
         "risque de récidive."),
        ("Qu'est-ce qu'une chimiothérapie préventive ?",
         "C'est le nom courant de la chimiothérapie adjuvante : donnée après l'opération, elle cherche à détruire les cellules "
         "cancéreuses invisibles qui pourraient rester, pour diminuer le risque que le cancer revienne."),
        ("Chimiothérapie palliative veut-elle dire fin de vie ?",
         "Non. Elle sert à contrôler un cancer qui s'est étendu, à soulager les symptômes et à prolonger la vie. Certaines personnes "
         "vivent des mois ou des années avec ce traitement."),
        ("Combien de temps dure une chimiothérapie adjuvante ?",
         "Le plus souvent trois à six mois, selon le cancer et le protocole. Elle commence en général quelques semaines après "
         "l'opération."),
        ("La chimiothérapie est-elle obligatoire ?",
         "Non. Elle vous est proposée après une discussion entre vos médecins, en mettant en balance le bénéfice attendu et les "
         "effets secondaires. La décision se prend avec vous ; un deuxième avis est possible."),
        ("Qu'est-ce qu'une chimiothérapie concomitante ?",
         "Une chimiothérapie donnée en même temps que la radiothérapie, pour la rendre plus efficace. C'est le traitement de "
         "référence de nombreux cancers du col de l'utérus, ORL ou du rectum."),
    ],
    "lexique": [
        ("Néoadjuvant", "donné avant le traitement principal, le plus souvent la chirurgie"),
        ("Adjuvant", "donné après le traitement principal, pour diminuer le risque de récidive"),
        ("Concomitant", "donné en même temps qu'un autre traitement, ici la radiothérapie"),
        ("Palliatif", "qui vise à contrôler la maladie et à soulager, quand la guérison n'est pas possible"),
        ("Récidive", "retour du cancer après un traitement"),
        ("Périopératoire", "donné avant et après l'opération"),
    ],
    "sources": [
        ("ESMO — Recommandations de pratique clinique (cancers du sein, du côlon, du rectum, de l'estomac, du poumon)",
         "définissent pour chaque cancer quand une chimiothérapie avant ou après l'opération apporte un bénéfice."),
        ("Institut national du cancer (INCa) — Comprendre la chimiothérapie, guide patients",
         "décrit les différents moments et objectifs de la chimiothérapie."),
        ("Ferrell BR et al. Integration of palliative care into standard oncology care : ASCO clinical practice guideline update. "
         "J Clin Oncol 2017",
         "recommande d'associer tôt les soins de support au traitement d'un cancer avancé."),
    ],
    "sujet": {"@type": "MedicalTherapy", "name": "Chimiothérapie",
              "alternateName": ["Chimiothérapie adjuvante", "Chimiothérapie néoadjuvante", "Chimiothérapie palliative",
                                "Chimiothérapie concomitante", "Chimiothérapie d'entretien"]},
    "precedent": ("Chimiothérapie", "chimiotherapie-casablanca"),
    "suivant": ("Effets secondaires de la chimiothérapie", "effets-secondaires-chimiotherapie-casablanca"),
    "liees": [("Traitement", "Chimiothérapie", "chimiotherapie-casablanca"),
              ("Article", "Radiothérapie ou chimiothérapie", "radiotherapie-vs-chimiotherapie-casablanca"),
              ("Article", "Effets secondaires de la chimiothérapie", "effets-secondaires-chimiotherapie-casablanca"),
              ("Article", "Travailler pendant une chimiothérapie", "travailler-pendant-chimiotherapie-casablanca"),
              ("Prise en charge", "Coût de la chimiothérapie", "prix-chimiotherapie-casablanca-maroc"),
              ("Avis", "Deuxième avis", "second-avis-cancer-maroc")],
}

if __name__ == "__main__":
    ecrire_page("curietherapie-casablanca.html", P)
