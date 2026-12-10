#!/usr/bin/env python3
"""Page arabe « Sarcomes » (ar/sarcome-casablanca.html), rubrique.

Usage : python3 scripts/arabe/sarcome_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import CANCERS, SARCOMES, ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, fil_hub, redige  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "sarcome-casablanca"
DATE = "2026-12-10"
NOM = SARCOMES
TITRE = "الساركومات بالدار البيضاء: الأنسجة الرخوة، والعظام، والرحم"
DESCRIPTION = (f"{NOM} بالدار البيضاء: الساركوما الشحمية، والعظمية، والغضروفية، وساركوما يوينغ، وساركوما الرحم. "
               "العلامات وأدلة المرضى لدى د. غيثة بنتهيلة.")

T = [
    redige(mois(DATE), date_fr="décembre 2026"),
    fil_hub("Sarcomes", NOM),
    ('<h1 class="pg-h1">Sarcomes pris en charge à Casablanca</h1>',
     f'<h1 class="pg-h1">التكفّل ب{NOM} بالدار البيضاء</h1>'),
    ('<p class="pg-lead">Les <strong>sarcomes</strong> sont des cancers rares qui naissent des tissus de soutien : graisse, '
     "muscles, os, cartilage. Il en existe de nombreux types, chacun avec ses traitements. Choisissez ci-dessous celui qui "
     "vous concerne pour accéder au guide patient dédié.</p>",
     f'<p class="pg-lead"><strong>{NOM}</strong> سرطانات نادرة تنشأ من الأنسجة الداعمة: الشحم، والعضلات، والعظام، '
     "والغضروف. وتوجد منها أنواع كثيرة، لكل منها علاجاته. اختر أدناه النوع الذي يخصّك للوصول إلى دليل المرضى الخاص به.</p>"),
    ('alt="Sarcomes pris en charge à Casablanca par Dr Rita Bentahila"',
     f'alt="التكفّل ب{NOM} بالدار البيضاء لدى الدكتورة غيثة بنتهيلة"'),
    ("<p>La plupart des boules sont bénignes (lipome par exemple). Mais en cas de doute, il est important de faire une IRM "
     "et une biopsie <strong>avant toute opération</strong>, dans une équipe habituée aux sarcomes : une première "
     "chirurgie mal adaptée peut compliquer la suite.</p>",
     "<p>معظم الكتل حميدة (الورم الشحمي مثلًا). لكن في حالة الشك، من المهم إجراء رنين مغناطيسي وخزعة <strong>قبل أي "
     "عملية</strong>، لدى فريق متعوّد على الساركومات: فجراحة أولى غير ملائمة قد تُعقّد ما بعدها.</p>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Pour les sarcomes, elle réalise "
     "la radiothérapie, avant ou après la chirurgie, et prescrit la chimiothérapie lorsqu'elle est indiquée, en lien avec "
     "votre chirurgien orthopédiste ou viscéral. ",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. بالنسبة "
     "للساركومات، تُجري العلاج بالأشعة، قبل الجراحة أو بعدها، وتصف العلاج الكيميائي حين يكون مستطبًّا، بالتنسيق مع جرّاح "
     "العظام أو جرّاح الأحشاء. "),
    ("<summary><span class=q><span class=nw>Qu'est-ce</span> qu'un sarcome ?</span></summary>",
     "<summary>ما هي الساركوما؟</summary>"),
    ("<summary><span class=q>Une boule sous la peau <span class=nw>est-elle</span> un sarcome ?</span></summary>",
     "<summary>هل الكتلة تحت الجلد ساركوما؟</summary>"),
    ("<summary><span class=q>Les sarcomes se <span class=nw>soignent-ils</span> ?</span></summary>",
     "<summary>هل تُعالَج الساركومات؟</summary>"),
]

# Sections ajoutées aux pages carrefour (audit SEO technique, décembre 2026)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "refonte", "contenus"))
from _enrichissement_hubs import paires_ar  # noqa: E402

T += paires_ar("sarcome-casablanca.html")

D = {
    "Le sarcome des tissus mous le plus fréquent, né de la graisse, souvent dans la cuisse ou le ventre.":
        "ساركوما الأنسجة الرخوة الأكثر شيوعًا، تنشأ من الشحم، غالبًا في الفخذ أو البطن.",
    "Cancer de l'os qui touche surtout l'adolescent et le jeune adulte.":
        "سرطان العظم الذي يصيب خاصة المراهقين والبالغين الشباب.",
    "Cancer du cartilage, surtout chez l'adulte, traité avant tout par chirurgie.":
        "سرطان الغضروف، خاصة لدى البالغين، يُعالَج أساسًا بالجراحة.",
    "Touche surtout l'enfant et le jeune adulte. Il associe plusieurs traitements.":
        "تصيب خاصة الأطفال والبالغين الشباب، ويقوم علاجها على الجمع بين عدة وسائل.",
    "Une tumeur rare du muscle de l'utérus.": "ورم نادر في عضلة الرحم.",
    "une boule sous la peau ou dans un muscle qui grossit, surtout si elle mesure plus de 5 cm ou est profonde ;":
        "كتلة تحت الجلد أو في عضلة تكبر، خاصة إذا تجاوز قطرها 5 سنتيمترات أو كانت عميقة؛",
    "une douleur d'un os qui persiste ou réveille la nuit, parfois avec un gonflement.":
        "ألم في عظم يستمر أو يوقظ من النوم ليلًا، أحيانًا مع انتفاخ.",
    "Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa (Casablanca) et à l'Hôpital "
    "Général de Casablanca (Sidi Bernoussi).":
        "الاستشارات والعلاجات في المستشفى الجامعي الدولي الشيخ خليفة (الدار البيضاء) والمستشفى العام بالدار البيضاء (سيدي "
        "البرنوصي).",
    "Un cancer rare qui naît des tissus de soutien : graisse, muscle, os ou cartilage.":
        "سرطان نادر ينشأ من الأنسجة الداعمة: الشحم، أو العضلات، أو العظام، أو الغضروف.",
    "Rarement : la plupart sont des lipomes, bénins. Une boule qui grossit, profonde ou de plus de 5 cm doit être "
    "explorée par IRM.":
        "نادرًا: فمعظمها أورام شحمية حميدة. والكتلة التي تكبر، أو العميقة، أو التي يتجاوز قطرها 5 سنتيمترات يجب فحصها "
        "بالرنين المغناطيسي.",
    "Pourquoi faire une biopsie avant l'opération ?": "لماذا تُجرى الخزعة قبل العملية؟",
    "Pour connaître le type de tumeur et planifier une chirurgie adaptée dès la première fois.":
        "لمعرفة نوع الورم والتخطيط لجراحة ملائمة من المرة الأولى.",
    "Quelle est la place de la radiothérapie ?": "ما مكانة العلاج بالأشعة؟",
    "Elle est souvent associée à la chirurgie, avant ou après, pour réduire le risque de récidive au même endroit.":
        "غالبًا ما يُقرن بالجراحة، قبلها أو بعدها، لتقليل خطر عودة الورم في المكان نفسه.",
    "Oui, surtout lorsqu'ils sont traités tôt par une équipe habituée à ces tumeurs.":
        "نعم، خاصة حين تُعالَج مبكرًا لدى فريق متعوّد على هذه الأورام.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", CANCERS, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
