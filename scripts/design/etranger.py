#!/usr/bin/env python3
"""Patients venant de l'étranger ou de hors Casablanca : pas d'avis à distance (consigne du Dr Bentahila, nov. 2026).
La consultation a lieu à Casablanca ; le secrétariat donne le rendez-vous et la liste des documents à apporter."""
import glob
import re
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from outils_pages import lire, ecrire, faq_reponse  # noqa: E402

PAS_AVIS = ("Aucun avis n'est donné par téléphone ou WhatsApp : le traitement est décidé en consultation, à "
            "Casablanca, après vous avoir examiné.")

ETAPES = ("<ol>"
          "<li><strong>Prenez rendez-vous</strong> auprès du secrétariat (téléphone, WhatsApp ou formulaire) : il vous "
          "indique les documents à apporter.</li>"
          "<li><strong>Rassemblez votre dossier</strong> : comptes rendus de biopsie, d'opération et d'imagerie (avec "
          "les images), prises de sang récentes.</li>"
          "<li><strong>À Casablanca, la consultation</strong> : le Dr Bentahila vous examine, étudie votre dossier et "
          "vous propose le traitement, avec sa durée. Des examens complémentaires peuvent être demandés.</li>"
          "<li><strong>Au retour</strong>, un compte rendu détaillé est remis pour votre médecin.</li>"
          "</ol><p>" + PAS_AVIS + "</p>")

CTA = ('<div class="cta-medical"><div><div>Préparer votre venue</div><div>Le secrétariat du Dr Rita Bentahila vous '
       "donne un rendez-vous et la liste des documents à apporter.</div></div>")

GENERAL = [
    # chapô et textes d'introduction
    (r" Votre dossier peut être étudié avant le voyage, pour savoir quel traitement est proposé et combien de temps "
     r"prévoir sur place\.", " La première consultation a lieu à Casablanca : venez avec votre dossier médical complet."),
    (r" Votre dossier peut être étudié <strong>avant le voyage</strong>, pour savoir quel traitement est proposé et "
     r"combien de temps prévoir sur place\.", " La première consultation a lieu à Casablanca : venez avec votre "
     "dossier médical complet."),
    (r" Votre dossier peut être étudié avant le voyage\.", " La consultation a lieu à Casablanca : venez avec votre "
     "dossier médical complet."),
    (r" Votre dossier peut être étudié avant le voyage, et le suivi est organisé avec votre médecin à votre retour\.",
     " La consultation a lieu à Casablanca, et un compte rendu est remis pour votre médecin à votre retour."),
    (r"Au retour, le suivi est organisé avec votre médecin dans votre pays\.",
     "Au retour, un compte rendu détaillé est remis pour votre médecin."),
    (r"Au retour, le suivi est organisé avec votre médecin\.",
     "Au retour, un compte rendu détaillé est remis pour votre médecin."),
    # étapes et appel à l'action
    (r'<ol><li><strong>Envoyez votre dossier</strong>.*?</ol>(?:<p>Un avis (?:à distance ne remplace pas la '
     r'consultation|définitif n\'est jamais donné à distance)[^<]*(?:<a [^>]*>[^<]*</a>[^<]*)*</p>)?', ETAPES),
    (r'<div class="cta-medical"><div><div>Faire étudier votre dossier avant de venir</div><div>[^<]*</div></div>', CTA),
    (r'<div class="cta-medical"><div><div>Envoyez votre dossier avant de réserver votre billet</div><div>[^<]*</div>'
     r'</div>', CTA),
    (r"Ce qu'il faut envoyer pour l'étude du dossier", "Les documents à apporter à la consultation"),
    (r"La durée exacte vous est indiquée après l'étude de votre dossier\.",
     "La durée exacte vous est indiquée lors de la consultation."),
    (r"La durée exacte est indiquée après l'étude du dossier\.", "La durée exacte est indiquée lors de la consultation."),
    # suivi au retour
    (r", et le suivi est organisé à distance avec lui", ""),
    (r", avec un suivi à distance si besoin\.", "."),
    (r", avec un suivi à distance\.", "."),
    (r" et un suivi à distance\.", "."),
    (r"<li>les examens de contrôle peuvent souvent être faits dans votre pays, et leurs résultats envoyés au "
     r"secrétariat ;</li><li>votre médecin peut échanger avec le Dr Bentahila si besoin ;</li><li>une nouvelle venue "
     r"n'est proposée que si elle est utile\.</li>",
     "<li>les examens de contrôle peuvent souvent être faits dans votre pays, avec votre médecin.</li>"),
    (r"<li>vous savez comment envoyer vos résultats au secrétariat et qui appeler en cas de problème\.</li>",
     "<li>vous savez qui appeler en cas de problème.</li>"),
    (r"Le PSA est contrôlé régulièrement dans votre pays et les résultats peuvent être envoyés au secrétariat\.",
     "Le PSA est contrôlé régulièrement dans votre pays."),
    (r"Oui\. Le PSA est contrôlé sur place et les résultats envoyés au secrétariat ; ",
     "Oui. Le PSA est contrôlé dans votre pays et "),
    # rôle du médecin
    (r"Elle étudie votre dossier avant le voyage, ", "Elle vous reçoit en consultation à Casablanca, "),
    (r"Elle étudie les dossiers avant le voyage, ", "Elle reçoit les patients en consultation à Casablanca, "),
    # divers
    (r"Pour les patients venant d'autres pays d'Afrique, le dossier peut être étudié avant le voyage\.",
     "Les patients venant d'autres pays d'Afrique sont reçus en consultation à Casablanca."),
    (r"<strong>Envoyez-le si possible avant</strong> la consultation, pour qu'il puisse être étudié\.",
     "<strong>Apportez-le complet</strong> le jour de la consultation (comptes rendus et images)."),
    (r"Second avis cancer à distance", "Second avis cancer"),
    (r"Patients d'Afrique et d'ailleurs : votre dossier peut être étudié avant le voyage pour préparer votre séjour à "
     r"Casablanca\.", "Patients d'Afrique et d'ailleurs : préparez votre venue et votre consultation à Casablanca."),
]

FAQ = {
    "Mon dossier peut-il être étudié avant de venir ?":
        ("Peut-on avoir un avis avant de venir ?",
         "Non. " + PAS_AVIS + " Le secrétariat vous indique les documents à apporter."),
    "Comment se faire soigner d'un cancer au Maroc depuis l'Afrique ?":
        (None, "Prenez rendez-vous auprès du secrétariat, qui vous indique les documents à apporter. Le traitement et "
               "la durée du séjour sont décidés lors de la consultation à Casablanca."),
    "Quels documents envoyer ?": ("Quels documents apporter ?", None),
    "Je viens d'un autre pays : comment faire ?":
        (None, "Prenez rendez-vous auprès du secrétariat, qui vous indique les documents à apporter. La consultation "
               "a lieu à Casablanca : aucun avis n'est donné par téléphone ou WhatsApp."),
}


def json_remplacer(s, motif, repl):
    """Applique le même remplacement au texte brut (visible et données structurées, mêmes chaînes)."""
    return re.sub(motif, lambda m: repl, s, flags=re.S)


def traiter(f):
    s = lire(f)
    o = s
    for motif, repl in GENERAL:
        s = json_remplacer(s, motif, repl)
    for q, (q2, r) in FAQ.items():
        m = re.search(r'<summary>' + re.escape(q) + r'</summary><div class="?acc-body"?>(.*?)</div></details>', s, re.S)
        if m:
            nouveau = r if r is not None else m.group(1)
            if r is not None and m.group(1).startswith("<p>"):
                lien = re.search(r"(<a [^>]*>[^<]*</a>)</p>$", m.group(1))
                nouveau = "<p>" + r + (" " + lien.group(1) if lien else "") + "</p>"
            s = faq_reponse(s, q, nouveau, q2)
    if s != o:
        ecrire(f, s)
        print("modifié", f)


if __name__ == "__main__":
    for f in sorted(glob.glob("*.html")):
        traiter(f)
