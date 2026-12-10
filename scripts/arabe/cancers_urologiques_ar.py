#!/usr/bin/env python3
"""Page arabe « Cancers urologiques » (ar/cancers-urologiques-casablanca.html), rubrique.

Usage : python3 scripts/arabe/cancers_urologiques_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import CANCERS, ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, fil_hub, redige  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "cancers-urologiques-casablanca"
DATE = "2026-12-10"
NOM = "سرطانات المسالك البولية"
TITRE = f"{NOM} بالدار البيضاء: البروستاتا، والمثانة، والكلية"
DESCRIPTION = ("سرطانات المسالك البولية بالدار البيضاء: البروستاتا، والمثانة، والكلية، والخصية. علامات الإنذار، والعلاج بالأشعة والعلاج الإشعاعي الموضعي. د. غيثة بنتهيلة.")

T = [
    redige(mois(DATE), date_fr="décembre 2026"),
    fil_hub("Cancers urologiques", NOM),
    ('<h1 class="pg-h1">Cancers urologiques pris en charge à Casablanca</h1>',
     f'<h1 class="pg-h1">التكفّل ب{NOM} بالدار البيضاء</h1>'),
    ('<p class="pg-lead">Les <strong>cancers urologiques</strong> touchent la prostate, la vessie, le rein ou le testicule. '
     "Chacun a ses propres examens et traitements. Choisissez ci-dessous la localisation qui vous concerne pour accéder au "
     "guide patient dédié.</p>",
     f'<p class="pg-lead">تصيب <strong>{NOM}</strong> البروستاتا، أو المثانة، أو الكلية، أو الخصية. ولكل منها فحوصاته '
     "وعلاجاته الخاصة. اختر أدناه الموضع الذي يخصّك للوصول إلى دليل المرضى الخاص به.</p>"),
    ('alt="Cancers urologiques pris en charge à Casablanca par Dr Rita Bentahila"',
     f'alt="التكفّل ب{NOM} بالدار البيضاء لدى الدكتورة غيثة بنتهيلة"'),
    ('<a href="#traitements">La place de la radiothérapie</a>', '<a href="#traitements">مكانة العلاج بالأشعة</a>'),
    ("<p>Ces signes ont le plus souvent une cause bénigne, mais ils justifient de consulter un urologue. Voir aussi <a "
     'href="cancer-prostate-symptomes-casablanca">les symptômes du cancer de la prostate</a>.</p>',
     "<p>لهذه العلامات في الغالب سبب حميد، لكنها تستدعي استشارة طبيب المسالك البولية. اطّلع أيضًا على <a "
     'href="cancer-prostate-symptomes-casablanca">أعراض سرطان البروستاتا</a>.</p>'),
    ('<li><strong>Prostate</strong> : la radiothérapie externe, la <a href="radiotherapie-stereotaxique-sbrt-casablanca">'
     'radiothérapie stéréotaxique</a> et la <a href="curietherapie-prostate-casablanca">curiethérapie à haut débit</a> sont '
     "des traitements de référence du cancer localisé, au même titre que la chirurgie ; une hormonothérapie y est souvent "
     "associée.</li>",
     '<li><strong>البروستاتا</strong>: العلاج بالأشعة الخارجية، و<a href="radiotherapie-stereotaxique-sbrt-casablanca">'
     'العلاج بالأشعة التجسيمي</a>، و<a href="curietherapie-prostate-casablanca">العلاج الإشعاعي الموضعي عالي الجرعة</a> '
     "علاجات مرجعية للسرطان الموضعي، شأنها شأن الجراحة؛ وغالبًا ما يُقرن بها علاج هرموني.</li>"),
    ("<li><strong>Vessie</strong> : pour certains patients, une radio-chimiothérapie permet de conserver la vessie, après une "
     "résection de la tumeur par l'urologue.</li>",
     "<li><strong>المثانة</strong>: بالنسبة لبعض المرضى، يتيح العلاج الإشعاعي الكيميائي الحفاظ على المثانة، بعد استئصال "
     "الورم من طرف طبيب المسالك البولية.</li>"),
    ("<li><strong>Rein</strong> : la chirurgie reste le traitement principal ; la radiothérapie stéréotaxique est une option "
     "pour certaines petites tumeurs ou des métastases.</li>",
     "<li><strong>الكلية</strong>: تبقى الجراحة العلاج الرئيسي؛ والعلاج بالأشعة التجسيمي خيار لبعض الأورام الصغيرة أو "
     "النقائل.</li>"),
    ("<li><strong>Testicule</strong> : après l'ablation du testicule, une surveillance, une chimiothérapie ou, plus "
     "rarement, une radiothérapie sont proposées selon le type de tumeur.</li>",
     "<li><strong>الخصية</strong>: بعد استئصال الخصية، تُقترح المراقبة، أو العلاج الكيميائي، أو بشكل أندر العلاج "
     "بالأشعة، حسب نوع الورم.</li>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Pour les cancers urologiques, "
     "elle réalise la radiothérapie et la curiethérapie, et prescrit les traitements médicaux (hormonothérapie, "
     "chimiothérapie, immunothérapie, thérapie ciblée), en lien avec votre urologue. ",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. بالنسبة "
     "لسرطانات المسالك البولية، تُجري العلاج بالأشعة والعلاج الإشعاعي الموضعي، وتصف العلاجات الدوائية (العلاج الهرموني، "
     "والعلاج الكيميائي، والعلاج المناعي، والعلاج الموجّه)، بالتنسيق مع طبيب المسالك البولية. "),
    ("<summary><span class=q>Du sang dans les urines, <span class=nw>est-ce</span> grave ?</span></summary>",
     "<summary>هل وجود الدم في البول خطير؟</summary>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> faire un dépistage du cancer de la prostate ?</span></summary>",
     "<summary>هل يجب إجراء كشف مبكر عن سرطان البروستاتا؟</summary>"),
    ("<summary><span class=q>Le tabac <span class=nw>augmente-t-il</span> le risque ?</span></summary>",
     "<summary>هل يزيد التدخين من الخطر؟</summary>"),
    ("<summary><span class=q>La radiothérapie de la prostate <span class=nw>a-t-elle</span> des effets sur la vie intime ?"
     "</span></summary>",
     "<summary>هل للعلاج بالأشعة للبروستاتا آثار على الحياة الحميمة؟</summary>"),
    ("<summary><span class=q>Le cancer du testicule se <span class=nw>guérit-il</span> ?</span></summary>",
     "<summary>هل يُشفى سرطان الخصية؟</summary>"),
]

# Sections ajoutées aux pages carrefour (audit contenu, décembre 2026)
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "refonte", "contenus"))
from _enrichissement_hubs import paires_ar  # noqa: E402

T += paires_ar("cancers-urologiques-casablanca.html")

D = {
    "Le plus fréquent chez l'homme. Découvert tôt, il se traite très bien ; certaines formes sont seulement surveillées.":
        "الأكثر شيوعًا لدى الرجل. إذا اكتُشف مبكرًا، يُعالَج بشكل جيد جدًا؛ وبعض أشكاله يُكتفى بمراقبتها.",
    "Souvent lié au tabac. Premier signe : du sang dans les urines.": "مرتبط غالبًا بالتدخين. العلامة الأولى: دم في البول.",
    "Souvent découvert par hasard lors d'une échographie ou d'un scanner.":
        "يُكتشف غالبًا بالصدفة خلال فحص بالصدى أو سكانير.",
    "Touche surtout l'homme jeune. Il se guérit dans la grande majorité des cas.":
        "يصيب خاصة الرجل الشاب. ويُشفى في الغالبية العظمى من الحالات.",
    "du sang dans les urines, même une seule fois ;": "دم في البول، ولو مرة واحدة؛",
    "des troubles urinaires qui s'installent : jet faible, envies fréquentes, surtout la nuit ;":
        "اضطرابات بولية تستمر: تدفق ضعيف، ورغبة متكررة في التبول، خاصة ليلًا؛",
    "une douleur du flanc qui persiste ;": "ألم في الخاصرة يستمر؛",
    "une boule ou une augmentation de volume d'un testicule.": "كتلة في إحدى الخصيتين أو زيادة في حجمها.",
    "La place de la radiothérapie": "مكانة العلاج بالأشعة",
    "Le traitement est décidé avec votre urologue, selon l'organe touché et le stade :":
        "يُقرَّر العلاج مع طبيب المسالك البولية، حسب العضو المصاب والمرحلة:",
    "Le Dr Bentahila consulte à l'Hôpital Universitaire International Cheikh Khalifa et à l'Hôpital Général de Casablanca. "
    "La curiethérapie de prostate est réalisée à l'Hôpital Cheikh Khalifa, et dans une clinique partenaire pour les "
    "patients suivis à l'Hôpital Général.":
        "تستقبل الدكتورة بنتهيلة المرضى في المستشفى الجامعي الدولي الشيخ خليفة وفي المستشفى العام بالدار البيضاء. ويُجرى "
        "العلاج الإشعاعي الموضعي للبروستاتا في مستشفى الشيخ خليفة، وفي مصحة شريكة بالنسبة للمرضى المتابَعين في المستشفى "
        "العام.",
    "Pas forcément, mais il faut toujours consulter, même si cela n'arrive qu'une fois, pour en trouver la cause.":
        "ليس بالضرورة، لكن يجب دائمًا الاستشارة، ولو حدث ذلك مرة واحدة فقط، لمعرفة السبب.",
    "Il se discute avec votre médecin à partir de 50 ans, ou 45 ans en cas d'antécédent familial ou d'origine africaine "
    "subsaharienne.":
        "يُناقَش مع طبيبك ابتداءً من سن 50، أو 45 في حالة سوابق عائلية أو أصول إفريقية من جنوب الصحراء.",
    "Oui, surtout pour la vessie et le rein. Arrêter de fumer réduit le risque.":
        "نعم، خاصة بالنسبة للمثانة والكلية. والإقلاع عن التدخين يقلّل الخطر.",
    "Elle peut en avoir, de façon variable. Parlez-en avant le traitement : des solutions existent.":
        "قد تكون له آثار، بشكل متفاوت. تحدّث عن ذلك قبل العلاج: فالحلول موجودة.",
    "Oui, dans la grande majorité des cas, même quand il s'est étendu.":
        "نعم، في الغالبية العظمى من الحالات، حتى حين يكون قد انتشر.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", CANCERS, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
