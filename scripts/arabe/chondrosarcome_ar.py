#!/usr/bin/env python3
"""Page arabe « Chondrosarcome » (ar/chondrosarcome-casablanca.html).

Usage : python3 scripts/arabe/chondrosarcome_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (SARCOMES, ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           fil_sarcome, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "chondrosarcome-casablanca"
DATE = "2026-12-05"
NOM = "الساركوما الغضروفية"
TITRE = f"{NOM} بالدار البيضاء: دليل المرضى | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: سرطان نادر في العظم. الجراحة، والعلاج بالأشعة في بعض الحالات، والمتابعة. "
               "التكفّل عبر الضمان الاجتماعي، والتأمين الإجباري، والتعاضديات، والتأمينات الخاصة.")
CHANGE = "ما الذي تغيّره:"

T = [
    redige(mois(DATE)),
    fil_sarcome("Chondrosarcome", NOM),
    ('<h1 class="pg-h1">Chondrosarcome à Casablanca : guide patient et options de traitement</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المرضى وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Chondrosarcome à Casablanca : cancer rare de l\'os. Chirurgie, radiothérapie dans certaines '
     "situations, suivi. Prise en charge CNSS, AMO, CNOPS, mutuelles et assurances privées.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: سرطان نادر في العظم. الجراحة، والعلاج بالأشعة في بعض الحالات، '
     "والمتابعة. التكفّل عبر الضمان الاجتماعي، والتأمين الإجباري، والتعاضديات، والتأمينات الخاصة.</p>"),
    ('alt="Chondrosarcome à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue-radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ("<li><strong>De quoi s'agit-il ?</strong> Un cancer rare de l'os, qui naît des cellules du cartilage. Il touche "
     "surtout l'adulte entre 40 et 70 ans.</li>",
     "<li><strong>ما هي؟</strong> سرطان نادر في العظم، ينشأ من خلايا الغضروف. ويصيب خاصة البالغين بين 40 و70 سنة.</li>"),
    ("<li><strong>Est-ce grave ?</strong> La plupart évoluent lentement. Le pronostic dépend surtout de son agressivité "
     "(grade) et de la qualité de l'opération.</li>",
     "<li><strong>هل هي خطيرة؟</strong> معظمها يتطور ببطء. وتتوقف التوقّعات أساسًا على درجة عدوانيتها (الدرجة) وجودة "
     "العملية.</li>"),
    ("<li><strong>Quels traitements ?</strong> La chirurgie est le traitement principal. La radiothérapie a une place dans "
     "certaines situations.</li>",
     "<li><strong>ما العلاجات؟</strong> الجراحة هي العلاج الرئيسي. وللعلاج بالأشعة مكانة في بعض الحالات.</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (IRM, scanner, biopsie) à "
     "Casablanca.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بملفك الكامل (الرنين المغناطيسي، والسكانير، والخزعة) بالدار البيضاء.</li>"),
    ('<p>Le chondrosarcome est peu sensible aux rayons : la <a href="radiotherapie-externe-casablanca">radiothérapie</a> '
     "est proposée dans des situations précises, par exemple quand la tumeur n'a pas pu être retirée avec une marge "
     "suffisante, ou quand elle est située à un endroit inopérable (base du crâne, colonne). Des doses élevées et une "
     "grande précision sont alors nécessaires.</p>",
     f'<p>{NOM} قليلة الحساسية للأشعة: لذلك يُقترح <a href="radiotherapie-externe-casablanca">العلاج بالأشعة</a> في حالات '
     "محددة، مثلًا حين يتعذّر استئصال الورم بهامش كافٍ، أو حين يقع في مكان لا تمكن فيه الجراحة (قاعدة الجمجمة، أو العمود "
     "الفقري). وتلزم حينئذ جرعات مرتفعة ودقة عالية.</p>"),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> garder mon membre ?</span></summary>",
     "<summary>هل سأتمكن من الحفاظ على طرفي؟</summary>"),
    ("<summary><span class=q>Le chondrosarcome <span class=nw>peut-il</span> revenir ?</span></summary>",
     f"<summary>هل يمكن أن تعود {NOM}؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre chirurgien "
     "orthopédiste et les autres médecins qui vous suivent.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع جرّاح العظام والأطباء الآخرين الذين يتابعونك.</p>"),
    ("<li><strong>À apporter :</strong> radiographies, IRM et scanner (avec les images sur CD ou clé USB), comptes-rendus "
     "de biopsie et d'opération.</li>",
     "<li><strong>ما يجب إحضاره:</strong> صور الأشعة السينية، والرنين المغناطيسي، والسكانير (مع الصور على قرص مدمج أو "
     "مفتاح USB)، وتقارير الخزعة والعملية.</li>"),
    ("<summary><span class=q>Le chondrosarcome <span class=nw>est-il</span> grave ?</span></summary>",
     f"<summary>هل {NOM} خطيرة؟</summary>"),
    ("<summary><span class=q>Pourquoi la chirurgie <span class=nw>est-elle</span> si importante ?</span></summary>",
     "<summary>لماذا الجراحة مهمة إلى هذا الحد؟</summary>"),
    ("<summary><span class=q>Quand la radiothérapie <span class=nw>est-elle</span> utile ?</span></summary>",
     "<summary>متى يكون العلاج بالأشعة مفيدًا؟</summary>"),
    faq_pec(feminin=False),
    # sources
    ("<li><strong>ESMO — Bone Sarcomas: ESMO–EURACAN–GENTURIS–ERN PaedCan Clinical Practice Guideline.</strong> Ce que ça "
     "change : encadre la place centrale de la chirurgie d'exérèse large pour le chondrosarcome conventionnel et les "
     "indications ciblées de radiothérapie ou de chimiothérapie pour les sous-types agressifs.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): ساركومات العظام، إرشادات الممارسة السريرية المشتركة "
     "(<span class=nw><bdi>ESMO–EURACAN–GENTURIS–ERN PaedCan</bdi></span>).</strong> "
     f"{CHANGE} تؤطّر المكانة المحورية للجراحة الاستئصالية الواسعة في الساركوما الغضروفية التقليدية، والدواعي المحددة "
     "للعلاج بالأشعة أو العلاج الكيميائي في الأنواع الفرعية العدوانية.</li>"),
    ("<li><strong>NCCN — Bone Cancer Clinical Practice Guidelines in Oncology.</strong> Ce que ça change : précise les "
     "critères de chirurgie conservatrice, les indications de radiothérapie selon la localisation et la stratégie pour "
     "les formes dédifférenciées.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات الممارسة السريرية لسرطان العظام.</strong> "
     f"{CHANGE} تحدّد معايير الجراحة المحافظة، ودواعي العلاج بالأشعة حسب الموضع، والاستراتيجية في الأشكال غير "
     "المتمايزة.</li>"),
    ("<li><strong>ASCO — Educational Resources on Chondrosarcoma.</strong> Ce que ça change : actualise la prise en charge "
     "des récidives et des métastases pulmonaires.</li>",
     "<li><strong>الجمعية الأمريكية لطب الأورام السريري (ASCO): موارد تثقيفية حول الساركوما الغضروفية.</strong> "
     f"{CHANGE} تحيّن التكفّل بحالات الانتكاس والنقائل الرئوية.</li>"),
    ("<li><strong>ESTRO — Recommendations on Radiotherapy for Bone and Soft Tissue Sarcomas.</strong> Ce que ça change : "
     "encadre les indications limitées de radiothérapie externe (IMRT/VMAT) et la gestion des marges insuffisantes.</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (ESTRO): توصيات حول العلاج بالأشعة لساركومات العظام والأنسجة "
     f"الرخوة.</strong> {CHANGE} تؤطّر الدواعي المحدودة للعلاج بالأشعة الخارجي (المعدَّل الشدة) وتدبير الهوامش غير "
     "الكافية.</li>"),
    ("<li><strong>OMS / WHO Classification of Tumours of Soft Tissue and Bone (5e édition).</strong> Ce que ça change : "
     "standardise la classification des sous-types de chondrosarcome (conventionnel, dédifférencié, mésenchymateux, à "
     "cellules claires) et intègre les marqueurs moléculaires.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الأنسجة الرخوة والعظام (الطبعة الخامسة).</strong> "
     f"{CHANGE} توحّد تصنيف الأنواع الفرعية للساركوما الغضروفية (التقليدية، وغير المتمايزة، والمتوسطية، وذات الخلايا "
     "الصافية) وتُدمج الواسمات الجزيئية.</li>"),
]

D = {
    "Sarcomes": SARCOMES,
    "Comprendre le chondrosarcome": f"فهم {NOM}",
    "Le chondrosarcome se développe le plus souvent dans le bassin, le fémur, l'humérus ou l'omoplate, plus rarement à "
    "la base du crâne ou dans la colonne. Il se manifeste par une douleur osseuse persistante ou une masse.":
        f"تتطور {NOM} في الغالب في الحوض، أو عظم الفخذ، أو عظم العضد، أو لوح الكتف، وبشكل أندر في قاعدة الجمجمة أو العمود "
        "الفقري. وتظهر بألم مستمر في العظم أو بكتلة.",
    "Le grade": "الدرجة",
    "L'analyse de la tumeur donne son grade, de 1 (peu agressif, évolution lente) à 3 (plus agressif). La plupart des "
    "chondrosarcomes sont de bas grade.":
        "يعطي تحليل الورم درجته، من 1 (قليل العدوانية، بطيء التطور) إلى 3 (أكثر عدوانية). ومعظم الساركومات الغضروفية "
        "منخفضة الدرجة.",
    "Une tumeur rare": "ورم نادر",
    "Les sarcomes sont rares : la biopsie et l'opération doivent être faites par une équipe habituée à ces tumeurs. Une "
    "biopsie mal placée peut compliquer l'opération ensuite.":
        "الساركومات نادرة: لذلك يجب أن يُجري الخزعة والعملية فريق متعوّد على هذه الأورام. فخزعة في غير موضعها قد تُعقّد "
        "العملية لاحقًا.",
    "Radiographie et IRM de l'os": "التصوير بالأشعة السينية والرنين المغناطيسي للعظم",
    "Voir la tumeur et son étendue": "رؤية الورم وامتداده",
    "Scanner de l'os et du thorax": "سكانير العظم والصدر",
    "Préciser l'atteinte de l'os et vérifier les poumons": "تحديد إصابة العظم والتحقق من الرئتين",
    "Biopsie, planifiée avec le chirurgien": "الخزعة، المخطَّط لها مع الجرّاح",
    "Confirmer le diagnostic et préciser le grade": "تأكيد التشخيص وتحديد الدرجة",
    "La chirurgie": "الجراحة",
    "Elle retire la tumeur en un seul bloc, avec une marge de tissu sain. C'est le traitement principal, et souvent le "
    "seul nécessaire. Le membre est conservé chaque fois que possible, avec une reconstruction (prothèse, greffe).":
        "تستأصل الورم كتلة واحدة، مع هامش من النسيج السليم. وهي العلاج الرئيسي، وغالبًا العلاج الوحيد اللازم. ويُحافَظ على "
        "الطرف كلما أمكن، مع إعادة بنائه (بديل اصطناعي، أو طُعم).",
    "La radiothérapie": "العلاج بالأشعة",
    "La chimiothérapie": "العلاج الكيميائي",
    "Elle n'est utile que pour certaines formes rares et plus agressives.": "لا يفيد إلا في بعض الأشكال النادرة والأكثر عدوانية.",
    "Dans la majorité des cas, oui. La chirurgie moderne retire la tumeur en conservant le membre, avec une "
    "reconstruction si nécessaire.":
        "في أغلب الحالات، نعم. فالجراحة الحديثة تستأصل الورم مع الحفاظ على الطرف، وإعادة بنائه عند الحاجة.",
    "Combien de temps dure la récupération ?": "كم تدوم مدة التعافي؟",
    "Elle dépend de l'os opéré et de la reconstruction. Une rééducation est le plus souvent nécessaire pendant plusieurs "
    "semaines à plusieurs mois.":
        "تتوقف على العظم الذي أُجريت عليه العملية وعلى إعادة البناء. وتلزم في الغالب إعادة تأهيل لعدة أسابيع إلى عدة أشهر.",
    "C'est possible, parfois plusieurs années après. C'est pourquoi une surveillance régulière par imagerie est organisée "
    "sur le long terme.":
        "هذا ممكن، أحيانًا بعد عدة سنوات. لذلك تُنظَّم مراقبة منتظمة بالتصوير على المدى الطويل.",
    "La plupart sont de bas grade et évoluent lentement. Retirés complètement, ils ont un bon pronostic.":
        "معظمها منخفض الدرجة ويتطور ببطء. وإذا استُؤصلت كليًا، تكون توقّعاتها جيدة.",
    "Parce que c'est le seul traitement qui peut guérir la plupart des chondrosarcomes, à condition de retirer la tumeur "
    "en un seul bloc avec une marge de sécurité.":
        "لأنها العلاج الوحيد القادر على شفاء معظم الساركومات الغضروفية، شريطة استئصال الورم كتلة واحدة مع هامش أمان.",
    "Quand la marge est insuffisante après l'opération, ou quand la tumeur est inopérable, notamment à la base du crâne "
    "ou dans la colonne.":
        "حين يكون الهامش غير كافٍ بعد العملية، أو حين لا تمكن جراحة الورم، خاصة في قاعدة الجمجمة أو العمود الفقري.",
    "Pourquoi consulter une équipe habituée aux sarcomes ?": "لماذا استشارة فريق متعوّد على الساركومات؟",
    "Parce que ces tumeurs sont rares et que la qualité de la biopsie et de l'opération conditionne le résultat.":
        "لأن هذه الأورام نادرة، وجودة الخزعة والعملية هي التي تحدد النتيجة.",
    "Comment se passe le suivi ?": "كيف تجري المتابعة؟",
    "Par un examen et des imageries régulières de la zone opérée et des poumons, pendant de nombreuses années.":
        "بفحص سريري وفحوصات تصوير منتظمة للمنطقة التي أُجريت فيها العملية وللرئتين، لسنوات عديدة.",
    "sarcome": "الساركوما",
    "cancer rare qui se développe dans les tissus de soutien (os, muscles, graisse, vaisseaux, tissus conjonctifs)":
        "سرطان نادر يتطور في الأنسجة الداعمة (العظام، والعضلات، والشحم، والأوعية، والأنسجة الضامة)",
    "chondrosarcome": NOM,
    "sarcome qui se développe à partir des cellules du cartilage": "ساركوما تتطور انطلاقًا من خلايا الغضروف",
    "prothèse": "البديل الاصطناعي",
    "pièce artificielle qui remplace une partie d'os ou d'articulation retirée":
        "قطعة اصطناعية تعوّض جزءًا مستأصلًا من العظم أو المفصل",
    "reconstruction": "إعادة البناء",
    "restauration de la forme et de la fonction après chirurgie d'ablation": "استعادة الشكل والوظيفة بعد جراحة الاستئصال",
    "IRM": "الرنين المغناطيسي",
    "imagerie par résonance magnétique, examen sans rayons X qui détaille les tissus mous":
        "التصوير بالرنين المغناطيسي، فحص دون أشعة سينية يُظهر تفاصيل الأنسجة الرخوة",
    "Sarcome — Vue d'ensemble": "الساركومات: نظرة عامة",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", SARCOMES, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(
             NOM, ["الساركوما الغضروفية العظمية", "السركوما الغضروفية"],
             possibleTreatment=["الجراحة الاستئصالية الواسعة",
                                "العلاج بالأشعة الخارجي المعدَّل الشدة (دواعٍ محددة)",
                                "العلاج الكيميائي (الأنواع غير المتمايزة والمتوسطية)",
                                "استئصال النقائل الرئوية القابلة للاستئصال"],
             typicalTest=["الرنين المغناطيسي للجزء المصاب",
                          "سكانير الجزء المصاب",
                          "سكانير الصدر",
                          "خزعة يخطّط لها فريق متعوّد على الساركومات",
                          "التحليل التشريحي المرضي مع تحديد الدرجة"])})
