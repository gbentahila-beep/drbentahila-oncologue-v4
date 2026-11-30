"""Nouvelle page : Marocains du monde (MRE) — se faire soigner du cancer à Casablanca (demande du 30/11/2026).
Le contenu MRE du hub « Patients internationaux » est déplacé et développé ici ; le hub ne garde que le tronc commun et
oriente vers deux guides : MRE (cette page) et patients d'Afrique.
Règles : aucun avis à distance ; consultation à Casablanca ; pas de paiement de consultation ; assurance étrangère :
renvoi vers la caisse du patient, sans affirmer de remboursement. Durées identiques au hub et aux guides voisins."""
import sys
sys.path.insert(0, "scripts/seo")
from nouvelle_page import ecrire_page  # noqa: E402

P = {
    "slug": "marocains-du-monde-cancer-casablanca",
    "date": "2026-11-30",
    "titre": "MRE : se faire soigner du cancer à Casablanca",
    "description": "Vous vivez en France, en Belgique, en Espagne ou au Canada ? Deuxième avis, traitement ou soins d'un parent "
                   "à Casablanca : étapes, assurance, suivi.",
    "ariane": [("Accueil", "/"), ("Patients internationaux", "patients-internationaux")],
    "ariane_courant": "Marocains du monde (MRE)",
    "surtitre": "Marocains du monde",
    "h1": "Marocains du monde (MRE) : se faire soigner du cancer à Casablanca",
    "chapo": "<strong>Vous vivez en France, en Belgique, en Espagne, en Italie, au Canada ou ailleurs, et vous pensez à "
             "Casablanca pour vous soigner, pour un deuxième avis ou pour un parent resté au Maroc ?</strong> Voici comment "
             "organiser la consultation, le traitement et le suivi entre les deux pays.",
    "image": {"base": "hopital-cheikh-khalifa-casablanca", "avif": True,
              "alt": "Hôpital Universitaire International Cheikh Khalifa à Casablanca, où consulte le Dr Rita Bentahila"},
    "blocs": [
        {"id": "essentiel", "court": "L'essentiel en 30 secondes", "titre": "L'essentiel en 30 secondes", "html":
            '<div class="cp-intro"><ul>'
            "<li><strong>La consultation a lieu à Casablanca</strong> : aucun avis n'est donné à distance, ni par téléphone ni "
            "par WhatsApp.</li>"
            "<li><strong>Apportez tout votre dossier</strong> : les comptes rendus rédigés en français ou en anglais sont lus "
            "directement.</li>"
            "<li><strong>Une radiothérapie ne s'interrompt pas</strong> : prévoyez toute sa durée sur place.</li>"
            "<li><strong>Au retour</strong>, un compte rendu détaillé est remis pour le médecin qui vous suit dans votre pays.</li>"
            "<li><strong>L'assurance</strong> : renseignez-vous avant le départ auprès de votre caisse ou de votre assurance.</li>"
            "</ul></div>"},
        {"id": "situations", "court": "Trois situations", "titre": "Trois situations fréquentes", "html":
            "<h3>Vous êtes suivi à l'étranger et vous voulez un deuxième avis</h3>"
            "<p>Un traitement vous a été proposé et vous voulez en parler en arabe ou en darija, près de votre famille, ou "
            "simplement avoir un autre regard. Le Dr Bentahila a été formée en France (Sorbonne Université, internat à "
            "l'Institut Gustave Roussy et à l'Institut Curie) : elle connaît la façon dont les dossiers sont présentés en Europe. "
            'Voir <a href="second-avis-cancer-maroc">le deuxième avis</a>.</p>'
            "<h3>Vous voulez être traité au Maroc</h3>"
            "<p>Pour être entouré de vos proches pendant le traitement, ou parce que vous rentrez vous installer au Maroc. Le "
            "traitement est organisé à l'Hôpital Universitaire International Cheikh Khalifa ou à l'Hôpital Général de "
            "Casablanca, et le suivi est coordonné avec votre médecin à l'étranger si vous y repartez.</p>"
            "<h3>Vous organisez les soins d'un parent qui vit au Maroc</h3>"
            "<p>C'est l'une des situations les plus fréquentes : un père ou une mère malade au Maroc, des enfants installés en "
            'Europe ou au Canada. Voir plus bas <a href="#parent">comment vous impliquer</a>.</p>'},
        {"id": "preparer", "court": "Préparer la consultation", "titre": "Préparer la consultation", "html":
            "<ol><li><strong>Le rendez-vous</strong> : par téléphone, WhatsApp ou <a href=\"contact\">formulaire</a>. Indiquez vos "
            "dates de séjour : le secrétariat vous propose une date et vous donne la liste des documents à apporter.</li>"
            "<li><strong>Le dossier</strong> : comptes rendus de biopsie, d'opération et d'imagerie, les images elles-mêmes (CD ou "
            "clé USB), les dernières prises de sang et la liste de vos médicaments. Les documents en français ou en anglais sont "
            "lus directement ; pour une autre langue, apportez si possible une traduction.</li>"
            "<li><strong>Les examens manquants</strong> peuvent être faits à Casablanca, pendant votre séjour.</li></ol>"
            "<p>Un symptôme vous inquiète ? N'attendez pas les vacances : consultez d'abord votre médecin dans votre pays, puis "
            "venez avec les résultats de vos examens.</p>"},
        {"id": "traitement", "court": "Se traiter au Maroc", "titre": "Se faire traiter au Maroc : combien de temps prévoir ?",
         "html":
            '<div class="tbl-wrap"><table class="empile"><thead><tr><th>Situation</th><th>Durée habituelle sur place</th></tr>'
            "</thead><tbody>"
            '<tr><td data-label="Situation">Consultation et avis, avec examens complémentaires</td>'
            '<td data-label="Durée habituelle sur place">Quelques jours</td></tr>'
            '<tr><td data-label="Situation">Radiothérapie seule</td><td data-label="Durée habituelle sur place">D\'une à six '
            "semaines selon le cancer</td></tr>"
            '<tr><td data-label="Situation">Radiothérapie associée à une chimiothérapie</td>'
            '<td data-label="Durée habituelle sur place">Souvent six à huit semaines</td></tr>'
            '<tr><td data-label="Situation">Radiothérapie stéréotaxique</td><td data-label="Durée habituelle sur place">Une à '
            "deux semaines</td></tr>"
            '<tr><td data-label="Situation">Chimiothérapie</td><td data-label="Durée habituelle sur place">Selon le protocole : '
            "parfois une partie des cures peut se faire dans votre pays</td></tr></tbody></table></div>"
            "<p>Une radiothérapie se fait <strong>sans interruption</strong>, du lundi au vendredi : ne la commencez pas si vous "
            "devez repartir avant la fin. La durée exacte vous est indiquée dès la consultation, ce qui permet d'organiser votre "
            "congé ou votre arrêt de travail.</p>"},
        {"id": "parent", "court": "Un parent au Maroc", "titre": "Vous organisez les soins d'un parent au Maroc", "html":
            "<ul><li><strong>Venez à la consultation</strong> si vous le pouvez, ou demandez à un proche sur place de "
            "l'accompagner : avec l'accord de votre parent, vous pouvez y assister, poser vos questions et repartir avec le "
            "plan de traitement.</li>"
            "<li><strong>Rassemblez son dossier</strong> avant le rendez-vous : comptes rendus, images, ordonnances.</li>"
            "<li><strong>La prise en charge</strong> passe par sa caisse marocaine (CNSS qui gère l'AMO, CNOPS, FAR ou mutuelle "
            "privée) : une demande d'accord préalable est envoyée avant la radiothérapie ou la chimiothérapie, et la "
            "reconnaissance en affection de longue durée (ALD) réduit la part restant à sa charge.</li>"
            "<li><strong>Les informations médicales</strong> sont données en consultation, pas par téléphone : cela protège "
            "votre parent et garantit que chaque décision est prise avec tout le dossier.</li></ul>"},
        {"id": "assurance", "court": "Assurance", "titre": "Vous êtes assuré à l'étranger", "html":
            "<p>La prise en charge de soins programmés au Maroc dépend de votre caisse ou de votre assurance (sécurité sociale, "
            "mutuelle, assurance privée). Certaines demandent une autorisation <strong>avant le départ</strong> : renseignez-vous "
            "auprès d'elles avant de venir, et demandez quels documents elles exigent.</p>"
            "<p>Une estimation écrite vous est remise avant le début du traitement, ainsi que les comptes rendus nécessaires. Si "
            "vous êtes aussi affilié à une caisse marocaine, la demande d'accord préalable se fait comme pour tout patient. Voir "
            '<a href="radiotherapie-prix-maroc-casablanca">le coût de la radiothérapie</a> et '
            '<a href="prix-chimiotherapie-casablanca-maroc">de la chimiothérapie</a>.</p>'},
        {"id": "retour", "court": "Le suivi au retour", "titre": "Le suivi au retour dans votre pays", "html":
            "<ul><li>un <strong>compte rendu détaillé</strong> du traitement est remis pour le médecin qui vous suit ;</li>"
            "<li>les examens de contrôle peuvent souvent être faits dans votre pays, au rythme prévu ;</li>"
            "<li>vous pouvez aussi revenir en consultation de suivi à Casablanca, lors d'un prochain séjour.</li></ul>"
            '<div class="cta-medical"><div><div>Vous préparez un séjour au Maroc ?</div><div>Le secrétariat du Dr Rita Bentahila '
            'vous propose une date de consultation à Casablanca et la liste des documents à apporter.</div></div><a href="contact">'
            "Prendre rendez-vous →</a></div>"},
    ],
    "prise_en_charge":
        "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Formée à Paris et à Lausanne, elle "
        "reçoit des patients et des familles venant de l'étranger, en français, en arabe ou en anglais.</p><ul>"
        "<li><strong>Où :</strong> à l'Hôpital Universitaire International Cheikh Khalifa (Hay Hassani) et à l'Hôpital Général de "
        "Casablanca (Sidi Bernoussi), du lundi au vendredi, sur rendez-vous.</li>"
        "<li><strong>Avant de venir :</strong> le secrétariat vous donne la liste des documents à apporter.</li>"
        "<li><strong>Après :</strong> un compte rendu détaillé est remis pour votre médecin.</li></ul>",
    "faq": [
        ("Je vis en France : puis-je me faire soigner à Casablanca ?",
         "Oui. La première consultation a lieu à Casablanca, avec votre dossier complet : le Dr Bentahila vous propose un plan de "
         "traitement et sa durée. Un compte rendu est remis pour le médecin qui vous suit en France."),
        ("Puis-je envoyer mon dossier avant de venir pour avoir un avis ?",
         "Non. Aucun avis médical n'est donné à distance, ni par téléphone ni par WhatsApp. Le secrétariat vous donne un rendez-vous "
         "à Casablanca et la liste des documents à apporter."),
        ("Peut-on faire une radiothérapie pendant les vacances au Maroc ?",
         "Seulement si toute la durée du traitement tient dans votre séjour : une radiothérapie se fait sans interruption, d'une à "
         "deux semaines pour une stéréotaxie à plusieurs semaines pour une radiothérapie classique."),
        ("Mon assurance française ou belge prend-elle en charge les soins au Maroc ?",
         "Cela dépend de votre caisse ou de votre assurance. Certaines demandent une autorisation avant le départ : renseignez-vous "
         "auprès d'elles avant de venir. Une estimation écrite vous est remise avant le début du traitement."),
        ("Puis-je assister à la consultation de mon père ou de ma mère ?",
         "Oui, avec son accord. C'est même conseillé : vous pourrez poser vos questions et repartir avec le plan de traitement."),
        ("Le suivi peut-il se faire dans mon pays ?",
         "Oui, le plus souvent. Un compte rendu détaillé est remis pour votre médecin, et les examens de contrôle peuvent souvent "
         "être faits dans votre pays."),
    ],
    "lexique": [
        ("MRE", "Marocains résidant à l'étranger, aussi appelés Marocains du monde"),
        ("Deuxième avis", "relecture complète d'un dossier par un autre spécialiste avant de décider d'un traitement"),
        ("Accord préalable", "accord demandé à la caisse avant le début d'un traitement, pour sa prise en charge"),
        ("ALD", "affection de longue durée : reconnaissance qui réduit la part restant à la charge du patient"),
        ("Soins programmés", "soins prévus à l'avance dans un autre pays, par opposition aux soins urgents"),
    ],
    "sources": [
        ("CLEISS — Centre des liaisons européennes et internationales de sécurité sociale : conventions bilatérales, dont celle "
         "entre la France et le Maroc",
         "indique quelles règles de sécurité sociale s'appliquent entre les deux pays ; votre caisse vous dit ce qui vaut pour vous."),
        ("Assurance maladie (ameli.fr) — Soins programmés à l'étranger",
         "rappelle qu'une autorisation peut être demandée avant de partir se soigner à l'étranger."),
    ],
    "sujet": {"@type": "MedicalCondition", "name": "Cancer", "alternateName": "Tumeur maligne"},
    "precedent": ("Patients internationaux", "patients-internationaux"),
    "suivant": ("Deuxième avis", "second-avis-cancer-maroc"),
    "liees": [("Hub", "Patients internationaux", "patients-internationaux"),
              ("Avis", "Deuxième avis", "second-avis-cancer-maroc"),
              ("Guide", "Guide pratique du voyage", "traitement-cancer-maroc"),
              ("Article", "Consultation d'oncologie", "quand-consulter-oncologue-casablanca"),
              ("Prise en charge", "Coût de la radiothérapie", "radiotherapie-prix-maroc-casablanca"),
              ("Contact", "Contact et accès", "contact")],
}

if __name__ == "__main__":
    ecrire_page("curietherapie-casablanca.html", P)
