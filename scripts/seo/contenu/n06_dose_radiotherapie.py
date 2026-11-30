"""Nouvelle page (Google Ads, nov. 2026) : la dose de radiothérapie, le Gray, le fractionnement et le boost.
Requêtes couvertes : gray radiothérapie, gy radiothérapie, radiothérapie 50 gy, boost radiothérapie, radiothérapie fractionnée,
hypofractionnée, schéma, durée du traitement, radiothérapie tous les jours.
Schémas cités = schémas de référence publiés (START, FAST-Forward, CHHiP, RECORAD) ; cohérents avec les pages du site
(sein 3 à 5 semaines, prostate 4 à 8 semaines ou 5 séances, rectum 1 à 5 semaines).
Prostate : 20 à 28 séances (précision du Dr, 30/11/2026)."""
import sys
sys.path.insert(0, "scripts/seo")
from nouvelle_page import ecrire_page  # noqa: E402

E = ["Situation", "Nombre de séances habituel", "Durée"]


def ligne(a, b, c):
    return (f'<tr><td data-label="{E[0]}">{a}</td><td data-label="{E[1]}">{b}</td><td data-label="{E[2]}">{c}</td></tr>')


TABLEAU = (
    '<div class="tbl-wrap"><table class="empile"><thead><tr>' + "".join(f"<th>{e}</th>" for e in E) + "</tr></thead><tbody>"
    + ligne('<a href="cancer-sein-casablanca">Sein</a>, après une chirurgie conservatrice',
            "15 séances, parfois 5 ; un complément (boost) peut s'ajouter", "3 semaines, parfois 1 semaine")
    + ligne('<a href="cancer-prostate-casablanca">Prostate</a>', "20 à 28 séances environ, ou 5 en stéréotaxie",
            "4 à 6 semaines, ou 1 à 2 semaines")
    + ligne('<a href="cancer-rectum-casablanca">Rectum</a>, avant l\'opération',
            "5 séances, ou 25 séances avec une chimiothérapie", "1 semaine, ou 5 semaines")
    + ligne('<a href="cancer-col-uterus-casablanca">Col de l\'utérus</a>',
            "25 séances environ, puis une curiethérapie", "5 semaines, puis la curiethérapie")
    + ligne('<a href="cancers-orl-casablanca">Cancers ORL</a>', "33 à 35 séances", "7 semaines environ")
    + ligne('<a href="metastases-osseuses-casablanca">Métastase osseuse douloureuse</a>', "1 séance, ou 5 à 10",
            "1 jour à 2 semaines")
    + "</tbody></table></div>")

P = {
    "slug": "dose-radiotherapie-gray-seances",
    "date": "2026-11-30",
    "titre": "Dose de radiothérapie : le Gray, les séances et le boost",
    "description": "Dose de radiothérapie expliquée : le Gray (Gy), pourquoi des séances chaque jour, combien de séances selon le "
                   "cancer, hypofractionnement et boost.",
    "ariane": [("Accueil", "/"), ("Articles", "articles-cancer-casablanca")],
    "ariane_courant": "Dose et nombre de séances",
    "surtitre": "Radiothérapie",
    "h1": "Dose de radiothérapie : comprendre le Gray, le nombre de séances et le boost",
    "chapo": "<strong>« 50 Gy en 25 séances », « un boost », « une radiothérapie hypofractionnée » : ces mots figurent sur votre "
             "plan de traitement.</strong> Voici ce qu'ils veulent dire, pourquoi la dose est répartie en plusieurs séances et "
             "pourquoi leur nombre varie autant d'un cancer à l'autre.",
    "image": {"base": "dr-bentahila-dosimetrie", "avif": False,
              "alt": "Le Dr Rita Bentahila calcule la dose d'une radiothérapie sur les images du patient"},
    "blocs": [
        {"id": "essentiel", "court": "L'essentiel en 30 secondes", "titre": "L'essentiel en 30 secondes", "html":
            '<div class="cp-intro"><ul>'
            "<li><strong>Le Gray (Gy)</strong> est l'unité de la dose de rayons reçue par les tissus.</li>"
            "<li><strong>La dose totale est répartie en séances</strong>, le plus souvent une par jour, du lundi au vendredi : les "
            "cellules saines ont ainsi le temps de se réparer entre deux séances.</li>"
            "<li><strong>Le nombre de séances</strong> va d'une seule à environ 35, selon le cancer, la zone et le but du "
            "traitement.</li>"
            "<li><strong>Le boost</strong> est un complément de dose donné sur la zone où se trouvait la tumeur.</li>"
            "<li><strong>Après une radiothérapie externe</strong>, vous n'êtes pas radioactif.</li></ul></div>"},
        {"id": "gray", "court": "Le Gray", "titre": "Qu'est-ce que le Gray ?", "html":
            "<p>Le <strong>Gray</strong>, noté <strong>Gy</strong>, mesure l'énergie des rayons absorbée par les tissus : un Gray "
            "correspond à un joule absorbé par kilogramme. Il porte le nom d'un physicien britannique, Louis Harold Gray.</p>"
            "<p>Sur votre plan de traitement, deux chiffres comptent : la <strong>dose totale</strong> (par exemple 50 Gy) et la "
            "<strong>dose par séance</strong> (par exemple 2 Gy). 50 Gy en séances de 2 Gy font 25 séances, soit 5 semaines à raison "
            "de 5 séances par semaine.</p>"
            "<p>Cette dose ne se sent pas : une séance ne fait pas mal, et les rayons ne restent pas dans le corps. Les effets "
            'secondaires viennent de l\'irradiation des tissus sains proches de la tumeur : voir <a href="effets-secondaires-'
            'radiotherapie-casablanca">les effets secondaires de la radiothérapie</a>.</p>'},
        {"id": "fractionnement", "court": "Pourquoi plusieurs séances", "titre": "Pourquoi répartir la dose en plusieurs séances ?",
         "html":
            "<p>Donner toute la dose en une fois abîmerait trop les tissus sains. En la <strong>fractionnant</strong>, on profite "
            "d'une différence entre les cellules : les cellules saines réparent mieux et plus vite les dégâts des rayons que les "
            "cellules cancéreuses. Séance après séance, la tumeur accumule les dégâts, alors que les tissus sains récupèrent.</p>"
            "<p>C'est aussi pourquoi la <strong>régularité</strong> compte : interrompre le traitement plusieurs jours peut laisser à la "
            "tumeur le temps de repousser. Une séance manquée n'est pas perdue : elle est en général rattrapée, par exemple ajoutée à la "
            "fin du traitement. Prévenez l'équipe si vous ne pouvez pas venir.</p>"},
        {"id": "schemas", "court": "Combien de séances ?", "titre": "Combien de séances selon le cancer ?", "html":
            "<p>Voici des schémas courants. Le vôtre peut être différent : il dépend du stade, de l'association avec d'autres "
            "traitements et de votre état de santé.</p>" + TABLEAU +
            "<p><small>Exemples tirés des recommandations et des grands essais publiés ; votre plan de traitement vous est expliqué "
            "en consultation.</small></p>"},
        {"id": "hypofractionnement", "court": "Hypofractionnement", "titre": "Hypofractionnement et stéréotaxie : moins de séances",
         "html":
            "<p>L'<strong>hypofractionnement</strong> consiste à donner une dose un peu plus élevée à chaque séance, ce qui permet "
            "d'en faire moins. De grands essais ont montré qu'il est aussi efficace et aussi bien toléré que les schémas longs dans "
            "plusieurs cancers, notamment ceux du sein et de la prostate. Le traitement est plus court, avec moins de trajets.</p>"
            '<p>La <a href="radiotherapie-stereotaxique-sbrt-casablanca">radiothérapie stéréotaxique</a> va plus loin : une dose très '
            "élevée et très précise, en une à quelques séances, pour de petites tumeurs ou des métastases. Elle n'est possible que "
            "grâce à des techniques de précision et à un contrôle par l'image avant chaque séance "
            '(<a href="radiotherapie-igrt-casablanca">IGRT</a>).</p>'},
        {"id": "boost", "court": "Le boost", "titre": "Qu'est-ce qu'un boost ?", "html":
            "<p>Le <strong>boost</strong> est un <strong>complément de dose</strong> donné sur une zone plus petite : là où se trouvait "
            "la tumeur, où le risque de récidive est le plus élevé. Il peut être donné à la fin du traitement, en quelques séances "
            "supplémentaires, ou en même temps que le reste, au cours des mêmes séances (boost intégré).</p><ul>"
            "<li><strong>Sein</strong> : après une chirurgie conservatrice, un boost sur le lit de la tumeur est proposé selon l'âge et "
            "les caractéristiques du cancer.</li>"
            "<li><strong>Col de l'utérus</strong> : le complément de dose est donné par "
            '<a href="curietherapie-gynecologique-casablanca">curiethérapie</a>, au contact de la tumeur.</li>'
            "<li><strong>Prostate</strong> : une curiethérapie peut aussi servir de complément à la radiothérapie externe "
            '(<a href="curietherapie-prostate-casablanca">curiethérapie de la prostate</a>).</li></ul>'},
        {"id": "calcul", "court": "Qui calcule la dose ?", "titre": "Qui décide et calcule la dose ?", "html":
            "<p>La dose et le nombre de séances sont <strong>prescrits par l'oncologue radiothérapeute</strong>, selon les "
            "recommandations. Le plan de traitement est ensuite calculé sur les images du scanner de préparation, avec un "
            "physicien médical : on vérifie, organe par organe, que la tumeur reçoit la dose prévue et que les organes voisins restent "
            "sous leurs limites de tolérance. Le plan est validé par le médecin et le physicien avant la première séance.</p>"
            '<div class="cta-medical"><div><div>Vous voulez comprendre votre plan de traitement ?</div><div>Le Dr Rita Bentahila vous '
            'explique la dose, le nombre de séances et leur raison, en consultation à Casablanca.</div></div><a href="contact">Prendre '
            "rendez-vous →</a></div>"},
    ],
    "prise_en_charge":
        "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle définit la dose et votre plan "
        "de radiothérapie, en supervise le calcul avec le physicien et vous suit chaque semaine pendant le traitement.</p><ul>"
        "<li><strong>Où :</strong> à l'Hôpital Universitaire International Cheikh Khalifa (Hay Hassani) et à l'Hôpital Général de "
        "Casablanca (Sidi Bernoussi), avec des techniques modernes (IMRT, VMAT, IGRT, stéréotaxie).</li>"
        "<li><strong>Prise en charge :</strong> une demande d'accord préalable est envoyée à votre caisse (CNSS qui gère l'AMO, CNOPS, "
        "FAR ou mutuelle privée) avant le début de la radiothérapie. La reconnaissance en affection de longue durée (ALD) réduit "
        'fortement la part restant à votre charge. Voir <a href="radiotherapie-prix-maroc-casablanca">le coût de la '
        "radiothérapie</a>.</li></ul>",
    "faq": [
        ("Que veut dire Gy en radiothérapie ?",
         "Gy est l'abréviation de Gray, l'unité de la dose de rayons absorbée par les tissus. Un Gray correspond à un joule absorbé "
         "par kilogramme."),
        ("Que signifie 50 Gy en 25 séances ?",
         "La dose totale de 50 Gray est répartie en 25 séances de 2 Gray, le plus souvent une par jour du lundi au vendredi, soit "
         "5 semaines de traitement."),
        ("Pourquoi faut-il venir tous les jours ?",
         "Répartir la dose permet aux cellules saines de se réparer entre deux séances, mieux que les cellules cancéreuses. La "
         "régularité est importante pour l'efficacité du traitement."),
        ("Que se passe-t-il si je manque une séance ?",
         "Elle n'est pas perdue : elle est en général rattrapée, par exemple ajoutée à la fin du traitement. Prévenez l'équipe dès "
         "que possible."),
        ("Qu'est-ce qu'un boost en radiothérapie ?",
         "Un complément de dose donné sur une zone plus petite, là où se trouvait la tumeur. Pour le col de l'utérus, il est donné "
         "par curiethérapie."),
        ("Moins de séances, est-ce moins efficace ?",
         "Non, quand le schéma est validé. De grands essais ont montré que les traitements plus courts sont aussi efficaces et aussi "
         "bien tolérés dans plusieurs cancers, dont ceux du sein et de la prostate."),
    ],
    "lexique": [
        ("Gray (Gy)", "unité de dose de rayons absorbée : un joule par kilogramme"),
        ("Fraction", "une séance de radiothérapie, avec sa dose"),
        ("Fractionnement", "répartition de la dose totale en plusieurs séances"),
        ("Hypofractionnement", "schéma avec moins de séances, chacune à dose un peu plus élevée"),
        ("Boost", "complément de dose sur la zone la plus à risque"),
        ("Physicien médical", "spécialiste qui calcule et vérifie le plan de dose avec le médecin"),
    ],
    "sources": [
        ("SFRO — RECORAD, recommandations françaises de radiothérapie (2022)",
         "fixent pour chaque cancer les doses, le nombre de séances et les limites pour les organes sains."),
        ("Haviland JS et al. The UK Standardisation of Breast Radiotherapy (START) trials. Lancet Oncol 2013",
         "ont validé le schéma en 15 séances pour le sein."),
        ("Murray Brunt A et al. FAST-Forward trial. Lancet 2020",
         "a montré qu'un schéma en 5 séances sur une semaine convient à de nombreuses patientes."),
        ("Dearnaley D et al. CHHiP trial. Lancet Oncol 2016",
         "a validé le schéma en 20 séances pour la prostate."),
    ],
    "sujet": {"@type": "RadiationTherapy", "name": "Radiothérapie externe fractionnée",
              "alternateName": ["Dose de radiothérapie", "Hypofractionnement", "Boost de radiothérapie"]},
    "precedent": ("Radiothérapie externe", "radiotherapie-externe-casablanca"),
    "suivant": ("Déroulement d'une séance", "radiotherapie-deroulement-seance-casablanca"),
    "liees": [("Catégorie", "Radiothérapie", "radiotherapie-cancer-casablanca"),
              ("Traitement", "Radiothérapie externe", "radiotherapie-externe-casablanca"),
              ("Traitement", "Radiothérapie stéréotaxique", "radiotherapie-stereotaxique-sbrt-casablanca"),
              ("Article", "Déroulement d'une séance", "radiotherapie-deroulement-seance-casablanca"),
              ("Article", "Effets secondaires", "effets-secondaires-radiotherapie-casablanca"),
              ("Prise en charge", "Coût de la radiothérapie", "radiotherapie-prix-maroc-casablanca")],
}

if __name__ == "__main__":
    ecrire_page("curietherapie-casablanca.html", P)
