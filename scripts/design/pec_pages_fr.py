#!/usr/bin/env python3
"""Corrections page par page des textes de prise en charge (hors pages de prix), novembre 2026."""
import re
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from outils_pages import lire, ecrire, remplacer, faq_reponse, description  # noqa: E402

CAISSES = "CNSS, CNOPS, FAR ou mutuelle privée"


def page(f, *operations):
    s = lire(f)
    for op in operations:
        s = op(s)
    ecrire(f, s)
    print("ok", f)


def R(a, b, n=1):
    return lambda s: remplacer(s, a, b, n)


def Q(question, reponse, nouvelle=None):
    return lambda s: faq_reponse(s, question, reponse, nouvelle)


def D(texte):
    return lambda s: description(s, texte)


page("cancer-poumon-casablanca.html",
     Q("Le traitement est-il pris en charge ?",
       "En grande partie : la chimiothérapie et la radiothérapie sont couvertes selon votre caisse (" + CAISSES + "), "
       "après accord préalable, et la reconnaissance en ALD réduit le reste à charge. L'immunothérapie et certaines "
       "thérapies ciblées ne sont pas prises en charge ; pour l'immunothérapie, une demande auprès de l'ANAM est "
       "possible."))

page("curietherapie-casablanca.html",
     Q("Est-elle prise en charge ?",
       "Oui, comme la radiothérapie : accord préalable de votre caisse, taux selon votre couverture. La "
       "reconnaissance en ALD, à demander, réduit le reste à charge."))

page("hormonotherapie-casablanca.html",
     Q("Est-elle prise en charge ?",
       "Cela dépend du médicament : certaines hormonothérapies sont couvertes par votre caisse, d'autres ne le sont "
       "pas. Votre médecin vous le précise avant de commencer."))

page("immunotherapie-casablanca.html",
     Q("L'immunothérapie est-elle remboursée au Maroc ?",
       "Non, elle n'est pas prise en charge par les caisses. Une demande peut être faite auprès de l'ANAM, dont la "
       "réponse peut prendre plusieurs mois. Voir <a href=\"prix-chimiotherapie-casablanca-maroc\">la prise en charge "
       "des traitements</a>."),
     R("Agence Nationale de l'Assurance Maladie — gère la prise en charge des traitements coûteux au Maroc",
       "Agence Nationale de l'Assurance Maladie — étudie les demandes pour des traitements non couverts, comme "
       "l'immunothérapie"),
     R("son secrétariat prépare le dossier de prise en charge auprès de l'ANAM",
       "son secrétariat prépare la demande auprès de l'ANAM"))

page("therapies-ciblees-casablanca.html",
     Q("Sont-elles prises en charge ?",
       "Cela dépend du médicament : certaines thérapies ciblées sont couvertes après accord préalable, d'autres ne "
       "sont pas prises en charge. Votre médecin vous le précise avant de commencer."),
     R("Agence Nationale de l'Assurance Maladie — gère certains traitements coûteux au Maroc",
       "Agence Nationale de l'Assurance Maladie — étudie les demandes pour certains traitements non couverts"))

page("metastases-casablanca.html",
     Q("Ces traitements sont-ils pris en charge ?",
       "En grande partie : selon votre couverture (" + CAISSES + "), après accord préalable de votre caisse. La "
       "reconnaissance en ALD, à demander, réduit le reste à charge."))

page("radiotherapie-cancer-casablanca.html",
     Q("Est-elle prise en charge ?",
       "Oui, selon votre couverture (" + CAISSES + "), après accord préalable de votre caisse et sans avance de "
       "frais. La reconnaissance en ALD réduit le reste à charge. En radiothérapie externe, les techniques IMRT et VMAT peuvent "
       "entraîner un supplément, parfois remboursé par les mutuelles privées ou complémentaires. Voir <a href=\"radiotherapie-prix-maroc-casablanca\">le coût de la radiothérapie</a>."))

page("radiotherapie-stereotaxique-sbrt-casablanca.html",
     Q("Est-elle prise en charge ?",
       "Oui, comme la radiothérapie classique : accord préalable de votre caisse, taux selon votre couverture."))

page("radiotherapie-vs-chimiotherapie-casablanca.html",
     Q("Sont-ils pris en charge au Maroc ?",
       "Oui, selon votre couverture, après accord préalable de votre caisse et sans avance de frais ; la "
       "reconnaissance en ALD réduit le reste à charge. Certains médicaments, comme l'immunothérapie, ne sont pas "
       "couverts. Voir les pages sur la <a href=\"radiotherapie-prix-maroc-casablanca\">prise en charge de la "
       "radiothérapie</a> et de la <a href=\"prix-chimiotherapie-casablanca-maroc\">chimiothérapie</a>."))

page("radiotherapie-ou-se-faire-traiter-casablanca.html",
     Q("Le traitement est-il pris en charge quel que soit le centre ?",
       "Dans les centres conventionnés, oui : selon votre couverture (" + CAISSES + "), après accord préalable. La "
       "reconnaissance en ALD, à demander, réduit le reste à charge. En radiothérapie externe, les techniques IMRT et VMAT peuvent "
       "entraîner un supplément, parfois remboursé par les mutuelles privées ou complémentaires : renseignez-vous avant de commencer."),
     R("Prise en charge par l'AMO, la CNSS, la CNOPS et la plupart des mutuelles.",
       "Prise en charge selon votre caisse (" + CAISSES + "), après accord préalable."))

page("traitements-cancer-casablanca.html",
     Q("Les traitements sont-ils pris en charge ?",
       "En grande partie : selon votre couverture, après accord préalable de votre caisse. La reconnaissance en ALD, à "
       "demander, réduit le reste à charge. Certains traitements, comme l'immunothérapie, ne sont pas couverts."),
     R("Pour comprendre la prise en charge par l'AMO, la CNSS, la CNOPS et les mutuelles :",
       "Pour comprendre la prise en charge (CNSS, CNOPS, FAR, mutuelles) :"))

page("traitements-medicaux-cancer-casablanca.html",
     Q("Ces traitements sont-ils remboursés ?",
       "La chimiothérapie oui, selon votre couverture et après accord préalable. Certaines hormonothérapies et "
       "thérapies ciblées ne sont pas couvertes ; l'immunothérapie non plus, mais une demande auprès de l'ANAM est "
       "possible."),
     lambda s: re.sub(r"La chimiothérapie et l'hormonothérapie sont prises en charge dans le cadre de l'ALD\. "
                      r"Certains traitements récents \(immunothérapie, certaines thérapies ciblées\) demandent une "
                      r"démarche auprès de l'ANAM\.",
                      "La chimiothérapie est prise en charge selon votre couverture, après accord préalable. Certaines "
                      "hormonothérapies et thérapies ciblées ne sont pas couvertes ; l'immunothérapie ne l'est pas, "
                      "mais une demande auprès de l'ANAM est possible.", s, count=1))

page("tumeurs-cerebrales-casablanca.html",
     Q("Ces traitements sont-ils pris en charge ?",
       "Oui, selon votre couverture, après accord préalable de votre caisse. Pour les tumeurs malignes, la "
       "reconnaissance en ALD, à demander, réduit le reste à charge."))

page("faq-casablanca.html",
     Q("Le cancer est-il reconnu en ALD au Maroc ?",
       "Oui, le cancer peut être reconnu en affection de longue durée (ALD). Ce n'est pas automatique : la demande se "
       "fait auprès de votre caisse, avec un dossier rempli par votre médecin. L'ALD réduit fortement la part restant "
       "à votre charge (en général 5 % du tarif, contre 30 % sans). Le secrétariat vous aide dans les démarches."),
     Q("Que couvrent l'AMO, la CNSS et la CNOPS ?",
       "La consultation se règle sur place et vous est remboursée selon votre couverture : le médecin remplit la "
       "feuille de soins. La radiothérapie et la chimiothérapie sont prises en charge après accord préalable, sans "
       "avance de frais, avec un taux qui dépend de votre caisse (CNSS, qui gère l'AMO, CNOPS, FAR ou mutuelle "
       "privée). En radiothérapie externe, les techniques IMRT et VMAT peuvent entraîner un supplément (parfois remboursé par les mutuelles privées ou complémentaires), "
       "et certains médicaments ne sont "
       "pas couverts. Voir <a href=\"radiotherapie-prix-maroc-casablanca\">la radiothérapie</a> et "
       "<a href=\"prix-chimiotherapie-casablanca-maroc\">la chimiothérapie</a>.",
       "Que couvrent la CNSS, la CNOPS et les mutuelles ?"),
     Q("Et les mutuelles et assurances privées ?",
       "Elles prennent aussi en charge les soins, après accord préalable pour les traitements, avec un reste à charge "
       "qui dépend de votre contrat. Une mutuelle complémentaire peut rembourser ce reste à charge : vérifiez auprès "
       "de votre assureur."),
     Q("L'immunothérapie est-elle prise en charge ?",
       "Non, elle n'est pas prise en charge par les caisses. Une demande peut être faite auprès de l'ANAM, dont la "
       "réponse peut prendre plusieurs mois. Un autre traitement peut être commencé en attendant."),
     R("<dd>Affection de longue durée — reconnaissance qui ouvre droit à une prise en charge spécifique",
       "<dd>Affection de longue durée — reconnaissance, à demander à votre caisse, qui réduit la part des frais "
       "restant à votre charge"),
     R("<dd>Assurance Maladie Obligatoire", "<dd>Assurance maladie obligatoire — couverture de base gérée par votre "
       "caisse (CNSS ou CNOPS)"),
     D("Questions fréquentes en oncologie à Casablanca : consultation, radiothérapie, chimiothérapie, vie "
       "quotidienne, prise en charge et ALD, urgences."))

page("contact.html",
     R("<summary>La consultation est-elle remboursée ?</summary> <div class=ct-faq-a>Une grande partie peut être "
       "couverte par l'<strong>AMO (CNSS, CNOPS)</strong>, votre assurance privée ou mutuelle, ou un dossier ALD. Une "
       "évaluation personnalisée vous sera proposée lors de la consultation.</div>",
       "<summary>La consultation est-elle remboursée ?</summary> <div class=ct-faq-a>La consultation se règle sur "
       "place. Le médecin remplit la feuille de soins de votre caisse ou de votre mutuelle (<strong>CNSS, CNOPS, FAR "
       "ou mutuelle privée</strong>), qui vous rembourse selon votre couverture. Aucune démarche préalable n'est "
       "nécessaire pour la consultation.</div>"))

page("articles-cancer-casablanca.html",
     R("Comment se passe la prise en charge : ALD, AMO, CNSS, CNOPS, mutuelles.",
       "Comment se passe la prise en charge : ALD, CNSS, CNOPS, mutuelles."),
     R("ALD, AMO, CNSS, CNOPS, mutuelles : les démarches expliquées.",
       "ALD, CNSS, CNOPS, mutuelles : les démarches expliquées."),
     lambda s: re.sub(r"<strong>La prise en charge AMO/CNSS est-elle possible \?</strong><br/>Oui, la radiothérapie "
                      r"et la chimiothérapie sont remboursées par l'AMO et la CNSS\.",
                      "<strong>La radiothérapie et la chimiothérapie sont-elles prises en charge ?</strong><br/>Oui, "
                      "selon votre couverture (" + CAISSES + "), après accord préalable de votre caisse ; la "
                      "demande d'ALD réduit le reste à charge.", s, count=1),
     lambda s: s.replace('"name":"La prise en charge AMO/CNSS est-elle possible ?","acceptedAnswer":{"@type":"Answer",'
                         '"text":"Oui, la radiothérapie et la chimiothérapie sont remboursées par l\'AMO et la CNSS."}',
                         '"name":"La radiothérapie et la chimiothérapie sont-elles prises en charge ?","acceptedAnswer":'
                         '{"@type":"Answer","text":"Oui, selon votre couverture (' + CAISSES + '), après accord '
                         'préalable de votre caisse ; la demande d\'ALD réduit le reste à charge."}'))

PEC_AP = ("<li><strong>Prise en charge</strong>&nbsp;: consultation réglée sur place (le médecin remplit la feuille de "
          "soins de votre mutuelle) ; radiothérapie et chimiothérapie couvertes selon votre caisse (<strong>CNSS, "
          "CNOPS, FAR</strong>) ou votre mutuelle privée (AXA, RMA, Wafa Assurance, Sanlam…), après accord préalable. "
          "La demande d'<strong>ALD</strong> réduit votre reste à charge.</li>")
page("a-propos-casablanca.html",
     lambda s: re.sub(r"<li><strong>Prise en charge</strong>(&nbsp;|\xa0): cancers reconnus en <strong>ALD</strong>.*?"
                      r"</li>", lambda m: PEC_AP, s, count=1, flags=re.S),
     Q("Quelles assurances et mutuelles sont acceptées ?",
       "<p>La consultation se règle sur place ; le médecin remplit la feuille de soins de votre mutuelle. La "
       "radiothérapie et la chimiothérapie sont prises en charge par votre caisse (CNSS, qui gère l'AMO, CNOPS, FAR) "
       "ou votre mutuelle privée (AXA, RMA, Wafa Assurance, Sanlam, MGPAP, MAMDA…), après accord préalable et sans "
       "avance de frais. La reconnaissance en ALD, à demander à votre caisse, réduit fortement le reste à charge. Le "
       "secrétariat vous aide à préparer les demandes.</p>"))
