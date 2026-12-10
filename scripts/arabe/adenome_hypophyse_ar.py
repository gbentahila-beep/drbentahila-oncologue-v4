#!/usr/bin/env python3
"""Page arabe « Adénome de l'hypophyse » (ar/adenome-hypophyse-casablanca.html).

Usage : python3 scripts/arabe/adenome_hypophyse_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (CERVEAU, ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           fil_cerveau, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "adenome-hypophyse-casablanca"
DATE = "2026-12-05"
NOM = "الورم الغدي النخامي"
TITRE = f"{NOM} بالدار البيضاء: دليل المرضى | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: ورم حميد. المراقبة، والأدوية، والجراحة عبر الأنف أو العلاج بالأشعة التجسيمي. "
               "د. غيثة بنتهيلة.")
CHANGE = "ما الذي تغيّره:"

T = [
    redige(mois(DATE)),
    fil_cerveau("Adénome de l'hypophyse", NOM),
    ('<h1 class="pg-h1">Adénome de l\'hypophyse à Casablanca : guide patient et options de traitement</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المرضى وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Adénome de l\'hypophyse à Casablanca : tumeur bénigne. Surveillance, médicaments, chirurgie par '
     "le nez ou radiothérapie stéréotaxique.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: ورم حميد. المراقبة، والأدوية، والجراحة عبر الأنف أو العلاج بالأشعة '
     "التجسيمي.</p>"),
    ('alt="Adénome de l\'hypophyse à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ("<li><strong>Est-ce un cancer ?</strong> Non. C'est une tumeur bénigne d'une petite glande située à la base du "
     "cerveau. Le pronostic est généralement excellent.</li>",
     "<li><strong>هل هو سرطان؟</strong> لا. إنه ورم حميد في غدة صغيرة توجد في قاعدة الدماغ. والتوقّعات ممتازة عمومًا."
     "</li>"),
    ("<li><strong>Quels problèmes peut-il causer ?</strong> Un excès ou un manque de certaines hormones, et parfois des "
     "troubles de la vision s'il appuie sur les nerfs optiques.</li>",
     "<li><strong>ما المشاكل التي قد يسببها؟</strong> زيادة أو نقصًا في بعض الهرمونات، وأحيانًا اضطرابات في البصر إذا "
     "ضغط على الأعصاب البصرية.</li>"),
    ("<li><strong>Quels traitements ?</strong> Selon le type : simple surveillance, médicaments, chirurgie par le nez, et "
     "plus rarement radiothérapie.</li>",
     "<li><strong>ما العلاجات؟</strong> حسب النوع: مراقبة بسيطة، أو أدوية، أو جراحة عبر الأنف، وبشكل أندر علاج بالأشعة."
     "</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation avec vos IRM, bilans hormonaux et examen de la vision.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بفحوصات الرنين المغناطيسي، والتحاليل الهرمونية، وفحص البصر.</li>"),
    ("<li><strong>Les adénomes qui fabriquent trop d'hormones</strong> : ils provoquent des symptômes liés à cet excès "
     "(absence de règles et écoulement de lait, transformation du visage et des mains, prise de poids…).</li>",
     "<li><strong>الأورام الغدية التي تُفرز هرمونات بكثرة</strong>: تسبب أعراضًا مرتبطة بهذه الزيادة (انقطاع الحيض وسيلان "
     "الحليب، وتغيّر ملامح الوجه واليدين، وزيادة الوزن…).</li>"),
    ("<li><strong>Les adénomes « non sécrétants »</strong> : ils se manifestent surtout quand ils grossissent, par des "
     "troubles de la vision ou des maux de tête.</li>",
     "<li><strong>الأورام الغدية «غير الإفرازية»</strong>: تظهر خاصة حين تكبر، باضطرابات في البصر أو بالصداع.</li>"),
    ("<p>Elle est le traitement principal des autres adénomes qui grossissent, gênent la vision ou fabriquent trop "
     "d'hormones. Elle se fait le plus souvent <strong>par le nez</strong>, sans cicatrice visible.</p>",
     "<p>هي العلاج الرئيسي للأورام الغدية الأخرى التي تكبر، أو تُعيق البصر، أو تُفرز هرمونات بكثرة. وتُجرى في الغالب "
     "<strong>عبر الأنف</strong>، دون ندبة ظاهرة.</p>"),
    ("<p>Elle est réservée aux adénomes qui persistent ou récidivent après la chirurgie. La <a "
     'href="radiotherapie-stereotaxique-sbrt-casablanca">radiothérapie stéréotaxique</a> permet de traiter l\'adénome avec '
     "une grande précision, en protégeant les nerfs optiques.</p>",
     "<p>يُخصَّص للأورام الغدية التي تستمر أو تعود بعد الجراحة. ويتيح <a "
     'href="radiotherapie-stereotaxique-sbrt-casablanca">العلاج بالأشعة التجسيمي</a> علاج الورم الغدي بدقة عالية، مع حماية '
     "الأعصاب البصرية.</p>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> toujours opérer ?</span></summary>",
     "<summary>هل يجب دائمًا إجراء العملية؟</summary>"),
    ("<summary><span class=q>L'opération <span class=nw>laisse-t-elle</span> une cicatrice ?</span></summary>",
     "<summary>هل تترك العملية ندبة؟</summary>"),
    ("<summary><span class=q><span class=nw>Aurai-je</span> un traitement hormonal à vie ?</span></summary>",
     "<summary>هل سأتناول علاجًا هرمونيًا مدى الحياة؟</summary>"),
    ("<summary><span class=q>La radiothérapie <span class=nw>touche-t-elle</span> la vision ?</span></summary>",
     "<summary>هل يؤثر العلاج بالأشعة على البصر؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre endocrinologue, "
     "votre neurochirurgien et votre ophtalmologue.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع طبيب الغدد الصماء، وجرّاح الأعصاب، وطبيب العيون.</p>"),
    ("<li><strong>À apporter :</strong> IRM de l'hypophyse (avec les images sur CD ou clé USB), bilans hormonaux, examen "
     "de la vision, compte-rendu d'opération si elle a eu lieu.</li>",
     "<li><strong>ما يجب إحضاره:</strong> الرنين المغناطيسي للغدة النخامية (مع الصور على قرص مدمج أو مفتاح USB)، "
     "والتحاليل الهرمونية، وفحص البصر، وتقرير العملية إن أُجريت.</li>"),
    ("<summary><span class=q>L'adénome de l'hypophyse <span class=nw>est-il</span> un cancer ?</span></summary>",
     f"<summary>هل {NOM} سرطان؟</summary>"),
    ("<summary><span class=q>Quand la radiothérapie <span class=nw>est-elle</span> proposée ?</span></summary>",
     "<summary>متى يُقترح العلاج بالأشعة؟</summary>"),
    faq_pec(feminin=False),
    # sources
    ("<li><strong>European Society of Endocrinology — Clinical Practice Guidelines for aggressive pituitary tumours and carcinomas (2018).</strong>"
     " Ce que ça change : encadre la place des médicaments, de la chirurgie et de la radiothérapie.</li>",
     "<li><strong>الجمعية الأوروبية لطب الغدد الصماء (ESE): إرشادات الممارسة السريرية للأورام النخامية العدوانية وسرطانات الغدة النخامية (2018).</strong>"
     f" {CHANGE} تؤطّر مكانة الأدوية، والجراحة، "
     "والعلاج بالأشعة.</li>"),
    ("<li><strong>Pituitary Society — International Consensus Statement on prolactin-secreting pituitary adenomas (2023).</strong> Ce que ça "
     "change : structure la démarche multidisciplinaire et les indications de la radiothérapie.</li>",
     "<li><strong>جمعية الغدة النخامية (Pituitary Society): بيان إجماع دولي حول الأورام الغدية النخامية المفرزة للبرولاكتين (2023).</strong> "
     f"{CHANGE} تنظّم المقاربة متعددة التخصصات ودواعي العلاج بالأشعة.</li>"),
    ("<li><strong>ESTRO — Recommendations on stereotactic radiotherapy and radiosurgery for pituitary adenomas.</strong> "
     "Ce que ça change : encadre les indications de la radiothérapie stéréotaxique et de la radiothérapie modulée selon la "
     "taille et la proximité du chiasma optique.</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (ESTRO): توصيات حول العلاج بالأشعة التجسيمي والجراحة "
     f"الإشعاعية للأورام الغدية النخامية.</strong> {CHANGE} تؤطّر دواعي العلاج بالأشعة التجسيمي والعلاج بالأشعة المعدَّل "
     "الشدة حسب الحجم والقرب من التصالب البصري.</li>"),
    ("<li><strong>OMS / WHO Classification of Tumours of Endocrine Organs (5e édition, 2022).</strong> Ce que ça "
     "change : intègre la classification des adénomes hypophysaires par lignée cellulaire et par profil hormonal.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الغدد الصماء (الطبعة الخامسة، 2022).</strong> "
     f"{CHANGE} تُدمج تصنيف الأورام الغدية النخامية حسب السلالة الخلوية والنمط الهرموني.</li>"),
    ("<li><strong>NCCN — Central Nervous System Cancers Guidelines (adénomes hypophysaires).</strong> Ce que ça change : "
     "précise les modalités de suivi à long terme et de prise en charge des récidives.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات سرطانات الجهاز العصبي المركزي (الأورام الغدية "
     f"النخامية).</strong> {CHANGE} تحدّد كيفيات المتابعة على المدى الطويل والتكفّل بحالات الانتكاس.</li>"),
]

D = {
    "Tumeurs cérébrales": CERVEAU,
    "Comprendre l'adénome de l'hypophyse": f"فهم {NOM}",
    "L'hypophyse est une petite glande située à la base du cerveau. Elle commande de nombreuses autres glandes (thyroïde, "
    "surrénales, ovaires ou testicules) et produit plusieurs hormones, dont l'hormone de croissance et la prolactine.":
        "الغدة النخامية غدة صغيرة توجد في قاعدة الدماغ. تتحكم في كثير من الغدد الأخرى (الغدة الدرقية، والغدتان فوق الكلويتين، "
        "والمبيضان أو الخصيتان) وتُنتج عدة هرمونات، منها هرمون النمو والبرولاكتين.",
    "Deux grandes familles": "عائلتان كبيرتان",
    "Le type d'adénome détermine le traitement. Le suivi est assuré avec un endocrinologue.":
        "يحدد نوع الورم الغدي العلاج. وتتم المتابعة مع طبيب الغدد الصماء.",
    "IRM de l'hypophyse": "الرنين المغناطيسي للغدة النخامية",
    "Mesurer l'adénome et voir s'il touche les nerfs optiques": "قياس الورم الغدي ومعرفة ما إذا كان يمسّ الأعصاب البصرية",
    "Bilan hormonal (prise de sang)": "التحليل الهرموني (أخذ عينة دم)",
    "Savoir si l'adénome fabrique des hormones ou en fait manquer":
        "معرفة ما إذا كان الورم الغدي يُفرز هرمونات أو يُسبب نقصها",
    "Examen de la vision (champ visuel)": "فحص البصر (مجال الرؤية)",
    "Vérifier que les nerfs optiques ne sont pas comprimés": "التحقق من أن الأعصاب البصرية غير مضغوطة",
    "Ces examens permettent de connaître le type d'adénome et de choisir le traitement.":
        "تتيح هذه الفحوصات معرفة نوع الورم الغدي واختيار العلاج.",
    "La surveillance": "المراقبة",
    "Pour un petit adénome non sécrétant, découvert par hasard et sans symptôme, une surveillance par IRM et bilan "
    "hormonal peut suffire.":
        "بالنسبة لورم غدي صغير غير إفرازي، اكتُشف بالصدفة ودون أعراض، قد تكفي المراقبة بالرنين المغناطيسي والتحليل "
        "الهرموني.",
    "Les médicaments": "الأدوية",
    "Pour l'adénome qui fabrique trop de prolactine (le plus fréquent), un traitement en comprimés est le plus souvent "
    "suffisant : il fait baisser l'hormone et réduit la taille de la tumeur.":
        "بالنسبة للورم الغدي الذي يُفرز البرولاكتين بكثرة (الأكثر شيوعًا)، يكفي في الغالب علاج على شكل أقراص: فهو يخفّض "
        "الهرمون ويقلّص حجم الورم.",
    "La chirurgie": "الجراحة",
    "La radiothérapie": "العلاج بالأشعة",
    "On vous a découvert un adénome de l'hypophyse ?": "اكتُشف لديك ورم غدي نخامي؟",
    "Non. L'adénome à prolactine se traite le plus souvent par des comprimés, et un petit adénome sans symptôme peut être "
    "simplement surveillé.":
        "لا. فالورم الغدي المُفرز للبرولاكتين يُعالَج في الغالب بأقراص، والورم الغدي الصغير دون أعراض يمكن الاكتفاء "
        "بمراقبته.",
    "Non, elle se fait le plus souvent par le nez. L'hospitalisation est courte.":
        "لا، فهي تُجرى في الغالب عبر الأنف. ومدة الاستشفاء قصيرة.",
    "Parfois, si l'hypophyse ne produit plus assez de certaines hormones après le traitement. Ce traitement de "
    "remplacement est simple et suivi par votre endocrinologue.":
        "أحيانًا، إذا لم تعد الغدة النخامية تُنتج ما يكفي من بعض الهرمونات بعد العلاج. وهذا العلاج التعويضي بسيط ويتابعه "
        "طبيب الغدد الصماء.",
    "Les nerfs optiques sont protégés avec soin lors de la planification. La vision est surveillée régulièrement.":
        "تُحمى الأعصاب البصرية بعناية أثناء التخطيط. ويُراقَب البصر بانتظام.",
    "Non. C'est une tumeur bénigne. Le pronostic est généralement excellent avec un traitement adapté.":
        "لا. إنه ورم حميد. والتوقّعات ممتازة عمومًا مع علاج مناسب.",
    "Quels sont les signes d'un adénome de l'hypophyse ?": f"ما علامات {NOM}؟",
    "Selon le type : troubles des règles, écoulement de lait, troubles de la vision, maux de tête, ou signes liés à un "
    "excès d'hormone de croissance ou de cortisol.":
        "حسب النوع: اضطرابات الحيض، أو سيلان الحليب، أو اضطرابات البصر، أو الصداع، أو علامات مرتبطة بزيادة هرمون النمو أو "
        "الكورتيزول.",
    "Quand l'adénome persiste ou récidive après la chirurgie, ou si la chirurgie n'est pas possible.":
        "حين يستمر الورم الغدي أو يعود بعد الجراحة، أو إذا لم تكن الجراحة ممكنة.",
    "Combien de séances de radiothérapie stéréotaxique ?": "كم عدد جلسات العلاج بالأشعة التجسيمي؟",
    "Peu de séances, parfois une seule, selon la taille de l'adénome et sa distance avec les nerfs optiques.":
        "جلسات قليلة، وأحيانًا جلسة واحدة، حسب حجم الورم الغدي وبُعده عن الأعصاب البصرية.",
    "Qui suit l'adénome au long cours ?": "من يتابع الورم الغدي على المدى الطويل؟",
    "Un endocrinologue, en lien avec le neurochirurgien et, si besoin, l'oncologue-radiothérapeute.":
        "طبيب الغدد الصماء، بالتنسيق مع جرّاح الأعصاب، وعند الحاجة، طبيب الأورام والعلاج بالأشعة.",
    "hypophyse": "الغدة النخامية",
    "glande à la base du cerveau qui régule plusieurs hormones": "غدة في قاعدة الدماغ تنظّم عدة هرمونات",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", CERVEAU, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(NOM, ["الورم الحميد للغدة النخامية", "ورم الغدة النخامية الحميد"],
             possibleTreatment=["المراقبة البسيطة (ورم غدي مجهري دون أعراض)",
                                "العلاج الدوائي (الورم الغدي المُفرز للبرولاكتين)",
                                "علاجات دوائية خاصة",
                                "الجراحة بالتنظير الداخلي عبر الوتدي",
                                "العلاج بالأشعة التجسيمي (الجراحة الإشعاعية)",
                                "العلاج بالأشعة المعدَّل الشدة",
                                "التعويض الهرموني في حالة قصور الغدة النخامية"],
             typicalTest=["الرنين المغناطيسي للدماغ مركّزًا على منطقة السرج التركي",
                          "تقييم شامل لهرمونات الغدة النخامية",
                          "فحص العيون (حدة البصر، ومجال الرؤية)"])})
