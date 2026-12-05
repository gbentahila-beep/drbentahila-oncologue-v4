#!/usr/bin/env python3
"""Page arabe « Métastases vertébrales » (ar/metastases-vertebrales-casablanca.html).

Usage : python3 scripts/arabe/metastases_vertebrales_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (METASTASES, ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, faq_pec,  # noqa: E402
                           fil_metastases, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "metastases-vertebrales-casablanca"
DATE = "2026-12-05"
NOM = "النقائل الفقرية"
TITRE = f"{NOM} بالدار البيضاء: دليل المرضى | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: العلاج بالأشعة التجسيمي، وتقوية الفقرة، وعلامات الحالة المستعجلة. د. غيثة "
               "بنتهيلة، طبيبة الأورام والعلاج بالأشعة.")
CH = "ما الذي تغيّره بالنسبة لك:"

T = [
    redige(mois(DATE)),
    fil_metastases("Métastases vertébrales", NOM),
    ('<h1 class="pg-h1">Métastases vertébrales à Casablanca : guide patient et options thérapeutiques</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المرضى والخيارات العلاجية</h1>'),
    ('<p class="pg-lead">Métastases vertébrales à Casablanca : radiothérapie stéréotaxique, consolidation de la vertèbre, '
     "signes d'urgence. Dr Rita Bentahila, oncologue-radiothérapeute.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: العلاج بالأشعة التجسيمي، وتقوية الفقرة، وعلامات الحالة المستعجلة. '
     "الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة.</p>"),
    ('alt="Prise en charge des métastases vertébrales à Casablanca par Dr Rita Bentahila"',
     f'alt="التكفّل بـ{NOM} بالدار البيضاء لدى الدكتورة غيثة بنتهيلة"'),
    ("<li><strong>De quoi s'agit-il ?</strong> Des localisations dans les vertèbres d'un cancer qui a commencé ailleurs "
     "(sein, prostate, poumon, rein…). La colonne est l'endroit le plus fréquent des métastases osseuses.</li>",
     "<li><strong>ما هي؟</strong> مواضع في الفقرات لسرطان بدأ في مكان آخر (الثدي، أو البروستاتا، أو الرئة، أو الكلية…). "
     "والعمود الفقري هو الموضع الأكثر شيوعًا للنقائل العظمية.</li>"),
    ("<li><strong>Les objectifs</strong> : soulager la douleur, maintenir la solidité de la colonne et protéger la moelle "
     "épinière.</li>",
     "<li><strong>الأهداف</strong>: تخفيف الألم، والحفاظ على صلابة العمود الفقري، وحماية النخاع الشوكي.</li>"),
    ("<li><strong>Quels traitements ?</strong> La radiothérapie, dont la radiothérapie stéréotaxique très précise ; "
     "parfois une consolidation de la vertèbre ou une chirurgie.</li>",
     "<li><strong>ما العلاجات؟</strong> العلاج بالأشعة، بما فيه العلاج بالأشعة التجسيمي الدقيق جدًا؛ وأحيانًا تقوية الفقرة "
     "أو الجراحة.</li>"),
    ("<li><strong>Urgence</strong> : une faiblesse des jambes ou des troubles urinaires doivent faire consulter "
     "immédiatement.</li>",
     "<li><strong>حالة مستعجلة</strong>: ضعف الساقين أو اضطرابات التبوّل تستوجب الاستشارة فورًا.</li>"),
    ("<li><strong>Par où commencer ?</strong> Une consultation avec votre IRM de la colonne et le dossier de votre "
     "cancer.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بالرنين المغناطيسي للعمود الفقري وملف سرطانك.</li>"),
    ('<div class="callout callout-urgence"><strong>Consultez immédiatement aux urgences</strong> en cas de faiblesse, de '
     "lourdeur ou de fourmillements dans les jambes, de difficulté à marcher, de troubles pour uriner ou aller à la selle, "
     "ou d'une douleur du dos qui s'aggrave brutalement. Il peut s'agir d'une compression de la moelle épinière, qui se "
     "traite d'autant mieux qu'elle est prise en charge vite.</div>",
     '<div class="callout callout-urgence"><strong>توجّه فورًا إلى المستعجلات</strong> في حالة ضعف، أو ثقل، أو تنميل في '
     "الساقين، أو صعوبة في المشي، أو اضطرابات في التبوّل أو التبرّز، أو ألم في الظهر يشتدّ فجأة. فقد يتعلق الأمر بانضغاط "
     "النخاع الشوكي، الذي يكون علاجه أنجع كلما كان التكفّل به سريعًا.</div>"),
    ('<p>Une <a href="radiotherapie-externe-casablanca">radiothérapie</a> courte, en une ou quelques séances, soulage la '
     "douleur chez la majorité des patients.</p>",
     '<p>يخفّف <a href="radiotherapie-externe-casablanca">علاج بالأشعة</a> قصير، في جلسة واحدة أو بضع جلسات، الألم لدى '
     "أغلب المرضى.</p>"),
    ('<p>La <a href="radiotherapie-stereotaxique-sbrt-casablanca">radiothérapie stéréotaxique</a> délivre une dose élevée '
     "sur la métastase tout en protégeant la moelle épinière, avec une précision millimétrique. Elle offre un contrôle "
     "durable, notamment quand il y a peu de métastases, et permet parfois de retraiter une zone déjà irradiée.</p>",
     '<p>يُوجّه <a href="radiotherapie-stereotaxique-sbrt-casablanca">العلاج بالأشعة التجسيمي</a> جرعة مرتفعة إلى النقيلة '
     "مع حماية النخاع الشوكي، بدقة ملّيمترية. ويوفّر سيطرة دائمة، خاصة حين تكون النقائل قليلة، ويتيح أحيانًا إعادة علاج "
     "منطقة سبق تشعيعها.</p>"),
    ("<summary><span class=q><span class=nw>Puis-je</span> continuer à bouger ?</span></summary>",
     "<summary>هل يمكنني مواصلة الحركة؟</summary>"),
    ("<summary><span class=q>La radiothérapie de la colonne <span class=nw>est-elle</span> bien tolérée ?</span>"
     "</summary>",
     "<summary>هل يُتحمَّل العلاج بالأشعة للعمود الفقري جيدًا؟</summary>"),
    ("<summary><span class=q>Quand <span class=nw>dois-je</span> consulter en urgence ?</span></summary>",
     "<summary>متى يجب أن أستشير بشكل مستعجل؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre oncologue, le "
     "chirurgien de la colonne et les autres médecins qui suivent votre cancer.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع طبيب الأورام، وجرّاح العمود الفقري، والأطباء الآخرين "
     "الذين يتابعون سرطانك.</p>"),
    ("<li><strong>À apporter :</strong> IRM et scanner de la colonne (avec les images sur CD ou clé USB), comptes-rendus "
     "du cancer d'origine et des traitements en cours.</li>",
     "<li><strong>ما يجب إحضاره:</strong> الرنين المغناطيسي والسكانير للعمود الفقري (مع الصور على قرص مدمج أو مفتاح USB)، "
     "وتقارير السرطان الأصلي والعلاجات الجارية.</li>"),
    ("<summary><span class=q><span class=nw>Qu'est-ce</span> qu'une métastase vertébrale ?</span></summary>",
     "<summary>ما هي النقيلة الفقرية؟</summary>"),
    ("<summary><span class=q>La radiothérapie stéréotaxique <span class=nw>protège-t-elle</span> la moelle épinière ?"
     "</span></summary>",
     "<summary>هل يحمي العلاج بالأشعة التجسيمي النخاع الشوكي؟</summary>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> opérer ?</span></summary>",
     "<summary>هل يجب إجراء عملية؟</summary>"),
    faq_pec(feminin=False),
    # sources
    ("<li><strong>ESTRO — ACROP guidelines on stereotactic body radiotherapy for spinal metastases.</strong> Ce qui change "
     "pour vous : cadre les indications et les contraintes dosimétriques de la SBRT rachidienne.</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (<span class=nw><bdi>ESTRO ACROP</bdi></span>): إرشادات حول "
     f"العلاج بالأشعة التجسيمي للجسم في نقائل العمود الفقري.</strong> {CH} تؤطّر دواعي العلاج بالأشعة التجسيمي (SBRT) "
     "للعمود الفقري وحدود جرعته.</li>"),
    ("<li><strong>NCCN — Adult Cancer Pain Guidelines / Central Nervous System Cancers (sections compression médullaire)."
     "</strong> Ce qui change pour vous : encadre la stratégie d'urgence devant une compression médullaire.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات ألم السرطان لدى البالغين وسرطانات الجهاز العصبي المركزي "
     f"(أقسام انضغاط النخاع).</strong> {CH} تؤطّر الاستراتيجية المستعجلة أمام انضغاط النخاع الشوكي.</li>"),
    ("<li><strong>EANS — European Association of Neurosurgical Societies, Spine section guidelines.</strong> Ce qui "
     "change pour vous : cadre les indications de la décompression et de la stabilisation rachidiennes.</li>",
     "<li><strong>الرابطة الأوروبية لجمعيات جراحة الأعصاب (EANS): إرشادات قسم العمود الفقري.</strong> "
     f"{CH} تؤطّر دواعي تخفيف الضغط عن العمود الفقري وتثبيته.</li>"),
    ("<li><strong>SOSG / SINS — Spinal Instability Neoplastic Score (Fisher et al.).</strong> Ce qui change pour vous : "
     "standardise l'évaluation de l'instabilité rachidienne.</li>",
     "<li><strong>مقياس عدم الاستقرار الورمي للعمود الفقري (SINS) لمجموعة دراسة أورام العمود الفقري (SOSG)، فيشر "
     f"وزملاؤه.</strong> {CH} يوحّد تقييم عدم استقرار العمود الفقري.</li>"),
    ("<li><strong>ESMO — Bone Health in Cancer Patients Clinical Practice Guidelines.</strong> Ce qui change pour vous : "
     "cadre l'utilisation des médicaments protecteurs de l'os.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية لصحة العظام لدى مرضى السرطان.</strong> "
     f"{CH} تؤطّر استعمال الأدوية الحامية للعظم.</li>"),
]

D = {
    "Métastases": METASTASES,
    "Comprendre les métastases vertébrales": f"فهم {NOM}",
    "Les vertèbres sont les os qui forment la colonne et protègent la moelle épinière. Une métastase peut provoquer une "
    "douleur du dos, fragiliser la vertèbre (risque de tassement) ou, plus rarement, appuyer sur la moelle épinière.":
        "الفقرات هي العظام التي تكوّن العمود الفقري وتحمي النخاع الشوكي. وقد تسبب النقيلة ألمًا في الظهر، أو تُضعف الفقرة "
        "(خطر الانهراس)، أو، بشكل أندر، تضغط على النخاع الشوكي.",
    "IRM de toute la colonne": "الرنين المغناطيسي للعمود الفقري كاملًا",
    "Repérer les vertèbres atteintes et vérifier la moelle épinière": "تحديد الفقرات المصابة والتحقق من النخاع الشوكي",
    "Scanner de la colonne": "سكانير العمود الفقري",
    "Évaluer la solidité de la vertèbre": "تقييم صلابة الفقرة",
    "Scintigraphie ou TEP-scanner": "التصوير الومضاني أو التصوير المقطعي بالإصدار البوزيتروني",
    "Faire le point sur les autres localisations": "تقييم المواضع الأخرى",
    "La radiothérapie pour soulager": "العلاج بالأشعة لتخفيف الألم",
    "La radiothérapie stéréotaxique": "العلاج بالأشعة التجسيمي",
    "Consolider la vertèbre": "تقوية الفقرة",
    "Une injection de ciment dans la vertèbre (vertébroplastie), réalisée par un radiologue ou un chirurgien, soulage et "
    "renforce une vertèbre fragilisée. En cas d'instabilité ou de compression, une chirurgie de la colonne peut être "
    "nécessaire, suivie d'une radiothérapie.":
        "يخفّف حقن الإسمنت في الفقرة (رأب الفقرة)، الذي يُجريه طبيب أشعة أو جرّاح، الألم ويقوّي الفقرة الضعيفة. وفي حالة "
        "عدم الاستقرار أو الانضغاط، قد تكون جراحة العمود الفقري ضرورية، يليها علاج بالأشعة.",
    "Les traitements médicaux": "العلاجات الدوائية",
    "Les traitements du cancer d'origine et des médicaments qui renforcent l'os complètent la prise en charge.":
        "تُكمل علاجات السرطان الأصلي وأدوية تقوّي العظم التكفّل.",
    "Des métastases vertébrales vous inquiètent ?": "هل تُقلقك النقائل الفقرية؟",
    "Oui, le plus souvent, en évitant les efforts violents et le port de charges lourdes. Un corset est parfois conseillé "
    "temporairement.":
        "نعم، في الغالب، مع تجنّب المجهودات العنيفة وحمل الأثقال. ويُنصح أحيانًا بمشدّ بشكل مؤقت.",
    "Oui. Les séances sont indolores. Selon la zone, une fatigue, des nausées ou une gêne pour avaler passagères sont "
    "possibles.":
        "نعم. فالجلسات غير مؤلمة. وحسب المنطقة، قد يحدث تعب، أو غثيان، أو انزعاج عند البلع بشكل عابر.",
    "En cas de faiblesse ou de fourmillements des jambes, de difficulté à marcher, ou de troubles urinaires ou digestifs "
    "nouveaux.":
        "في حالة ضعف أو تنميل في الساقين، أو صعوبة في المشي، أو اضطرابات بولية أو هضمية جديدة.",
    "Une localisation dans une vertèbre d'un cancer qui a commencé ailleurs. C'est l'endroit le plus fréquent des "
    "métastases osseuses.":
        "موضع في فقرة لسرطان بدأ في مكان آخر. وهو الموضع الأكثر شيوعًا للنقائل العظمية.",
    "Oui. Sa très grande précision permet de traiter la métastase tout en respectant strictement la dose reçue par la "
    "moelle.":
        "نعم. فدقته العالية جدًا تتيح علاج النقيلة مع الاحترام الصارم للجرعة التي يتلقاها النخاع.",
    "Combien de séances ?": "كم عدد الجلسات؟",
    "Une à quelques séances pour soulager la douleur ou en stéréotaxie, selon la situation.":
        "من جلسة واحدة إلى بضع جلسات لتخفيف الألم أو بالأشعة التجسيمية، حسب الحالة.",
    "Seulement en cas d'instabilité de la colonne ou de compression de la moelle épinière. Une consolidation par ciment "
    "suffit parfois.":
        "فقط في حالة عدم استقرار العمود الفقري أو انضغاط النخاع الشوكي. وتكفي أحيانًا التقوية بالإسمنت.",
    "Quels sont les signes d'une compression de la moelle ?": "ما علامات انضغاط النخاع؟",
    "Faiblesse ou fourmillements des jambes, difficulté à marcher, troubles urinaires ou digestifs : c'est une urgence.":
        "ضعف أو تنميل في الساقين، أو صعوبة في المشي، أو اضطرابات بولية أو هضمية: إنها حالة مستعجلة.",
    "Métastase vertébrale": "النقيلة الفقرية",
    "Localisation dans une vertèbre d'un cancer parti d'un autre organe": "موضع في فقرة لسرطان انطلق من عضو آخر",
    "Moelle épinière": "النخاع الشوكي",
    "faisceau de nerfs qui passe à l'intérieur de la colonne vertébrale": "حزمة من الأعصاب تمرّ داخل العمود الفقري",
    "Vertébroplastie": "رأب الفقرة",
    "injection de ciment dans une vertèbre fragilisée": "حقن الإسمنت في فقرة ضعيفة",
    "Métastases pulmonaires": "النقائل الرئوية",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", METASTASES, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(
             NOM, ["نقائل العمود الفقري"],
             possibleTreatment=["العلاج بالأشعة التجسيمي للعمود الفقري",
                                "العلاج بالأشعة الخارجي المسكّن للألم",
                                "تخفيف الضغط بجراحة الأعصاب",
                                "رأب الفقرة / رأب الحدبة",
                                "الأدوية الحامية للعظم",
                                "العلاج الجهازي"],
             typicalTest=["الرنين المغناطيسي الموجّه للعمود الفقري",
                          "سكانير العمود الفقري",
                          "التصوير الومضاني للعظام",
                          "التصوير المقطعي بالإصدار البوزيتروني",
                          "التحاليل البيولوجية"])})
