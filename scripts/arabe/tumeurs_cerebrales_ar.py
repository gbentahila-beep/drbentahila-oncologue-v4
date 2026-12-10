#!/usr/bin/env python3
"""Page arabe « Tumeurs cérébrales » (ar/tumeurs-cerebrales-casablanca.html), rubrique.

Usage : python3 scripts/arabe/tumeurs_cerebrales_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import CANCERS, CERVEAU, ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, fil_hub, redige  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "tumeurs-cerebrales-casablanca"
DATE = "2026-12-10"
NOM = CERVEAU
TITRE = f"{NOM} بالدار البيضاء: أدلة المرضى | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: الورم الأرومي الدبقي، والأورام الدبقية، والورم السحائي، والورم الشفاني، والورم "
               "الغدي النخامي، والنقائل. أدلة المرضى لدى د. غيثة بنتهيلة.")

T = [
    redige(mois(DATE), date_fr="décembre 2026"),
    fil_hub("Tumeurs cérébrales", NOM),
    ('<h1 class="pg-h1">Tumeurs cérébrales prises en charge à Casablanca</h1>',
     f'<h1 class="pg-h1">التكفّل ب{NOM} بالدار البيضاء</h1>'),
    ('<p class="pg-lead">Les <strong>tumeurs cérébrales</strong> regroupent des maladies très différentes : certaines sont '
     "cancéreuses, beaucoup sont bénignes, d'autres sont des métastases d'un cancer situé ailleurs. Choisissez ci-dessous "
     "la situation qui vous concerne pour accéder au guide patient dédié.</p>",
     f'<p class="pg-lead">تضم <strong>{NOM}</strong> أمراضًا مختلفة جدًا: بعضها سرطاني، وكثير منها حميد، وبعضها الآخر '
     "نقائل لسرطان موجود في مكان آخر. اختر أدناه الحالة التي تخصّك للوصول إلى دليل المرضى الخاص بها.</p>"),
    ('alt="Tumeurs cérébrales prises en charge à Casablanca par Dr Rita Bentahila"',
     f'alt="التكفّل ب{NOM} بالدار البيضاء لدى الدكتورة غيثة بنتهيلة"'),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Pour les tumeurs cérébrales, "
     "elle réalise la radiothérapie, dont la radiothérapie stéréotaxique, et prescrit la chimiothérapie lorsqu'elle est "
     "indiquée, en lien avec votre neurochirurgien et votre neurologue. ",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. بالنسبة لأورام "
     "الدماغ، تُجري العلاج بالأشعة، بما فيه العلاج بالأشعة التجسيمي، وتصف العلاج الكيميائي حين يكون مستطبًّا، بالتنسيق مع "
     "جرّاح الأعصاب وطبيب الأعصاب. "),
    ("<summary><span class=q>Une tumeur au cerveau <span class=nw>est-elle</span> toujours un cancer ?</span></summary>",
     "<summary>هل ورم الدماغ سرطان دائمًا؟</summary>"),
    ("<summary><span class=q>La radiothérapie du cerveau <span class=nw>fait-elle</span> tomber les cheveux ?</span>"
     "</summary>",
     "<summary>هل يُسقط العلاج بالأشعة للدماغ الشعر؟</summary>"),
    ("<summary><span class=q>Une tumeur bénigne <span class=nw>doit-elle</span> toujours être traitée ?</span></summary>",
     "<summary>هل يجب دائمًا علاج الورم الحميد؟</summary>"),
    ("<summary><span class=q>Ces traitements <span class=nw>sont-ils</span> pris en charge ?</span></summary>",
     "<summary>هل يُتكفَّل بهذه العلاجات؟</summary>"),
]

# Sections ajoutées aux pages carrefour (audit contenu, décembre 2026)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "refonte", "contenus"))
from _enrichissement_hubs import paires_ar  # noqa: E402

T += paires_ar("tumeurs-cerebrales-casablanca.html")

D = {
    "La tumeur maligne du cerveau la plus fréquente chez l'adulte.": "الورم الخبيث الأكثر شيوعًا في الدماغ لدى البالغين.",
    "Des tumeurs d'évolution plus lente, souvent chez l'adulte jeune.": "أورام أبطأ تطورًا، غالبًا لدى البالغين الشباب.",
    "Le plus souvent bénin, né de l'enveloppe du cerveau. Parfois simplement surveillé.":
        "حميد في الغالب، ينشأ من غلاف الدماغ. ويُكتفى أحيانًا بمراقبته.",
    "Tumeur bénigne d'un nerf, le plus souvent le nerf de l'audition.": "ورم حميد في عصب، غالبًا عصب السمع.",
    "Tumeur bénigne de la glande qui règle les hormones.": "ورم حميد في الغدة التي تنظّم الهرمونات.",
    "Tumeur bénigne rare, proche de l'hypophyse et des nerfs de la vue.":
        "ورم حميد نادر، قريب من الغدة النخامية وأعصاب البصر.",
    "Tumeurs venant d'un cancer situé ailleurs dans le corps.": "أورام ناتجة عن سرطان موجود في مكان آخر من الجسم.",
    "des maux de tête nouveaux, qui s'aggravent ou réveillent la nuit, surtout avec des vomissements ;":
        "صداع جديد، يشتدّ أو يوقظ من النوم ليلًا، خاصة مع القيء؛",
    "une crise d'épilepsie ;": "نوبة صرع؛",
    "une faiblesse d'un côté du corps, des troubles de la parole ou de la vue ;":
        "ضعف في جانب واحد من الجسم، أو اضطرابات في الكلام أو البصر؛",
    "des changements de comportement ou de mémoire.": "تغيّرات في السلوك أو الذاكرة.",
    "En cas de signe brutal (paralysie, trouble de la parole, crise), rendez-vous aux urgences sans attendre.":
        "في حالة علامة مفاجئة (شلل، أو اضطراب في الكلام، أو نوبة)، توجّه إلى المستعجلات دون انتظار.",
    "Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa (Casablanca) et à l'Hôpital "
    "Général de Casablanca (Sidi Bernoussi).":
        "الاستشارات والعلاجات في المستشفى الجامعي الدولي الشيخ خليفة (الدار البيضاء) والمستشفى العام بالدار البيضاء (سيدي "
        "البرنوصي).",
    "Non. Beaucoup sont bénignes, comme la plupart des méningiomes, des schwannomes ou des adénomes de l'hypophyse.":
        "لا. فكثير منها حميد، مثل أغلب الأورام السحائية، والأورام الشفانية، والأورام الغدية النخامية.",
    "Quels signes doivent faire consulter ?": "ما العلامات التي تستوجب الاستشارة؟",
    "Des maux de tête nouveaux qui s'aggravent, une crise d'épilepsie, une faiblesse d'un côté, des troubles de la "
    "parole, de la vue ou de la mémoire.":
        "صداع جديد يشتدّ، أو نوبة صرع، أو ضعف في جانب واحد، أو اضطرابات في الكلام أو البصر أو الذاكرة.",
    "Sur la zone traitée, souvent de façon temporaire. Avec la radiothérapie stéréotaxique, la zone est très limitée.":
        "في المنطقة المعالَجة، وغالبًا بشكل مؤقت. ومع العلاج بالأشعة التجسيمي، تكون المنطقة محدودة جدًا.",
    "Pas toujours. Certaines sont simplement surveillées par IRM, surtout si elles sont petites et ne donnent pas de "
    "symptôme.":
        "ليس دائمًا. فبعضها يُكتفى بمراقبته بالرنين المغناطيسي، خاصة إذا كان صغيرًا ولا يسبب أعراضًا.",
    "Oui, selon votre couverture, après accord préalable de votre caisse. Pour les tumeurs malignes, la reconnaissance en "
    "ALD, à demander, réduit le reste à charge.":
        "نعم، حسب تغطيتك، بعد الموافقة المسبقة لصندوقك. وبالنسبة للأورام الخبيثة، يقلّص الاعتراف بالمرض المزمن طويل الأمد، "
        "الذي يجب طلبه، المبلغ الباقي على عاتقك.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", CANCERS, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
