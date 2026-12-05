#!/usr/bin/env python3
"""Page arabe « Cancer du pancréas » (ar/cancer-pancreas-casablanca.html).

Usage : python3 scripts/arabe/cancer_pancreas_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (DIGESTIFS, ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           fil_digestif, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "cancer-pancreas-casablanca"
DATE = "2026-12-05"
NOM = "سرطان البنكرياس"
CA199 = "<span class=nw><bdi>CA 19-9</bdi></span>"
TITRE = f"{NOM} بالدار البيضاء: دليل المرضى | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: العلامات، والفحوصات، والجراحة، والعلاج الكيميائي والرعاية الداعمة. التكفّل عبر "
               "CNSS والتأمين الإجباري عن المرض وCNOPS والتعاضديات والتأمينات الخاصة.")

T = [
    redige(mois(DATE)),
    fil_digestif("Cancer du pancréas", NOM),
    ('<h1 class="pg-h1">Cancer du pancréas à Casablanca : guide patient et options de traitement</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المرضى وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Cancer du pancréas à Casablanca : signes, examens, chirurgie, chimiothérapie et soins de support. '
     "Prise en charge CNSS, AMO, CNOPS, mutuelles et assurances privées.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: العلامات، والفحوصات، والجراحة، والعلاج الكيميائي والرعاية الداعمة. '
     "التكفّل عبر الصندوق الوطني للضمان الاجتماعي، والتأمين الإجباري عن المرض، والصندوق الوطني لمنظمات الاحتياط "
     "الاجتماعي، والتعاضديات والتأمينات الخاصة.</p>"),
    ('alt="Cancer du pancréas à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ("<li><strong>Est-ce grave ?</strong> C'est un cancer sérieux, souvent découvert tard. Quand il est opérable, "
     "l'association de la chirurgie et de la chimiothérapie donne les meilleures chances.</li>",
     "<li><strong>هل هو خطير؟</strong> إنه سرطان جدّي، يُكتشف غالبًا متأخرًا. وحين تكون الجراحة ممكنة، يمنح الجمع بين "
     "الجراحة والعلاج الكيميائي أفضل الفرص.</li>"),
    ("<li><strong>Quels traitements ?</strong> La chirurgie quand elle est possible, presque toujours associée à une "
     "chimiothérapie ; parfois une radiothérapie.</li>",
     "<li><strong>ما العلاجات؟</strong> الجراحة حين تكون ممكنة، مقرونة في جميع الحالات تقريبًا بعلاج كيميائي؛ وأحيانًا "
     "علاج بالأشعة.</li>"),
    ("<li><strong>Et le confort ?</strong> Les soins de support (douleur, nutrition, jaunisse) sont une priorité dès le "
     "début et améliorent nettement la qualité de vie.</li>",
     "<li><strong>وماذا عن الراحة؟</strong> الرعاية الداعمة (الألم، والتغذية، واليرقان) أولوية منذ البداية، وتحسّن "
     "جودة الحياة بشكل واضح.</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation rapide avec votre dossier complet (scanner, IRM, biopsie, "
     "bilan sanguin) à Casablanca.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة سريعة بملفك الكامل (السكانير، والرنين المغناطيسي، والخزعة، وتحاليل الدم) "
     "بالدار البيضاء.</li>"),
    ("<p>Le cancer du pancréas se manifeste souvent par une perte de poids, des douleurs du haut du ventre qui irradient "
     "dans le dos, ou une <strong>jaunisse</strong> (peau et yeux jaunes) quand la tumeur bloque le canal de la bile. Un "
     "diabète apparu récemment peut aussi être un signe.</p>",
     "<p>كثيرًا ما يظهر سرطان البنكرياس بفقدان الوزن، أو آلام في أعلى البطن تمتد إلى الظهر، أو <strong>يرقان</strong> "
     "(اصفرار الجلد والعينين) حين يسدّ الورم قناة الصفراء. وقد يكون داء السكري الذي ظهر حديثًا علامة أيضًا.</p>"),
    ('<td data-label="Examen">Prise de sang (marqueur CA 19-9)</td>',
     f'<td data-label="Examen">تحليل الدم (الواسم {CA199})</td>'),
    ("<p>La <strong>chirurgie</strong> retire la partie du pancréas atteinte. Pour une tumeur de la tête du pancréas, "
     "l'intervention est lourde et réalisée par un chirurgien spécialisé ; la récupération prend plusieurs mois. Une <a "
     'href="chimiotherapie-casablanca">chimiothérapie</a> est ensuite donnée pendant plusieurs mois pour réduire le risque '
     "de récidive.</p>",
     "<p><strong>الجراحة</strong> تستأصل الجزء المصاب من البنكرياس. وبالنسبة لورم في رأس البنكرياس، تكون العملية ثقيلة "
     "ويُجريها جرّاح متخصص؛ ويستغرق التعافي عدة أشهر. ثم يُعطى <a href=\"chimiotherapie-casablanca\">علاج كيميائي</a> "
     "لعدة أشهر لتقليل خطر الانتكاس.</p>"),
    ('<p>Une chimiothérapie est donnée d\'abord pour réduire la tumeur, parfois suivie d\'une <a '
     'href="radiotherapie-externe-casablanca">radiothérapie</a>. Si la tumeur diminue suffisamment, une chirurgie peut '
     "ensuite être proposée.</p>",
     "<p>يُعطى علاج كيميائي أولًا لتقليص الورم، يليه أحيانًا <a href=\"radiotherapie-externe-casablanca\">علاج "
     "بالأشعة</a>. وإذا تقلّص الورم بما يكفي، يمكن بعد ذلك اقتراح الجراحة.</p>"),
    ("<p>La chimiothérapie vise à contrôler la maladie et à préserver la qualité de vie. Pour certains profils particuliers "
     'de la tumeur, une <a href="therapies-ciblees-casablanca">thérapie ciblée</a> peut s\'y ajouter.</p>',
     "<p>يهدف العلاج الكيميائي إلى السيطرة على المرض والحفاظ على جودة الحياة. وبالنسبة لبعض الأنماط الخاصة للورم، "
     'يمكن أن يُضاف إليه <a href="therapies-ciblees-casablanca">علاج موجّه</a>.</p>'),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> manger normalement ?</span></summary>",
     "<summary>هل سأتمكن من الأكل بشكل طبيعي؟</summary>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> devenir diabétique ?</span></summary>",
     "<summary>هل سأصاب بداء السكري؟</summary>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> avoir mal ?</span></summary>",
     "<summary>هل سأشعر بالألم؟</summary>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> perdre mes cheveux ?</span></summary>",
     "<summary>هل سأفقد شعري؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre gastro-entérologue, "
     "votre chirurgien et les autres médecins qui vous suivent.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع طبيب الجهاز الهضمي، وجرّاحك، والأطباء الآخرين الذين "
     "يتابعونك.</p>"),
    ("<li><strong>À apporter :</strong> comptes-rendus de scanner, d'IRM et de biopsie (avec les images sur CD ou clé "
     "USB), derniers bilans sanguins.</li>",
     "<li><strong>ما يجب إحضاره:</strong> تقارير السكانير والرنين المغناطيسي والخزعة (مع الصور على قرص مدمج أو مفتاح "
     "USB)، وآخر تحاليل الدم.</li>"),
    ("<summary><span class=q>La radiothérapie <span class=nw>a-t-elle</span> une place ?</span></summary>",
     "<summary>هل للعلاج بالأشعة مكانة؟</summary>"),
    ("<summary><span class=q><span class=nw>Qu'est-ce</span> qu'une tumeur neuroendocrine du pancréas ?</span></summary>",
     "<summary>ما هو الورم العصبي الصماوي للبنكرياس؟</summary>"),
    faq_pec(feminin=False),
    ("<dt><dfn>CA 19-9</dfn></dt>", f"<dt><dfn>{CA199}</dfn></dt>"),
    # sources
    ("<li><strong>ESMO — Pancreatic Cancer Clinical Practice Guidelines.</strong> Ce que ça change : encadre les "
     "indications selon la résécabilité (résécable, borderline, localement avancé, métastatique).</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية لسرطان البنكرياس.</strong> ما الذي "
     "تغيّره: تؤطّر الدواعي حسب قابلية الاستئصال (قابل للاستئصال، أو على الحدّ، أو متقدم موضعيًا، أو نقيلي).</li>"),
    ("<li><strong>NCCN — Pancreatic Adenocarcinoma Guidelines.</strong> Ce que ça change : actualise la place de la "
     "chimiothérapie néoadjuvante pour les tumeurs borderline et la stratégie en métastatique.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات السرطانة الغدية للبنكرياس.</strong> ما الذي تغيّره: "
     "تحيّن مكانة العلاج الكيميائي المُمهِّد للأورام التي على حدّ الاستئصال، والاستراتيجية في المرحلة النقيلية.</li>"),
    ("<li><strong>ESTRO — Target volume delineation for pancreatic cancer radiotherapy.</strong> Ce que ça change : encadre "
     "les volumes cibles et les contraintes dosimétriques pour les organes voisins (duodénum, estomac, reins).</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (ESTRO): تحديد الأحجام المستهدفة في العلاج بالأشعة لسرطان "
     "البنكرياس.</strong> ما الذي تغيّره: تؤطّر الأحجام المستهدفة وحدود الجرعة للأعضاء المجاورة (الاثنا عشر، والمعدة، "
     "والكليتان).</li>"),
    ("<li><strong>ENETS — Guidelines for Pancreatic Neuroendocrine Tumours.</strong> Ce que ça change : encadre la "
     "stratégie spécifique des tumeurs neuroendocrines (chirurgie, médicaments spécifiques, traitement par "
     "radio-nucléides).</li>",
     "<li><strong>الجمعية الأوروبية للأورام العصبية الصماوية (ENETS): إرشادات الأورام العصبية الصماوية للبنكرياس."
     "</strong> ما الذي تغيّره: تؤطّر الاستراتيجية الخاصة بالأورام العصبية الصماوية (الجراحة، والأدوية الخاصة، والعلاج "
     "بالنظائر المشعة).</li>"),
    ("<li><strong>ASPEN / ESPEN — Recommandations nutritionnelles en oncologie digestive.</strong> Ce que ça change : "
     "encadre l'évaluation et le soutien nutritionnel, central dans le cancer du pancréas.</li>",
     "<li><strong>الجمعيتان الأمريكية والأوروبية للتغذية السريرية (<span class=nw><bdi>ASPEN / ESPEN</bdi></span>): توصيات التغذية في أورام "
     "الجهاز الهضمي.</strong> ما الذي تغيّره: تؤطّر التقييم والدعم الغذائي، وهو محوري في سرطان البنكرياس.</li>"),
]

D = {
    "Comprendre le cancer du pancréas": f"فهم {NOM}",
    "Le pancréas est une glande située derrière l'estomac. Il fabrique des enzymes qui servent à digérer et des hormones, "
    "dont l'insuline, qui régulent le sucre dans le sang.":
        "البنكرياس غدة تقع خلف المعدة. وهو يصنع إنزيمات تساعد على الهضم وهرمونات، منها الأنسولين، تنظّم السكر في الدم.",
    "Des signes souvent tardifs": "علامات متأخرة في الغالب",
    "Deux types très différents": "نوعان مختلفان جدًا",
    "Le plus fréquent (adénocarcinome) est un cancer agressif. Plus rarement, il s'agit d'une tumeur neuroendocrine, qui "
    "évolue souvent plus lentement et se traite différemment.":
        "النوع الأكثر شيوعًا (السرطانة الغدية) سرطان عدواني. وفي حالات أندر، يتعلق الأمر بورم عصبي صماوي، يتطور غالبًا "
        "ببطء أكبر ويُعالَج بطريقة مختلفة.",
    "Opérable ou non ?": "قابل للجراحة أم لا؟",
    "C'est la question centrale. Elle dépend surtout du contact de la tumeur avec les gros vaisseaux voisins, évalué au "
    "scanner.":
        "هذا هو السؤال المحوري. ويتوقف خاصة على تماسّ الورم مع الأوعية الدموية الكبيرة المجاورة، الذي يُقيَّم بالسكانير.",
    "Scanner de l'abdomen": "سكانير البطن",
    "Voir la tumeur et ses rapports avec les vaisseaux : opérable ou non":
        "رؤية الورم وعلاقته بالأوعية الدموية: قابل للجراحة أم لا",
    "IRM": "الرنين المغناطيسي",
    "Préciser l'aspect de la tumeur et des voies biliaires": "تحديد مظهر الورم والقنوات الصفراوية",
    "Écho-endoscopie et biopsie": "التنظير بالصدى والخزعة",
    "Prélever la tumeur pour confirmer le diagnostic": "أخذ عيّنة من الورم لتأكيد التشخيص",
    "Servir de référence pour suivre l'efficacité du traitement": "اتخاذه مرجعًا لتتبّع فعالية العلاج",
    "Quand la tumeur est opérable": "حين يكون الورم قابلًا للجراحة",
    "Quand la tumeur touche les vaisseaux": "حين يمسّ الورم الأوعية الدموية",
    "Les soins de support, dès le début": "الرعاية الداعمة، منذ البداية",
    "Pose d'une petite prothèse pour lever la jaunisse, traitement de la douleur (la radiothérapie peut aussi la "
    "soulager), enzymes à prendre aux repas pour mieux digérer, suivi nutritionnel : ces soins font partie du traitement.":
        "تركيب دعامة صغيرة لإزالة اليرقان، وعلاج الألم (يمكن للعلاج بالأشعة أيضًا تخفيفه)، وإنزيمات تؤخذ مع الوجبات "
        "لهضم أفضل، ومتابعة غذائية: هذه الرعاية جزء من العلاج.",
    "La digestion peut être plus difficile. Des enzymes en gélules, à prendre pendant les repas, aident à mieux digérer et "
    "à garder du poids. Un suivi diététique vous accompagne.":
        "قد يصبح الهضم أصعب. وتساعد إنزيمات على شكل كبسولات، تؤخذ خلال الوجبات، على هضم أفضل والحفاظ على الوزن. "
        "وترافقك متابعة غذائية.",
    "C'est possible, car le pancréas fabrique l'insuline. Votre glycémie est surveillée et un traitement est mis en place "
    "si besoin.":
        "هذا ممكن، لأن البنكرياس يصنع الأنسولين. وتُراقَب نسبة السكر في دمك ويُوضع علاج عند الحاجة.",
    "La douleur, quand elle existe, se traite efficacement : médicaments adaptés, et parfois radiothérapie ou geste sur les "
    "nerfs de la région. N'hésitez jamais à en parler.":
        "الألم، حين يوجد، يُعالَج بفعالية: أدوية ملائمة، وأحيانًا علاج بالأشعة أو تدخّل على أعصاب المنطقة. لا تتردّد "
        "أبدًا في الحديث عنه.",
    "Certaines chimiothérapies utilisées font tomber les cheveux, de façon temporaire ; d'autres beaucoup moins.":
        "تُسقط بعض أدوية العلاج الكيميائي المستعملة الشعر، بشكل مؤقت؛ وأخرى أقل بكثير.",
    "Quels sont les signes du cancer du pancréas ?": "ما علامات سرطان البنكرياس؟",
    "Une perte de poids, des douleurs du haut du ventre qui irradient dans le dos, une jaunisse, des démangeaisons, ou un "
    "diabète apparu récemment. Ces signes doivent faire consulter rapidement.":
        "فقدان الوزن، وآلام في أعلى البطن تمتد إلى الظهر، واليرقان، والحكّة، أو داء السكري الذي ظهر حديثًا. وتستوجب هذه "
        "العلامات الاستشارة بسرعة.",
    "Comment savoir si la tumeur est opérable ?": "كيف نعرف إن كان الورم قابلًا للجراحة؟",
    "Grâce au scanner, qui montre si la tumeur touche les gros vaisseaux voisins. Cette évaluation est faite avec le "
    "chirurgien.":
        "بفضل السكانير، الذي يُظهر ما إذا كان الورم يمسّ الأوعية الدموية الكبيرة المجاورة. ويُجرى هذا التقييم مع الجرّاح.",
    "Pourquoi une chimiothérapie après l'opération ?": "لماذا العلاج الكيميائي بعد العملية؟",
    "Parce qu'elle réduit nettement le risque que la maladie revienne. Elle dure en général plusieurs mois.":
        "لأنه يقلّل بشكل واضح خطر عودة المرض. ويدوم عادة عدة أشهر.",
    "Oui, dans certaines situations : pour réduire une tumeur qui touche les vaisseaux, ou pour soulager une douleur.":
        "نعم، في بعض الحالات: لتقليص ورم يمسّ الأوعية الدموية، أو لتخفيف ألم.",
    "Une forme plus rare, qui évolue souvent plus lentement et dont le traitement est différent. Le compte-rendu de la "
    "biopsie précise de quel type il s'agit.":
        "شكل أندر، يتطور غالبًا ببطء أكبر وعلاجه مختلف. ويحدّد تقرير الخزعة النوع المعني.",
    "tumeur neuroendocrine": "الورم العصبي الصماوي",
    "tumeur des cellules qui produisent les hormones (pronostic souvent plus favorable)":
        "ورم يصيب الخلايا المنتجة للهرمونات (مآله غالبًا أفضل)",
    "écho-endoscopie": "التنظير بالصدى",
    "échographie via une sonde au bout de l'endoscope": "فحص بالصدى عبر مسبار في طرف المنظار",
    "marqueur sanguin du cancer du pancréas": "واسم دموي لسرطان البنكرياس",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", DIGESTIFS, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(NOM, ["السرطانة الغدية للبنكرياس", "الورم العصبي الصماوي للبنكرياس"],
             possibleTreatment=["عملية ويبل (استئصال رأس البنكرياس والاثني عشر)",
                                "استئصال البنكرياس الأيسر (الجسم والذيل)", "العلاج الكيميائي المُمهِّد",
                                "العلاج الكيميائي المساعد",
                                "العلاج الإشعاعي الكيميائي للورم على حدّ الاستئصال أو المتقدم موضعيًا",
                                "العلاج الكيميائي في المرحلة النقيلية",
                                "الرعاية الداعمة (تصريف الصفراء، ومسكّنات الألم، والتغذية، وإنزيمات البنكرياس)"],
             typicalTest=["سكانير الصدر والبطن ثلاثي المراحل", "الرنين المغناطيسي مع تصوير القنوات الصفراوية",
                          "التنظير بالصدى مع الخزعات", "الواسم CA 19-9", "التقييم الغذائي",
                          "البحث عن طفرات BRCA"])})
