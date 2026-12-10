"""Nouvelle page (priorité 3, déc. 2026) : Ramadan et traitement du cancer (jeûner ou non selon le traitement).
Requêtes couvertes : ramadan et cancer, jeûner pendant une chimiothérapie, jeûne et radiothérapie, hormonothérapie ramadan,
peut-on faire le ramadan avec un cancer.
Cohérent avec les FAQ existantes (cancer du sein, alimentation pendant la radiothérapie) : radiothérapie seule, jeûne parfois
possible ; chimiothérapie ou fatigue importante, en général déconseillé ; en parler avant le Ramadan."""
import sys
sys.path.insert(0, "scripts/seo")
from nouvelle_page import ecrire_page  # noqa: E402

P = {
    "slug": "ramadan-traitement-cancer-casablanca",
    "date": "2026-12-10",
    "mois": "décembre 2026",
    "titre": "Ramadan et cancer : peut-on jeûner pendant le traitement ?",
    "description": "Ramadan et cancer : jeûner ou non selon le traitement (chimiothérapie, radiothérapie, hormonothérapie), "
                   "horaires des médicaments, signes d'alerte.",
    "ariane": [("Accueil", "/"), ("Articles", "articles-cancer-casablanca")],
    "ariane_courant": "Ramadan et traitement du cancer",
    "surtitre": "Guide patient",
    "h1": "Ramadan et traitement du cancer : jeûner ou pas ?",
    "chapo": "<strong>Le Ramadan approche et vous êtes en traitement : pouvez-vous jeûner ?</strong> La réponse dépend du "
             "traitement, de son calendrier et de votre état général. Voici ce qui est en général possible, ce qui est "
             "déconseillé, et comment en parler avec votre médecin avant le premier jour.",
    "image": {"base": "ramadan-traitement-cancer-casablanca", "avif": True,
              "alt": "Lanterne et croissant du Ramadan au coucher du soleil"},
    "blocs": [
        {"id": "essentiel", "court": "L'essentiel en 30 secondes", "titre": "L'essentiel en 30 secondes", "html":
            '<div class="cp-intro"><ul>'
            "<li><strong>Parlez-en avant le Ramadan</strong> : la décision se prend avec votre médecin, selon votre traitement "
            "et votre état de santé.</li>"
            "<li><strong>Pendant une chimiothérapie</strong>, le jeûne est en général déconseillé, surtout les jours de cure et "
            "les jours qui suivent.</li>"
            "<li><strong>Pendant une radiothérapie seule</strong>, il est parfois possible si vous mangez et buvez bien et si "
            "la zone traitée ne gêne pas l'alimentation.</li>"
            "<li><strong>Une hormonothérapie en comprimés</strong> se prend le plus souvent sans difficulté au ftour ou au "
            "shour, toujours à la même heure.</li>"
            "<li><strong>N'arrêtez jamais un traitement et ne changez pas les horaires</strong> de vos médicaments sans avis "
            "médical.</li>"
            "</ul></div>"},
        {"id": "selon-traitement", "court": "Selon votre traitement", "titre": "Jeûner ou non : cela dépend du traitement",
         "html":
            "<p>Il n'existe pas de réponse unique : la même personne peut parfois jeûner certains jours et pas d'autres. "
            "Voici les situations les plus fréquentes :</p><ul>"
            '<li><strong>Chimiothérapie par perfusion</strong> : le jeûne est en général déconseillé. Les nausées, la fatigue '
            "et le risque de déshydratation sont plus importants, certains médicaments demandent de bien boire pour protéger "
            "les reins, et les défenses contre les infections peuvent baisser. Voir <a "
            'href="effets-secondaires-chimiotherapie-casablanca">les effets secondaires de la chimiothérapie</a>.</li>'
            "<li><strong>Chimiothérapie ou thérapie ciblée en comprimés</strong> : certains comprimés se prennent pendant un "
            "repas, d'autres à jeun, d'autres deux fois par jour à heures fixes. Le jeûne n'est envisageable que si votre "
            "médecin confirme que les prises peuvent être placées au ftour et au shour.</li>"
            "<li><strong>Radiothérapie seule</strong> : le jeûne est parfois possible si vous allez bien. Il est déconseillé "
            "quand la zone traitée gêne l'alimentation (bouche, gorge, œsophage), en cas de diarrhée lors d'une "
            "radiothérapie du ventre ou du bassin, ou quand une chimiothérapie est donnée en même temps. Voir <a "
            'href="radiotherapie-alimentation-casablanca">l\'alimentation pendant la radiothérapie</a>.</li>'
            '<li><strong>Hormonothérapie en comprimés</strong> (par exemple pour un cancer du sein ou de la prostate) : '
            "une prise par jour, le plus souvent compatible avec le jeûne, au ftour ou au shour. Voir <a "
            'href="hormonotherapie-casablanca">l\'hormonothérapie</a>.</li>'
            '<li><strong>Immunothérapie</strong> : à discuter au cas par cas, selon la date des perfusions et la façon dont '
            "vous les supportez.</li>"
            "<li><strong>Après les traitements, en surveillance</strong> : le jeûne est souvent possible si vous allez bien, "
            "après avis de votre médecin.</li></ul>"},
        {"id": "deconseille", "court": "Quand ne pas jeûner", "titre": "Les situations où il vaut mieux ne pas jeûner",
         "html":
            "<ul><li>une chimiothérapie en cours, surtout les jours de cure et la semaine qui suit ;</li>"
            "<li>des globules blancs bas, ou une fièvre récente ;</li>"
            '<li>une perte de poids pendant le traitement, ou des difficultés à manger (voir <a '
            'href="perte-poids-cancer-casablanca">la perte de poids</a>) ;</li>'
            "<li>des vomissements, une diarrhée ou des aphtes douloureux dans la bouche ;</li>"
            "<li>des reins fragiles, un diabète (surtout sous insuline ou avec de la cortisone), une maladie du cœur ;</li>"
            "<li>des médicaments contre la douleur à prendre à heures fixes dans la journée ;</li>"
            "<li>une opération récente ou une grande fatigue.</li></ul>"
            "<p>Dans ces situations, le jeûne peut aggraver les effets du traitement et obliger à le décaler : protéger votre "
            "traitement passe d'abord.</p>"},
        {"id": "preparer", "court": "Bien préparer le jeûne", "titre": "Si votre médecin vous autorise à jeûner", "html":
            "<ul><li><strong>Faites le point avant le premier jour</strong> : apportez la liste de vos médicaments et "
            "décidez ensemble à quelle heure prendre chacun (au ftour ou au shour). Ne modifiez rien seul.</li>"
            "<li><strong>Buvez régulièrement</strong> de l'eau entre le ftour et le shour, par petites quantités, plutôt que "
            "beaucoup d'un coup.</li>"
            "<li><strong>Ne sautez pas le shour</strong> : un repas avec des protéines (œufs, lben, fromage, légumineuses) et "
            "des féculents aide à tenir la journée.</li>"
            "<li><strong>Au ftour</strong>, commencez doucement (eau, dattes, harira), puis un repas équilibré. Limitez les "
            "fritures et les pâtisseries très sucrées, qui donnent soif et peuvent aggraver les nausées.</li>"
            "<li><strong>Surveillez votre poids</strong> : si vous en perdez, signalez-le, le jeûne n'est peut-être pas "
            "adapté.</li>"
            "<li><strong>Reposez-vous</strong> pendant les heures chaudes et évitez les efforts intenses en fin de "
            "journée.</li></ul>"},
        {"id": "rompre", "court": "Quand rompre le jeûne", "titre": "Les signes qui imposent de rompre le jeûne", "cta":
            "Un doute sur le jeûne pendant votre traitement ?", "html":
            "<p>Arrêtez de jeûner et buvez si vous ressentez :</p><ul>"
            "<li>des vertiges, un malaise ou une faiblesse inhabituelle ;</li>"
            "<li>une fièvre au-dessus de 38,5 °C ou des frissons : appelez sans attendre, surtout si vous recevez une "
            "chimiothérapie ;</li>"
            "<li>des vomissements ou une diarrhée ;</li>"
            "<li>très peu d'urines, ou des urines très foncées ;</li>"
            "<li>une douleur qui n'est plus soulagée ;</li>"
            "<li>chez une personne diabétique, une glycémie trop basse ou trop haute.</li></ul>"},
        {"id": "religion", "court": "Malade et jeûne", "titre": "Ne pas jeûner quand on est malade", "html":
            "<p>Beaucoup de patients se sentent coupables de ne pas jeûner. L'islam dispense du jeûne les personnes malades : "
            "les jours manqués peuvent être rattrapés plus tard, quand la santé le permet, ou compensés si la maladie dure. "
            "Pour la question religieuse, un imam ou un ouléma peut vous conseiller ; votre médecin vous dit ce qui est "
            "prudent pour votre santé et pour l'efficacité de votre traitement.</p>"
            "<p>Ne pas jeûner n'empêche pas de vivre le Ramadan : partager le ftour en famille, la prière et les veillées "
            "restent possibles.</p>"},
    ],
    "prise_en_charge":
        "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Avant le Ramadan, elle fait "
        "le point avec vous sur votre traitement, vos médicaments et votre état général, pour décider si le jeûne est "
        "possible et à quelles conditions.</p><ul>"
        "<li><strong>Où :</strong> à l'Hôpital Universitaire International Cheikh Khalifa (Hay Hassani) et à l'Hôpital "
        "Général de Casablanca (Sidi Bernoussi).</li>"
        "<li><strong>Quand en parler :</strong> idéalement quelques semaines avant le Ramadan, ou lors de votre prochaine "
        "consultation.</li>"
        "<li><strong>À apporter :</strong> la liste de vos médicaments avec leurs horaires, et vos derniers résultats de "
        "prise de sang.</li></ul>",
    "faq": [
        ("Peut-on jeûner pendant une chimiothérapie ?",
         "En général, c'est déconseillé, surtout les jours de cure et les jours qui suivent : le jeûne augmente le risque de "
         "déshydratation, de fatigue et de nausées. Votre médecin peut parfois autoriser certains jours, selon votre "
         "protocole."),
        ("Peut-on jeûner pendant une radiothérapie ?",
         "C'est parfois possible si la radiothérapie est seule, que vous mangez et buvez bien et que la zone traitée ne gêne "
         "pas l'alimentation. Parlez-en avec votre médecin avant le Ramadan."),
        ("Comment prendre mon hormonothérapie pendant le Ramadan ?",
         "Le plus souvent au ftour ou au shour, toujours à la même heure. Ne sautez pas de prise : si vous hésitez sur "
         "l'horaire, demandez à votre médecin."),
        ("Peut-on arrêter son traitement le temps du Ramadan ?",
         "Non, sans avis médical. Interrompre une radiothérapie ou décaler une chimiothérapie peut réduire l'efficacité du "
         "traitement. Si le jeûne n'est pas compatible, c'est le jeûne qui est reporté."),
        ("Le jeûne aide-t-il à guérir le cancer ?",
         "Non. Aucun jeûne ni régime n'a montré qu'il guérissait le cancer. Pendant le traitement, perdre du poids et des "
         "muscles est au contraire nuisible."),
        ("Je suis en surveillance après mon cancer : puis-je jeûner ?",
         "Le plus souvent oui, si vous allez bien et que vos traitements sont terminés. Demandez l'avis de votre médecin si "
         "vous prenez encore des médicaments à horaires fixes."),
    ],
    "lexique": [
        ("Ftour", "repas de rupture du jeûne, au coucher du soleil"),
        ("Shour", "repas pris avant l'aube, avant le début du jeûne"),
        ("Cure", "jour où la chimiothérapie est administrée, suivi d'une période de repos"),
        ("Déshydratation", "manque d'eau dans le corps, qui peut fatiguer les reins et provoquer des malaises"),
        ("Globules blancs", "cellules du sang qui défendent contre les infections, parfois abaissées par la chimiothérapie"),
        ("Dénutrition", "perte de poids et de muscles due à une alimentation insuffisante"),
    ],
    "sources": [
        ("Zeeneldin AA et al. — Fasting among Muslim cancer patients during the holy month of Ramadan (Annals of Saudi "
         "Medicine, 2012)",
         "beaucoup de patients jeûnent pendant leur traitement, mais un peu moins de la moitié en avaient parlé à leur "
         "cancérologue : abordez la question avant le Ramadan."),
        ("Zeeneldin AA et al. — Does fasting during Ramadan trigger non-adherence to oral hormonal therapy in breast cancer "
         "patients? (Journal of the Egyptian National Cancer Institute, 2012)",
         "le jeûne n'a pas diminué la prise régulière de l'hormonothérapie : l'important est de garder une heure fixe."),
        ("ESPEN — Practical guideline: Clinical Nutrition in cancer (2021)",
         "rappelle qu'il faut éviter la perte de poids et la dénutrition pendant les traitements du cancer."),
    ],
    "sujet": {"@type": "MedicalTherapy", "name": "Traitement du cancer pendant le Ramadan",
              "alternateName": ["Ramadan et cancer", "Jeûne du Ramadan pendant un traitement du cancer"]},
    "precedent": ("Alimentation pendant la radiothérapie", "radiotherapie-alimentation-casablanca"),
    "suivant": ("Lymphœdème du bras", "lymphoedeme-bras-cancer-sein-casablanca"),
    "liees": [("Article", "Alimentation pendant la radiothérapie", "radiotherapie-alimentation-casablanca"),
              ("Article", "Effets secondaires de la chimiothérapie", "effets-secondaires-chimiotherapie-casablanca"),
              ("Traitement", "Hormonothérapie", "hormonotherapie-casablanca"),
              ("Article", "Perte de poids et cancer", "perte-poids-cancer-casablanca"),
              ("Traitement", "Chimiothérapie", "chimiotherapie-casablanca"),
              ("Catégorie", "Guides patients", "articles-cancer-casablanca")],
}

if __name__ == "__main__":
    ecrire_page("curietherapie-casablanca.html", P)
