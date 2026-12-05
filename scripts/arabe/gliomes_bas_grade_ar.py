#!/usr/bin/env python3
"""Page arabe « Gliomes de bas grade » (ar/gliomes-bas-grade-casablanca.html).

Usage : python3 scripts/arabe/gliomes_bas_grade_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (CERVEAU, ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           fil_cerveau, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "gliomes-bas-grade-casablanca"
DATE = "2026-12-05"
NOM = "الأورام الدبقية منخفضة الدرجة"
TITRE = f"{NOM} بالدار البيضاء: دليل المرضى | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: العلامات، والرنين المغناطيسي، والجراحة، والعلاج بالأشعة، والعلاج الكيميائي "
               "والمراقبة. التكفّل عبر الضمان الاجتماعي، والتأمين الإجباري، والتعاضديات، والتأمينات الخاصة.")
CHANGE = "ما الذي تغيّره:"
CODEL = "<span class=nw><bdi>1p/19q</bdi></span>"

T = [
    redige(mois(DATE)),
    fil_cerveau("Gliomes de bas grade", NOM),
    ('<h1 class="pg-h1">Gliomes de bas grade à Casablanca : guide patient et options de traitement</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المرضى وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Gliomes de bas grade à Casablanca : signes, IRM, chirurgie, radiothérapie, chimiothérapie et '
     "surveillance. Prise en charge CNSS, AMO, CNOPS, mutuelles et assurances privées.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: العلامات، والرنين المغناطيسي، والجراحة، والعلاج بالأشعة، والعلاج '
     "الكيميائي والمراقبة. التكفّل عبر الضمان الاجتماعي، والتأمين الإجباري، والتعاضديات، والتأمينات الخاصة.</p>"),
    ('alt="Gliomes de bas grade à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ("<li><strong>De quoi s'agit-il ?</strong> Une tumeur du cerveau d'évolution lente, qui touche souvent l'adulte "
     "jeune.</li>",
     "<li><strong>ما هو؟</strong> ورم في الدماغ بطيء التطور، يصيب غالبًا البالغين الشباب.</li>"),
    ("<li><strong>Quels traitements ?</strong> La chirurgie quand elle est possible ; selon le profil de la tumeur, une "
     "radiothérapie, une chimiothérapie ou une simple surveillance.</li>",
     "<li><strong>ما العلاجات؟</strong> الجراحة حين تكون ممكنة؛ وحسب نمط الورم، علاج بالأشعة، أو علاج كيميائي، أو مراقبة "
     "بسيطة.</li>"),
    ("<li><strong>Pourquoi chaque patient est différent ?</strong> Le profil de la tumeur, analysé au laboratoire, change "
     "beaucoup le pronostic et le traitement.</li>",
     "<li><strong>لماذا يختلف كل مريض عن الآخر؟</strong> نمط الورم، الذي يُحلَّل في المختبر، يغيّر كثيرًا من توقّعات "
     "المرض ومن العلاج.</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (IRM, compte-rendu d'opération "
     "et d'analyse) à Casablanca.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بملفك الكامل (الرنين المغناطيسي، وتقرير العملية والتحليل) بالدار "
     "البيضاء.</li>"),
    ("<p>Le plus souvent une <strong>crise d'épilepsie</strong>, parfois des maux de tête ou des troubles du langage, de la "
     "mémoire ou de la force. Ils sont parfois découverts par hasard sur une IRM.</p>",
     "<p>في الغالب <strong>نوبة صرع</strong>، وأحيانًا صداع أو اضطرابات في الكلام أو الذاكرة أو القوة. وتُكتشف أحيانًا "
     "بالصدفة في فحص بالرنين المغناطيسي.</p>"),
    ("<li><strong>Une surveillance par IRM</strong> peut suffire pour certains patients jeunes, quand l'opération a été "
     "complète.</li>",
     "<li><strong>المراقبة بالرنين المغناطيسي</strong> قد تكفي لدى بعض المرضى الشباب، حين تكون العملية كاملة.</li>"),
    ('<li><strong>Une <a href="radiotherapie-externe-casablanca">radiothérapie</a></strong> de précision, suivie d\'une <a '
     'href="chimiotherapie-casablanca">chimiothérapie</a>, est proposée quand le risque d\'évolution est plus élevé.</li>',
     '<li><strong><a href="radiotherapie-externe-casablanca">علاج بالأشعة</a></strong> دقيق، يليه <a '
     'href="chimiotherapie-casablanca">علاج كيميائي</a>، يُقترح حين يكون خطر التطور أعلى.</li>'),
    ('<li><strong>Une <a href="therapies-ciblees-casablanca">thérapie ciblée</a></strong> en comprimés peut être proposée '
     "pour certains profils de tumeur, afin de retarder la radiothérapie.</li>",
     '<li><strong><a href="therapies-ciblees-casablanca">علاج موجّه</a></strong> على شكل أقراص يمكن اقتراحه لبعض أنماط '
     "الورم، بهدف تأخير العلاج بالأشعة.</li>"),
    ("<summary><span class=q><span class=nw>Aurai-je</span> des séquelles ?</span></summary>",
     "<summary>هل ستبقى لديّ آثار دائمة؟</summary>"),
    ("<summary><span class=q><span class=nw>Puis-je</span> conduire ?</span></summary>",
     "<summary>هل يمكنني قيادة السيارة؟</summary>"),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> reprendre une vie normale ?</span></summary>",
     "<summary>هل سأتمكن من استئناف حياة طبيعية؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre neurochirurgien, "
     "votre neurologue et les autres médecins qui vous suivent.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع جرّاح الأعصاب، وطبيب الأعصاب، والأطباء الآخرين الذين "
     "يتابعونك.</p>"),
    ("<li><strong>À apporter :</strong> IRM (avec les images sur CD ou clé USB), comptes-rendus d'opération et d'analyse, "
     "liste de vos médicaments.</li>",
     "<li><strong>ما يجب إحضاره:</strong> الرنين المغناطيسي (مع الصور على قرص مدمج أو مفتاح USB)، وتقارير العملية "
     "والتحليل، وقائمة أدويتك.</li>"),
    ("<summary><span class=q>Un gliome de bas grade <span class=nw>est-il</span> un cancer ?</span></summary>",
     "<summary>هل الورم الدبقي منخفض الدرجة سرطان؟</summary>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> toujours opérer ?</span></summary>",
     "<summary>هل يجب دائمًا إجراء العملية؟</summary>"),
    ("<summary><span class=q>Quand la radiothérapie <span class=nw>est-elle</span> proposée ?</span></summary>",
     "<summary>متى يُقترح العلاج بالأشعة؟</summary>"),
    faq_pec(feminin=False),
    # sources
    ("<li><strong>EANO — European Association of Neuro-Oncology Guidelines on the diagnosis and treatment of adult diffuse "
     "gliomas.</strong> Ce que ça change : encadre la stratégie selon le profil moléculaire IDH et 1p/19q.</li>",
     "<li><strong>الجمعية الأوروبية لطب أورام الجهاز العصبي (EANO): إرشادات تشخيص وعلاج الأورام الدبقية المنتشرة لدى "
     f"البالغين.</strong> {CHANGE} تؤطّر الاستراتيجية حسب النمط الجزيئي (IDH، {CODEL}).</li>"),
    ("<li><strong>NCCN — Central Nervous System Cancers Guidelines (gliomes).</strong> Ce que ça change : actualise les "
     "indications de la radiothérapie et de la chimiothérapie selon les sous-groupes moléculaires.</li>",
     f"<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات سرطانات الجهاز العصبي المركزي (الأورام الدبقية)."
     f"</strong> {CHANGE} تحيّن دواعي العلاج بالأشعة والعلاج الكيميائي حسب المجموعات الفرعية الجزيئية.</li>"),
    ("<li><strong>ESTRO — Recommendations on target volume delineation for glioma radiotherapy.</strong> Ce que ça "
     "change : encadre les volumes cibles et les contraintes dosimétriques pour épargner les structures sensibles "
     "(hippocampes, voies optiques).</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (ESTRO): توصيات حول تحديد الأحجام المستهدفة في العلاج "
     f"بالأشعة للأورام الدبقية.</strong> {CHANGE} تؤطّر الأحجام المستهدفة وحدود الجرعة لتجنيب البُنى الحساسة (الحُصينان، "
     "والمسالك البصرية).</li>"),
    ("<li><strong>OMS / WHO Classification of Tumours of the Central Nervous System (5e édition, 2021).</strong> Ce que "
     "ça change : intègre les marqueurs moléculaires (IDH, 1p/19q, MGMT, TERT) comme critères diagnostiques, modifiant "
     "les noms et catégories des gliomes.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الجهاز العصبي المركزي (الطبعة الخامسة، 2021).</strong> "
     f"{CHANGE} تُدمج الواسمات الجزيئية (IDH، {CODEL}، MGMT، TERT) معاييرَ للتشخيص، مما يغيّر أسماء الأورام الدبقية "
     "وفئاتها.</li>"),
    ("<li><strong>RANO — Response Assessment in Neuro-Oncology criteria for low-grade gliomas.</strong> Ce que ça "
     "change : encadre l'évaluation de la réponse au traitement et le rythme du suivi par IRM.</li>",
     "<li><strong>معايير RANO لتقييم الاستجابة في طب أورام الجهاز العصبي، الخاصة بالأورام الدبقية منخفضة الدرجة."
     f"</strong> {CHANGE} تؤطّر تقييم الاستجابة للعلاج ووتيرة المتابعة بالرنين المغناطيسي.</li>"),
]

D = {
    "Tumeurs cérébrales": CERVEAU,
    "Comprendre les gliomes de bas grade": f"فهم {NOM}",
    "Les gliomes naissent des cellules qui soutiennent et protègent les neurones. Les gliomes de « bas grade » évoluent "
    "lentement, souvent sur plusieurs années, contrairement au glioblastome.":
        "تنشأ الأورام الدبقية من الخلايا التي تدعم الخلايا العصبية وتحميها. والأورام الدبقية «منخفضة الدرجة» تتطور ببطء، "
        "غالبًا على مدى عدة سنوات، خلافًا للورم الأرومي الدبقي.",
    "Les signes": "العلامات",
    "L'analyse de la tumeur recherche des marqueurs précis. Ils permettent de distinguer plusieurs types de gliomes, dont "
    "l'évolution et le traitement diffèrent. Certains profils sont particulièrement favorables.":
        "يبحث تحليل الورم عن واسمات محددة. وهي تتيح التمييز بين عدة أنواع من الأورام الدبقية، يختلف تطورها وعلاجها. "
        "وبعض الأنماط مواتية بشكل خاص.",
    "IRM du cerveau": "الرنين المغناطيسي للدماغ",
    "Voir la tumeur, sa taille et sa position": "رؤية الورم وحجمه وموضعه",
    "Opération ou biopsie": "العملية أو الخزعة",
    "Confirmer le diagnostic et analyser la tumeur": "تأكيد التشخيص وتحليل الورم",
    "Analyse des marqueurs de la tumeur": "تحليل واسمات الورم",
    "Connaître son type et guider le traitement": "معرفة نوعه وتوجيه العلاج",
    "Bilan de la mémoire et de la concentration": "تقييم الذاكرة والتركيز",
    "Avoir une référence avant le traitement": "الحصول على مرجع قبل العلاج",
    "La chirurgie": "الجراحة",
    "Retirer la tumeur le plus complètement possible, sans abîmer les fonctions du cerveau, est l'étape la plus "
    "importante. Pour les tumeurs proches des zones du langage ou du mouvement, l'opération se fait parfois éveillé. Si la "
    "tumeur n'est pas accessible, une biopsie permet d'obtenir le diagnostic.":
        "استئصال الورم بأكبر قدر ممكن، دون الإضرار بوظائف الدماغ، هو المرحلة الأهم. وبالنسبة للأورام القريبة من مناطق "
        "الكلام أو الحركة، تُجرى العملية أحيانًا والمريض مستيقظ. وإذا تعذّر الوصول إلى الورم، تتيح الخزعة الحصول على "
        "التشخيص.",
    "Après la chirurgie": "بعد الجراحة",
    "Cela dépend de la position de la tumeur. Les techniques modernes réduisent les risques. Un bilan de la mémoire avant "
    "et après le traitement permet de repérer et d'accompagner d'éventuelles difficultés.":
        "يتوقف ذلك على موضع الورم. وتقلّل التقنيات الحديثة من المخاطر. ويتيح تقييم الذاكرة قبل العلاج وبعده رصد الصعوبات "
        "المحتملة ومرافقتها.",
    "Comment gérer les crises d'épilepsie ?": "كيف أتعامل مع نوبات الصرع؟",
    "Un traitement antiépileptique est prescrit et ajusté. La plupart des patients ont peu ou pas de crises sous "
    "traitement.":
        "يُوصف علاج مضاد للصرع ويُعدَّل. ومعظم المرضى تكون لديهم نوبات قليلة أو منعدمة تحت العلاج.",
    "Après une crise d'épilepsie, la conduite est déconseillée pendant une période définie par votre neurologue.":
        "بعد نوبة صرع، لا يُنصح بالقيادة لفترة يحددها طبيب الأعصاب.",
    "Souvent oui : de nombreux patients reprennent leur travail et leurs activités, avec une surveillance régulière.":
        "غالبًا نعم: فكثير من المرضى يستأنفون عملهم وأنشطتهم، مع مراقبة منتظمة.",
    "C'est une tumeur du cerveau qui évolue lentement, mais qui peut se transformer avec le temps. C'est pourquoi un "
    "traitement ou une surveillance régulière sont nécessaires.":
        "هو ورم في الدماغ يتطور ببطء، لكنه قد يتحوّل مع مرور الوقت. لذلك يلزم علاج أو مراقبة منتظمة.",
    "L'opération est recommandée quand elle est possible sans risque important. Sinon, une biopsie permet d'obtenir le "
    "diagnostic.":
        "يُنصح بالعملية حين تكون ممكنة دون خطر كبير. وإلا، تتيح الخزعة الحصول على التشخيص.",
    "Quand le risque d'évolution est plus élevé, par exemple si la tumeur n'a pas pu être retirée complètement ou selon "
    "son profil.":
        "حين يكون خطر التطور أعلى، مثلًا إذا تعذّر استئصال الورم كليًا أو حسب نمطه.",
    "Comment se passe la surveillance ?": "كيف تجري المراقبة؟",
    "Par des IRM régulières, d'abord rapprochées puis plus espacées, pendant de nombreuses années.":
        "بفحوصات منتظمة بالرنين المغناطيسي، متقاربة في البداية ثم أكثر تباعدًا، على مدى سنوات عديدة.",
    "Quel est le pronostic ?": "ما هي توقّعات تطور المرض؟",
    "Il dépend surtout du type de gliome, révélé par l'analyse de la tumeur. Certains types sont contrôlés pendant de très "
    "longues années.":
        "تتوقف أساسًا على نوع الورم الدبقي، الذي يكشفه تحليل الورم. وبعض الأنواع تبقى تحت السيطرة لسنوات طويلة جدًا.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", CERVEAU, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(NOM, ["الأورام الغليومية من الدرجة المنخفضة", "الورم النجمي منخفض الدرجة", "الورم الدبقي قليل التغصن"],
             possibleTreatment=["الجراحة الاستئصالية القصوى",
                                "الخزعة التجسيمية إذا تعذّرت العملية",
                                "المراقبة الفعّالة بالرنين المغناطيسي (حالات منتقاة)",
                                "العلاج بالأشعة المعدَّل الشدة للدماغ",
                                "العلاج الكيميائي المساعد",
                                "الجمع بين العلاج بالأشعة والعلاج الكيميائي حسب النمط الجزيئي"],
             typicalTest=["الرنين المغناطيسي للدماغ متعدد الوسائط مع التحليل الطيفي والتروية",
                          "التشريح المرضي على قطعة من الورم",
                          "النمط الجزيئي (IDH، 1p/19q، MGMT، TERT)",
                          "التقييم المعرفي",
                          "تخطيط كهربية الدماغ"])})
