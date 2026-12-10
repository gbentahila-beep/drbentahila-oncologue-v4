"""Remplace les liens « En savoir plus » / « اقرأ المزيد » par un texte qui décrit
la page visée (FR + AR). Les scripts arabes (cancer_prostate_ar, curietherapie_ar,
guides_ar) produisent déjà les mêmes ancres. Idempotent :
python3 scripts/seo/contenu/p47_ancres_descriptives.py"""
import sys

RE, SBRT, CP, CG = ("radiotherapie-externe-casablanca", "radiotherapie-stereotaxique-sbrt-casablanca",
                    "curietherapie-prostate-casablanca", "curietherapie-gynecologique-casablanca")
QC = "quand-consulter-oncologue-casablanca"

# (page, lien FR, ancre FR, ancre AR, occurrences attendues)
LIENS = [
    ("cancer-prostate-casablanca", RE, "en savoir plus", "la radiothérapie externe en détail",
     "اقرأ المزيد", "تفاصيل العلاج بالأشعة الخارجية", 1),
    ("cancer-prostate-casablanca", SBRT, "en savoir plus", "la radiothérapie stéréotaxique en détail",
     "اقرأ المزيد", "تفاصيل العلاج بالأشعة التجسيمي", 1),
    ("cancer-prostate-casablanca", CP, "en savoir plus", "la curiethérapie de la prostate en détail",
     "اقرأ المزيد", "تفاصيل العلاج الإشعاعي الموضعي للبروستاتا", 1),
    ("curietherapie-casablanca", CG, "En savoir plus", "La curiethérapie gynécologique en détail",
     "اقرأ المزيد", "تفاصيل العلاج الإشعاعي الموضعي النسائي", 2),
    ("curietherapie-casablanca", CP, "En savoir plus", "La curiethérapie de la prostate en détail",
     "اقرأ المزيد", "تفاصيل العلاج الإشعاعي الموضعي للبروستاتا", 1),
    ("articles-cancer-casablanca", QC, "En savoir plus", "Tout savoir sur la consultation d'oncologie",
     "اقرأ المزيد", "كل ما يجب معرفته عن استشارة طب الأورام", 1),
    ("articles-cancer-casablanca", "effets-secondaires-radiotherapie-casablanca", "Détails",
     "Les effets secondaires de la radiothérapie", "التفاصيل", "الآثار الجانبية للعلاج بالأشعة", 1),
    ("articles-cancer-casablanca", "radiotherapie-prix-maroc-casablanca", "Voir le détail",
     "Le coût de la radiothérapie au Maroc", "اطّلع على التفاصيل", "تكلفة العلاج بالأشعة في المغرب", 1),
]


def remplacer(chemin, href, avant, apres, n):
    s = open(chemin, encoding="utf-8").read()
    a, b = f'<a href="{href}">{avant}</a>', f'<a href="{href}">{apres}</a>'
    if s.count(b) == n and a not in s:
        return "déjà fait"
    if s.count(a) != n:
        sys.exit(f"{chemin} : {a} trouvé {s.count(a)} fois, {n} attendu(s)")
    open(chemin, "w", encoding="utf-8").write(s.replace(a, b))
    return "remplacé"


# Réponse FAQ reprise dans les données structurées (FAQPage) de la page des guides
JSONLD = [
    ("articles-cancer-casablanca.html", 'second avis. En savoir plus."',
     'second avis. Tout savoir sur la consultation d\'oncologie."'),
    ("ar/articles-cancer-casablanca.html", 'ثانٍ. اقرأ المزيد."', 'ثانٍ. كل ما يجب معرفته عن استشارة طب الأورام."'),
    ("articles-cancer-casablanca.html", 'peuvent survenir. Détails."',
     'peuvent survenir. Les effets secondaires de la radiothérapie."'),
    ("ar/articles-cancer-casablanca.html", 'تأثر الجلد). التفاصيل."', 'تأثر الجلد). الآثار الجانبية للعلاج بالأشعة."'),
    ("articles-cancer-casablanca.html", 'reste à charge. Voir le détail."',
     'reste à charge. Le coût de la radiothérapie au Maroc."'),
    ("ar/articles-cancer-casablanca.html", 'على عاتقك. اطّلع على التفاصيل."',
     'على عاتقك. تكلفة العلاج بالأشعة في المغرب."'),
]


def remplacer_texte(chemin, avant, apres):
    s = open(chemin, encoding="utf-8").read()
    if apres in s and avant not in s:
        return "déjà fait"
    if s.count(avant) != 1:
        sys.exit(f"{chemin} : {avant} introuvable")
    open(chemin, "w", encoding="utf-8").write(s.replace(avant, apres))
    return "remplacé"


if __name__ == "__main__":
    for chemin, avant, apres in JSONLD:
        print(chemin, "FAQPage :", remplacer_texte(chemin, avant, apres))
    for page, href, fr0, fr1, ar0, ar1, n in LIENS:
        print(page, href, ":", remplacer(f"{page}.html", href, fr0, fr1, n),
              "/", remplacer(f"ar/{page}.html", f"/ar/{href}", ar0, ar1, n))
