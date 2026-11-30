#!/usr/bin/env python3
"""Réécrit les pages françaises sur le coût de la radiothérapie et de la chimiothérapie
d'après les règles de prise en charge du Dr Bentahila et sa fiche « Obtenir l'ALD » (novembre 2026)."""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from outils_pages import lire, ecrire, bloc, chapo, faq, description, remplacer  # noqa: E402

ETAPES_ALD = (
    "<ol>"
    "<li><strong>Retirez le dossier d'examen ALD</strong> auprès de votre caisse (CNSS, CNOPS, FAR, MUPRAS…).</li>"
    "<li><strong>Faites-le remplir par votre médecin</strong>, qui le complète et le signe.</li>"
    "<li><strong>Déposez-le à votre caisse</strong> avec votre carte d'identité nationale (CIN), votre dossier médical "
    "complet (comptes rendus, analyses, imagerie, anatomopathologie) et votre carte de mutuelle ou d'assurance "
    "maladie.</li>"
    "<li><strong>Suivez vous-même votre demande</strong> auprès de votre caisse jusqu'à l'accord. Dès que vous le "
    "recevez, apportez-en une copie au service qui vous traite.</li>"
    "</ol>")
CNOPS = ('<div class="callout callout-alerte"><strong>Vous êtes affilié(e) à la CNOPS ?</strong> Elle exige les '
         "documents originaux. Avant tout dépôt, demandez un duplicata de chaque examen au laboratoire ou au centre "
         "qui l'a réalisé, ou faites des photocopies couleur. Gardez toujours une copie de ce que vous déposez.</div>")
RESTE = ('<div class="callout callout-info"><strong>Ce qui reste à votre charge :</strong> avec l\'ALD, en général '
         "<strong>5 %</strong> du tarif ; sans l'ALD, en général <strong>30 %</strong>. Ces pourcentages peuvent "
         "varier selon votre caisse. Ce reste à charge est parfois remboursé par une mutuelle complémentaire : "
         "renseignez-vous.</div>")
ALD_INTRO = ("<p>Le cancer peut être reconnu comme <strong>affection de longue durée (ALD)</strong>. Cette "
             "reconnaissance <strong>n'est pas automatique</strong> : c'est une demande à faire auprès de votre caisse. "
             "Elle réduit fortement la part des frais qui reste à votre charge.</p>")


def radiotherapie():
    f = "radiotherapie-prix-maroc-casablanca.html"
    s = lire(f)
    s = chapo(s, "<strong>La radiothérapie est prise en charge au Maroc</strong>, selon votre couverture : CNSS (qui "
                 "gère l'AMO), CNOPS, FAR ou mutuelle privée. Une <strong>demande d'accord préalable</strong> est "
                 "envoyée à votre caisse avant le début du traitement ; une fois l'accord obtenu, vous n'avancez pas "
                 "les frais. Si votre cancer est reconnu en <strong>affection de longue durée (ALD)</strong>, une "
                 "demande à faire auprès de votre caisse, la part qui reste à votre charge est fortement réduite.")
    s = bloc(s, "ald", ALD_INTRO + RESTE + "<h3>Comment obtenir l'ALD</h3>" + ETAPES_ALD + CNOPS,
             "L'ALD : une demande à faire, qui réduit votre reste à charge")
    s = bloc(s, "couvert",
             '<div class="tbl-wrap"><table class="empile"><thead><tr><th>Étape</th><th>Comment elle est prise en '
             'charge</th></tr></thead><tbody>'
             '<tr><td data-label="Étape">Consultation</td><td data-label="Comment elle est prise en charge">Réglée '
             "sur place, sans accord préalable. Le médecin remplit la feuille de soins de votre mutuelle pour le "
             "remboursement, selon votre couverture.</td></tr>"
             '<tr><td data-label="Étape">Radiothérapie : scanner de centrage, dosimétrie, séances, suivi</td>'
             '<td data-label="Comment elle est prise en charge">Accord préalable de votre caisse avant le début du '
             "traitement. Taux selon votre couverture. Une fois l'accord obtenu, pas d'avance de frais : vous réglez "
             "seulement la part restant à votre charge.</td></tr>"
             '<tr><td data-label="Étape">Techniques IMRT et VMAT</td><td data-label="Comment elle est prise en '
             'charge">En radiothérapie externe, un supplément peut être demandé pour ces techniques, parfois remboursé par les mutuelles privées ou complémentaires.</td></tr>'
             '<tr><td data-label="Étape">Chimiothérapie associée</td><td data-label="Comment elle est prise en '
             'charge">Même principe : accord préalable, taux selon votre couverture.</td></tr>'
             "</tbody></table></div>"
             '<p>La <a href="radiotherapie-stereotaxique-sbrt-casablanca">radiothérapie stéréotaxique</a>, le '
             '<a href="radiotherapie-igrt-casablanca">guidage par l\'image</a> et la '
             '<a href="curietherapie-casablanca">curiethérapie</a> suivent le même principe d\'accord préalable ; '
             "selon la technique, un supplément peut être demandé.</p>"
             "<p>Si vous n'avez pas de couverture, parlez-en au secrétariat : des solutions peuvent être étudiées.</p>")
    s = bloc(s, "demarches",
             "<ol>"
             "<li><strong>La consultation d'annonce.</strong> Le médecin vous explique le traitement proposé : "
             "technique, nombre de séances, durée. Elle se règle sur place.</li>"
             "<li><strong>Préparez votre dossier :</strong> dossier médical complet (au moins 4 photocopies), CIN, "
             "carte de mutuelle ou d'assurance maladie, et accord ALD si vous l'avez déjà.</li>"
             "<li><strong>Demandez l'ALD</strong> si ce n'est pas déjà fait (voir plus haut).</li>"
             "<li><strong>La demande de prise en charge de la radiothérapie</strong> est envoyée à votre caisse par "
             "la clinique ou l'hôpital : en même temps que la demande d'ALD (le plus rapide), ou après l'accord "
             "ALD.</li>"
             "<li><strong>L'ouverture du dossier.</strong> Une fois la prise en charge acceptée, vous passez au "
             "service de facturation pour ouvrir votre dossier et régler la part restant à votre charge.</li>"
             "<li><strong>Le scanner de centrage, la dosimétrie, puis les séances.</strong> Pour gagner du temps, le "
             "scanner de centrage peut être fait dès l'envoi de la demande de prise en charge.</li>"
             "</ol>"
             '<div class="cta-medical"><div><div>Besoin d\'aide pour vos démarches ?</div><div>Le secrétariat du Dr '
             "Rita Bentahila vous accompagne, de la demande d'ALD jusqu'au suivi de l'accord préalable.</div></div>"
             '<a href="contact">Prendre rendez-vous →</a></div>')
    s = bloc(s, "conseils",
             "<ul>"
             "<li><strong>Faites la demande d'ALD tôt :</strong> envoyée en même temps que la demande de prise en "
             "charge, c'est le plus rapide.</li>"
             "<li><strong>Demandez avant de commencer</strong> ce qui pourrait rester à votre charge (supplément "
             "pour certaines techniques, part non couverte).</li>"
             "<li><strong>Ne commencez pas le traitement</strong> sans l'accord de prise en charge.</li>"
             "<li><strong>Gardez une copie</strong> de tout ce que vous déposez.</li>"
             "<li><strong>Renseignez-vous auprès de votre mutuelle complémentaire :</strong> elle peut rembourser "
             "le reste à charge.</li>"
             "</ul>")
    s = faq(s, "faq", [
        ("Combien coûte une radiothérapie au Maroc ?",
         "Le tarif dépend du centre, de la technique et du nombre de séances. Ce que vous payez dépend surtout de "
         "votre couverture : après accord préalable, votre caisse prend en charge l'essentiel, et il reste en général "
         "5 % du tarif à votre charge avec l'ALD, contre 30 % sans. En radiothérapie externe, les techniques IMRT et VMAT "
         "peuvent entraîner un supplément, parfois remboursé par les mutuelles privées ou complémentaires."),
        ("Dois-je avancer les frais ?",
         "Non pour la radiothérapie : une fois l'accord préalable obtenu, vous réglez seulement la part restant à "
         "votre charge au service de facturation. La consultation, elle, se règle sur place ; le médecin remplit la "
         "feuille de soins de votre mutuelle pour le remboursement."),
        ("Le nombre de séances change-t-il la prise en charge ?",
         "Non. C'est l'ensemble du traitement qui fait l'objet de la demande de prise en charge. Le nombre de séances "
         "change le tarif, pas le principe de la prise en charge."),
        ("La radiothérapie stéréotaxique (SBRT) et la curiethérapie sont-elles couvertes ?",
         "Elles suivent le même principe que la radiothérapie classique : accord préalable de votre caisse, taux "
         "selon votre couverture."),
        ("Pourquoi un supplément peut-il être demandé ?",
         "Certaines techniques, comme l'IMRT ou la radiothérapie en arc (VMAT), peuvent entraîner un supplément qui "
         "n'est pas couvert par votre caisse. Renseignez-vous avant le début du traitement."),
        ("Combien de temps pour obtenir l'accord préalable ?",
         "De quelques jours à quelques semaines selon votre caisse. Pour gagner du temps, la demande de prise en "
         "charge peut partir en même temps que la demande d'ALD, et le scanner de centrage peut être fait dès l'envoi "
         "de la demande."),
        ("Que faire si je n'ai pas de couverture ?",
         "Parlez-en dès la première consultation. Des solutions peuvent être étudiées, comme la régularisation de "
         "votre couverture ou des programmes d'aide sociale."),
    ])
    s = description(s, "Coût de la radiothérapie au Maroc : prise en charge CNSS (AMO), CNOPS, FAR, mutuelles, "
                       "demande d'ALD, accord préalable et reste à charge.")
    ecrire(f, s)


def chimiotherapie():
    f = "prix-chimiotherapie-casablanca-maroc.html"
    s = lire(f)
    s = chapo(s, "<strong>La chimiothérapie est prise en charge au Maroc</strong>, selon votre couverture : CNSS "
                 "(qui gère l'AMO), CNOPS, FAR ou mutuelle privée. Une <strong>demande d'accord préalable</strong> "
                 "est envoyée à votre caisse avant la première séance ; une fois l'accord obtenu, vous n'avancez pas "
                 "les frais. La reconnaissance en <strong>affection de longue durée (ALD)</strong>, à demander, "
                 "réduit fortement ce qui reste à votre charge. <strong>Attention :</strong> l'immunothérapie, "
                 "certaines thérapies ciblées et certaines hormonothérapies ne sont pas prises en charge.")
    s = bloc(s, "ald", ALD_INTRO + RESTE + "<h3>Comment obtenir l'ALD</h3>" + ETAPES_ALD + CNOPS,
             "L'ALD : une demande à faire, qui réduit votre reste à charge")
    s = bloc(s, "selon-traitement",
             '<div class="tbl-wrap"><table class="empile"><thead><tr><th>Traitement</th><th>Prise en charge</th>'
             "</tr></thead><tbody>"
             '<tr><td data-label="Traitement">Consultation</td><td data-label="Prise en charge">Réglée sur place, '
             "sans accord préalable ; le médecin remplit la feuille de soins de votre mutuelle.</td></tr>"
             '<tr><td data-label="Traitement">Chimiothérapie</td><td data-label="Prise en charge">Accord préalable '
             "avant la première séance, taux selon votre couverture, pas d'avance de frais.</td></tr>"
             '<tr><td data-label="Traitement">Hormonothérapie</td><td data-label="Prise en charge">Selon le '
             "médicament : certaines sont couvertes, d'autres ne le sont pas.</td></tr>"
             '<tr><td data-label="Traitement">Thérapies ciblées</td><td data-label="Prise en charge">Selon le '
             "médicament : certaines sont couvertes après accord préalable, d'autres ne le sont pas.</td></tr>"
             '<tr><td data-label="Traitement">Immunothérapie</td><td data-label="Prise en charge">Pas prise en '
             "charge par les caisses. Une demande auprès de l'ANAM est possible.</td></tr>"
             "</tbody></table></div>"
             "<p>Votre médecin vous dit, avant de commencer, si le traitement prescrit est couvert et ce qui pourrait "
             "rester à votre charge.</p>"
             "<p>Si vous n'avez pas de couverture, parlez-en au secrétariat : des solutions peuvent être étudiées.</p>")
    s = bloc(s, "anam",
             "<p>L'immunothérapie n'est pas prise en charge par les caisses. Une <strong>demande peut être faite "
             "auprès de l'ANAM</strong> (Agence nationale de l'assurance maladie) :</p>"
             "<ol>"
             "<li>Le secrétariat du Dr Bentahila prépare le dossier : rapport médical détaillé, comptes rendus et "
             "résultats d'analyses.</li>"
             "<li>Le dossier est transmis à l'ANAM, qui l'étudie.</li>"
             "<li>La réponse peut prendre du temps. En attendant, un autre traitement peut être commencé, pour ne pas "
             "perdre de temps.</li>"
             "</ol>",
             "Immunothérapie : pas prise en charge, mais une demande ANAM est possible")
    s = bloc(s, "demarches",
             "<ol>"
             "<li><strong>La consultation.</strong> Le médecin vous explique le traitement proposé. Elle se règle sur "
             "place.</li>"
             "<li><strong>Préparez votre dossier :</strong> dossier médical complet, CIN, carte de mutuelle ou "
             "d'assurance maladie, et accord ALD si vous l'avez déjà.</li>"
             "<li><strong>Demandez l'ALD</strong> si ce n'est pas déjà fait (voir plus haut).</li>"
             "<li><strong>La demande d'accord préalable</strong> pour la chimiothérapie est envoyée à votre caisse "
             "avant la première séance.</li>"
             "<li><strong>Le traitement commence</strong> une fois l'accord obtenu, sans avance de frais : vous "
             "réglez seulement la part restant à votre charge.</li>"
             "</ol>"
             '<div class="cta-medical"><div><div>Besoin d\'aide pour vos démarches ?</div><div>Le secrétariat du Dr '
             "Rita Bentahila prépare avec vous les demandes d'ALD, d'accord préalable et, si besoin, le dossier ANAM."
             '</div></div><a href="contact">Prendre rendez-vous →</a></div>')
    s = bloc(s, "conseils",
             "<ul>"
             "<li><strong>Faites la demande d'ALD tôt</strong> : elle réduit fortement votre reste à charge.</li>"
             "<li><strong>Demandez avant de commencer</strong> si le traitement prescrit est couvert.</li>"
             "<li><strong>Si une immunothérapie est envisagée</strong>, le dossier ANAM se prépare tôt.</li>"
             "<li><strong>Gardez une copie</strong> de tout ce que vous déposez.</li>"
             "<li><strong>Renseignez-vous auprès de votre mutuelle complémentaire :</strong> elle peut rembourser "
             "le reste à charge.</li>"
             "</ul>")
    s = remplacer(s, "elle rédige les rapports médicaux nécessaires aux dossiers ALD, d'accord préalable et ANAM",
                  "elle remplit les dossiers d'ALD et rédige les rapports médicaux nécessaires aux demandes d'accord "
                  "préalable et ANAM")
    s = faq(s, "faq", [
        ("Combien coûte une chimiothérapie au Maroc ?",
         "Le coût dépend du traitement prescrit, du nombre de séances et du centre. Ce que vous payez dépend surtout "
         "de votre couverture : après accord préalable, votre caisse prend en charge l'essentiel, et la "
         "reconnaissance en ALD réduit fortement ce qui reste à votre charge (en général 5 % du tarif, contre 30 % "
         "sans, selon les caisses)."),
        ("Dois-je avancer les frais ?",
         "Non pour la chimiothérapie : une fois l'accord préalable obtenu, vous réglez seulement la part restant à "
         "votre charge. La consultation, elle, se règle sur place ; le médecin remplit la feuille de soins de votre "
         "mutuelle."),
        ("L'immunothérapie est-elle remboursée au Maroc ?",
         "Non, elle n'est pas prise en charge par les caisses. Une demande peut être faite auprès de l'ANAM ; en "
         "attendant la réponse, un autre traitement peut être commencé."),
        ("L'hormonothérapie et les thérapies ciblées sont-elles prises en charge ?",
         "Cela dépend du médicament : certaines sont couvertes, d'autres ne le sont pas. Votre médecin vous le "
         "précise avant de commencer."),
        ("Quels documents faut-il fournir ?",
         "Votre CIN, votre carte de mutuelle ou d'assurance maladie, votre dossier médical complet (comptes rendus, "
         "analyses, imagerie, anatomopathologie) et votre accord ALD si vous l'avez. La CNOPS exige les documents "
         "originaux. Pour l'ANAM, un rapport médical détaillé du médecin s'y ajoute."),
    ], "Questions fréquentes sur la prise en charge")
    s = description(s, "Coût de la chimiothérapie au Maroc : prise en charge CNSS (AMO), CNOPS, FAR, mutuelles, "
                       "ALD, accord préalable. Immunothérapie : demande ANAM.")
    ecrire(f, s)


if __name__ == "__main__":
    radiotherapie()
    chimiotherapie()
    print("ok")
