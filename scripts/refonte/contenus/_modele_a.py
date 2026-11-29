"""Gabarit commun du modèle A (page pathologie)."""

LIEUX = ("<li><strong>Lieux de consultation et de traitement :</strong> Hôpital Universitaire International Cheikh "
         "Khalifa (Casablanca) et Hôpital Général de Casablanca (Sidi Bernoussi).</li>")


FEMININ = {"cancer-col-uterus-casablanca.html", "cancer-endometre-casablanca.html", "cancer-ovaire-casablanca.html",
           "cancer-vagin-casablanca.html", "cancer-vulve-casablanca.html", "sarcome-uterin-casablanca.html"}


def page_a(fichier, nom, essentiel, comprendre, examens, traitements, quotidien, faq,
           coordination="les autres médecins qui vous suivent", ald=None, apporter=None,
           cta_titre="Vous venez d'apprendre votre diagnostic ?", examens_note=None, description=None,
           nom_court=None):
    """nom : « le cancer du côlon » ; nom_court : « Comprendre le cancer du côlon » sert de titre."""
    titre_comprendre = "Comprendre " + (nom_court or nom)
    ald = ald or (f"<li><strong>Prise en charge :</strong> en tant qu'affection de longue durée (ALD), {nom} est "
                  "couvert par l'AMO, la CNSS, la CNOPS et la plupart des mutuelles, après accord préalable. Le "
                  "secrétariat vous aide à préparer le dossier.</li>")
    apporter = apporter or ("comptes-rendus de biopsie et d'opération si elle a eu lieu, imageries sur CD ou clé USB, "
                            "derniers bilans sanguins")
    exam_blocs = [("table", (["Examen", "À quoi il sert"], examens))]
    patient = "patiente" if fichier in FEMININ else "patient"
    exam_blocs.append(("html", "<p>" + (examens_note or "Tous ces examens ne sont pas nécessaires pour chaque "
                                         f"{patient} : ils sont demandés selon votre situation.") + "</p>"))
    c = {
        "fichier": fichier,
        "sommaire": [("comprendre", "Comprendre"), ("examens", "Examens"), ("traitements", "Traitements"),
                     ("quotidien", "Au quotidien"), ("prise-en-charge", "Prise en charge"), ("faq", "FAQ")],
        "essentiel_titre": "L'essentiel en 30 secondes",
        "essentiel": essentiel,
        "sections": [
            {"id": "comprendre", "titre": titre_comprendre, "blocs": [("html", comprendre)]},
            {"id": "examens", "titre": "Les examens et à quoi ils servent", "blocs": exam_blocs},
            {"id": "traitements", "titre": "Les traitements selon la situation", "blocs": [
                ("html", traitements),
                ("cta", {"titre": cta_titre,
                         "texte": "Le Dr Rita Bentahila peut relire votre dossier en consultation à Casablanca et "
                                  "vous expliquer les options."}),
            ]},
            {"id": "quotidien", "titre": "Vos questions de tous les jours", "blocs": [("acc", quotidien)]},
            {"id": "prise-en-charge", "titre": "Votre prise en charge avec le Dr Bentahila", "blocs": [
                ("medecin",
                 "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre "
                 "dossier, vous explique les options de traitement avec des mots simples et coordonne votre parcours "
                 f"avec {coordination}.</p><ul>" + LIEUX + ald +
                 f"<li><strong>À apporter :</strong> {apporter}.</li></ul>"),
            ]},
        ],
        "faq_titre": "Questions fréquentes",
        "faq": faq,
    }
    if description:
        c["description"] = description
    return c


FAQ_ALD = lambda nom: ("Comment fonctionne la prise en charge AMO, CNSS ou CNOPS ?",
                       f"{nom[0].upper() + nom[1:]} est reconnu comme affection de longue durée (ALD). Après un accord "
                       "préalable de votre organisme, une grande partie des soins est prise en charge. Le secrétariat "
                       "vous aide à constituer le dossier.")

# Tumeurs le plus souvent bénignes : pas d'affirmation automatique d'ALD
ALD_BENIN = ("<li><strong>Prise en charge :</strong> les consultations, examens et traitements sont pris en charge par "
             "l'AMO, la CNSS, la CNOPS et la plupart des mutuelles, selon votre couverture et après accord préalable "
             "pour les traitements. Le secrétariat vous aide à préparer le dossier.</li>")
FAQ_BENIN = ("Comment fonctionne la prise en charge AMO, CNSS ou CNOPS ?",
             "Les consultations, examens et traitements sont pris en charge selon votre couverture. Une demande d'accord "
             "préalable est faite pour la chirurgie ou la radiothérapie ; le secrétariat vous aide à constituer le "
             "dossier.")


def page_b(fichier, essentiel, sections, faq, texte_medecin, description, sommaire, cta=None,
           apporter="comptes-rendus médicaux (biopsie, imageries sur CD ou clé USB, opérations), derniers bilans "
                    "sanguins, liste de vos médicaments"):
    """Modèle B (traitement) : sections libres + encart standard de prise en charge."""
    c = {"fichier": fichier, "sommaire": sommaire, "essentiel_titre": "L'essentiel en 30 secondes",
         "essentiel": essentiel, "sections": list(sections), "faq_titre": "Questions fréquentes", "faq": faq,
         "description": description}
    if cta:
        c["sections"][-1]["blocs"].append(("cta", cta))
    c["sections"].append({"id": "prise-en-charge", "titre": "Votre prise en charge avec le Dr Bentahila", "blocs": [
        ("medecin", "<p>" + texte_medecin + "</p><ul>" + LIEUX +
         "<li><strong>Prise en charge :</strong> le cancer est reconnu comme affection de longue durée (ALD) : "
         "l'AMO, la CNSS, la CNOPS et la plupart des mutuelles couvrent une grande partie du traitement, après "
         "accord préalable.</li>"
         f"<li><strong>À apporter :</strong> {apporter}.</li></ul>")]})
    return c
