#!/usr/bin/env python3
"""Page arabe « Oligométastases » (ar/oligometastases-casablanca.html).

Usage : python3 scripts/arabe/oligometastases_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (METASTASES, ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           fil_metastases, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "oligometastases-casablanca"
DATE = "2026-12-05"
NOM = "النقائل القليلة"
TITRE = f"{NOM} بالدار البيضاء: دليل المرضى | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: علاج عدد صغير من النقائل بالعلاج بالأشعة التجسيمي من أجل سيطرة دائمة. "
               "د. غيثة بنتهيلة.")
CH = "ما الذي تغيّره بالنسبة لك:"

T = [
    redige(mois(DATE)),
    fil_metastases("Oligométastases", NOM),
    ('<h1 class="pg-h1">Oligométastases à Casablanca : guide patient et options de traitement</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المرضى وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Oligométastases à Casablanca : traiter un petit nombre de métastases par radiothérapie '
     "stéréotaxique pour un contrôle durable.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: علاج عدد صغير من النقائل بالعلاج بالأشعة التجسيمي من أجل سيطرة '
     "دائمة.</p>"),
    ('alt="Stratégie oligométastases à Casablanca par Dr Rita Bentahila"',
     f'alt="استراتيجية علاج {NOM} بالدار البيضاء لدى الدكتورة غيثة بنتهيلة"'),
    ("<li><strong>De quoi s'agit-il ?</strong> Un cancer qui s'est étendu, mais à un petit nombre d'endroits seulement (en "
     "général 1 à 5 métastases).</li>",
     "<li><strong>ما هي؟</strong> سرطان امتد، لكن إلى عدد صغير من المواضع فقط (عمومًا من نقيلة واحدة إلى 5 نقائل).</li>"),
    ("<li><strong>Pourquoi c'est important ?</strong> Dans cette situation, traiter chaque métastase peut permettre un "
     "contrôle durable de la maladie, parfois très prolongé.</li>",
     "<li><strong>لماذا هذا مهم؟</strong> في هذه الحالة، قد يتيح علاج كل نقيلة سيطرة دائمة على المرض، وأحيانًا طويلة "
     "جدًا.</li>"),
    ("<li><strong>Quels traitements ?</strong> Surtout la radiothérapie stéréotaxique, parfois la chirurgie ou la "
     "destruction locale, associées au traitement médical du cancer.</li>",
     "<li><strong>ما العلاجات؟</strong> أساسًا العلاج بالأشعة التجسيمي، وأحيانًا الجراحة أو الإتلاف الموضعي، مقرونة "
     "بالعلاج الدوائي للسرطان.</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation avec votre bilan d'imagerie récent et le dossier de votre "
     "cancer.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بآخر فحوصات التصوير وملف سرطانك.</li>"),
    ("<p>Longtemps, un cancer avec des métastases était considéré comme une maladie à traiter seulement par des "
     "médicaments. On sait aujourd'hui que, lorsque les métastases sont <strong>peu nombreuses</strong>, les traiter une "
     "par une peut ralentir durablement la maladie.</p>",
     "<p>لمدة طويلة، كان السرطان المصحوب بنقائل يُعتبر مرضًا لا يُعالَج إلا بالأدوية. ونعلم اليوم أنه حين تكون النقائل "
     "<strong>قليلة العدد</strong>، قد يتيح علاجها واحدة تلو الأخرى السيطرة على المرض لمدة طويلة.</p>"),
    ("<p>C'est le traitement le plus utilisé. La <a href=\"radiotherapie-stereotaxique-sbrt-casablanca\">radiothérapie "
     "stéréotaxique</a> délivre une dose élevée sur chaque métastase, en quelques séances, sans incision ni "
     "hospitalisation, en épargnant les tissus voisins. Elle peut traiter plusieurs endroits du corps et être répétée si "
     "une nouvelle métastase apparaît.</p>",
     "<p>هو العلاج الأكثر استعمالًا. يُوجّه <a href=\"radiotherapie-stereotaxique-sbrt-casablanca\">العلاج بالأشعة "
     "التجسيمي</a> جرعة مرتفعة إلى كل نقيلة، في بضع جلسات، دون شقّ ولا استشفاء، مع تجنيب الأنسجة المجاورة. ويمكنه علاج "
     "عدة مواضع في الجسم ويمكن تكراره إذا ظهرت نقيلة جديدة.</p>"),
    ('<p>Le traitement du cancer d\'origine (<a href="hormonotherapie-casablanca">hormonothérapie</a>, <a '
     'href="chimiotherapie-casablanca">chimiothérapie</a>, <a href="immunotherapie-casablanca">immunothérapie</a> ou <a '
     'href="therapies-ciblees-casablanca">thérapie ciblée</a>) est le plus souvent poursuivi en parallèle.</p>',
     '<p>يُواصَل في الغالب علاج السرطان الأصلي (<a href="hormonotherapie-casablanca">العلاج الهرموني</a>، أو <a '
     'href="chimiotherapie-casablanca">العلاج الكيميائي</a>، أو <a href="immunotherapie-casablanca">العلاج المناعي</a>، أو '
     '<a href="therapies-ciblees-casablanca">العلاج الموجّه</a>) بالتوازي.</p>'),
    ("<summary><span class=q><span class=nw>Peut-on</span> guérir ?</span></summary>",
     "<summary>هل يمكن الشفاء؟</summary>"),
    ("<summary><span class=q>La radiothérapie stéréotaxique <span class=nw>est-elle</span> lourde ?</span></summary>",
     "<summary>هل العلاج بالأشعة التجسيمي مُرهق؟</summary>"),
    ("<summary><span class=q>Que se <span class=nw>passe-t-il</span> si une nouvelle métastase apparaît ?</span>"
     "</summary>",
     "<summary>ماذا يحدث إذا ظهرت نقيلة جديدة؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre oncologue et les "
     "autres médecins qui suivent votre cancer.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع طبيب الأورام والأطباء الآخرين الذين يتابعون سرطانك.</p>"),
    ("<li><strong>À apporter :</strong> TEP-scanner et imageries récentes (avec les images sur CD ou clé USB), "
     "comptes-rendus du cancer d'origine et des traitements en cours.</li>",
     "<li><strong>ما يجب إحضاره:</strong> التصوير المقطعي بالإصدار البوزيتروني وفحوصات التصوير الحديثة (مع الصور على قرص "
     "مدمج أو مفتاح USB)، وتقارير السرطان الأصلي والعلاجات الجارية.</li>"),
    ("<summary><span class=q><span class=nw>Qu'est-ce</span> qu'une oligométastase ?</span></summary>",
     f"<summary>ما هي {NOM}؟</summary>"),
    ("<summary><span class=q>Le traitement médical <span class=nw>s'arrête-t-il</span> ?</span></summary>",
     "<summary>هل يتوقف العلاج الدوائي؟</summary>"),
    faq_pec(feminin=False),
    # sources
    ("<li><strong>ESTRO / EORTC — Recommandations sur la stratégie oligométastases.</strong> Ce qui change pour vous : "
     "cadre les indications et les techniques de SBRT en situation oligométastatique.</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (ESTRO) والمنظمة الأوروبية لأبحاث وعلاج السرطان (EORTC): "
     f"توصيات حول استراتيجية علاج النقائل القليلة.</strong> {CH} تؤطّر دواعي العلاج بالأشعة التجسيمي (SBRT) وتقنياته "
     "في حالة النقائل القليلة.</li>"),
    ("<li><strong>ESMO — Clinical Practice Guidelines (sections oligométastases par cancer).</strong> Ce qui change pour "
     "vous : actualise la stratégie locale selon le cancer primitif.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية (أقسام النقائل القليلة حسب كل سرطان)."
     f"</strong> {CH} تحيّن الاستراتيجية الموضعية حسب السرطان الأصلي.</li>"),
    ("<li><strong>NCCN — Guidelines par cancer (sections métastases et oligométastases).</strong> Ce qui change pour "
     "vous : cadre les décisions et les techniques par site.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات حسب كل سرطان (أقسام النقائل والنقائل القليلة)."
     f"</strong> {CH} تؤطّر القرارات والتقنيات حسب الموضع.</li>"),
    ("<li><strong>ASTRO — Stereotactic Body Radiation Therapy for Oligometastatic Cancer (Clinical Practice Guideline)."
     "</strong> Ce qui change pour vous : cadre l'utilisation de la SBRT comme outil central de la stratégie ablative "
     "locale.</li>",
     "<li><strong>الجمعية الأمريكية للعلاج بالأشعة (ASTRO): العلاج بالأشعة التجسيمي للجسم في السرطان قليل النقائل "
     f"(إرشادات الممارسة السريرية).</strong> {CH} تؤطّر استعمال العلاج بالأشعة التجسيمي أداةً محورية في استراتيجية "
     "الإتلاف الموضعي.</li>"),
    ("<li><strong>EORTC / ESTRO (consortium OligoCare) — Recommandations de consensus sur la radiothérapie stéréotaxique "
     "des métastases associée à une thérapie ciblée ou une immunothérapie (2023).</strong> Ce qui change pour vous : "
     "précise comment associer la stéréotaxie aux traitements médicaux en cours, et quand les suspendre.</li>",
     "<li><strong>المنظمة الأوروبية لأبحاث وعلاج السرطان والجمعية الأوروبية للعلاج بالأشعة والأورام (EORTC / ESTRO، "
     "اتحاد <span class=nw><bdi>OligoCare</bdi></span>): توصيات إجماع حول العلاج بالأشعة التجسيمي للنقائل المقرون "
     f"بعلاج موجّه أو علاج مناعي (2023).</strong> {CH} تحدّد كيفية الجمع بين العلاج بالأشعة التجسيمي والعلاجات "
     "الدوائية الجارية، ومتى يمكن إيقافها مؤقتًا.</li>"),
]

D = {
    "Métastases": METASTASES,
    "Comprendre les oligométastases": f"فهم {NOM}",
    "Qui est concerné ?": "من المعنيّ؟",
    "Les patients dont le cancer d'origine est contrôlé et qui ont un petit nombre de métastases, par exemple dans les "
    "poumons, le foie, les os, les ganglions ou le cerveau. Cela concerne notamment les cancers du sein, de la prostate, "
    "du côlon, du rein et du poumon.":
        "المرضى الذين يكون سرطانهم الأصلي تحت السيطرة ولديهم عدد صغير من النقائل، مثلًا في الرئتين، أو الكبد، أو العظام، "
        "أو العقد اللمفاوية، أو الدماغ. ويخص ذلك خاصة سرطانات الثدي، والبروستاتا، والقولون، والكلية، والرئة.",
    "Un bilan précis": "فحص شامل دقيق",
    "Avant tout traitement, un bilan complet (souvent par TEP-scanner) vérifie qu'il n'existe pas d'autres métastases.":
        "قبل أي علاج، يتحقق فحص شامل (غالبًا بالتصوير المقطعي بالإصدار البوزيتروني) من عدم وجود نقائل أخرى.",
    "TEP-scanner": "التصوير المقطعي بالإصدار البوزيتروني",
    "Compter précisément les métastases dans tout le corps": "عدّ النقائل بدقة في الجسم كله",
    "IRM du cerveau": "الرنين المغناطيسي للدماغ",
    "Vérifier l'absence de métastase cérébrale, selon le cancer": "التحقق من عدم وجود نقيلة دماغية، حسب نوع السرطان",
    "IRM ou scanner de chaque zone atteinte": "الرنين المغناطيسي أو السكانير لكل منطقة مصابة",
    "Préparer un traitement très précis": "التحضير لعلاج دقيق جدًا",
    "Biopsie": "الخزعة",
    "Parfois, confirmer qu'il s'agit bien d'une métastase": "أحيانًا، تأكيد أن الأمر يتعلق فعلًا بنقيلة",
    "La radiothérapie stéréotaxique": "العلاج بالأشعة التجسيمي",
    "La chirurgie et la destruction locale": "الجراحة والإتلاف الموضعي",
    "Selon la position, une métastase peut aussi être retirée par chirurgie ou détruite par la chaleur ou le froid, à "
    "travers la peau.":
        "حسب الموضع، يمكن أيضًا استئصال النقيلة بالجراحة أو إتلافها بالحرارة أو بالبرودة، عبر الجلد.",
    "Le traitement médical": "العلاج الدوائي",
    "Vous avez peu de métastases ?": "هل لديك نقائل قليلة؟",
    "Chez certains patients, la maladie reste contrôlée pendant de nombreuses années. L'objectif réaliste est discuté "
    "avec vous selon votre situation.":
        "لدى بعض المرضى، يبقى المرض تحت السيطرة لسنوات عديدة. ويُناقَش معك الهدف الواقعي حسب حالتك.",
    "Non. Elle se fait en quelques séances courtes, sans hospitalisation, et est le plus souvent bien tolérée.":
        "لا. فهو يُجرى في بضع جلسات قصيرة، دون استشفاء، ويُتحمَّل جيدًا في الغالب.",
    "Si elle reste isolée, elle peut souvent être traitée à son tour de la même façon.":
        "إذا بقيت معزولة، يمكن غالبًا علاجها بدورها بالطريقة نفسها.",
    "Une situation où le cancer s'est étendu à un petit nombre d'endroits seulement, en général 1 à 5 métastases.":
        "حالة يمتد فيها السرطان إلى عدد صغير من المواضع فقط، عمومًا من نقيلة واحدة إلى 5 نقائل.",
    "Pourquoi traiter les métastases une par une ?": "لماذا تُعالَج النقائل واحدة تلو الأخرى؟",
    "Parce que, quand elles sont peu nombreuses, les traiter localement peut contrôler la maladie durablement, en "
    "complément des médicaments.":
        "لأنه حين تكون قليلة العدد، قد يتيح علاجها موضعيًا السيطرة على المرض بشكل دائم، إلى جانب الأدوية.",
    "Combien de séances de radiothérapie stéréotaxique ?": "كم عدد جلسات العلاج بالأشعة التجسيمي؟",
    "En général 1 à 5 séances par métastase, sur une à deux semaines.":
        "عمومًا من جلسة واحدة إلى 5 جلسات لكل نقيلة، على مدى أسبوع إلى أسبوعين.",
    "Le plus souvent non : il est poursuivi en parallèle, selon le cancer d'origine.":
        "في الغالب لا: إذ يُواصَل بالتوازي، حسب السرطان الأصلي.",
    "Comment se passe le suivi ?": "كيف تجري المتابعة؟",
    "Par des imageries régulières, pour vérifier l'efficacité et détecter tôt toute nouvelle lésion.":
        "بفحوصات تصوير منتظمة، للتحقق من الفعالية والكشف المبكر عن أي آفة جديدة.",
    "Oligométastases": NOM,
    "petit nombre de métastases, quand le cancer d'origine est contrôlé":
        "عدد صغير من النقائل، حين يكون السرطان الأصلي تحت السيطرة",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", METASTASES, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(
             NOM, ["الحالة قليلة النقائل", "الانتكاس قليل النقائل", "التطور قليل النقائل"],
             possibleTreatment=["العلاج بالأشعة التجسيمي (SBRT)",
                                "الجراحة الاستئصالية (استئصال النقائل)",
                                "الإتلاف عبر الجلد",
                                "علاج جهازي مكيّف"],
             typicalTest=["التصوير المقطعي بالإصدار البوزيتروني",
                          "الرنين المغناطيسي للدماغ",
                          "سكانير الصدر والبطن والحوض",
                          "واسمات الورم الخاصة"])})
