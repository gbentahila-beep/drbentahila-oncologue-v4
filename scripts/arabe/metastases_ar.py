#!/usr/bin/env python3
"""Page arabe « Métastases » (ar/metastases-casablanca.html), rubrique.

Usage : python3 scripts/arabe/metastases_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import CANCERS, ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "metastases-casablanca"
DATE = "2026-12-10"
NOM = "النقائل"
TITRE = f"{NOM} بالدار البيضاء: العلاجات والأدلة | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: النقائل القليلة، والنقائل الدماغية، والعظمية، ونقائل العمود الفقري، والرئوية. "
               "العلاجات والتكفّل لدى د. غيثة بنتهيلة.")

T = [
    redige(mois(DATE), date_fr="décembre 2026"),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="cancers-casablanca">Cancers</a> › Métastases</nav>',
     f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="cancers-casablanca">{CANCERS}</a> › {NOM}</nav>'),
    ('<h1 class="pg-h1">Métastases prises en charge à Casablanca</h1>',
     f'<h1 class="pg-h1">التكفّل ب{NOM} بالدار البيضاء</h1>'),
    ('<p class="pg-lead">Une <strong>métastase</strong> est une tumeur qui s\'est formée à distance du cancer d\'origine, '
     "par exemple dans un os, le cerveau ou le poumon. Il existe aujourd'hui de nombreux traitements pour la contrôler et "
     "soulager les symptômes. Choisissez ci-dessous la situation qui vous concerne.</p>",
     '<p class="pg-lead"><strong>النقيلة</strong> ورم تكوّن بعيدًا عن السرطان الأصلي، مثلًا في عظم، أو في الدماغ، أو في '
     "الرئة. وتوجد اليوم علاجات كثيرة للسيطرة عليها وتخفيف الأعراض. اختر أدناه الحالة التي تخصّك.</p>"),
    ('alt="Métastases prises en charge à Casablanca par Dr Rita Bentahila"',
     f'alt="التكفّل ب{NOM} بالدار البيضاء لدى الدكتورة غيثة بنتهيلة"'),
    ('<h2 id="traitements">Comment <span class=nw>traite-t-on</span> les métastases ?</h2>',
     f'<h2 id="traitements">كيف تُعالَج {NOM}؟</h2>'),
    ("<li><strong>Les traitements médicaux</strong> (chimiothérapie, immunothérapie, thérapie ciblée, hormonothérapie) "
     "agissent dans tout le corps.</li>",
     "<li><strong>العلاجات الدوائية</strong> (العلاج الكيميائي، والعلاج المناعي، والعلاج الموجّه، والعلاج الهرموني) تؤثر "
     "في الجسم كله.</li>"),
    ("<li><strong>La radiothérapie</strong> traite une métastase précise, pour la contrôler ou soulager une douleur (<a "
     'href="radiotherapie-palliative-casablanca">radiothérapie palliative</a>). La <a '
     'href="radiotherapie-stereotaxique-sbrt-casablanca">radiothérapie stéréotaxique</a> le fait en quelques séances très '
     "précises.</li>",
     "<li><strong>العلاج بالأشعة</strong> يعالج نقيلة محددة، للسيطرة عليها أو لتخفيف ألم (<a "
     'href="radiotherapie-palliative-casablanca">العلاج التلطيفي بالأشعة</a>). ويقوم <a '
     'href="radiotherapie-stereotaxique-sbrt-casablanca">العلاج بالأشعة التجسيمي</a> بذلك في بضع جلسات دقيقة جدًا.</li>'),
    ("<li><strong>La chirurgie</strong> est parfois utile, par exemple pour stabiliser un os.</li>",
     "<li><strong>الجراحة</strong> مفيدة أحيانًا، مثلًا لتثبيت عظم.</li>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Pour les métastases, elle "
     "associe les traitements médicaux et la radiothérapie, dont la radiothérapie stéréotaxique, et accorde une place "
     "importante au soulagement des symptômes. ",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. بالنسبة للنقائل، "
     "تجمع بين العلاجات الدوائية والعلاج بالأشعة، بما فيه العلاج بالأشعة التجسيمي، وتولي مكانة مهمة لتخفيف الأعراض. "),
    ("<summary><span class=q>Une métastase <span class=nw>veut-elle</span> dire que l'on ne peut plus rien faire ?</span>"
     "</summary>",
     "<summary>هل تعني النقيلة أنه لم يعد بالإمكان فعل أي شيء؟</summary>"),
    ("<summary><span class=q>La radiothérapie <span class=nw>soulage-t-elle</span> la douleur des métastases osseuses ?"
     "</span></summary>",
     "<summary>هل يخفّف العلاج بالأشعة ألم النقائل العظمية؟</summary>"),
    ("<summary><span class=q>Ces traitements <span class=nw>sont-ils</span> pris en charge ?</span></summary>",
     "<summary>هل يُتكفَّل بهذه العلاجات؟</summary>"),
    ('<div class="acc-body">En grande partie : selon votre couverture (CNSS, CNOPS, FAR, mutuelle ou assurance privée), '
     "après accord préalable de votre caisse. La reconnaissance en ALD, à demander, réduit le reste à charge.</div>",
     '<div class="acc-body">في جزء كبير منها: حسب تغطيتك (CNSS، أو CNOPS، أو FAR، أو التعاضدية، أو التأمين الخاص)، بعد '
     "الموافقة المسبقة لصندوقك. والاعتراف بالمرض المزمن طويل الأمد، الذي يجب طلبه، يقلّص المبلغ الباقي على عاتقك.</div>"),
]

# Sections ajoutées aux pages carrefour (audit SEO technique, décembre 2026)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "refonte", "contenus"))
from _enrichissement_hubs import paires_ar  # noqa: E402

T += paires_ar("metastases-casablanca.html")

D = {
    "Choisissez votre situation": "اختر الحالة التي تخصّك",
    "Comment traite-t-on les métastases ?": f"كيف تُعالَج {NOM}؟",
    "Quand les métastases sont peu nombreuses : les traiter toutes peut permettre un contrôle durable.":
        "حين تكون النقائل قليلة العدد: قد يتيح علاجها كلها سيطرة دائمة.",
    "La radiothérapie de précision permet souvent de les traiter en protégeant le reste du cerveau.":
        "يتيح العلاج الدقيق بالأشعة غالبًا علاجها مع حماية باقي الدماغ.",
    "La radiothérapie soulage très efficacement la douleur, souvent en peu de séances.":
        "يخفّف العلاج بالأشعة الألم بفعالية كبيرة، غالبًا في جلسات قليلة.",
    "Métastases de la colonne": "النقائل الفقرية",
    "Elles demandent une attention particulière pour protéger la moelle épinière.":
        "تتطلب عناية خاصة لحماية النخاع الشوكي.",
    "Métastases pulmonaires": "النقائل الرئوية",
    "Quand elles sont peu nombreuses, une radiothérapie stéréotaxique peut être proposée.":
        "حين تكون قليلة العدد، يمكن اقتراح علاج بالأشعة التجسيمي.",
    "Ces traitements sont souvent associés. L'objectif est de contrôler la maladie le plus longtemps possible en "
    "préservant votre qualité de vie.":
        "غالبًا ما تُجمع هذه العلاجات. والهدف هو السيطرة على المرض أطول مدة ممكنة مع الحفاظ على جودة حياتك.",
    "Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa (Casablanca) et à l'Hôpital "
    "Général de Casablanca (Sidi Bernoussi).":
        "الاستشارات والعلاجات في المستشفى الجامعي الدولي الشيخ خليفة (الدار البيضاء) والمستشفى العام بالدار البيضاء (سيدي "
        "البرنوصي).",
    "Non. De nombreux traitements permettent de contrôler la maladie, parfois pendant des années, et de soulager les "
    "symptômes.":
        "لا. فعلاجات كثيرة تتيح السيطرة على المرض، أحيانًا لسنوات، وتخفيف الأعراض.",
    "Que sont les oligométastases ?": "ما هي النقائل القليلة؟",
    "Une situation où les métastases sont peu nombreuses. Les traiter toutes, par exemple par radiothérapie "
    "stéréotaxique, peut permettre un contrôle durable.":
        "حالة تكون فيها النقائل قليلة العدد. وقد يتيح علاجها كلها، مثلًا بالعلاج بالأشعة التجسيمي، سيطرة دائمة.",
    "Oui, très souvent, et en peu de séances.": "نعم، في كثير من الأحيان، وفي جلسات قليلة.",
    "Quels signes doivent faire consulter en urgence ?": "ما العلامات التي تستوجب استشارة مستعجلة؟",
    "Une faiblesse ou un engourdissement des jambes, des troubles pour uriner, des maux de tête violents ou une "
    "confusion. Rendez-vous aux urgences sans attendre.":
        "ضعف أو تنميل في الساقين، أو اضطرابات في التبوّل، أو صداع حاد، أو تشوّش ذهني. توجّه إلى المستعجلات دون انتظار.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", CANCERS, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
