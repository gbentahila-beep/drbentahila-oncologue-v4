#!/usr/bin/env python3
"""Page arabe « Ostéosarcome » (ar/osteosarcome-casablanca.html).

Usage : python3 scripts/arabe/osteosarcome_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (SARCOMES, ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           fil_sarcome, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "osteosarcome-casablanca"
DATE = "2026-12-05"
NOM = "الساركوما العظمية"
TITRE = f"{NOM} بالدار البيضاء: دليل المرضى | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: سرطان العظم لدى المراهقين والبالغين الشباب. العلاج الكيميائي، والجراحة، "
               "والمتابعة. التكفّل عبر الضمان الاجتماعي، والتأمين الإجباري، والتعاضديات، والتأمينات الخاصة.")
CHANGE = "ما الذي تغيّره:"

T = [
    redige(mois(DATE)),
    fil_sarcome("Ostéosarcome", NOM),
    ('<h1 class="pg-h1">Ostéosarcome à Casablanca : guide patient et options de traitement</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المرضى وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Ostéosarcome à Casablanca : cancer de l\'os de l\'adolescent et du jeune adulte. Chimiothérapie, '
     "chirurgie, suivi. Prise en charge CNSS, AMO, CNOPS, mutuelles et assurances privées.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: سرطان العظم لدى المراهقين والبالغين الشباب. العلاج الكيميائي، والجراحة، '
     "والمتابعة. التكفّل عبر الضمان الاجتماعي، والتأمين الإجباري، والتعاضديات، والتأمينات الخاصة.</p>"),
    ('alt="Ostéosarcome à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue-radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ("<li><strong>De quoi s'agit-il ?</strong> Le cancer de l'os le plus fréquent, qui touche surtout l'adolescent et le "
     "jeune adulte, souvent autour du genou.</li>",
     "<li><strong>ما هي؟</strong> سرطان العظم الأكثر شيوعًا، يصيب خاصة المراهقين والبالغين الشباب، غالبًا حول الركبة."
     "</li>"),
    ("<li><strong>Est-ce grave ?</strong> C'est un cancer sérieux, mais les traitements actuels permettent de guérir de "
     "nombreux patients, surtout quand la maladie est localisée.</li>",
     "<li><strong>هل هي خطيرة؟</strong> هو سرطان جدّي، لكن العلاجات الحالية تتيح شفاء كثير من المرضى، خاصة حين يكون "
     "المرض موضعيًا.</li>"),
    ("<li><strong>Quels traitements ?</strong> Une chimiothérapie avant et après la chirurgie, dans un centre spécialisé. "
     "La radiothérapie a une place limitée.</li>",
     "<li><strong>ما العلاجات؟</strong> علاج كيميائي قبل الجراحة وبعدها، في مركز متخصص. وللعلاج بالأشعة مكانة محدودة."
     "</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation rapide avec votre dossier (radiographie, IRM, biopsie).</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة سريعة بملفك (التصوير بالأشعة السينية، والرنين المغناطيسي، والخزعة).</li>"),
    ("<p>Une <strong>douleur osseuse persistante</strong>, souvent la nuit, parfois un gonflement. Chez un jeune, une "
     "douleur osseuse qui ne passe pas en quelques semaines doit faire faire une radiographie.</p>",
     "<p><strong>ألم مستمر في العظم</strong>، غالبًا في الليل، وأحيانًا انتفاخ. ولدى الشاب، يستوجب ألم العظم الذي لا يزول "
     "في بضعة أسابيع إجراء تصوير بالأشعة السينية.</p>"),
    ('<p>Une <a href="chimiotherapie-casablanca">chimiothérapie</a> intensive est donnée pendant plusieurs semaines à '
     "l'hôpital, pour réduire la tumeur et traiter d'éventuelles cellules cancéreuses invisibles.</p>",
     '<p>يُعطى <a href="chimiotherapie-casablanca">علاج كيميائي</a> مكثّف لعدة أسابيع في المستشفى، لتقليص الورم ومعالجة '
     "الخلايا السرطانية غير المرئية المحتملة.</p>"),
    ('<p>L\'ostéosarcome est peu sensible aux rayons : la <a href="radiotherapie-externe-casablanca">radiothérapie</a> est '
     "réservée aux tumeurs inopérables, aux marges insuffisantes ou au soulagement de la douleur.</p>",
     f'<p>{NOM} قليلة الحساسية للأشعة: لذلك يُخصَّص <a href="radiotherapie-externe-casablanca">العلاج بالأشعة</a> للأورام '
     "غير القابلة للجراحة، أو لحالات الهوامش غير الكافية، أو لتخفيف الألم.</p>"),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> garder ma jambe ou mon bras ?</span></summary>",
     "<summary>هل سأتمكن من الحفاظ على ساقي أو ذراعي؟</summary>"),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> avoir des enfants plus tard ?</span></summary>",
     "<summary>هل سأتمكن من الإنجاب لاحقًا؟</summary>"),
    ("<summary><span class=q>Le suivi <span class=nw>est-il</span> long ?</span></summary>",
     "<summary>هل المتابعة طويلة؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre chirurgien "
     "orthopédiste, l'oncologue du centre spécialisé et les autres médecins qui vous suivent.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع جرّاح العظام، وطبيب الأورام في المركز المتخصص، والأطباء "
     "الآخرين الذين يتابعونك.</p>"),
    ("<li><strong>À apporter :</strong> radiographies, IRM et scanner (avec les images sur CD ou clé USB), comptes-rendus "
     "de biopsie.</li>",
     "<li><strong>ما يجب إحضاره:</strong> صور الأشعة السينية، والرنين المغناطيسي، والسكانير (مع الصور على قرص مدمج أو "
     "مفتاح USB)، وتقارير الخزعة.</li>"),
    ("<summary><span class=q>L'ostéosarcome se <span class=nw>guérit-il</span> ?</span></summary>",
     f"<summary>هل يمكن الشفاء من {NOM}؟</summary>"),
    ("<summary><span class=q>La radiothérapie <span class=nw>est-elle</span> utile ?</span></summary>",
     "<summary>هل العلاج بالأشعة مفيد؟</summary>"),
    faq_pec(feminin=False),
    # sources
    ("<li><strong>ESMO — Bone Sarcomas: ESMO–EURACAN–GENTURIS–ERN PaedCan Clinical Practice Guideline.</strong> Ce que ça "
     "change : encadre la séquence chimio néoadjuvante → chirurgie → chimio adjuvante, les critères de prise en charge "
     "multidisciplinaire et la gestion des métastases pulmonaires.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): ساركومات العظام، إرشادات الممارسة السريرية المشتركة "
     "(<span class=nw><bdi>ESMO–EURACAN–GENTURIS–ERN PaedCan</bdi></span>).</strong> "
     f"{CHANGE} تؤطّر التسلسل: علاج كيميائي قبل الجراحة ← الجراحة ← علاج كيميائي مساعد، ومعايير التكفّل متعدد التخصصات، "
     "وتدبير النقائل الرئوية.</li>"),
    ("<li><strong>NCCN — Bone Cancer Clinical Practice Guidelines in Oncology.</strong> Ce que ça change : précise les "
     "protocoles de chimiothérapie multi-drogues, les critères de chirurgie conservatrice et les indications de "
     "radiothérapie.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات الممارسة السريرية لسرطان العظام.</strong> "
     f"{CHANGE} تحدّد بروتوكولات العلاج الكيميائي متعدد الأدوية، ومعايير الجراحة المحافظة، ودواعي العلاج بالأشعة.</li>"),
    ("<li><strong>ASCO — Recommendations and Educational Resources on Bone Sarcomas.</strong> Ce que ça change : actualise "
     "la place de la métastasectomie pulmonaire et le suivi à long terme.</li>",
     "<li><strong>الجمعية الأمريكية لطب الأورام السريري (ASCO): توصيات وموارد تثقيفية حول ساركومات العظام.</strong> "
     f"{CHANGE} تحيّن مكانة استئصال النقائل الرئوية والمتابعة على المدى الطويل.</li>"),
    ("<li><strong>ESTRO — Recommendations on Radiotherapy for Bone and Soft Tissue Sarcomas.</strong> Ce que ça change : "
     "encadre les indications ciblées de radiothérapie externe et de SBRT (marges, tumeur axiale, palliatif).</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (ESTRO): توصيات حول العلاج بالأشعة لساركومات العظام والأنسجة "
     f"الرخوة.</strong> {CHANGE} تؤطّر الدواعي المحددة للعلاج بالأشعة الخارجي والعلاج بالأشعة التجسيمي (الهوامش، والأورام "
     "المحورية، والعلاج التلطيفي).</li>"),
    ("<li><strong>OMS / WHO Classification of Tumours of Soft Tissue and Bone (5e édition).</strong> Ce que ça change : "
     "standardise la nomenclature anatomopathologique (sous-types d'ostéosarcome) et l'intégration des marqueurs "
     "moléculaires.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الأنسجة الرخوة والعظام (الطبعة الخامسة).</strong> "
     f"{CHANGE} توحّد المصطلحات التشريحية المرضية (الأنواع الفرعية للساركوما العظمية) وإدماج الواسمات الجزيئية.</li>"),
]

D = {
    "Sarcomes": SARCOMES,
    "Comprendre l'ostéosarcome": f"فهم {NOM}",
    "L'ostéosarcome naît des cellules qui fabriquent l'os. Il se développe le plus souvent au bout des os longs, près du "
    "genou (bas du fémur, haut du tibia) ou de l'épaule.":
        f"تنشأ {NOM} من الخلايا التي تصنع العظم. وتتطور في الغالب عند أطراف العظام الطويلة، قرب الركبة (أسفل عظم الفخذ، "
        "أو أعلى عظم الساق) أو الكتف.",
    "Les signes": "العلامات",
    "Une prise en charge spécialisée": "تكفّل متخصص",
    "C'est un cancer rare : la biopsie, la chimiothérapie et la chirurgie doivent être réalisées par une équipe habituée "
    "aux sarcomes des os. Les enfants sont suivis dans des centres pédiatriques spécialisés ; le Dr Bentahila reçoit les "
    "adultes.":
        "هو سرطان نادر: لذلك يجب أن يُجري الخزعة والعلاج الكيميائي والجراحة فريق متعوّد على ساركومات العظام. ويُتابَع "
        "الأطفال في مراكز متخصصة في طب الأطفال؛ أما الدكتورة بنتهيلة فتستقبل البالغين.",
    "Radiographie et IRM de l'os": "التصوير بالأشعة السينية والرنين المغناطيسي للعظم",
    "Voir la tumeur et son étendue": "رؤية الورم وامتداده",
    "Biopsie, planifiée avec le chirurgien": "الخزعة، المخطَّط لها مع الجرّاح",
    "Confirmer le diagnostic": "تأكيد التشخيص",
    "Scanner du thorax": "سكانير الصدر",
    "Rechercher une atteinte des poumons": "البحث عن إصابة الرئتين",
    "Scintigraphie osseuse ou TEP-scanner": "التصوير الومضاني للعظام أو التصوير المقطعي بالإصدار البوزيتروني",
    "Vérifier l'absence d'atteinte d'autres os": "التحقق من عدم إصابة عظام أخرى",
    "La chimiothérapie avant l'opération": "العلاج الكيميائي قبل العملية",
    "La chirurgie": "الجراحة",
    "Elle retire la tumeur en un seul bloc. Dans la grande majorité des cas, le membre est conservé grâce à une prothèse "
    "ou une greffe osseuse.":
        "تستأصل الورم كتلة واحدة. وفي الغالبية العظمى من الحالات، يُحافَظ على الطرف بفضل بديل اصطناعي أو طُعم عظمي.",
    "La chimiothérapie après l'opération": "العلاج الكيميائي بعد العملية",
    "Elle complète le traitement. Son adaptation tient compte de la réponse de la tumeur à la première chimiothérapie, "
    "mesurée sur la pièce opérée.":
        "يُكمل العلاج. ويراعي تكييفُه استجابةَ الورم للعلاج الكيميائي الأول، التي تُقاس على القطعة المستأصلة.",
    "La radiothérapie": "العلاج بالأشعة",
    "Dans la grande majorité des cas, oui. La chirurgie moderne conserve le membre, avec une reconstruction.":
        "في الغالبية العظمى من الحالات، نعم. فالجراحة الحديثة تحافظ على الطرف، مع إعادة بنائه.",
    "Et la scolarité ou les études ?": "وماذا عن الدراسة؟",
    "Le traitement dure plusieurs mois. Un accompagnement scolaire ou universitaire est organisé pour limiter "
    "l'interruption.":
        "يدوم العلاج عدة أشهر. وتُنظَّم مرافقة مدرسية أو جامعية للحدّ من الانقطاع.",
    "La chimiothérapie peut réduire la fertilité. Une conservation de sperme ou d'ovocytes est proposée avant le "
    "traitement.":
        "قد يقلّل العلاج الكيميائي الخصوبة. ويُقترح حفظ الحيوانات المنوية أو البويضات قبل العلاج.",
    "Oui : des examens réguliers des poumons et de la zone opérée sont faits pendant plusieurs années.":
        "نعم: تُجرى فحوصات منتظمة للرئتين وللمنطقة التي أُجريت فيها العملية لعدة سنوات.",
    "Oui, chez de nombreux patients, surtout quand la maladie est localisée au moment du diagnostic.":
        "نعم، لدى كثير من المرضى، خاصة حين يكون المرض موضعيًا عند التشخيص.",
    "Quels sont les premiers signes ?": "ما العلامات الأولى؟",
    "Une douleur osseuse persistante, souvent la nuit, parfois un gonflement, surtout près du genou ou de l'épaule.":
        "ألم مستمر في العظم، غالبًا في الليل، وأحيانًا انتفاخ، خاصة قرب الركبة أو الكتف.",
    "Pourquoi une chimiothérapie avant l'opération ?": "لماذا علاج كيميائي قبل العملية؟",
    "Pour réduire la tumeur, traiter d'éventuelles cellules cancéreuses invisibles et faciliter une chirurgie qui conserve "
    "le membre.":
        "لتقليص الورم، ومعالجة الخلايا السرطانية غير المرئية المحتملة، وتسهيل جراحة تحافظ على الطرف.",
    "Rarement : l'ostéosarcome est peu sensible aux rayons. Elle est réservée à des situations particulières.":
        f"نادرًا: فـ{NOM} قليلة الحساسية للأشعة. ويُخصَّص لحالات خاصة.",
    "Combien de temps dure le traitement ?": "كم تدوم مدة العلاج؟",
    "En général de 9 à 12 mois au total, chimiothérapie et chirurgie comprises.":
        "عمومًا من 9 إلى 12 شهرًا في المجموع، بما في ذلك العلاج الكيميائي والجراحة.",
    "sarcome": "الساركوما",
    "cancer rare qui se développe dans les tissus de soutien (os, muscles, graisse, vaisseaux, tissus conjonctifs)":
        "سرطان نادر يتطور في الأنسجة الداعمة (العظام، والعضلات، والشحم، والأوعية، والأنسجة الضامة)",
    "ostéosarcome": NOM,
    "sarcome qui se développe à partir des cellules de l'os": "ساركوما تتطور انطلاقًا من خلايا العظم",
    "reconstruction": "إعادة البناء",
    "restauration de la forme et de la fonction après chirurgie d'ablation": "استعادة الشكل والوظيفة بعد جراحة الاستئصال",
    "prothèse": "البديل الاصطناعي",
    "pièce artificielle qui remplace une partie d'os ou d'articulation retirée":
        "قطعة اصطناعية تعوّض جزءًا مستأصلًا من العظم أو المفصل",
    "IRM": "الرنين المغناطيسي",
    "imagerie par résonance magnétique, examen sans rayons X qui détaille les tissus mous":
        "التصوير بالرنين المغناطيسي، فحص دون أشعة سينية يُظهر تفاصيل الأنسجة الرخوة",
    "Sarcome — Vue d'ensemble": "الساركومات: نظرة عامة",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", SARCOMES, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(
             NOM, ["الساركوما المكوّنة للعظم", "السركوما العظمية"],
             possibleTreatment=["العلاج الكيميائي متعدد الأدوية قبل الجراحة",
                                "الجراحة الاستئصالية الواسعة (محافظة أو بالبتر)",
                                "العلاج الكيميائي المساعد",
                                "العلاج بالأشعة الخارجي (دواعٍ محددة)",
                                "استئصال النقائل الرئوية القابلة للاستئصال"],
             typicalTest=["الرنين المغناطيسي للجزء المصاب من العظم",
                          "سكانير الصدر المرجعي",
                          "خزعة جراحية يخطّط لها فريق متعوّد على الساركومات",
                          "التصوير المقطعي بالإصدار البوزيتروني",
                          "التحليل التشريحي المرضي والجزيئي"])})
