#!/usr/bin/env python3
"""Page arabe « Métastases cérébrales » (ar/metastases-cerebrales-casablanca.html).

Usage : python3 scripts/arabe/metastases_cerebrales_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (CERVEAU, ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "metastases-cerebrales-casablanca"
DATE = "2026-12-05"
METAS = "النقائل"
NOM = "النقائل الدماغية"
TITRE = f"{NOM} بالدار البيضاء: دليل المرضى | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: العلاج بالأشعة التجسيمي، والجراحة، والعلاجات الدوائية. د. غيثة بنتهيلة، طبيبة "
               "الأورام والعلاج بالأشعة.")
CHANGE = "ما الذي تغيّره:"

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="metastases-casablanca">Métastases</a> › Métastases '
     "cérébrales</nav>",
     f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="metastases-casablanca">{METAS}</a> › {NOM}</nav>'),
    ('<h1 class="pg-h1">Métastases cérébrales à Casablanca : guide patient et options de traitement</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المرضى وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Métastases cérébrales à Casablanca : radiothérapie stéréotaxique, chirurgie et traitements '
     "médicaux. Dr Rita Bentahila, oncologue-radiothérapeute.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: العلاج بالأشعة التجسيمي، والجراحة، والعلاجات الدوائية. الدكتورة غيثة '
     "بنتهيلة، طبيبة الأورام والعلاج بالأشعة.</p>"),
    ('alt="Métastases cérébrales à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ("<li><strong>De quoi s'agit-il ?</strong> Des tumeurs dans le cerveau provenant d'un cancer qui a commencé ailleurs "
     "(poumon, sein, rein, peau…).</li>",
     "<li><strong>ما هي؟</strong> أورام في الدماغ مصدرها سرطان بدأ في مكان آخر (الرئة، أو الثدي، أو الكلية، أو الجلد…)."
     "</li>"),
    ("<li><strong>Est-ce trop tard ?</strong> Non. Leur traitement a beaucoup progressé, et de nombreux patients gardent "
     "une bonne qualité de vie pendant longtemps.</li>",
     "<li><strong>هل فات الأوان؟</strong> لا. فقد تقدّم علاجها كثيرًا، ويحتفظ كثير من المرضى بجودة حياة جيدة لمدة طويلة."
     "</li>"),
    ("<li><strong>Quels traitements ?</strong> Surtout la radiothérapie stéréotaxique, très précise ; parfois la chirurgie ; "
     "et les traitements médicaux du cancer d'origine.</li>",
     "<li><strong>ما العلاجات؟</strong> أساسًا العلاج بالأشعة التجسيمي، الدقيق جدًا؛ وأحيانًا الجراحة؛ والعلاجات الدوائية "
     "للسرطان الأصلي.</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation rapide avec votre IRM et le dossier de votre cancer.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة سريعة بفحص الرنين المغناطيسي وملف سرطانك.</li>"),
    ("<p>C'est aujourd'hui le traitement de référence pour une ou plusieurs métastases de petite ou moyenne taille. La <a "
     'href="radiotherapie-stereotaxique-sbrt-casablanca">radiothérapie stéréotaxique</a> vise chaque métastase avec une '
     "précision millimétrique, en épargnant le cerveau sain. Elle se fait en une ou quelques séances, sans "
     "hospitalisation, et peut être répétée si de nouvelles métastases apparaissent.</p>",
     "<p>هو اليوم العلاج المرجعي لنقيلة واحدة أو عدة نقائل صغيرة أو متوسطة الحجم. ويستهدف <a "
     'href="radiotherapie-stereotaxique-sbrt-casablanca">العلاج بالأشعة التجسيمي</a> كل نقيلة بدقة ملّيمترية، مع تجنيب '
     "الدماغ السليم. ويُجرى في جلسة واحدة أو بضع جلسات، دون استشفاء، ويمكن تكراره إذا ظهرت نقائل جديدة.</p>"),
    ('<p>Certaines <a href="therapies-ciblees-casablanca">thérapies ciblées</a> et <a href="immunotherapie-casablanca">'
     "immunothérapies</a> agissent aussi dans le cerveau. Elles sont choisies selon le cancer d'origine et souvent "
     "associées à la radiothérapie.</p>",
     '<p>تؤثر بعض <a href="therapies-ciblees-casablanca">العلاجات الموجّهة</a> و<a href="immunotherapie-casablanca">'
     "العلاجات المناعية</a> في الدماغ أيضًا. وتُختار حسب السرطان الأصلي، وغالبًا ما تُقرن بالعلاج بالأشعة.</p>"),
    ("<summary><span class=q>Cela <span class=nw>veut-il</span> dire que c'est la fin ?</span></summary>",
     "<summary>هل يعني هذا أنها النهاية؟</summary>"),
    ("<summary><span class=q>La radiothérapie <span class=nw>va-t-elle</span> abîmer ma mémoire ?</span></summary>",
     "<summary>هل سيضرّ العلاج بالأشعة بذاكرتي؟</summary>"),
    ("<summary><span class=q><span class=nw>Puis-je</span> conduire ?</span></summary>",
     "<summary>هل يمكنني قيادة السيارة؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre oncologue, votre "
     "neurochirurgien et les autres médecins qui suivent votre cancer.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع طبيب الأورام، وجرّاح الأعصاب، والأطباء الآخرين الذين "
     "يتابعون سرطانك.</p>"),
    ("<li><strong>À apporter :</strong> IRM du cerveau (avec les images sur CD ou clé USB), comptes-rendus du cancer "
     "d'origine et des traitements en cours, derniers bilans sanguins.</li>",
     "<li><strong>ما يجب إحضاره:</strong> الرنين المغناطيسي للدماغ (مع الصور على قرص مدمج أو مفتاح USB)، وتقارير السرطان "
     "الأصلي والعلاجات الجارية، وآخر تحاليل الدم.</li>"),
    ("<summary><span class=q><span class=nw>Qu'est-ce</span> qu'une métastase cérébrale ?</span></summary>",
     "<summary>ما هي النقيلة الدماغية؟</summary>"),
    ("<summary><span class=q><span class=nw>Peut-on</span> traiter plusieurs métastases en même temps ?</span></summary>",
     "<summary>هل يمكن علاج عدة نقائل في الوقت نفسه؟</summary>"),
    ("<summary><span class=q>La radiothérapie <span class=nw>peut-elle</span> être refaite ?</span></summary>",
     "<summary>هل يمكن إعادة العلاج بالأشعة؟</summary>"),
    faq_pec(feminin=False),
    ('<span class="pnl" style="margin-top:1.5rem">Parcours : Métastases</span>',
     f'<span class="pnl" style="margin-top:1.5rem">المسار: {METAS}</span>'),
    ('<span class="pnl" style="margin-top:1.25rem">Parcours : Tumeurs cérébrales</span>',
     f'<span class="pnl" style="margin-top:1.25rem">المسار: {CERVEAU}</span>'),
    # sources
    ("<li><strong>EANO — European Association of Neuro-Oncology Guidelines on brain metastases.</strong> Ce que ça "
     "change : encadre les indications de la radiothérapie stéréotaxique, de la chirurgie et des traitements systémiques "
     "selon le nombre, la taille et le cancer primitif.</li>",
     "<li><strong>الجمعية الأوروبية لطب أورام الجهاز العصبي (EANO): إرشادات حول النقائل الدماغية.</strong> "
     f"{CHANGE} تؤطّر دواعي العلاج بالأشعة التجسيمي، والجراحة، والعلاجات الجهازية حسب عدد النقائل وحجمها والسرطان "
     "الأصلي.</li>"),
    ("<li><strong>NCCN — Central Nervous System Cancers Guidelines (métastases cérébrales).</strong> Ce que ça change : "
     "actualise la place des traitements systémiques modernes (immunothérapie, thérapies ciblées) et la stratégie "
     "multimodale.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات سرطانات الجهاز العصبي المركزي (النقائل الدماغية)."
     f"</strong> {CHANGE} تحيّن مكانة العلاجات الجهازية الحديثة (العلاج المناعي، والعلاجات الموجّهة) والاستراتيجية "
     "متعددة الوسائل.</li>"),
    ("<li><strong>ASCO / SNO / ASTRO — Treatment for Brain Metastases, guideline (2022).</strong> "
     "Ce que ça change : encadre les indications, les volumes cibles et les contraintes dosimétriques de la radiothérapie "
     "stéréotaxique cérébrale.</li>",
     "<li><strong>الجمعية الأمريكية لطب الأورام السريري وجمعية أورام الأعصاب والجمعية الأمريكية لعلاج الأورام بالأشعة (ASCO / SNO / ASTRO): إرشادات علاج النقائل الدماغية (2022).</strong>"
     f" {CHANGE} تؤطّر الدواعي، والأحجام المستهدفة، وحدود الجرعة في العلاج بالأشعة "
     "التجسيمي للدماغ.</li>"),
    ("<li><strong>ASTRO — Whole brain radiation therapy with hippocampal avoidance guidelines.</strong> Ce que ça change : "
     "encadre l'épargne hippocampique pendant l'irradiation cérébrale totale pour préserver la mémoire.</li>",
     "<li><strong>الجمعية الأمريكية للعلاج بالأشعة (ASTRO): إرشادات العلاج بالأشعة للدماغ كاملًا مع تجنيب الحُصين."
     f"</strong> {CHANGE} تؤطّر تجنيب الحُصين أثناء تشعيع الدماغ كاملًا للحفاظ على الذاكرة.</li>"),
    ("<li><strong>OMS / WHO Classification of Tumours of the Central Nervous System (5e édition, 2021).</strong> Ce que "
     "ça change : standardise la classification des métastases cérébrales et le bilan moléculaire associé.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الجهاز العصبي المركزي (الطبعة الخامسة، 2021).</strong> "
     f"{CHANGE} توحّد تصنيف النقائل الدماغية والتحليل الجزيئي المرتبط بها.</li>"),
]

D = {
    "Métastases": METAS,
    "Comprendre les métastases cérébrales": f"فهم {NOM}",
    "Les métastases cérébrales se forment quand des cellules d'un cancer situé ailleurs dans le corps atteignent le "
    "cerveau par le sang. Ce ne sont pas des tumeurs « du cerveau » au sens strict : elles gardent les caractéristiques du "
    "cancer d'origine.":
        "تتكوّن النقائل الدماغية حين تصل خلايا سرطان موجود في مكان آخر من الجسم إلى الدماغ عبر الدم. وهي ليست أورامًا «من "
        "الدماغ» بالمعنى الدقيق: إذ تحتفظ بخصائص السرطان الأصلي.",
    "Les signes": "العلامات",
    "Maux de tête inhabituels, nausées, crise d'épilepsie, faiblesse d'un côté, troubles de la parole, de l'équilibre ou "
    "de la vision. Elles sont aussi parfois découvertes lors d'une IRM de surveillance, sans symptôme.":
        "صداع غير معتاد، أو غثيان، أو نوبة صرع، أو ضعف في جانب واحد، أو اضطرابات في الكلام أو التوازن أو البصر. وتُكتشف "
        "أحيانًا أيضًا أثناء فحص مراقبة بالرنين المغناطيسي، دون أعراض.",
    "Ce qui guide le traitement": "ما الذي يوجّه العلاج",
    "Le nombre et la taille des métastases, leur position, le type de cancer d'origine et son contrôle ailleurs dans le "
    "corps, et votre état général.":
        "عدد النقائل وحجمها، وموضعها، ونوع السرطان الأصلي ومدى السيطرة عليه في باقي الجسم، وحالتك العامة.",
    "IRM du cerveau": "الرنين المغناطيسي للدماغ",
    "Compter et mesurer les métastases, avec une grande précision": "عدّ النقائل وقياسها بدقة عالية",
    "Scanner ou TEP-scanner du corps": "سكانير الجسم أو التصوير المقطعي بالإصدار البوزيتروني",
    "Faire le point sur le cancer d'origine": "تقييم وضع السرطان الأصلي",
    "Analyses de la tumeur d'origine": "تحاليل الورم الأصلي",
    "Savoir si des traitements ciblés efficaces dans le cerveau sont possibles":
        "معرفة ما إذا كانت علاجات موجّهة فعّالة في الدماغ ممكنة",
    "La radiothérapie stéréotaxique": "العلاج بالأشعة التجسيمي",
    "La chirurgie": "الجراحة",
    "Elle est proposée pour une métastase volumineuse qui appuie sur le cerveau, ou quand le diagnostic doit être "
    "confirmé. Elle est souvent complétée par une radiothérapie stéréotaxique.":
        "تُقترح لنقيلة كبيرة تضغط على الدماغ، أو حين يجب تأكيد التشخيص. وغالبًا ما تُستكمل بعلاج بالأشعة التجسيمي.",
    "La radiothérapie de tout le cerveau": "العلاج بالأشعة للدماغ كاملًا",
    "Elle est réservée aux situations où les métastases sont très nombreuses. Des techniques modernes protègent les zones "
    "de la mémoire.":
        "يُخصَّص للحالات التي تكون فيها النقائل كثيرة جدًا. وتحمي التقنيات الحديثة مناطق الذاكرة.",
    "Les traitements médicaux": "العلاجات الدوائية",
    "On vous a découvert des métastases cérébrales ?": "اكتُشفت لديك نقائل دماغية؟",
    "Non. Le traitement des métastases cérébrales a beaucoup progressé. Selon la situation, de nombreux patients vivent "
    "longtemps avec une bonne qualité de vie.":
        "لا. فقد تقدّم علاج النقائل الدماغية كثيرًا. وحسب الحالة، يعيش كثير من المرضى طويلًا بجودة حياة جيدة.",
    "La radiothérapie stéréotaxique a très peu d'effet sur la mémoire. Quand une radiothérapie de tout le cerveau est "
    "nécessaire, des techniques modernes réduisent ce risque.":
        "للعلاج بالأشعة التجسيمي تأثير ضئيل جدًا على الذاكرة. وحين يكون العلاج بالأشعة للدماغ كاملًا ضروريًا، تقلّل "
        "التقنيات الحديثة من هذا الخطر.",
    "En cas de crise d'épilepsie ou de troubles neurologiques, la conduite est déconseillée. Parlez-en avec votre "
    "médecin.":
        "في حالة نوبة صرع أو اضطرابات عصبية، لا يُنصح بالقيادة. تحدّث عن ذلك مع طبيبك.",
    "Comment gérer les maux de tête ?": "كيف أتعامل مع الصداع؟",
    "Des médicaments réduisent le gonflement autour des métastases et soulagent rapidement les maux de tête. Signalez "
    "toute aggravation.":
        "تقلّل بعض الأدوية الانتفاخ حول النقائل وتخفّف الصداع بسرعة. أبلغ عن أي تفاقم.",
    "Une tumeur dans le cerveau qui provient d'un cancer situé ailleurs (poumon, sein, rein, peau…). Elle garde les "
    "caractéristiques de ce cancer d'origine.":
        "ورم في الدماغ مصدره سرطان موجود في مكان آخر (الرئة، أو الثدي، أو الكلية، أو الجلد…). ويحتفظ بخصائص هذا السرطان "
        "الأصلي.",
    "Combien de séances de radiothérapie stéréotaxique ?": "كم عدد جلسات العلاج بالأشعة التجسيمي؟",
    "Une à quelques séances seulement, selon la taille et la position des métastases.":
        "من جلسة واحدة إلى بضع جلسات فقط، حسب حجم النقائل وموضعها.",
    "Oui. La radiothérapie stéréotaxique peut traiter plusieurs métastases lors de la même séance.":
        "نعم. يمكن للعلاج بالأشعة التجسيمي علاج عدة نقائل في الجلسة نفسها.",
    "Oui. Si de nouvelles métastases apparaissent, la radiothérapie stéréotaxique peut être répétée.":
        "نعم. إذا ظهرت نقائل جديدة، يمكن تكرار العلاج بالأشعة التجسيمي.",
    "Comment se passe le suivi ?": "كيف تجري المتابعة؟",
    "Par des IRM régulières, souvent tous les 2 à 3 mois au début, pour vérifier l'efficacité et détecter tôt toute "
    "nouvelle lésion.":
        "بفحوصات منتظمة بالرنين المغناطيسي، غالبًا كل 2 إلى 3 أشهر في البداية، للتحقق من الفعالية والكشف المبكر عن أي آفة "
        "جديدة.",
    "métastase": "النقيلة",
    "localisation secondaire d'un cancer d'un autre organe": "موضع ثانوي لسرطان نشأ في عضو آخر",
    "Thérapies ciblées": "العلاجات الموجّهة",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", METAS, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(
             NOM, ["الانتشارات السرطانية في الدماغ", "المواضع الثانوية داخل الدماغ"],
             possibleTreatment=["العلاج بالأشعة التجسيمي للدماغ (الجراحة الإشعاعية)",
                                "الجراحة الاستئصالية للنقيلة",
                                "العلاج بالأشعة التجسيمي لمكان الاستئصال",
                                "تشعيع الدماغ كاملًا (مع تجنيب الحُصين أو دونه)",
                                "العلاج المناعي الفعّال داخل الدماغ",
                                "العلاجات الموجّهة الفعّالة داخل الدماغ",
                                "العلاج العرضي (الكورتيكويدات، ومضادات الصرع)"],
             typicalTest=["الرنين المغناطيسي للدماغ مع الحقن",
                          "التقييم الشامل لامتداد السرطان الأصلي",
                          "النمط الجزيئي للسرطان الأصلي"])})
