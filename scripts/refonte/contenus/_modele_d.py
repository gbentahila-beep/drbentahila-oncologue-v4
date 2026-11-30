"""Gabarit du modèle D (page carrefour), sur le modèle du pilote cancers-digestifs validé."""

LIEUX_ALD = ("<p>Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa (Casablanca) et à "
             "l'Hôpital Général de Casablanca (Sidi Bernoussi). Le cancer est reconnu comme affection de longue durée "
             "(ALD) : AMO, CNSS, CNOPS et mutuelles couvrent une grande partie des soins.</p>")


def carte(href, titre, texte):
    return (f'<a class=subtype-card href={href}><span class=subtype-card-t>{titre}</span>'
            f'<span class=subtype-card-d>{texte}</span><span class=subtype-card-cta>En savoir plus</span></a>')


def grille(cartes):
    return "<div class=subtype-grid>" + "".join(carte(*c) for c in cartes) + "</div>"


def page_d(fichier, intro, cartes, role, faq, description, titre_grille="Choisissez votre localisation",
           avant=None, apres=None, cta=None, **extra):
    """intro : phrase(s) de réponse ; cartes : [(href, titre, texte)] ; role : texte HTML du paragraphe médecin ;
    avant / apres : sections supplémentaires (liste de dicts) avant ou après le bloc « rôle »."""
    cta = cta or {"titre": "Vous ne savez pas par où commencer ?",
                  "texte": "Le Dr Rita Bentahila peut relire votre dossier en consultation à Casablanca et vous "
                           "orienter."}
    sections = [{"id": "localisations", "titre": titre_grille,
                 "blocs": [("html", grille(cartes)), ("cta", cta)]}]
    sections += avant or []
    sections.append({"id": "role", "titre": "Le rôle du Dr Bentahila", "blocs": [("html",
        f"<p>{role} <a href=\"a-propos-casablanca\">En savoir plus sur son parcours →</a></p>" + LIEUX_ALD)]})
    sections += apres or []
    c = {"fichier": fichier, "fin": r"<div class=pnrow>", "sommaire": [],
         "reponse": f"<p style=\"margin:0;\">{intro}</p>", "sections": sections,
         "description": description, "faq_titre": "Questions fréquentes", "faq": faq}
    c.update(extra)
    return c
