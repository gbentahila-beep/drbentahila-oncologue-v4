#!/usr/bin/env python3
"""Page arabe « Cancers digestifs : venir de l'étranger » (ar/cancers-digestifs-traitement-maroc-afrique.html).

Usage : python3 scripts/arabe/digestifs_etranger_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (ETAPES_ETRANGER_T, ETIQUETTES, ETRANGER_D, FRAGMENTS_GUIDE, GABARIT, GUIDE,  # noqa: E402
                           PATIENTS_INTERNATIONAUX, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "cancers-digestifs-traitement-maroc-afrique"
DATE = "2026-12-05"
NOM = "السرطانات الهضمية"
TITRE = "السرطانات الهضمية: العلاج بالدار البيضاء للقادمين من الخارج | د. غيثة بنتهيلة"
DESCRIPTION = ("السرطانات الهضمية: القدوم من الخارج (أوروبا، إفريقيا) للعلاج بالدار البيضاء: المستقيم، والمريء، والمعدة، "
               "والقولون، والكبد. الملف، والإقامة، والمتابعة.")


def q(fr, ar):
    return (f"<summary><span class=q>{fr}</span></summary>", f"<summary>{ar}</summary>")


T = ETAPES_ETRANGER_T + [
    redige(mois(DATE), date_fr="décembre 2026"),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="patients-internationaux">Patients internationaux</a> › '
     "Cancers digestifs</nav>",
     f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="patients-internationaux">{PATIENTS_INTERNATIONAUX}</a> › '
     f'{NOM}</nav>'),
    ("<h1 class=\"pg-h1\">Cancers digestifs : venir se faire traiter à Casablanca depuis l'étranger</h1>",
     '<h1 class="pg-h1">السرطانات الهضمية: القدوم من الخارج للعلاج بالدار البيضاء</h1>'),
    ("<p class=\"pg-lead\">Des patients vivant à l'étranger, Marocains du monde installés en Europe ou au Canada, ou "
     "patients venant de toute l'Afrique, viennent à Casablanca pour le traitement d'un cancer du <strong>rectum</strong>, "
     "de l'<strong>œsophage</strong>, de l'<strong>estomac</strong>, du <strong>côlon</strong> ou du <strong>foie</strong>. "
     "Selon le cas, il s'agit d'une radiothérapie, souvent associée à une chimiothérapie, ou d'un traitement médical seul. "
     "La consultation a lieu à Casablanca : venez avec votre dossier médical complet. Selon votre situation, voir aussi le "
     "guide <a href=\"marocains-du-monde-cancer-casablanca\">Marocains du monde (MRE)</a> ou celui des <a "
     "href=\"patients-africains-cancer-maroc\">patients d'Afrique</a>.</p>",
     "<p class=\"pg-lead\">يأتي إلى الدار البيضاء مرضى يعيشون في الخارج، من مغاربة العالم المقيمين في أوروبا أو كندا، أو من "
     "مرضى قادمين من مختلف أنحاء إفريقيا، لعلاج سرطان <strong>المستقيم</strong> أو <strong>المريء</strong> أو "
     "<strong>المعدة</strong> أو <strong>القولون</strong> أو <strong>الكبد</strong>. وحسب الحالة، يتعلق الأمر بالعلاج "
     "بالأشعة، الذي غالبًا ما يُقرن بالعلاج الكيميائي، أو بعلاج دوائي وحده. تجري الاستشارة بالدار البيضاء: أحضِر ملفك الطبي "
     "كاملًا. وحسب وضعك، راجع أيضًا دليل <a href=\"marocains-du-monde-cancer-casablanca\">مغاربة العالم</a> أو دليل <a "
     "href=\"patients-africains-cancer-maroc\">المرضى القادمين من إفريقيا</a>.</p>"),
    ('alt="Traitement des cancers digestifs à Casablanca par le Dr Rita Bentahila, pour les patients venant de '
     'l\'étranger"',
     'alt="علاج السرطانات الهضمية بالدار البيضاء لدى الدكتورة غيثة بنتهيلة، للمرضى القادمين من الخارج"'),
    ("<p>Les symptômes, les examens et les traitements sont expliqués en détail sur la page <a "
     "href=\"cancers-digestifs-casablanca\">cancers digestifs</a>.</p>",
     "<p>الأعراض والفحوصات والعلاجات مشروحة بالتفصيل في صفحة <a href=\"cancers-digestifs-casablanca\">السرطانات "
     "الهضمية</a>.</p>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle vous reçoit en consultation "
     "à Casablanca, réalise la radiothérapie, prescrit la chimiothérapie et les autres traitements médicaux, et organise le "
     "suivi avec votre gastro-entérologue et votre chirurgien.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تستقبلك في "
     "الاستشارة بالدار البيضاء، وتُجري العلاج بالأشعة، وتصف العلاج الكيميائي والعلاجات الدوائية الأخرى، وتنظّم المتابعة مع "
     "طبيبك المختص في أمراض الجهاز الهضمي وجرّاحك.</p>"),
    q("Combien de temps <span class=nw>faut-il</span> rester ?", "كم من الوقت يجب البقاء؟"),
    q("L'opération <span class=nw>peut-elle</span> se faire dans mon pays ?", "هل يمكن إجراء العملية الجراحية في بلدي؟"),
    q("Le suivi <span class=nw>peut-il</span> se faire dans mon pays ?", "هل يمكن أن تتم المتابعة في بلدي؟"),
]

D = {
    "le compte rendu de l'endoscopie (coloscopie ou fibroscopie) et de la biopsie (anatomopathologie) ;":
        "تقرير التنظير (تنظير القولون أو التنظير الهضمي العلوي) والخزعة (التشريح المرضي)؛",
    "le scanner et, pour le rectum, l'IRM du bassin, avec les images ;":
        "الفحص بالسكانير، وبالنسبة للمستقيم، الرنين المغناطيسي للحوض، مع الصور؛",
    "le compte rendu d'opération si vous avez été opéré ;": "تقرير العملية الجراحية إذا كنت قد خضعت لها؛",
    "une prise de sang récente, avec les marqueurs s'ils ont été dosés, vos autres maladies et médicaments.":
        "تحليل دم حديث، مع الواسمات إن أُجري تحليلها، وأمراضك الأخرى وأدويتك.",
    "Radiothérapie associée à une chimiothérapie (rectum, œsophage)": "العلاج بالأشعة مع العلاج الكيميائي (المستقيم، المريء)",
    "Souvent cinq à six semaines": "غالبًا من خمسة إلى ستة أسابيع",
    "Radiothérapie courte du rectum": "العلاج بالأشعة القصير للمستقيم",
    "Environ une semaine": "أسبوع تقريبًا",
    "Plusieurs mois : parfois en alternance avec votre pays": "عدة أشهر: أحيانًا بالتناوب مع بلدك",
    "La chirurgie, quand elle est prévue, se fait souvent quelques semaines après la radiothérapie : elle peut être "
    "réalisée à Casablanca ou dans votre pays, selon ce qui est possible.":
        "حين تكون الجراحة مقرّرة، تُجرى غالبًا بعد العلاج بالأشعة ببضعة أسابيع: ويمكن إجراؤها بالدار البيضاء أو في بلدك، "
        "حسب ما هو ممكن.",
    "Au retour, vous recevez un compte rendu détaillé pour votre médecin et votre chirurgien. Les examens de contrôle "
    "(scanner, prise de sang, endoscopie) peuvent souvent être faits dans votre pays.":
        "عند العودة، تتسلّم تقريرًا مفصّلًا لطبيبك وجرّاحك. ويمكن في الغالب إجراء فحوصات المراقبة (السكانير، وتحليل الدم، "
        "والتنظير) في بلدك.",
    "Questions fréquentes": "أسئلة شائعة",
    "Quels cancers digestifs peuvent être traités à Casablanca ?": "ما السرطانات الهضمية التي يمكن علاجها بالدار البيضاء؟",
    "Les cancers du rectum, de l'œsophage, de l'estomac, du côlon, du foie et du pancréas, selon le traitement proposé.":
        "سرطانات المستقيم، والمريء، والمعدة، والقولون، والكبد، والبنكرياس، حسب العلاج المقترح.",
    "Souvent cinq à six semaines pour une radiothérapie associée à une chimiothérapie, environ une semaine pour une "
    "radiothérapie courte du rectum.":
        "غالبًا من خمسة إلى ستة أسابيع للعلاج بالأشعة مع العلاج الكيميائي، وأسبوع تقريبًا للعلاج بالأشعة القصير للمستقيم.",
    "Parfois, oui. Cela se discute selon le cancer et ce qui est possible dans votre pays.":
        "أحيانًا، نعم. ويُناقَش ذلك حسب نوع السرطان وما هو ممكن في بلدك.",
    "Les comptes rendus d'endoscopie, de biopsie et d'imagerie avec les images, et le compte rendu d'opération si vous avez "
    "été opéré.":
        "تقارير التنظير والخزعة والتصوير مع الصور، وتقرير العملية الجراحية إذا كنت قد خضعت لها.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", PATIENTS_INTERNATIONAUX, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE, **ETRANGER_D}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(NOM, ["سرطانات الجهاز الهضمي"],
                                              associatedAnatomy=["القولون", "المستقيم", "المعدة", "الكبد", "المريء",
                                                                 "البنكرياس"])})
