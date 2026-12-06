#!/usr/bin/env python3
"""Page arabe « Cancer du sein : venir de l'étranger » (ar/traitement-cancer-sein-maroc-patientes-afrique.html).

Usage : python3 scripts/arabe/sein_etranger_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (ETAPES_ETRANGER_T_F, ETIQUETTES, ETRANGER_D_F, FRAGMENTS_GUIDE, GABARIT, GUIDE,  # noqa: E402
                           PATIENTS_INTERNATIONAUX, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "traitement-cancer-sein-maroc-patientes-afrique"
DATE = "2026-12-05"
NOM = "سرطان الثدي"
TITRE = "سرطان الثدي: العلاج بالدار البيضاء للقادمات من الخارج | د. غيثة بنتهيلة"
DESCRIPTION = ("سرطان الثدي: القدوم من الخارج (أوروبا، إفريقيا) للعلاج بالدار البيضاء. الملف الواجب إحضاره، ومدة الإقامة، "
               "والمتابعة بعد العودة.")


def q(fr, ar):
    return (f"<summary><span class=q>{fr}</span></summary>", f"<summary>{ar}</summary>")


T = ETAPES_ETRANGER_T_F + [
    redige(mois(DATE), date_fr="décembre 2026"),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="patients-internationaux">Patients internationaux</a> › '
     "Cancer du sein</nav>",
     f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="patients-internationaux">{PATIENTS_INTERNATIONAUX}</a> › '
     f'{NOM}</nav>'),
    ("<h1 class=\"pg-h1\">Cancer du sein : venir se faire traiter à Casablanca depuis l'étranger</h1>",
     '<h1 class="pg-h1">سرطان الثدي: القدوم من الخارج للعلاج بالدار البيضاء</h1>'),
    ("<p class=\"pg-lead\">Des patientes vivant à l'étranger, Marocaines du monde installées en Europe ou au Canada, ou "
     "patientes du Sénégal, de Côte d'Ivoire, du Cameroun et d'autres pays d'Afrique, viennent à Casablanca pour la "
     "<strong>radiothérapie</strong> ou les <strong>traitements médicaux</strong> de leur cancer du sein. La consultation a "
     "lieu à Casablanca : venez avec votre dossier médical complet. L'hormonothérapie, souvent prise pendant plusieurs "
     "années, se poursuit ensuite dans votre pays. Selon votre situation, voir aussi le guide <a "
     "href=\"marocains-du-monde-cancer-casablanca\">Marocains du monde (MRE)</a> ou celui des <a "
     "href=\"patients-africains-cancer-maroc\">patients d'Afrique</a>.</p>",
     "<p class=\"pg-lead\">تأتي إلى الدار البيضاء مريضات يعشن في الخارج، من مغربيات العالم المقيمات في أوروبا أو كندا، أو "
     "من مريضات قادمات من السنغال وكوت ديفوار والكاميرون وبلدان إفريقية أخرى، من أجل <strong>العلاج بالأشعة</strong> أو "
     "<strong>العلاجات الدوائية</strong> لسرطان الثدي. تجري الاستشارة بالدار البيضاء: أحضري ملفك الطبي كاملًا. أما العلاج "
     "الهرموني، الذي يُتناول غالبًا لعدة سنوات، فيتواصل بعد ذلك في بلدك. وحسب وضعك، راجعي أيضًا دليل <a "
     "href=\"marocains-du-monde-cancer-casablanca\">مغاربة العالم</a> أو دليل <a "
     "href=\"patients-africains-cancer-maroc\">المرضى القادمين من إفريقيا</a>.</p>"),
    ('alt="Traitement du cancer du sein à Casablanca par le Dr Rita Bentahila, pour les patientes venant de l\'étranger"',
     'alt="علاج سرطان الثدي بالدار البيضاء لدى الدكتورة غيثة بنتهيلة، للمريضات القادمات من الخارج"'),
    ("<p>Les symptômes, les examens et les traitements sont expliqués en détail sur la page <a "
     "href=\"cancer-sein-casablanca\">cancer du sein</a>.</p>",
     "<p>الأعراض والفحوصات والعلاجات مشروحة بالتفصيل في صفحة <a href=\"cancer-sein-casablanca\">سرطان الثدي</a>.</p>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle vous reçoit en consultation "
     "à Casablanca, réalise la radiothérapie du sein, prescrit les traitements médicaux et organise le suivi avec votre "
     "médecin.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تستقبلك في "
     "الاستشارة بالدار البيضاء، وتُجري العلاج بالأشعة للثدي، وتصف العلاجات الدوائية، وتنظّم المتابعة مع طبيبك.</p>"),
    q("<span class=nw>Peut-on</span> venir uniquement pour la radiothérapie ?", "هل يمكن القدوم من أجل العلاج بالأشعة فقط؟"),
    q("Combien de temps <span class=nw>faut-il</span> rester pour une radiothérapie du sein ?",
      "كم من الوقت يجب البقاء من أجل العلاج بالأشعة للثدي؟"),
    q("L'hormonothérapie <span class=nw>peut-elle</span> être suivie dans mon pays ?",
      "هل يمكن متابعة العلاج الهرموني في بلدي؟"),
    q("<span class=nw>Puis-je</span> venir accompagnée ?", "هل يمكنني القدوم برفقة أحد؟"),
]

D = {
    "le compte rendu de la biopsie et, si vous avez été opérée, celui de l'opération (anatomopathologie), avec les "
    "résultats des récepteurs hormonaux et de HER2 ;":
        "تقرير الخزعة، وتقرير العملية الجراحية إذا كنتِ قد خضعتِ لها (التشريح المرضي)، مع نتائج المستقبلات الهرمونية "
        "وفحص HER2؛",
    "la mammographie, l'échographie et, si elles ont été faites, l'IRM ou le scanner, avec les images ;":
        "تصوير الثدي بالأشعة، والفحص بالصدى، والرنين المغناطيسي أو السكانير إن أُجريا، مع الصور؛",
    "les traitements déjà reçus (chimiothérapie, chirurgie, hormonothérapie), avec les dates ;":
        "العلاجات التي تلقيتِها (العلاج الكيميائي، والجراحة، والعلاج الهرموني)، مع التواريخ؛",
    "une prise de sang récente, vos autres maladies et médicaments.": "تحليل دم حديث، وأمراضك الأخرى وأدويتك.",
    "Radiothérapie après chirurgie": "العلاج بالأشعة بعد الجراحة",
    "Le plus souvent trois à cinq semaines, parfois une seule": "في الغالب من ثلاثة إلى خمسة أسابيع، وأحيانًا أسبوع واحد",
    "Plusieurs mois : parfois une partie des cures peut se faire dans votre pays":
        "عدة أشهر: أحيانًا يمكن إجراء جزء من الدورات في بلدك",
    "Venir accompagnée est conseillé. Pendant la radiothérapie, les séances ont lieu en semaine : le week-end reste libre.":
        "يُنصح بالقدوم برفقة أحد. وخلال العلاج بالأشعة، تُجرى الجلسات من الاثنين إلى الجمعة، وتبقى عطلة نهاية الأسبوع حرة.",
    "Au retour, vous recevez un compte rendu détaillé. L'hormonothérapie, quand elle est prescrite, se poursuit avec votre "
    "médecin, et les contrôles (examen, mammographie) se font dans votre pays.":
        "عند العودة، تتسلّمين تقريرًا مفصّلًا. ويتواصل العلاج الهرموني، حين يكون موصوفًا، مع طبيبك، وتُجرى فحوصات المراقبة "
        "(الفحص السريري، وتصوير الثدي بالأشعة) في بلدك.",
    "Questions fréquentes": "أسئلة شائعة",
    "Oui. L'opération et la chimiothérapie peuvent être faites dans votre pays, et la radiothérapie à Casablanca.":
        "نعم. يمكن إجراء العملية الجراحية والعلاج الكيميائي في بلدك، والعلاج بالأشعة بالدار البيضاء.",
    "Le plus souvent trois à cinq semaines, parfois une seule, selon le schéma proposé.":
        "في الغالب من ثلاثة إلى خمسة أسابيع، وأحيانًا أسبوع واحد، حسب البروتوكول المقترح.",
    "Les comptes rendus de biopsie et d'opération, l'imagerie avec les images, et les traitements déjà reçus.":
        "تقارير الخزعة والعملية الجراحية، والتصوير مع الصور، والعلاجات التي تلقيتِها.",
    "Oui. Elle se prend en comprimés ou en injections, avec un suivi par votre médecin.":
        "نعم. يُتناول على شكل أقراص أو حقن، مع متابعة من طرف طبيبك.",
    "Oui, c'est conseillé, pour le soutien au quotidien et les consultations.":
        "نعم، يُنصح بذلك، للدعم في الحياة اليومية وخلال الاستشارات.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", PATIENTS_INTERNATIONAUX, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE, **ETRANGER_D_F}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(NOM, ["السرطانة الغدية للثدي"], anatomie="الثدي")})
