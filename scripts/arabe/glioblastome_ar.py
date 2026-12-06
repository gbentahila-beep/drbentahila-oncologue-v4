#!/usr/bin/env python3
"""Page arabe « Glioblastome » (ar/glioblastome-casablanca.html).

Usage : python3 scripts/arabe/glioblastome_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (CERVEAU, ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           fil_cerveau, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "glioblastome-casablanca"
DATE = "2026-12-05"
NOM = "الورم الأرومي الدبقي"
TITRE = f"{NOM} بالدار البيضاء: دليل المرضى | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: العلامات، والرنين المغناطيسي، والجراحة، والعلاج بالأشعة والعلاج الكيميائي، "
               "والرعاية الداعمة. التكفّل عبر الضمان الاجتماعي، والتأمين الإجباري، والتعاضديات، والتأمينات الخاصة.")
CHANGE = "ما الذي تغيّره:"

T = [
    redige(mois(DATE)),
    fil_cerveau("Glioblastome", NOM),
    ('<h1 class="pg-h1">Glioblastome à Casablanca : guide patient et options de traitement</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المرضى وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Glioblastome à Casablanca : signes, IRM, chirurgie, radiothérapie et chimiothérapie, soins de '
     "support. Prise en charge CNSS, AMO, CNOPS, mutuelles et assurances privées.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: العلامات، والرنين المغناطيسي، والجراحة، والعلاج بالأشعة والعلاج '
     "الكيميائي، والرعاية الداعمة. التكفّل عبر الضمان الاجتماعي، والتأمين الإجباري، والتعاضديات، والتأمينات الخاصة.</p>"),
    ('alt="Glioblastome à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ("<li><strong>De quoi s'agit-il ?</strong> Une tumeur maligne qui naît dans le cerveau. C'est une maladie sérieuse, "
     "mais un traitement bien conduit permet souvent de la contrôler pendant une période prolongée.</li>",
     "<li><strong>ما هو؟</strong> ورم خبيث ينشأ في الدماغ. وهو مرض جدّي، لكن العلاج المُحكم يتيح غالبًا السيطرة عليه "
     "لفترة طويلة.</li>"),
    ("<li><strong>Quels traitements ?</strong> La chirurgie quand elle est possible, puis une radiothérapie associée à une "
     "chimiothérapie en comprimés.</li>",
     "<li><strong>ما العلاجات؟</strong> الجراحة حين تكون ممكنة، ثم علاج بالأشعة مقرون بعلاج كيميائي على شكل أقراص.</li>"),
    ("<li><strong>Pourquoi chaque patient est différent ?</strong> L'âge, l'état général, l'étendue de l'opération et le "
     "profil de la tumeur guident le traitement.</li>",
     "<li><strong>لماذا يختلف كل مريض عن الآخر؟</strong> السن، والحالة العامة، ومدى العملية، ونمط الورم هي التي توجّه "
     "العلاج.</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (IRM, compte-rendu d'opération "
     "et d'analyse) à Casablanca.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بملفك الكامل (الرنين المغناطيسي، وتقرير العملية والتحليل) بالدار "
     "البيضاء.</li>"),
    ('<p>Quelques semaines après l\'opération commence le traitement de référence : une <a '
     'href="radiotherapie-externe-casablanca">radiothérapie</a> du cerveau, en séances quotidiennes pendant environ 6 '
     'semaines, associée à une <a href="chimiotherapie-casablanca">chimiothérapie</a> en comprimés. La chimiothérapie est '
     "ensuite poursuivie seule pendant plusieurs mois.</p>",
     '<p>بعد بضعة أسابيع من العملية يبدأ العلاج المرجعي: <a href="radiotherapie-externe-casablanca">علاج بالأشعة</a> '
     'للدماغ، في جلسات يومية لمدة 6 أسابيع تقريبًا، مقرون ب<a href="chimiotherapie-casablanca">علاج كيميائي</a> على شكل '
     "أقراص. ثم يُواصَل العلاج الكيميائي وحده لعدة أشهر.</p>"),
    ("<p>Plusieurs options peuvent être discutées : nouvelle opération, nouvelle radiothérapie très précise, <a "
     'href="therapies-ciblees-casablanca">thérapie ciblée</a> ou chimiothérapie, selon la situation.</p>',
     "<p>يمكن مناقشة عدة خيارات: عملية جديدة، أو علاج جديد بالأشعة دقيق جدًا، أو <a "
     'href="therapies-ciblees-casablanca">علاج موجّه</a> أو علاج كيميائي، حسب الحالة.</p>'),
    ("<summary><span class=q><span class=nw>Vais-je</span> perdre mes capacités intellectuelles ?</span></summary>",
     "<summary>هل سأفقد قدراتي الذهنية؟</summary>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> perdre mes cheveux ?</span></summary>",
     "<summary>هل سأفقد شعري؟</summary>"),
    ("<summary><span class=q><span class=nw>Puis-je</span> conduire ?</span></summary>",
     "<summary>هل يمكنني قيادة السيارة؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre neurochirurgien, "
     "votre neurologue et les autres médecins qui vous suivent.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع جرّاح الأعصاب، وطبيب الأعصاب، والأطباء الآخرين الذين "
     "يتابعونك.</p>"),
    ("<li><strong>À apporter :</strong> IRM avant et après l'opération (avec les images sur CD ou clé USB), comptes-rendus "
     "d'opération et d'analyse, liste de vos médicaments.</li>",
     "<li><strong>ما يجب إحضاره:</strong> الرنين المغناطيسي قبل العملية وبعدها (مع الصور على قرص مدمج أو مفتاح USB)، "
     "وتقارير العملية والتحليل، وقائمة أدويتك.</li>"),
    ("<summary><span class=q>Le glioblastome se <span class=nw>soigne-t-il</span> ?</span></summary>",
     f"<summary>هل يُعالَج {NOM}؟</summary>"),
    ("<summary><span class=q>La chimiothérapie se <span class=nw>prend-elle</span> à la maison ?</span></summary>",
     "<summary>هل يؤخذ العلاج الكيميائي في المنزل؟</summary>"),
    faq_pec(feminin=False),
    # sources
    ("<li><strong>EANO (European Association of Neuro-Oncology) — Guidelines on Glioblastoma.</strong> Ce que ça change : "
     "encadre la radio-chimiothérapie standard, l'usage de la chimiothérapie selon MGMT et les options en récidive.</li>",
     f"<li><strong>الجمعية الأوروبية لطب أورام الجهاز العصبي (EANO): إرشادات حول {NOM}.</strong> {CHANGE} تؤطّر العلاج "
     "الإشعاعي الكيميائي المعياري، واستعمال العلاج الكيميائي حسب حالة MGMT، والخيارات في حالة الانتكاس.</li>"),
    ("<li><strong>ESMO (European Society for Medical Oncology) — Clinical Practice Guidelines : High-Grade Gliomas."
     "</strong> Ce que ça change : actualise les options thérapeutiques en récidive (thérapie ciblée, chimiothérapie) et "
     "les critères de prise en charge des sujets âgés.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية للأورام الدبقية عالية الدرجة.</strong> "
     f"{CHANGE} تحيّن الخيارات العلاجية في حالة الانتكاس (العلاج الموجّه، والعلاج الكيميائي) ومعايير التكفّل بالمسنّين."
     "</li>"),
    ("<li><strong>NCCN (National Comprehensive Cancer Network) — Central Nervous System Cancers.</strong> Ce que ça "
     "change : définit les schémas de radiothérapie (standard à dose adaptée versus hypofractionné) et les "
     "recommandations adjuvantes.</li>",
     f"<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): سرطانات الجهاز العصبي المركزي.</strong> {CHANGE} تحدّد "
     "بروتوكولات العلاج بالأشعة (المعياري بجرعة مكيّفة مقابل المختصر التجزئة) والتوصيات المساعدة.</li>"),
    ("<li><strong>ESTRO (European Society for Radiotherapy and Oncology) — Glioma Consensus.</strong> Ce que ça change : "
     "encadre la définition des volumes cibles, la fusion IRM-scanner et les schémas hypofractionnés validés.</li>",
     f"<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (ESTRO): إجماع حول الأورام الدبقية.</strong> {CHANGE} تؤطّر "
     "تحديد الأحجام المستهدفة، ودمج صور الرنين المغناطيسي والسكانير، والبروتوكولات المختصرة التجزئة المعتمدة.</li>"),
    ("<li><strong>OMS / WHO Classification of Tumors of the Central Nervous System (2021).</strong> Ce que ça change : "
     "redéfinit le glioblastome comme tumeur IDH non mutée, ce qui standardise la nomenclature anatomopathologique de "
     "votre compte-rendu.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الجهاز العصبي المركزي (2021).</strong> "
     f"{CHANGE} تعيد تعريف {NOM} بوصفه ورمًا دون طفرة IDH، مما يوحّد المصطلحات التشريحية المرضية في تقريرك.</li>"),
]

D = {
    "Tumeurs cérébrales": CERVEAU,
    "Comprendre le glioblastome": f"فهم {NOM}",
    "Le glioblastome est la tumeur maligne la plus fréquente qui naît dans le cerveau chez l'adulte. Il se développe à "
    "partir des cellules qui soutiennent les neurones.":
        f"{NOM} هو الورم الخبيث الأكثر شيوعًا الذي ينشأ في الدماغ لدى البالغين. ويتطور انطلاقًا من الخلايا التي تدعم "
        "الخلايا العصبية.",
    "Les signes": "العلامات",
    "Maux de tête inhabituels, crises d'épilepsie, faiblesse d'un côté du corps, troubles du langage, de la vision ou du "
    "comportement. Ils s'installent souvent en quelques semaines.":
        "صداع غير معتاد، أو نوبات صرع، أو ضعف في جانب واحد من الجسم، أو اضطرابات في الكلام أو البصر أو السلوك. وتظهر غالبًا "
        "في غضون بضعة أسابيع.",
    "L'IRM fait suspecter le diagnostic, mais seule l'analyse d'un fragment de la tumeur (obtenu par l'opération ou une "
    "biopsie) le confirme. Cette analyse étudie aussi certains marqueurs de la tumeur, qui indiquent notamment sa "
    "sensibilité à la chimiothérapie.":
        "يُثير الرنين المغناطيسي الشك في التشخيص، لكن تحليل قطعة من الورم (تُؤخذ بالعملية أو بخزعة) هو وحده الذي يؤكده. "
        "ويدرس هذا التحليل أيضًا بعض واسمات الورم، التي تدل خاصة على حساسيته للعلاج الكيميائي.",
    "IRM du cerveau": "الرنين المغناطيسي للدماغ",
    "Voir la tumeur, sa taille et sa position": "رؤية الورم وحجمه وموضعه",
    "Opération ou biopsie": "العملية أو الخزعة",
    "Confirmer le diagnostic et analyser la tumeur": "تأكيد التشخيص وتحليل الورم",
    "Analyse des marqueurs de la tumeur": "تحليل واسمات الورم",
    "Prévoir sa sensibilité à la chimiothérapie": "توقّع حساسيته للعلاج الكيميائي",
    "IRM après l'opération": "الرنين المغناطيسي بعد العملية",
    "Mesurer ce qui reste de la tumeur avant la radiothérapie": "قياس ما تبقّى من الورم قبل العلاج بالأشعة",
    "La chirurgie": "الجراحة",
    "Quand elle est possible sans risque important pour les fonctions du cerveau, le neurochirurgien retire la tumeur le "
    "plus complètement possible. Sinon, une biopsie permet d'obtenir le diagnostic.":
        "حين تكون ممكنة دون خطر كبير على وظائف الدماغ، يستأصل جرّاح الأعصاب الورم بأكبر قدر ممكن. وإلا، تتيح الخزعة الحصول "
        "على التشخيص.",
    "La radiothérapie et la chimiothérapie": "العلاج بالأشعة والعلاج الكيميائي",
    "Pour les personnes âgées ou fatiguées, un traitement plus court est souvent proposé.":
        "بالنسبة للمسنّين أو لمن تكون حالتهم العامة هشّة، يُقترح غالبًا علاج أقصر.",
    "Les soins de support": "الرعاية الداعمة",
    "Des médicaments peuvent réduire le gonflement autour de la tumeur ou prévenir les crises d'épilepsie. La "
    "kinésithérapie, l'orthophonie et un soutien psychologique font partie de la prise en charge.":
        "يمكن لبعض الأدوية تقليل الانتفاخ حول الورم أو الوقاية من نوبات الصرع. والعلاج الطبيعي، وتقويم النطق، والدعم "
        "النفسي جزء من التكفّل.",
    "En cas de récidive": "في حالة الانتكاس",
    "On vient de vous annoncer un glioblastome ?": f"أُعلن لك للتو عن إصابتك ب{NOM}؟",
    "La tumeur et la radiothérapie peuvent affecter la mémoire, la concentration ou l'humeur. Les techniques modernes "
    "limitent ces effets, et un accompagnement cognitif peut être proposé.":
        "قد يؤثر الورم والعلاج بالأشعة على الذاكرة أو التركيز أو المزاج. وتحدّ التقنيات الحديثة من هذه الآثار، ويمكن "
        "اقتراح مرافقة معرفية.",
    "Oui, dans la zone traitée par la radiothérapie. Ils repoussent souvent, en partie ou complètement, dans les mois qui "
    "suivent.":
        "نعم، في المنطقة المعالَجة بالأشعة. وينمو الشعر غالبًا من جديد، جزئيًا أو كليًا، في الأشهر التالية.",
    "En cas de crise d'épilepsie ou de troubles de la vision ou de la force, la conduite est déconseillée. Parlez-en avec "
    "votre médecin.":
        "في حالة نوبة صرع أو اضطرابات في البصر أو القوة، لا يُنصح بالقيادة. تحدّث عن ذلك مع طبيبك.",
    "Comment soutenir mon proche ?": "كيف أدعم قريبي؟",
    "La maladie touche toute la famille. Un soutien psychologique et social peut être proposé aux proches, à toutes les "
    "étapes.":
        "يمسّ المرض العائلة كلها. ويمكن اقتراح دعم نفسي واجتماعي للأقارب، في جميع المراحل.",
    "Il ne se guérit généralement pas, mais le traitement associant chirurgie, radiothérapie et chimiothérapie permet "
    "souvent de contrôler la maladie pendant une période prolongée, en préservant la qualité de vie.":
        "لا يُشفى منه عمومًا، لكن العلاج الذي يجمع بين الجراحة والعلاج بالأشعة والعلاج الكيميائي يتيح غالبًا السيطرة على "
        "المرض لفترة طويلة، مع الحفاظ على جودة الحياة.",
    "Combien de temps dure la radiothérapie ?": "كم تدوم مدة العلاج بالأشعة؟",
    "En général environ 6 semaines, du lundi au vendredi. Un schéma plus court est proposé aux personnes âgées ou "
    "fatiguées.":
        "عمومًا نحو 6 أسابيع، من الاثنين إلى الجمعة. ويُقترح بروتوكول أقصر على المسنّين أو على من تكون حالتهم العامة هشّة.",
    "Pourquoi analyser les marqueurs de la tumeur ?": "لماذا تحليل واسمات الورم؟",
    "Ils renseignent sur la sensibilité de la tumeur à la chimiothérapie et aident à choisir le traitement le plus "
    "adapté.":
        "تُعطي معلومات عن حساسية الورم للعلاج الكيميائي وتساعد على اختيار العلاج الأنسب.",
    "Oui, il s'agit de comprimés, pris pendant la radiothérapie puis par cures de quelques jours chaque mois.":
        "نعم، الأمر يتعلق بأقراص، تؤخذ أثناء العلاج بالأشعة ثم على شكل دورات من بضعة أيام كل شهر.",
    "Que faire en cas de récidive ?": "ماذا أفعل في حالة الانتكاس؟",
    "Plusieurs options sont discutées selon la situation : nouvelle opération, nouvelle radiothérapie, thérapie ciblée ou "
    "chimiothérapie.":
        "تُناقَش عدة خيارات حسب الحالة: عملية جديدة، أو علاج جديد بالأشعة، أو علاج موجّه، أو علاج كيميائي.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", CERVEAU, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(
             NOM, [],
             possibleTreatment=["الجراحة الاستئصالية القصوى (مع الحفاظ على الوظائف)",
                                "العلاج بالأشعة الخارجي بجرعة مكيّفة على عدة جلسات",
                                "بروتوكول مختصر التجزئة (بجرعة مكيّفة على عدة جلسات) للمسنّين أو الضعفاء",
                                "العلاج الكيميائي المتزامن مع العلاج بالأشعة",
                                "العلاج الكيميائي المساعد (6 دورات)",
                                "العلاج الموجّه في حالة الانتكاس",
                                "العلاج الكيميائي في حالة الانتكاس",
                                "إعادة التشعيع التجسيمي الموضعي في حالة الانتكاس"],
             typicalTest=["الرنين المغناطيسي للدماغ متعدد المعايير مع الحقن",
                          "الخزعة أو الاستئصال الجراحي مع التحليل التشريحي المرضي",
                          "النمط الجزيئي (MGMT، IDH، TERT، EGFR)"])})
