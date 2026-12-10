"""Nouvelle page (priorité 3, déc. 2026) : lymphœdème du bras après un cancer du sein.
Requêtes couvertes : lymphœdème du bras, gros bras après cancer du sein, bras gonflé après curage, drainage lymphatique,
manchon de compression, lymphœdème et radiothérapie, lymphœdème et sport, lymphœdème et hammam.
Chiffres : DiSipio 2013 (méta-analyse, Lancet Oncol). Musculation progressive : Schmitz 2009 (NEJM)."""
import sys
sys.path.insert(0, "scripts/seo")
from nouvelle_page import ecrire_page  # noqa: E402

P = {
    "slug": "lymphoedeme-bras-cancer-sein-casablanca",
    "date": "2026-12-10",
    "mois": "décembre 2026",
    "titre": "Lymphœdème du bras après cancer du sein : signes, traitement",
    "description": "Lymphœdème du bras après un cancer du sein : qui est à risque, premiers signes, drainage, bandages et "
                   "manchon, sport, gestes du quotidien et signes d'alerte.",
    "ariane": [("Accueil", "/"), ("Articles", "articles-cancer-casablanca")],
    "ariane_courant": "Lymphœdème du bras",
    "surtitre": "Guide patient",
    "h1": "Lymphœdème du bras après un cancer du sein : reconnaître, traiter, prévenir",
    "chapo": "<strong>Votre bras paraît plus lourd ou plus gonflé depuis votre traitement ?</strong> Il peut s'agir d'un "
             "lymphœdème, une complication possible de la chirurgie ou de la radiothérapie des ganglions de l'aisselle. "
             "Pris tôt, il se traite bien. Voici comment le reconnaître, le soigner et protéger votre bras au quotidien.",
    "image": {"base": "lymphoedeme-bras-cancer-sein-casablanca", "avif": True,
              "alt": "Pose d'un bandage de compression sur le bras pour traiter un lymphœdème"},
    "blocs": [
        {"id": "essentiel", "court": "L'essentiel en 30 secondes", "titre": "L'essentiel en 30 secondes", "html":
            '<div class="cp-intro"><ul>'
            "<li><strong>Le lymphœdème</strong> est un gonflement du bras dû à une mauvaise circulation de la lymphe, après "
            "un traitement des ganglions de l'aisselle.</li>"
            "<li><strong>Il touche environ une femme sur cinq</strong> après un cancer du sein, beaucoup moins souvent après "
            "un ganglion sentinelle qu'après un curage de l'aisselle.</li>"
            "<li><strong>Les premiers signes</strong> : bras lourd ou tendu, bague ou manche qui serre, main ou avant-bras "
            "gonflé.</li>"
            "<li><strong>Le traitement</strong> associe drainage, bandages, manchon de compression, exercices et soins de la "
            "peau. Plus il commence tôt, mieux il marche.</li>"
            "<li><strong>Un bras rouge, chaud et douloureux</strong>, avec ou sans fièvre, doit faire consulter le jour même.</li>"
            "</ul></div>"},
        {"id": "definition", "court": "Qu'est-ce que c'est ?", "titre": "Qu'est-ce que le lymphœdème du bras ?", "html":
            "<p>La lymphe est un liquide qui circule dans de petits vaisseaux et passe par les ganglions. Ceux de l'aisselle "
            "drainent le bras et une partie du sein. Quand ces ganglions sont retirés (curage) ou traités par radiothérapie, "
            "la lymphe peut moins bien s'évacuer : elle s'accumule et le bras gonfle. Le gonflement peut toucher la main, "
            "l'avant-bras, le bras entier, parfois le sein ou le côté du thorax.</p>"
            "<p>Il peut apparaître quelques semaines après le traitement, mais aussi des mois ou des années plus tard ; le "
            "risque est le plus élevé pendant les deux premières années.</p>"},
        {"id": "risque", "court": "Qui est à risque ?", "titre": "Qui est le plus à risque ?", "html":
            "<ul><li><strong>Le curage de l'aisselle</strong> : le risque est environ quatre fois plus élevé qu'après la "
            "seule biopsie du ganglion sentinelle (environ 20 % contre 6 %).</li>"
            "<li><strong>Un nombre important de ganglions retirés</strong>, et la mastectomie.</li>"
            "<li><strong>Le surpoids</strong> : c'est l'un des facteurs les mieux démontrés, et l'un des seuls sur lesquels "
            "on peut agir.</li>"
            "<li><strong>La radiothérapie des ganglions</strong> (aisselle, creux au-dessus de la clavicule), surtout quand "
            "elle s'ajoute à un curage. Voir <a href=\"radiotherapie-apres-chirurgie-casablanca\">la radiothérapie après la "
            "chirurgie</a>.</li>"
            "<li><strong>Une infection du bras</strong> du côté opéré.</li></ul>"
            "<p>La radiothérapie du sein seul, sans les ganglions, expose peu à ce risque.</p>"},
        {"id": "signes", "court": "Les premiers signes", "titre": "Les premiers signes à surveiller", "html":
            "<ul><li>une sensation de lourdeur, de tension ou de fatigue dans le bras ;</li>"
            "<li>une bague, une montre ou une manche qui serre plus que d'habitude ;</li>"
            "<li>un gonflement de la main, des doigts ou de l'avant-bras, plus marqué le soir ou par temps chaud ;</li>"
            "<li>une peau qui paraît plus épaisse, ou un pli du coude moins visible.</li></ul>"
            "<p>Comparez régulièrement vos deux bras. Au moindre doute, signalez-le : une simple mesure du tour du bras à "
            "plusieurs niveaux permet de suivre l'évolution. Un lymphœdème traité au début régresse beaucoup mieux qu'un "
            "lymphœdème installé depuis longtemps.</p>"},
        {"id": "traitement", "court": "Le traitement", "titre": "Comment traite-t-on un lymphœdème ?", "html":
            "<p>Le traitement de référence s'appelle la <strong>physiothérapie décongestive</strong>. Il se fait en deux "
            "temps :</p><ul>"
            "<li><strong>Une phase intensive</strong> de quelques semaines, avec un kinésithérapeute formé : drainage "
            "lymphatique manuel (massage doux qui guide la lymphe), puis bandages de compression en plusieurs couches, "
            "gardés entre les séances, et exercices du bras.</li>"
            "<li><strong>Une phase d'entretien</strong>, pour garder le résultat : un manchon de compression fait sur mesure, "
            "porté dans la journée, des exercices réguliers et des soins de la peau. Le manchon est renouvelé quand il perd "
            "sa tension.</li></ul>"
            "<p>Le drainage seul ne suffit pas : c'est la compression qui maintient le bras dégonflé. Les diurétiques ne "
            "traitent pas le lymphœdème. Garder un poids stable aide aussi. Quand le lymphœdème résiste malgré un traitement "
            "bien suivi, certaines techniques chirurgicales peuvent être discutées dans des centres spécialisés.</p>"},
        {"id": "quotidien", "court": "Au quotidien", "titre": "Protéger son bras au quotidien", "html":
            "<ul><li><strong>Bougez</strong> : la marche, la natation et le renforcement musculaire progressif sont "
            "bénéfiques. Une étude a montré que la musculation reprise doucement, avec un manchon, n'aggravait pas le "
            "lymphœdème et réduisait même les poussées.</li>"
            "<li><strong>Prenez soin de la peau</strong> : hydratez-la chaque jour, mettez des gants pour le jardinage et la "
            "vaisselle, désinfectez toute coupure, piqûre ou griffure.</li>"
            "<li><strong>Prises de sang et tension</strong> : par prudence, utilisez l'autre bras quand c'est possible.</li>"
            "<li><strong>Chaleur</strong> : le hammam très chaud ou prolongé peut faire gonfler le bras chez certaines "
            "patientes ; limitez sa durée et observez votre bras.</li>"
            "<li><strong>Voyages en avion</strong> : si vous avez déjà un lymphœdème, portez votre manchon pendant le "
            "vol.</li></ul>"},
        {"id": "alerte", "court": "Quand consulter vite ?", "titre": "Quand consulter rapidement ?", "cta":
            "Votre bras a changé depuis votre traitement ?", "html":
            "<ul><li><strong>Un bras rouge, chaud, douloureux, avec ou sans fièvre</strong> : c'est souvent une infection de "
            "la peau (érysipèle), plus fréquente sur un bras qui a un lymphœdème. Elle se soigne par antibiotiques : "
            "consultez le jour même.</li>"
            "<li><strong>Un gonflement qui apparaît brutalement</strong>, surtout avec une douleur : il doit être examiné "
            "rapidement, pour rechercher une autre cause.</li>"
            "<li><strong>Un gonflement qui augmente malgré le traitement</strong>, ou une gêne pour bouger l'épaule.</li></ul>"
            '<p>Voir aussi <a href="effets-secondaires-radiotherapie-casablanca">les effets secondaires de la '
            "radiothérapie</a>.</p>"},
    ],
    "prise_en_charge":
        "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Lors du suivi après le "
        "traitement d'un cancer du sein, elle examine votre bras, recherche les premiers signes de lymphœdème et vous oriente "
        "vers un kinésithérapeute formé au drainage lymphatique, en lien avec votre chirurgien.</p><ul>"
        "<li><strong>Où :</strong> à l'Hôpital Universitaire International Cheikh Khalifa (Hay Hassani) et à l'Hôpital "
        "Général de Casablanca (Sidi Bernoussi).</li>"
        "<li><strong>À apporter :</strong> le compte rendu opératoire (nombre de ganglions retirés), le compte rendu de "
        "radiothérapie et, si vous en avez, les mesures de vos bras faites par le kinésithérapeute.</li></ul>",
    "faq": [
        ("Le lymphœdème du bras peut-il guérir ?",
         "Il ne disparaît pas toujours complètement, mais pris tôt, il régresse souvent nettement et se contrôle bien avec "
         "la compression, les exercices et les soins de la peau."),
        ("Combien de temps après l'opération peut-il apparaître ?",
         "Le plus souvent dans les deux premières années, mais il peut survenir plus tard. Signalez tout gonflement nouveau, "
         "même des années après."),
        ("Puis-je faire du sport et porter des charges avec ce bras ?",
         "Oui, en reprenant progressivement. Le renforcement musculaire progressif, avec un manchon si vous avez un "
         "lymphœdème, n'aggrave pas le gonflement et améliore la force."),
        ("Le drainage lymphatique suffit-il ?",
         "Non. Il est associé aux bandages, puis au manchon de compression : c'est la compression qui garde le bras "
         "dégonflé."),
        ("Le hammam est-il interdit ?",
         "Pas forcément. La chaleur intense et prolongée peut faire gonfler le bras chez certaines patientes : limitez la "
         "durée et arrêtez si le bras gonfle."),
        ("Un lymphœdème est-il le signe que le cancer revient ?",
         "Le plus souvent non : il est lié aux traitements. Mais un gonflement qui apparaît brutalement doit être examiné "
         "rapidement par votre médecin."),
    ],
    "lexique": [
        ("Lymphe", "liquide clair qui circule dans les vaisseaux lymphatiques et passe par les ganglions"),
        ("Curage axillaire", "opération qui retire plusieurs ganglions de l'aisselle"),
        ("Ganglion sentinelle", "premier ganglion qui draine la tumeur, retiré seul pour vérifier s'il est atteint"),
        ("Drainage lymphatique manuel", "massage doux qui aide la lymphe à s'évacuer"),
        ("Manchon de compression", "vêtement élastique fait sur mesure qui comprime le bras et empêche le gonflement"),
        ("Érysipèle", "infection de la peau qui rend le membre rouge, chaud et douloureux"),
    ],
    "sources": [
        ("DiSipio T et al. — Incidence of unilateral arm lymphoedema after breast cancer: a systematic review and "
         "meta-analysis (Lancet Oncology, 2013)",
         "environ une femme sur cinq développe un lymphœdème, quatre fois plus souvent après un curage qu'après un ganglion "
         "sentinelle ; le surpoids augmente le risque."),
        ("ASBrS — Diagnosis, Prevention, and Treatment of Breast Cancer-Related Lymphedema, Part 1: Definitions, "
         "Assessments, Education (2017)",
         "recommande de mesurer les bras et de rechercher les premiers signes pour traiter tôt."),
        ("ASBrS — Diagnosis, Prevention, and Treatment of Breast Cancer-Related Lymphedema, Part 2: Preventive and "
         "Therapeutic Options (2017)",
         "décrit le traitement : physiothérapie décongestive, compression, soins de la peau, chirurgie dans certains cas."),
        ("Schmitz KH et al. — Weight lifting in women with breast-cancer-related lymphedema (New England Journal of "
         "Medicine, 2009)",
         "la musculation progressive n'aggrave pas le lymphœdème et réduit les poussées : vous pouvez rester active."),
    ],
    "sujet": {"@type": "MedicalCondition", "name": "Lymphœdème du bras",
              "alternateName": ["Lymphœdème après cancer du sein", "Gros bras après cancer du sein"],
              "code": {"@type": "MedicalCode", "codingSystem": "ICD-10", "codeValue": "I97.2"},
              "associatedAnatomy": {"@type": "AnatomicalStructure", "name": "Membre supérieur"},
              "riskFactor": [{"@type": "MedicalRiskFactor", "name": "Curage axillaire"},
                             {"@type": "MedicalRiskFactor", "name": "Radiothérapie des ganglions"},
                             {"@type": "MedicalRiskFactor", "name": "Surpoids"}],
              "signOrSymptom": [{"@type": "MedicalSignOrSymptom", "name": "Gonflement du bras"},
                                {"@type": "MedicalSignOrSymptom", "name": "Lourdeur du bras"}],
              "possibleTreatment": [{"@type": "MedicalTherapy", "name": "Physiothérapie décongestive"},
                                    {"@type": "MedicalTherapy", "name": "Drainage lymphatique manuel"},
                                    {"@type": "MedicalTherapy", "name": "Manchon de compression"}]},
    "precedent": ("Ramadan et traitement du cancer", "ramadan-traitement-cancer-casablanca"),
    "suivant": ("Après une radiothérapie", "apres-radiotherapie-casablanca"),
    "liees": [("Cancer", "Cancer du sein", "cancer-sein-casablanca"),
              ("Article", "Radiothérapie après chirurgie", "radiotherapie-apres-chirurgie-casablanca"),
              ("Article", "Après une radiothérapie", "apres-radiotherapie-casablanca"),
              ("Article", "Effets secondaires de la radiothérapie", "effets-secondaires-radiotherapie-casablanca"),
              ("Article", "Gérer la fatigue", "fatigue-radiotherapie-conseils-casablanca"),
              ("Catégorie", "Guides patients", "articles-cancer-casablanca")],
}

if __name__ == "__main__":
    ecrire_page("curietherapie-casablanca.html", P)
