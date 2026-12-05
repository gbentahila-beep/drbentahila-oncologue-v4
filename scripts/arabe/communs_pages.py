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
