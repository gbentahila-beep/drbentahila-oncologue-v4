"""Libellés répétés d'une page à l'autre (gabarit des pages de contenu)."""

# Textes entiers (entre deux balises), valables sur les pages au gabarit standard
GABARIT = {
    "Accueil": "الرئيسية",
    "Vue d'ensemble": "نظرة عامة",
    "Sur cette page": "في هذه الصفحة",
    "Un avis sur votre dossier ?": "هل تريد رأيًا في ملفك؟",
    "Consultations à Casablanca : Hôpital Cheikh Khalifa et Hôpital Général de Casablanca.":
        "الاستشارات بالدار البيضاء: مستشفى الشيخ خليفة والمستشفى العام بالدار البيضاء.",
    "Questions fréquentes": "أسئلة شائعة",
    "En savoir plus": "اقرأ المزيد",
    "Précédent": "السابق",
    "Suivant": "التالي",
    "Approfondir — pages liées": "مزيد من المعلومات — صفحات ذات صلة",
}

# Étiquettes des cartes « pages liées »
ETIQUETTES = {
    "Hub": "محور",
    "Patient": "خدمة",
    "Traitement": "علاج",
    "À propos": "من نحن",
    "FAQ": "أسئلة",
}

# Fragments d'attributs
ATTRIBUTS = [
    ('<nav aria-label="Sur cette page">', '<nav aria-label="في هذه الصفحة">'),
    ('<section aria-label="Articles liés"', '<section aria-label="مقالات ذات صلة"'),
]

# Encadré « Vous ne savez pas par où commencer ? », rôle du médecin, lieux (textes entiers)
GABARIT.update({
    "Vous ne savez pas par où commencer ?": "لا تعرف من أين تبدأ؟",
    "Hôpital Universitaire International Cheikh Khalifa &amp; Hôpital Général de Casablanca":
        "المستشفى الجامعي الدولي الشيخ خليفة والمستشفى العام بالدار البيضاء",
    "Ou faire une demande en ligne": "أو اطلب موعدًا عبر الإنترنت",
    "Le rôle du Dr Bentahila": "دور الدكتورة بنتهيلة",
    "Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa (Casablanca) et à l'Hôpital "
    "Général de Casablanca (Sidi Bernoussi).":
        "الاستشارات والعلاجات في المستشفى الجامعي الدولي الشيخ خليفة (الدار البيضاء) وفي المستشفى العام بالدار البيضاء "
        "(سيدي البرنوصي).",
    "Lire l'article": "اقرأ المقال",
})

# Titres de pages (cartes « pages liées », précédent / suivant)
GABARIT.update({
    "Traitements du cancer": "علاج السرطان",
    "Tous les traitements du cancer": "جميع علاجات السرطان",
    "Radiothérapie du cancer": "العلاج بالأشعة للسرطان",
    "Traitements médicaux": "العلاجات الدوائية",
    "Second avis oncologique": "الرأي الطبي الثاني في الأورام",
    "Guides patients": "أدلة المرضى",
    "Chimiothérapie": "العلاج الكيميائي",
    "Immunothérapie": "العلاج المناعي",
    "Radiothérapie externe": "العلاج بالأشعة الخارجية",
    "Dr Rita Bentahila": "د. غيثة بنتهيلة",
})

ETIQUETTES.update({"Pratique": "عملي", "Comparatif": "مقارنة"})


def redige(date_ar, br="<br/>"):
    """Ligne « Rédigé par … Mis à jour en novembre 2026 » (date_ar : mois et année en arabe)."""
    return (f"<span>Rédigé par le <strong>Dr Rita Bentahila</strong> (Oncologue Radiothérapeute){br}Mis à jour en "
            f"novembre 2026</span>",
            f"<span>بقلم <strong>الدكتورة غيثة بنتهيلة</strong> (طبيبة الأورام والعلاج بالأشعة){br}آخر تحديث: "
            f"{date_ar}</span>")
