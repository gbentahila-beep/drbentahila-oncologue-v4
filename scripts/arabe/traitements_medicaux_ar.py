#!/usr/bin/env python3
"""Page arabe « Traitements médicaux » (ar/traitements-medicaux-cancer-casablanca.html).

Usage : python3 scripts/arabe/traitements_medicaux_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ATTRIBUTS, ETIQUETTES, GABARIT, redige  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "traitements-medicaux-cancer-casablanca"
DATE = "2026-12-10"
TITRE = "العلاج الكيميائي والعلاج المناعي: العلاجات الدوائية للسرطان"
DESCRIPTION = ("العلاجات الدوائية للسرطان بالدار البيضاء: العلاج الكيميائي، والعلاج المناعي، والعلاجات الموجّهة، والعلاج "
               "الهرموني. كيف تجري، وكيف يتم التكفّل بها.")

T = ATTRIBUTS + [
    redige(mois(DATE), date_fr="décembre 2026"),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="traitements-cancer-casablanca">Traitements</a> › '
     'Traitements médicaux</nav>',
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="traitements-cancer-casablanca">العلاجات</a> › '
     'العلاجات الدوائية</nav>'),
    ('<h1 class="pg-h1">Traitements médicaux du cancer à Casablanca</h1>',
     '<h1 class="pg-h1">العلاجات الدوائية للسرطان بالدار البيضاء</h1>'),
    ('<p class="pg-lead">Les <strong>traitements médicaux du cancer</strong> se donnent en perfusion, en comprimés ou en '
     "injection. Contrairement à la chirurgie et à la radiothérapie, ils agissent <strong>dans tout le corps</strong>. Ils "
     "sont souvent associés aux autres traitements. Choisissez ci-dessous celui qui vous concerne.</p>",
     '<p class="pg-lead">تُعطى <strong>العلاجات الدوائية للسرطان</strong> عن طريق التسريب الوريدي أو الأقراص أو الحقن. '
     "وعلى عكس الجراحة والعلاج بالأشعة، فهي تؤثر <strong>في الجسم كله</strong>. وغالبًا ما يُجمع بينها وبين العلاجات "
     "الأخرى. اختر أسفله العلاج الذي يعنيك.</p>"),
    ('alt="Traitements médicaux du cancer à Casablanca — chimiothérapie, immunothérapie, thérapies ciblées — Dr Rita '
     'Bentahila"',
     'alt="العلاجات الدوائية للسرطان بالدار البيضاء: العلاج الكيميائي، والعلاج المناعي، والعلاجات الموجّهة، د. غيثة '
     'بنتهيلة"'),
    ('<h2 id="deroulement">Comment se <span class=nw>passent-ils</span> ?</h2>', '<h2 id="deroulement">كيف تجري؟</h2>'),
    ("<li><strong>En perfusion</strong>, en hôpital de jour, sans dormir à l'hôpital. Un petit boîtier sous la peau "
     "(chambre implantable) est parfois posé pour faciliter les perfusions.</li>",
     "<li><strong>بالتسريب الوريدي</strong>، في مستشفى النهار، دون المبيت في المستشفى. ويُوضع أحيانًا جهاز صغير تحت "
     "الجلد (حجرة قابلة للزرع) لتسهيل عمليات التسريب.</li>"),
    ("<li><strong>En comprimés</strong>, à la maison, avec un suivi régulier.</li>",
     "<li><strong>بالأقراص</strong>، في المنزل، مع متابعة منتظمة.</li>"),
    ("<li><strong>Le suivi</strong> comprend des consultations, des prises de sang et des imageries de contrôle.</li>",
     "<li><strong>المتابعة</strong> تشمل استشارات، وتحاليل دم، وفحوصات تصوير للمراقبة.</li>"),
    ('<p>Voir aussi <a href="effets-secondaires-chimiotherapie-casablanca">les effets secondaires de la chimiothérapie</a> '
     'et <a href="travailler-pendant-chimiotherapie-casablanca">travailler pendant le traitement</a>.</p>',
     '<p>اطّلع أيضًا على <a href="effets-secondaires-chimiotherapie-casablanca">الآثار الجانبية للعلاج الكيميائي</a> '
     'و<a href="travailler-pendant-chimiotherapie-casablanca">العمل خلال العلاج</a>.</p>'),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle prescrit et suit "
     "chimiothérapie, immunothérapie, thérapies ciblées et hormonothérapie, et les associe si besoin à la radiothérapie. Son "
     "secrétariat prépare les dossiers de prise en charge. <a href=\"a-propos-casablanca\">En savoir plus sur son parcours "
     "→</a></p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. وهي تصف "
     "العلاج الكيميائي والعلاج المناعي والعلاجات الموجّهة والعلاج الهرموني وتتابعها، وتجمع بينها وبين العلاج بالأشعة "
     "عند الحاجة. وتُعدّ كتابتها ملفات التكفّل. <a href=\"a-propos-casablanca\">تعرّف على مسارها ←</a></p>"),
    ("<p>La chimiothérapie est prise en charge selon votre couverture, après accord préalable. Certaines hormonothérapies "
     "et thérapies ciblées ne sont pas couvertes ; l'immunothérapie ne l'est pas, mais une demande auprès de l'ANAM est "
     "possible. Voir <a href=\"prix-chimiotherapie-casablanca-maroc\">le coût et la prise en charge des traitements</a>.</p>",
     "<p>يُتكفَّل بالعلاج الكيميائي حسب تغطيتك، بعد الموافقة المسبقة. وبعض العلاجات الهرمونية والعلاجات الموجّهة غير "
     "مغطاة؛ والعلاج المناعي غير مغطى كذلك، لكن يمكن تقديم طلب إلى الوكالة الوطنية للتأمين الصحي. اطّلع على <a "
     "href=\"prix-chimiotherapie-casablanca-maroc\">تكلفة العلاجات والتكفّل بها</a>.</p>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> être hospitalisé ?</span></summary>",
     "<summary>هل يجب المبيت في المستشفى؟</summary>"),
    ("<summary><span class=q>Ces traitements <span class=nw>sont-ils</span> remboursés ?</span></summary>",
     "<summary>هل تُسترجع مصاريف هذه العلاجات؟</summary>"),
]

# Sections ajoutées aux pages carrefour (audit contenu, décembre 2026)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "refonte", "contenus"))
from _enrichissement_hubs import paires_ar  # noqa: E402

T += paires_ar("traitements-medicaux-cancer-casablanca.html")

D = {
    "Traitements": "العلاجات",
    "Choisissez un traitement": "اختر علاجًا",
    "Comment se passent-ils ?": "كيف تجري؟",
    "La prise en charge": "التكفّل",
    "Des médicaments qui détruisent les cellules qui se multiplient vite.": "أدوية تدمّر الخلايا التي تتكاثر بسرعة.",
    "Elle aide votre système immunitaire à reconnaître et attaquer le cancer.":
        "يساعد جهازك المناعي على التعرّف على السرطان ومهاجمته.",
    "Thérapies ciblées": "العلاجات الموجّهة",
    "Elles bloquent une anomalie précise de la tumeur, identifiée par ses analyses.":
        "تعطّل خللًا محددًا في الورم، تكشفه تحاليله.",
    "Hormonothérapie": "العلاج الهرموني",
    "Elle empêche les hormones de stimuler certains cancers, comme ceux du sein ou de la prostate.":
        "يمنع الهرمونات من تحفيز بعض السرطانات، مثل سرطان الثدي أو البروستاتا.",
    "Quelle différence entre chimiothérapie et immunothérapie ?": "ما الفرق بين العلاج الكيميائي والعلاج المناعي؟",
    "La chimiothérapie détruit directement les cellules qui se multiplient vite. L'immunothérapie aide le système "
    "immunitaire à attaquer le cancer. Leurs effets secondaires sont différents.":
        "يدمّر العلاج الكيميائي مباشرة الخلايا التي تتكاثر بسرعة. أما العلاج المناعي فيساعد الجهاز المناعي على مهاجمة "
        "السرطان. وتختلف آثارهما الجانبية.",
    "Rarement. Les perfusions se font en hôpital de jour, et certains traitements se prennent en comprimés à la maison.":
        "نادرًا. تتم عمليات التسريب في مستشفى النهار، وتؤخذ بعض العلاجات على شكل أقراص في المنزل.",
    "Combien de temps dure un traitement médical ?": "كم تدوم مدة العلاج الدوائي؟",
    "De quelques mois pour une chimiothérapie à plusieurs années pour une hormonothérapie, selon le cancer.":
        "من بضعة أشهر في العلاج الكيميائي إلى عدة سنوات في العلاج الهرموني، حسب نوع السرطان.",
    "La chimiothérapie oui, selon votre couverture et après accord préalable. Certaines hormonothérapies et thérapies "
    "ciblées ne sont pas couvertes ; l'immunothérapie non plus, mais une demande auprès de l'ANAM est possible.":
        "العلاج الكيميائي نعم، حسب تغطيتك وبعد الموافقة المسبقة. وبعض العلاجات الهرمونية والعلاجات الموجّهة غير "
        "مغطاة؛ وكذلك العلاج المناعي، لكن يمكن تقديم طلب إلى الوكالة الوطنية للتأمين الصحي.",
    "Radio vs chimio": "الأشعة أم الكيميائي؟",
    "Tous les traitements": "جميع العلاجات",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "العلاجات", "العلاجات الدوائية"],
         optionnels=dict(GABARIT, **ETIQUETTES))
