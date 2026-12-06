#!/usr/bin/env python3
"""Page arabe « Liposarcome » (ar/liposarcome-casablanca.html).

Usage : python3 scripts/arabe/liposarcome_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (SARCOMES, ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           fil_sarcome, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "liposarcome-casablanca"
DATE = "2026-12-05"
NOM = "الساركوما الشحمية"
TITRE = f"{NOM} بالدار البيضاء: دليل المرضى | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: ساركوما الأنسجة الرخوة. الجراحة، والعلاج بالأشعة قبل العملية أو بعدها، "
               "والمتابعة. التكفّل عبر الضمان الاجتماعي، والتأمين الإجباري، والتعاضديات، والتأمينات الخاصة.")
CHANGE = "ما الذي تغيّره:"

T = [
    redige(mois(DATE)),
    fil_sarcome("Liposarcome", NOM),
    ('<h1 class="pg-h1">Liposarcome à Casablanca : guide patient et options de traitement</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المرضى وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Liposarcome à Casablanca : sarcome des tissus mous. Chirurgie, radiothérapie avant ou après '
     "l'opération, suivi. Prise en charge CNSS, AMO, CNOPS, mutuelles et assurances privées.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: ساركوما الأنسجة الرخوة. الجراحة، والعلاج بالأشعة قبل العملية أو بعدها، '
     "والمتابعة. التكفّل عبر الضمان الاجتماعي، والتأمين الإجباري، والتعاضديات، والتأمينات الخاصة.</p>"),
    ('alt="Liposarcome à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue-radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ("<li><strong>De quoi s'agit-il ?</strong> Un cancer rare qui naît du tissu graisseux, le plus souvent dans une cuisse "
     "ou au fond du ventre. C'est le sarcome des tissus mous le plus fréquent chez l'adulte.</li>",
     "<li><strong>ما هي؟</strong> سرطان نادر ينشأ من النسيج الشحمي، في الغالب في الفخذ أو في عمق البطن. وهي أكثر "
     "ساركومات الأنسجة الرخوة شيوعًا لدى البالغين.</li>"),
    ("<li><strong>Est-ce grave ?</strong> Cela dépend beaucoup de son type : beaucoup évoluent lentement.</li>",
     "<li><strong>هل هي خطيرة؟</strong> يتوقف ذلك كثيرًا على نوعها: فكثير منها يتطور ببطء.</li>"),
    ("<li><strong>Quels traitements ?</strong> La chirurgie est le traitement principal, souvent associée à une "
     "radiothérapie, avant ou après l'opération.</li>",
     "<li><strong>ما العلاجات؟</strong> الجراحة هي العلاج الرئيسي، وغالبًا ما يُضاف إليها علاج بالأشعة، قبل العملية أو "
     "بعدها.</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (IRM ou scanner, biopsie) à "
     "Casablanca.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بملفك الكامل (الرنين المغناطيسي أو السكانير، والخزعة) بالدار البيضاء."
     "</li>"),
    ("<p>Le liposarcome se manifeste le plus souvent par une <strong>masse qui grossit</strong>, souvent indolore, dans un "
     "membre ou au fond du ventre. Une « boule » de plus de 5 cm, profonde ou qui grossit doit faire consulter.</p>",
     f"<p>تظهر {NOM} في الغالب على شكل <strong>كتلة تكبر</strong>، غالبًا دون ألم، في أحد الأطراف أو في عمق البطن. "
     "وتستوجب كلُّ «كتلة» يتجاوز حجمها 5 سنتيمترات، أو تكون عميقة، أو تكبر، الاستشارةَ الطبية.</p>"),
    ('<p>Une <a href="radiotherapie-externe-casablanca">radiothérapie</a> est souvent associée à la chirurgie :</p>',
     '<p>غالبًا ما يُضاف <a href="radiotherapie-externe-casablanca">العلاج بالأشعة</a> إلى الجراحة:</p>'),
    ("<li><strong>avant l'opération</strong>, pour réduire la tumeur et faciliter une chirurgie qui conserve le membre ;</li>",
     "<li><strong>قبل العملية</strong>، لتقليص الورم وتسهيل جراحة تحافظ على الطرف؛</li>"),
    ("<li><strong>ou après</strong>, pour réduire le risque de récidive à cet endroit.</li>",
     "<li><strong>أو بعدها</strong>، للحدّ من خطر عودة المرض في المكان نفسه.</li>"),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> garder mon membre ?</span></summary>",
     "<summary>هل سأتمكن من الحفاظ على طرفي؟</summary>"),
    ("<summary><span class=q>La radiothérapie <span class=nw>fait-elle</span> mal ?</span></summary>",
     "<summary>هل العلاج بالأشعة مؤلم؟</summary>"),
    ("<summary><span class=q>Le liposarcome <span class=nw>peut-il</span> revenir ?</span></summary>",
     f"<summary>هل يمكن أن تعود {NOM}؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre chirurgien et les "
     "autres médecins qui vous suivent.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع جرّاحك والأطباء الآخرين الذين يتابعونك.</p>"),
    ("<li><strong>À apporter :</strong> IRM ou scanner (avec les images sur CD ou clé USB), comptes-rendus de biopsie et "
     "d'opération.</li>",
     "<li><strong>ما يجب إحضاره:</strong> الرنين المغناطيسي أو السكانير (مع الصور على قرص مدمج أو مفتاح USB)، وتقارير "
     "الخزعة والعملية.</li>"),
    ("<summary><span class=q>Le liposarcome <span class=nw>est-il</span> grave ?</span></summary>",
     f"<summary>هل {NOM} خطيرة؟</summary>"),
    faq_pec(feminin=False),
    # sources
    ("<li><strong>ESMO — Soft Tissue and Visceral Sarcomas: ESMO–EURACAN–GENTURIS Clinical Practice Guideline.</strong> "
     "Ce que ça change : encadre la séquence chirurgie ± radiothérapie ± chimiothérapie selon le sous-type, et le rôle de "
     "la planification chirurgicale par une équipe habituée aux sarcomes.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): ساركومات الأنسجة الرخوة والأحشاء، إرشادات الممارسة السريرية "
     "المشتركة (<span class=nw><bdi>ESMO–EURACAN–GENTURIS</bdi></span>).</strong> "
     f"{CHANGE} تؤطّر التسلسل: الجراحة ± العلاج بالأشعة ± العلاج الكيميائي حسب النوع الفرعي، ودور التخطيط الجراحي من قِبل "
     "فريق متعوّد على الساركومات.</li>"),
    ("<li><strong>NCCN — Soft Tissue Sarcoma Clinical Practice Guidelines in Oncology.</strong> Ce que ça change : précise "
     "les indications de radiothérapie néoadjuvante ou adjuvante, et les protocoles de chimiothérapie dans les formes de "
     "haut grade.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات الممارسة السريرية لساركوما الأنسجة الرخوة.</strong> "
     f"{CHANGE} تحدّد دواعي العلاج بالأشعة قبل الجراحة أو بعدها، وبروتوكولات العلاج الكيميائي في الأشكال عالية الدرجة."
     "</li>"),
    ("<li><strong>ASCO — Educational Resources on Soft Tissue Sarcomas.</strong> Ce que ça change : actualise la place de "
     "la métastasectomie pulmonaire et du suivi à long terme.</li>",
     "<li><strong>الجمعية الأمريكية لطب الأورام السريري (ASCO): موارد تثقيفية حول ساركومات الأنسجة الرخوة.</strong> "
     f"{CHANGE} تحيّن مكانة استئصال النقائل الرئوية والمتابعة على المدى الطويل.</li>"),
    ("<li><strong>ESTRO — Recommendations on Radiotherapy for Soft Tissue Sarcomas.</strong> Ce que ça change : encadre "
     "les indications de radiothérapie IMRT/VMAT (néoadjuvante ou adjuvante) et la gestion des marges insuffisantes.</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (ESTRO): توصيات حول العلاج بالأشعة لساركومات الأنسجة الرخوة."
     f"</strong> {CHANGE} تؤطّر دواعي العلاج بالأشعة المعدَّل الشدة (IMRT/VMAT) قبل الجراحة أو بعدها، وتدبير الهوامش "
     "غير الكافية.</li>"),
    ("<li><strong>OMS / WHO Classification of Tumours of Soft Tissue and Bone (5e édition).</strong> Ce que ça change : "
     "standardise la classification des sous-types de liposarcome et intègre les marqueurs moléculaires (MDM2, FUS-DDIT3) "
     "dans le diagnostic.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الأنسجة الرخوة والعظام (الطبعة الخامسة).</strong> "
     f"{CHANGE} توحّد تصنيف الأنواع الفرعية ل{NOM[1:]}، وتدمج الواسمات الجزيئية "
     "(<span class=nw><bdi>MDM2، FUS-DDIT3</bdi></span>) في التشخيص.</li>"),
]

D = {
    "Sarcomes": SARCOMES,
    "Comprendre le liposarcome": f"فهم {NOM}",
    "Plusieurs types": "عدة أنواع",
    "Il existe plusieurs sortes de liposarcomes, qui n'évoluent pas de la même façon. Certains grossissent lentement "
    "pendant des années ; d'autres sont plus agressifs. Certains sont très sensibles à la radiothérapie. Le type est "
    "précisé par la biopsie.":
        f"توجد عدة أصناف من {NOM}، لا تتطور بالطريقة نفسها. فبعضها يكبر ببطء على مدى سنوات؛ وبعضها الآخر أكثر عدوانية. "
        "وبعضها شديد الحساسية للعلاج بالأشعة. وتحدّد الخزعةُ النوع.",
    "Une tumeur rare": "ورم نادر",
    "La biopsie et l'opération doivent être faites par une équipe habituée aux sarcomes : une opération mal préparée "
    "augmente le risque de récidive.":
        "يجب أن يُجري الخزعة والعملية فريق متعوّد على الساركومات: فالعملية غير المحضَّرة جيدًا تزيد خطر عودة المرض.",
    "IRM (membre) ou scanner (ventre)": "الرنين المغناطيسي (للطرف) أو السكانير (للبطن)",
    "Voir la tumeur et ses rapports avec les organes voisins": "رؤية الورم وعلاقته بالأعضاء المجاورة",
    "Biopsie, planifiée avec le chirurgien": "الخزعة، المخطَّط لها مع الجرّاح",
    "Confirmer le diagnostic et préciser le type": "تأكيد التشخيص وتحديد النوع",
    "Scanner du thorax": "سكانير الصدر",
    "Vérifier l'absence d'atteinte des poumons": "التحقق من عدم إصابة الرئتين",
    "La chirurgie": "الجراحة",
    "Elle retire la tumeur en un seul bloc, avec une marge de tissu sain, en conservant le membre chaque fois que "
    "possible. C'est le traitement principal.":
        "تستأصل الورم كتلة واحدة، مع هامش من النسيج السليم، مع الحفاظ على الطرف كلما أمكن ذلك. وهي العلاج الرئيسي.",
    "La radiothérapie": "العلاج بالأشعة",
    "Elle est particulièrement efficace pour certains types de liposarcome.":
        f"وهو فعّال بشكل خاص في بعض أنواع {NOM}.",
    "La chimiothérapie": "العلاج الكيميائي",
    "Elle est réservée aux formes agressives ou étendues.": "يُخصَّص للأشكال العدوانية أو الممتدة.",
    "Dans la grande majorité des cas, oui, grâce à l'association de la chirurgie et de la radiothérapie.":
        "في الغالبية العظمى من الحالات، نعم، بفضل الجمع بين الجراحة والعلاج بالأشعة.",
    "Non. Les séances sont indolores. Une réaction de la peau ou un retard de cicatrisation sont possibles et surveillés.":
        "لا. فالجلسات غير مؤلمة. وقد يحدث تفاعل جلدي أو تأخر في التئام الجرح، ويخضعان للمراقبة.",
    "C'est possible, surtout pour les tumeurs du ventre. Une surveillance régulière par imagerie est organisée pendant "
    "plusieurs années.":
        "هذا ممكن، خاصة في أورام البطن. وتُنظَّم مراقبة منتظمة بالتصوير لعدة سنوات.",
    "Cela dépend de son type. Beaucoup évoluent lentement et se traitent bien par la chirurgie, associée ou non à la "
    "radiothérapie.":
        "يتوقف ذلك على نوعها. فكثير منها يتطور ببطء ويُعالَج جيدًا بالجراحة، مع العلاج بالأشعة أو دونه.",
    "Quelle différence avec un lipome ?": "ما الفرق بينها وبين الورم الشحمي؟",
    "Le lipome est une boule de graisse bénigne, très fréquente. Une masse de plus de 5 cm, profonde ou qui grossit doit "
    "être vérifiée par une IRM, pour ne pas méconnaître un liposarcome.":
        "الورم الشحمي كتلة دهنية حميدة، شائعة جدًا. ويجب التحقق بالرنين المغناطيسي من كل كتلة يتجاوز حجمها 5 سنتيمترات، "
        f"أو تكون عميقة، أو تكبر، حتى لا يفوت تشخيص {NOM}.",
    "Radiothérapie avant ou après l'opération ?": "العلاج بالأشعة قبل العملية أم بعدها؟",
    "Les deux sont possibles. Avant l'opération, elle réduit souvent la tumeur ; après, elle réduit le risque de récidive. "
    "Le choix dépend de la situation.":
        "كلاهما ممكن. فقبل العملية، غالبًا ما يقلّص الورم؛ وبعدها، يقلّل خطر عودة المرض. ويتوقف الاختيار على الحالة.",
    "Pourquoi consulter une équipe habituée aux sarcomes ?": "لماذا أستشير فريقًا متعوّدًا على الساركومات؟",
    "Parce que ces tumeurs sont rares, et que la qualité de la biopsie et de l'opération conditionne le résultat.":
        "لأن هذه الأورام نادرة، ولأن جودة الخزعة والعملية تحدّد النتيجة.",
    "Comment se passe le suivi ?": "كيف تجري المتابعة؟",
    "Par des examens et des imageries réguliers de la zone traitée et des poumons, pendant plusieurs années.":
        "بفحوصات وصور منتظمة للمنطقة المعالَجة وللرئتين، لعدة سنوات.",
    "liposarcome": NOM,
    "sarcome qui se développe à partir des cellules graisseuses": "ساركوما تتطور انطلاقًا من الخلايا الدهنية",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", SARCOMES, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(
             NOM, ["ساركوما النسيج الشحمي", "السركوما الشحمية"],
             possibleTreatment=["الجراحة الاستئصالية الواسعة",
                                "العلاج بالأشعة الخارجي المعدَّل الشدة قبل الجراحة أو بعدها",
                                "العلاج الكيميائي (الأشكال عالية الدرجة أو النقيلية)",
                                "استئصال النقائل الرئوية القابلة للاستئصال"],
             typicalTest=["الرنين المغناطيسي للجزء المصاب",
                          "سكانير الصدر والبطن والحوض",
                          "خزعة يخطّط لها فريق متعوّد على الساركومات",
                          "التحليل التشريحي المرضي مع تحديد النوع الفرعي",
                          "التحليل الجزيئي حسب السياق"])})
