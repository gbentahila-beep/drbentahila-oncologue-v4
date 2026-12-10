#!/usr/bin/env python3
"""Page arabe « Traitements du cancer » (ar/traitements-cancer-casablanca.html).

Usage : python3 scripts/arabe/traitements_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ATTRIBUTS, ETIQUETTES, GABARIT  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "traitements-cancer-casablanca"
DATE = "2026-12-10"
TITRE = "علاج السرطان بالدار البيضاء | د. غيثة بنتهيلة"
DESCRIPTION = ("علاج السرطان بالدار البيضاء: الجراحة، والعلاج بالأشعة، والعلاج الكيميائي، والعلاج المناعي، والعلاجات "
               "الموجّهة. كيف يتم اختيارها؟ د. غيثة بنتهيلة.")

T = ATTRIBUTS + [
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › Traitements du cancer</nav>',
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › علاج السرطان</nav>'),
    ('<h1 class="pg-h1">Traitements du cancer à Casablanca</h1>', '<h1 class="pg-h1">علاج السرطان بالدار البيضاء</h1>'),
    ("<p class=\"pg-lead\">Le traitement d'un cancer repose sur trois grandes familles : <strong>la chirurgie</strong>, "
     "<strong>la radiothérapie</strong>, qui agissent sur une zone précise, et <strong>les traitements médicaux</strong>, qui "
     "agissent dans tout le corps. Ils sont souvent associés. Choisissez ci-dessous la famille qui vous intéresse.</p>",
     "<p class=\"pg-lead\">يعتمد علاج السرطان على ثلاث عائلات كبرى: <strong>الجراحة</strong> و<strong>العلاج بالأشعة</strong>"
     "، اللذان يؤثران في منطقة محددة، و<strong>العلاجات الدوائية</strong> التي تؤثر في الجسم كله. وغالبًا ما يُجمع "
     "بينها. اختر أسفله العائلة التي تهمّك.</p>"),
    ("<span>Rédigé par le <strong>Dr Rita Bentahila</strong> (Oncologue Radiothérapeute)<br/>Mis à jour en décembre 2026</span>",
     f"<span>بقلم <strong>الدكتورة غيثة بنتهيلة</strong> (طبيبة الأورام والعلاج بالأشعة)<br/>آخر تحديث: {mois(DATE)}</span>"),
    ('alt="Traitements du cancer à Casablanca — chimiothérapie, radiothérapie, immunothérapie — Dr Rita Bentahila"',
     'alt="علاج السرطان بالدار البيضاء: العلاج الكيميائي، والعلاج بالأشعة، والعلاج المناعي، د. غيثة بنتهيلة"'),
    ('<h2 id="decision">Comment le traitement <span class=nw>est-il</span> choisi ?</h2>',
     '<h2 id="decision">كيف يتم اختيار العلاج؟</h2>'),
    ('<summary><span class=q>Comment le traitement <span class=nw>est-il</span> choisi ?</span></summary>',
     "<summary>كيف يتم اختيار العلاج؟</summary>"),
    ('<summary><span class=q><span class=nw>Peut-on</span> faire plusieurs traitements en même temps ?</span></summary>',
     "<summary>هل يمكن الجمع بين عدة علاجات في الوقت نفسه؟</summary>"),
    ('<summary><span class=q>Les traitements <span class=nw>sont-ils</span> pris en charge ?</span></summary>',
     "<summary>هل تتكفّل التأمينات بالعلاجات؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle prescrit à la fois la "
     "radiothérapie et les traitements médicaux, ce qui permet un parcours cohérent avec un même médecin, en lien avec votre "
     "chirurgien. <a href=\"a-propos-casablanca\">En savoir plus sur son parcours →</a></p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. وهي تصف العلاج "
     "بالأشعة والعلاجات الدوائية معًا، مما يتيح مسارًا علاجيًا متناسقًا مع الطبيبة نفسها، بالتنسيق مع جرّاحك. <a "
     "href=\"a-propos-casablanca\">تعرّف على مسارها ←</a></p>"),
    ("<p>Pour comprendre la prise en charge (CNSS, CNOPS, FAR, mutuelles) : <a href=\"radiotherapie-prix-maroc-casablanca\">"
     "coût de la radiothérapie</a> et <a href=\"prix-chimiotherapie-casablanca-maroc\">coût de la chimiothérapie</a>.</p>",
     "<p>لفهم التكفّل من طرف CNSS أو CNOPS أو FAR أو التعاضديات، اطّلع على: <a "
     "href=\"radiotherapie-prix-maroc-casablanca\">تكلفة العلاج بالأشعة</a> و<a "
     "href=\"prix-chimiotherapie-casablanca-maroc\">تكلفة العلاج الكيميائي</a>.</p>"),
]

# Sections ajoutées aux pages carrefour (audit SEO technique, décembre 2026)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "refonte", "contenus"))
from _enrichissement_hubs import paires_ar  # noqa: E402

T += paires_ar("traitements-cancer-casablanca.html")

D = {
    # sommaire
    "Choisissez une famille de traitement": "اختر عائلة العلاج",
    "Comment le traitement est-il choisi ?": "كيف يتم اختيار العلاج؟",
    "Le rôle du Dr Bentahila": "دور الدكتورة بنتهيلة",
    "La prise en charge": "التكفّل",
    # familles
    "Radiothérapie": "العلاج بالأشعة",
    "Des rayons dirigés sur la tumeur, en séances courtes et indolores.": "أشعة موجَّهة نحو الورم، في جلسات قصيرة وغير مؤلمة.",
    "Traitements médicaux": "العلاجات الدوائية",
    "Chimiothérapie, immunothérapie, thérapies ciblées, hormonothérapie : ils agissent dans tout le corps.":
        "العلاج الكيميائي، والعلاج المناعي، والعلاجات الموجّهة، والعلاج الهرموني: تؤثر في الجسم كله.",
    "Deuxième avis": "الرأي الطبي الثاني",
    "Faire relire son dossier avant de commencer un traitement.": "مراجعة ملفك من طرف طبيب آخر قبل بدء العلاج.",
    "Vous ne savez pas par où commencer ?": "لا تعرف من أين تبدأ؟",
    "Hôpital Universitaire International Cheikh Khalifa &amp; Hôpital Général de Casablanca":
        "المستشفى الجامعي الدولي الشيخ خليفة والمستشفى العام بالدار البيضاء",
    "Ou faire une demande en ligne": "أو اطلب موعدًا عبر الإنترنت",
    # choix du traitement
    "Le traitement est adapté à chaque patient. Il dépend :": "يُكيَّف العلاج مع كل مريض، وهو يتوقف على:",
    "du type de cancer, précisé par la biopsie ;": "نوع السرطان، الذي تحدده الخزعة؛",
    "de son étendue (le stade) ;": "مدى انتشاره (المرحلة)؛",
    "parfois des analyses de la tumeur ;": "تحاليل الورم أحيانًا؛",
    "de votre état de santé et de vos souhaits.": "حالتك الصحية ورغباتك.",
    "Il suit les recommandations internationales et vous est expliqué en consultation, avec le temps de poser vos questions.":
        "ويتبع العلاج التوصيات الدولية، ويُشرح لك خلال الاستشارة، مع ما يكفي من الوقت لطرح أسئلتك.",
    # rôle
    "Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa (Casablanca) et à l'Hôpital "
    "Général de Casablanca (Sidi Bernoussi).":
        "الاستشارات والعلاجات في المستشفى الجامعي الدولي الشيخ خليفة (الدار البيضاء) وفي المستشفى العام بالدار البيضاء "
        "(سيدي البرنوصي).",
    # questions fréquentes
    "Quels sont les principaux traitements du cancer ?": "ما هي العلاجات الرئيسية للسرطان؟",
    "La chirurgie, la radiothérapie et les traitements médicaux (chimiothérapie, immunothérapie, thérapies ciblées, "
    "hormonothérapie). Ils sont souvent associés.":
        "الجراحة، والعلاج بالأشعة، والعلاجات الدوائية (العلاج الكيميائي، والعلاج المناعي، والعلاجات الموجّهة، والعلاج "
        "الهرموني). وغالبًا ما يُجمع بينها.",
    "Selon le type de cancer, son stade, parfois les analyses de la tumeur, votre état de santé et vos souhaits, en suivant "
    "les recommandations internationales.":
        "حسب نوع السرطان، ومرحلته، وتحاليل الورم أحيانًا، وحالتك الصحية ورغباتك، مع اتباع التوصيات الدولية.",
    "Oui. Par exemple, une chimiothérapie est souvent donnée pendant la radiothérapie dans certains cancers.":
        "نعم. فمثلًا، يُعطى العلاج الكيميائي غالبًا خلال فترة العلاج بالأشعة في بعض السرطانات.",
    "En grande partie : selon votre couverture, après accord préalable de votre caisse. La reconnaissance en ALD, à "
    "demander, réduit le reste à charge. Certains traitements, comme l'immunothérapie, ne sont pas couverts.":
        "في جزء كبير منها: حسب تغطيتك، وبعد الموافقة المسبقة من صندوقك. والاعتراف بالمرض كمرض مزمن طويل الأمد، الذي "
        "يجب طلبه، يقلّص المبلغ الباقي على عاتقك. وبعض العلاجات، مثل العلاج المناعي، غير مغطاة.",
    # navigation et pages liées
    "Radiothérapie du cancer": "العلاج بالأشعة للسرطان",
    "Second avis oncologique": "الرأي الطبي الثاني في الأورام",
    "Chimiothérapie": "العلاج الكيميائي",
    "Immunothérapie": "العلاج المناعي",
    "Radiothérapie externe": "العلاج بالأشعة الخارجية",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "علاج السرطان"], optionnels=dict(GABARIT, **ETIQUETTES))
