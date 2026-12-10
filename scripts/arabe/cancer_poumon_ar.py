#!/usr/bin/env python3
"""Page arabe « Cancer du poumon » (ar/cancer-poumon-casablanca.html), page d'orientation vers les deux types.

Usage : python3 scripts/arabe/cancer_poumon_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "cancer-poumon-casablanca"
DATE = "2026-12-10"
NOM = "سرطان الرئة"
CANCERS = "السرطانات"
TITRE = f"{NOM} بالدار البيضاء: الأنواع والعلاجات"
DESCRIPTION = (f"{NOM} بالدار البيضاء: النوع غير صغير الخلايا والنوع صغير الخلايا، والأعراض، والعلاجات. أدلة للمرضى، "
               "د. غيثة بنتهيلة.")
NSCLC = "Cancer du poumon non à petites cellules"
SCLC = "Cancer du poumon à petites cellules"

T = [
    redige(mois(DATE), date_fr="décembre 2026"),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="cancers-casablanca">Cancers</a> › Cancer du '
     "poumon</nav>",
     f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="cancers-casablanca">{CANCERS}</a> › {NOM}'
     "</nav>"),
    ('<h1 class="pg-h1">Cancer du poumon pris en charge à Casablanca</h1>',
     f'<h1 class="pg-h1">التكفّل ب{NOM} بالدار البيضاء</h1>'),
    ('<p class="pg-lead">Il existe deux grands types de <strong>cancer du poumon</strong>, qui ne se traitent pas de la même '
     "façon : le cancer « non à petites cellules », le plus fréquent, et le cancer « à petites cellules ». C'est la biopsie "
     "qui indique le type. Choisissez ci-dessous celui qui vous concerne pour accéder au guide patient dédié.</p>",
     f'<p class="pg-lead">يوجد نوعان كبيران من <strong>{NOM}</strong>، لا يُعالَجان بالطريقة نفسها: السرطان «غير صغير '
     "الخلايا»، وهو الأكثر شيوعًا، والسرطان «صغير الخلايا». والخزعة هي التي تحدّد النوع. اختر أدناه النوع الذي يخصّك "
     "للوصول إلى دليل المرضى الخاص به.</p>"),
    ('alt="Cancer du poumon pris en charge à Casablanca par Dr Rita Bentahila"',
     f'alt="التكفّل ب{NOM} بالدار البيضاء لدى الدكتورة غيثة بنتهيلة"'),
    ("<li><strong>la chirurgie</strong>, pour les tumeurs découvertes tôt ;</li>",
     "<li><strong>الجراحة</strong>، للأورام المكتشفة مبكرًا؛</li>"),
    ('<li><strong>la radiothérapie</strong>, dont la <a href="radiotherapie-stereotaxique-sbrt-casablanca">radiothérapie '
     "stéréotaxique</a> pour les petites tumeurs qui ne peuvent pas être opérées ;</li>",
     '<li><strong>العلاج بالأشعة</strong>، ومنه <a href="radiotherapie-stereotaxique-sbrt-casablanca">العلاج بالأشعة '
     "التجسيمي</a> للأورام الصغيرة التي لا يمكن استئصالها جراحيًا؛</li>"),
    ('<li><strong>les traitements médicaux</strong> : <a href="chimiotherapie-casablanca">chimiothérapie</a>, <a '
     'href="immunotherapie-casablanca">immunothérapie</a>, <a href="therapies-ciblees-casablanca">thérapies ciblées</a>.'
     "</li>",
     '<li><strong>العلاجات الدوائية</strong>: <a href="chimiotherapie-casablanca">العلاج الكيميائي</a>، و<a '
     'href="immunotherapie-casablanca">العلاج المناعي</a>، و<a href="therapies-ciblees-casablanca">العلاجات '
     "الموجّهة</a>.</li>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Pour le cancer du poumon, elle "
     "prescrit les traitements médicaux et réalise la radiothérapie, dont la radiothérapie stéréotaxique, en lien avec "
     'votre pneumologue et votre chirurgien thoracique. <a href="a-propos-casablanca">En savoir plus sur son parcours '
     "→</a></p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. بالنسبة لسرطان "
     "الرئة، تصف العلاجات الدوائية وتُجري العلاج بالأشعة، ومنه العلاج بالأشعة التجسيمي، بالتنسيق مع طبيب الأمراض "
     'الصدرية وجرّاح الصدر المعالجين لك. <a href="a-propos-casablanca">اقرأ المزيد عن مسارها ←</a></p>'),
    ("<summary><span class=q>Le cancer du poumon <span class=nw>touche-t-il</span> les <span class=nw>non-fumeurs</span> ?"
     "</span></summary>",
     "<summary>هل يصيب سرطان الرئة غير المدخنين؟</summary>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> arrêter de fumer après le diagnostic ?</span></summary>",
     "<summary>هل يجب الإقلاع عن التدخين بعد التشخيص؟</summary>"),
    ("<summary><span class=q>Le traitement <span class=nw>est-il</span> pris en charge ?</span></summary>",
     "<summary>هل يُتكفَّل بالعلاج؟</summary>"),
]

# Sections ajoutées aux pages carrefour (audit SEO technique, décembre 2026)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "refonte", "contenus"))
from _enrichissement_hubs import paires_ar  # noqa: E402

T += paires_ar("cancer-poumon-casablanca.html")

D = {
    "Choisissez votre type de cancer du poumon": "اختر نوع سرطان الرئة الذي يخصّك",
    "Les traitements en bref": "العلاجات باختصار",
    NSCLC: "سرطان الرئة غير صغير الخلايا",
    "Environ 85 % des cas. Les analyses de la tumeur guident souvent le choix du traitement.":
        "نحو 85% من الحالات. وغالبًا ما توجّه تحاليل الورم اختيار العلاج.",
    SCLC: "سرطان الرئة صغير الخلايا",
    "Environ 15 % des cas, très lié au tabac. Il évolue plus vite et se traite rapidement.":
        "نحو 15% من الحالات، وهو مرتبط بقوة بالتدخين. يتطور بسرعة أكبر ويُعالَج بسرعة.",
    "Les symptômes": "الأعراض",
    "Toux qui dure, crachats de sang, essoufflement : quand consulter.":
        "سعال مستمر، وبصق الدم، وضيق التنفس: متى يجب الاستشارة.",
    "Un scanner ou une biopsie du poumon vous inquiète ?": "هل يقلقك فحص سكانير أو خزعة للرئة؟",
    "Selon le type et le stade, le traitement associe :": "حسب النوع والمرحلة، يجمع العلاج بين:",
    "Arrêter de fumer, même au moment du diagnostic, améliore la tolérance et l'efficacité des traitements.":
        "الإقلاع عن التدخين، ولو عند التشخيص، يحسّن تحمّل العلاجات وفعاليتها.",
    "Quels sont les deux types de cancer du poumon ?": "ما هما نوعا سرطان الرئة؟",
    "Le cancer non à petites cellules, le plus fréquent, et le cancer à petites cellules, plus rapide et très lié au tabac. "
    "Ils ne se traitent pas de la même façon.":
        "السرطان غير صغير الخلايا، وهو الأكثر شيوعًا، والسرطان صغير الخلايا، وهو أسرع ومرتبط بقوة بالتدخين. ولا يُعالَجان "
        "بالطريقة نفسها.",
    "Pourquoi analyser la tumeur ?": "لماذا يُحلَّل الورم؟",
    "Pour certains cancers non à petites cellules, l'analyse de la tumeur permet de proposer une thérapie ciblée ou une "
    "immunothérapie adaptée.":
        "بالنسبة لبعض السرطانات غير صغيرة الخلايا، يتيح تحليل الورم اقتراح علاج موجّه أو علاج مناعي ملائم.",
    "Oui. Le tabac est la première cause, mais il touche aussi des personnes qui n'ont jamais fumé.":
        "نعم. فالتدخين هو السبب الأول، لكنه يصيب أيضًا أشخاصًا لم يدخّنوا قط.",
    "Oui. Cela améliore la tolérance et l'efficacité des traitements. Une aide est possible.":
        "نعم. فذلك يحسّن تحمّل العلاجات وفعاليتها. ويمكن الحصول على مساعدة.",
    "En grande partie : la chimiothérapie et la radiothérapie sont couvertes selon votre caisse (CNSS, CNOPS, FAR, mutuelle "
    "ou assurance privée), après accord préalable, et la reconnaissance en ALD réduit le reste à charge. L'immunothérapie "
    "et certaines thérapies ciblées ne sont pas prises en charge ; pour l'immunothérapie, une demande auprès de l'ANAM est "
    "possible.":
        "في جزء كبير منه: العلاج الكيميائي والعلاج بالأشعة مغطّيان حسب صندوقك (CNSS، أو CNOPS، أو FAR، أو التعاضدية، أو "
        "التأمين الخاص)، بعد الموافقة المسبقة، والاعتراف بالمرض المزمن طويل الأمد يقلّص المبلغ الباقي على عاتقك. أما "
        "العلاج المناعي وبعض العلاجات الموجّهة فلا يُتكفَّل بها؛ وبالنسبة للعلاج المناعي، يمكن تقديم طلب إلى الوكالة "
        "الوطنية للتأمين الصحي (ANAM).",
    "Cancers": CANCERS,
    "Cancers ORL": "سرطانات الأنف والأذن والحنجرة",
    "Cancer du poumon (NSCLC)": "سرطان الرئة غير صغير الخلايا",
    "Pour aller plus loin": "لمزيد من المعلومات",
    "Tous les cancers": "جميع السرطانات",
    "Oligométastases": "النقائل القليلة",
    "Second avis cancer": "الرأي الطبي الثاني",
    "Service": "خدمة",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", CANCERS, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
