"""Gabarit des pages « cancer X — patients venant d'Afrique » (modèle E) : angle logistique uniquement,
le contenu médical renvoie vers la page pathologie."""

ETAPES = ("<ol>"
          "<li><strong>Envoyez votre dossier</strong> au secrétariat par WhatsApp ou e-mail.</li>"
          "<li><strong>Le dossier est étudié</strong> : vous recevez une première orientation, la durée de séjour à "
          "prévoir et la liste des examens éventuellement à compléter.</li>"
          "<li><strong>À Casablanca</strong>, une consultation confirme le traitement, puis celui-ci commence.</li>"
          "<li><strong>Au retour</strong>, un compte rendu détaillé est remis pour votre médecin, et le suivi est "
          "organisé à distance avec lui.</li>"
          "</ol>"
          "<p>Un avis définitif n'est jamais donné à distance : le traitement est confirmé après vous avoir examiné. "
          "Pour préparer le voyage : <a href=\"traitement-cancer-maroc\">guide pratique</a> et "
          "<a href=\"patients-africains-cancer-maroc\">patients d'Afrique francophone</a>.</p>")

LIEUX = ("<p>Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa (Casablanca, Hay "
         "Hassani) et à l'Hôpital Général de Casablanca (Sidi Bernoussi). Les échanges se font en français.</p>")


def page_e(fichier, intro, dossier, durees, sur_place, retour, role, faq, description, page_medicale, nom,
           **extra):
    sections = [
        {"id": "dossier", "titre": "Ce qu'il faut envoyer pour l'étude du dossier", "blocs": [
            ("html", "<ul>" + "".join(f"<li>{x}</li>" for x in dossier) + "</ul>"),
            ("cta", {"titre": "Faire étudier votre dossier avant de venir",
                     "texte": "Envoyez vos comptes rendus au secrétariat du Dr Rita Bentahila par WhatsApp ou "
                              "e-mail."})]},
        {"id": "etapes", "titre": "Les étapes, de votre pays au retour", "blocs": [("html", ETAPES)]},
        {"id": "duree", "titre": "Combien de temps rester à Casablanca ?", "blocs": [
            ("table", (["Traitement", "Durée habituelle sur place"], durees)),
            ("html", f"<p>{sur_place}</p>")]},
        {"id": "retour", "titre": "Le suivi au retour dans votre pays", "blocs": [("html", f"<p>{retour}</p>")]},
        {"id": "medical", "titre": "Comprendre la maladie et ses traitements", "blocs": [("html",
            f"<p>Les symptômes, les examens et les traitements sont expliqués en détail sur la page "
            f"<a href=\"{page_medicale}\">{nom}</a>.</p>")]},
        {"id": "prise-en-charge", "titre": "Le rôle du Dr Bentahila", "blocs": [("medecin", f"<p>{role}</p>" + LIEUX)]},
    ]
    c = {"fichier": fichier, "fin": r"<div class=pnrow>", "sommaire": [],
         "reponse": f"<p style=\"margin:0;\">{intro}</p>", "sections": sections, "description": description,
         "faq_titre": "Questions fréquentes", "faq": faq}
    c.update(extra)
    return c
