#!/usr/bin/env python3
"""Page arabe « Sarcome d'Ewing » (ar/sarcome-ewing-casablanca.html).

Usage : python3 scripts/arabe/sarcome_ewing_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (SARCOMES, ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           fil_sarcome, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "sarcome-ewing-casablanca"
DATE = "2026-12-05"
NOM = "ساركوما يوينغ"
TITRE = f"{NOM} بالدار البيضاء: دليل المرضى | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: سرطان العظم لدى الشباب. العلاج الكيميائي، والجراحة، والعلاج بالأشعة. التكفّل "
               "عبر الضمان الاجتماعي، والتأمين الإجباري، والتعاضديات، والتأمينات الخاصة. د. غيثة بنتهيلة.")
CHANGE = "ما الذي تغيّره:"

T = [
    redige(mois(DATE)),
    fil_sarcome("Sarcome d'Ewing", NOM),
    ('<h1 class="pg-h1">Sarcome d\'Ewing à Casablanca : guide patient et options de traitement</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المرضى وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Sarcome d\'Ewing à Casablanca : cancer de l\'os du jeune. Chimiothérapie, chirurgie et '
     "radiothérapie. Prise en charge CNSS, AMO, CNOPS, mutuelles et assurances privées.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: سرطان العظم لدى الشباب. العلاج الكيميائي، والجراحة، والعلاج بالأشعة. '
     "التكفّل عبر الضمان الاجتماعي، والتأمين الإجباري، والتعاضديات، والتأمينات الخاصة.</p>"),
    ('alt="Sarcome d\'Ewing à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue-radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ("<li><strong>De quoi s'agit-il ?</strong> Un cancer rare de l'os ou des tissus mous, qui touche surtout l'enfant, "
     "l'adolescent et le jeune adulte.</li>",
     "<li><strong>ما هي؟</strong> سرطان نادر يصيب العظم أو الأنسجة الرخوة، ويصيب خاصة الأطفال والمراهقين والبالغين "
     "الشباب.</li>"),
    ("<li><strong>Est-ce grave ?</strong> C'est un cancer sérieux, mais les traitements actuels permettent de guérir de "
     "nombreux patients, surtout quand la maladie est localisée.</li>",
     "<li><strong>هل هي خطيرة؟</strong> إنها سرطان جدّي، لكن العلاجات الحالية تتيح شفاء كثير من المرضى، خاصة حين يكون "
     "المرض موضعيًا.</li>"),
    ("<li><strong>Quels traitements ?</strong> Une chimiothérapie intensive, puis un traitement local par chirurgie et/ou "
     "radiothérapie, puis la suite de la chimiothérapie.</li>",
     "<li><strong>ما العلاجات؟</strong> علاج كيميائي مكثّف، ثم علاج موضعي بالجراحة و/أو العلاج بالأشعة، ثم استكمال "
     "العلاج الكيميائي.</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation rapide avec votre dossier (IRM, biopsie, bilan).</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة سريعة بملفك (الرنين المغناطيسي، والخزعة، والفحوصات التقييمية).</li>"),
    ('<p>Une <a href="chimiotherapie-casablanca">chimiothérapie</a> intensive est donnée pendant plusieurs mois, à '
     "l'hôpital, pour réduire la tumeur et traiter d'éventuelles cellules cancéreuses invisibles.</p>",
     '<p>يُعطى <a href="chimiotherapie-casablanca">علاج كيميائي</a> مكثّف لعدة أشهر في المستشفى، لتقليص الورم ومعالجة '
     "الخلايا السرطانية غير المرئية المحتملة.</p>"),
    ("<p>Ensuite, la tumeur est traitée par <strong>chirurgie</strong> quand elle peut être retirée complètement, en "
     'conservant le membre chaque fois que possible, et/ou par <a href="radiotherapie-externe-casablanca">radiothérapie</a>'
     ". La radiothérapie est particulièrement utile quand la chirurgie n'est pas possible (bassin, colonne) ou quand la "
     "marge est insuffisante.</p>",
     "<p>بعد ذلك، يُعالَج الورم <strong>بالجراحة</strong> حين يمكن استئصاله كاملًا، مع الحفاظ على الطرف كلما أمكن، و/أو "
     '<a href="radiotherapie-externe-casablanca">بالعلاج بالأشعة</a>. ويكون العلاج بالأشعة مفيدًا بشكل خاص حين تتعذّر '
     "الجراحة (الحوض، والعمود الفقري) أو حين يكون الهامش غير كافٍ.</p>"),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> avoir des enfants plus tard ?</span></summary>",
     "<summary>هل سأتمكن من الإنجاب لاحقًا؟</summary>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> perdre mes cheveux ?</span></summary>",
     "<summary>هل سأفقد شعري؟</summary>"),
    ("<summary><span class=q>Le suivi <span class=nw>est-il</span> long ?</span></summary>",
     "<summary>هل المتابعة طويلة؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre chirurgien, "
     "l'oncologue du centre spécialisé et les autres médecins qui vous suivent.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع جرّاحك، وطبيب الأورام في المركز المتخصص، والأطباء "
     "الآخرين الذين يتابعونك.</p>"),
    ("<li><strong>À apporter :</strong> IRM, scanner et TEP-scanner (avec les images sur CD ou clé USB), comptes-rendus de "
     "biopsie.</li>",
     "<li><strong>ما يجب إحضاره:</strong> الرنين المغناطيسي، والسكانير، والتصوير المقطعي بالإصدار البوزيتروني (مع الصور "
     "على قرص مدمج أو مفتاح USB)، وتقارير الخزعة.</li>"),
    ("<summary><span class=q>Le sarcome d'Ewing se <span class=nw>guérit-il</span> ?</span></summary>",
     f"<summary>هل يمكن الشفاء من {NOM}؟</summary>"),
    faq_pec(feminin=False),
    # sources
    ("<li><strong>ESMO — Bone Sarcomas: ESMO–EURACAN–GENTURIS–ERN PaedCan Clinical Practice Guideline.</strong> Ce que ça "
     "change : encadre la séquence chimiothérapie d'induction → traitement local → consolidation, la place de la "
     "radiothérapie pour les tumeurs axiales, et la prise en charge des métastases pulmonaires.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): ساركومات العظام، إرشادات الممارسة السريرية المشتركة "
     "(<span class=nw><bdi>ESMO–EURACAN–GENTURIS–ERN PaedCan</bdi></span>).</strong> "
     f"{CHANGE} تؤطّر التسلسل: علاج كيميائي تحريضي ← علاج موضعي ← علاج تعزيزي، ومكانة العلاج بالأشعة في الأورام "
     "المحورية، والتكفّل بالنقائل الرئوية.</li>"),
    ("<li><strong>NCCN — Bone Cancer Clinical Practice Guidelines in Oncology.</strong> Ce que ça change : précise les "
     "critères de chirurgie conservatrice et les indications de radiothérapie selon la localisation.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات الممارسة السريرية لسرطان العظام.</strong> "
     f"{CHANGE} تحدّد معايير الجراحة المحافظة، ودواعي العلاج بالأشعة حسب الموضع.</li>"),
    ("<li><strong>ASCO — Educational Resources on Ewing Sarcoma.</strong> Ce que ça change : actualise la stratégie en cas "
     "de métastases pulmonaires et le suivi à long terme.</li>",
     f"<li><strong>الجمعية الأمريكية لطب الأورام السريري (ASCO): موارد تثقيفية حول {NOM}.</strong> "
     f"{CHANGE} تحيّن الاستراتيجية في حال النقائل الرئوية، والمتابعة على المدى الطويل.</li>"),
    ("<li><strong>ESTRO — Recommendations on Radiotherapy for Bone and Soft Tissue Sarcomas.</strong> Ce que ça change : "
     "encadre les indications de radiothérapie externe (IMRT/VMAT) et d'irradiation pulmonaire totale.</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (ESTRO): توصيات حول العلاج بالأشعة لساركومات العظام والأنسجة "
     f"الرخوة.</strong> {CHANGE} تؤطّر دواعي العلاج بالأشعة الخارجية (IMRT/VMAT) وتشعيع الرئتين الكلي.</li>"),
    ("<li><strong>OMS / WHO Classification of Tumours of Soft Tissue and Bone (5e édition).</strong> Ce que ça change : "
     "standardise la classification du sarcome d'Ewing et intègre les marqueurs moléculaires (translocation EWSR1-FLI1 et "
     "variants) dans le diagnostic.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الأنسجة الرخوة والعظام (الطبعة الخامسة).</strong> "
     f"{CHANGE} توحّد تصنيف {NOM}، وتدمج الواسمات الجزيئية (الإزفاء <span class=nw><bdi>EWSR1-FLI1</bdi></span> "
     "ومتغيّراته) في التشخيص.</li>"),
]

D = {
    "Sarcomes": SARCOMES,
    "Comprendre le sarcome d'Ewing": f"فهم {NOM}",
    "Le sarcome d'Ewing touche le plus souvent le bassin, le fémur, le tibia, la colonne ou la paroi du thorax. Il se "
    "manifeste par une douleur osseuse persistante, un gonflement, parfois de la fièvre ou une fatigue.":
        f"تصيب {NOM} في الغالب الحوضَ، أو عظم الفخذ، أو عظم الساق، أو العمود الفقري، أو جدار الصدر. وتظهر على شكل ألم "
        "مستمر في العظم، وانتفاخ، وأحيانًا حمّى أو تعب.",
    "Une maladie très sensible aux traitements": "مرض شديد الحساسية للعلاجات",
    "Contrairement à d'autres cancers de l'os, le sarcome d'Ewing est sensible à la fois à la chimiothérapie et à la "
    "radiothérapie, ce qui permet de combiner ces traitements.":
        f"على خلاف سرطانات العظم الأخرى، فإن {NOM} حساسة للعلاج الكيميائي وللعلاج بالأشعة معًا، مما يتيح الجمع بين هذين "
        "العلاجين.",
    "Une prise en charge spécialisée": "تكفّل متخصص",
    "C'est un cancer rare, traité dans un centre habitué aux sarcomes, avec une équipe qui associe chirurgien, oncologue "
    "et radiothérapeute. Les enfants sont suivis dans des centres pédiatriques spécialisés ; le Dr Bentahila reçoit les "
    "adultes.":
        "إنها سرطان نادر، يُعالَج في مركز متعوّد على الساركومات، مع فريق يضمّ الجرّاح وطبيب الأورام وطبيب العلاج بالأشعة. "
        "ويُتابَع الأطفال في مراكز متخصصة في طب الأطفال؛ أما الدكتورة بنتهيلة فتستقبل البالغين.",
    "IRM de la zone atteinte": "الرنين المغناطيسي للمنطقة المصابة",
    "Voir la tumeur et son étendue": "رؤية الورم وامتداده",
    "Biopsie, planifiée avec le chirurgien": "الخزعة، المخطَّط لها مع الجرّاح",
    "Confirmer le diagnostic": "تأكيد التشخيص",
    "Scanner du thorax et TEP-scanner": "سكانير الصدر والتصوير المقطعي بالإصدار البوزيتروني",
    "Rechercher une atteinte des poumons ou d'autres os": "البحث عن إصابة الرئتين أو عظام أخرى",
    "Examen de la moelle osseuse": "فحص نخاع العظم",
    "Vérifier qu'elle n'est pas atteinte": "التحقق من عدم إصابته",
    "La chimiothérapie de départ": "العلاج الكيميائي الأولي",
    "Le traitement local": "العلاج الموضعي",
    "La suite du traitement": "استكمال العلاج",
    "La chimiothérapie est poursuivie après le traitement local. En cas d'atteinte des poumons, une radiothérapie des "
    "poumons peut être ajoutée.":
        "يُواصَل العلاج الكيميائي بعد العلاج الموضعي. وفي حال إصابة الرئتين، يمكن إضافة علاج بالأشعة للرئتين.",
    "Combien de temps dure le traitement ?": "كم تدوم مدة العلاج؟",
    "Souvent près d'un an au total. Un accompagnement scolaire ou professionnel est organisé pendant cette période.":
        "غالبًا قرابة سنة في المجموع. وتُنظَّم مرافقة مدرسية أو مهنية خلال هذه الفترة.",
    "La chimiothérapie et la radiothérapie du bassin peuvent réduire la fertilité. Une conservation de sperme ou "
    "d'ovocytes est proposée avant le traitement.":
        "قد يقلّل العلاج الكيميائي والعلاج بالأشعة للحوض الخصوبة. ويُقترح حفظ الحيوانات المنوية أو البويضات قبل العلاج.",
    "Oui, avec la chimiothérapie utilisée, de façon temporaire. Ils repoussent après le traitement.":
        "نعم، بسبب العلاج الكيميائي المستعمل، بشكل مؤقت. ويعود الشعر إلى النمو بعد العلاج.",
    "Oui : des examens réguliers sont faits pendant de nombreuses années, pour surveiller la maladie et les effets tardifs "
    "des traitements.":
        "نعم: تُجرى فحوصات منتظمة لسنوات عديدة، لمراقبة المرض والآثار المتأخرة للعلاجات.",
    "Oui, chez de nombreux patients, surtout quand la maladie est localisée au moment du diagnostic.":
        "نعم، لدى كثير من المرضى، خاصة حين يكون المرض موضعيًا عند التشخيص.",
    "Quels sont les premiers signes ?": "ما العلامات الأولى؟",
    "Une douleur osseuse persistante, un gonflement, parfois de la fièvre ou une fatigue. Chez un jeune, une douleur "
    "osseuse qui dure doit faire faire une radiographie.":
        "ألم مستمر في العظم، وانتفاخ، وأحيانًا حمّى أو تعب. ولدى الشاب، يستوجب ألم العظم الذي يدوم إجراء تصوير بالأشعة "
        "السينية.",
    "Chirurgie ou radiothérapie ?": "الجراحة أم العلاج بالأشعة؟",
    "Les deux traitent la tumeur. La chirurgie est préférée quand elle peut tout retirer ; la radiothérapie quand "
    "l'opération est impossible ou incomplète. Elles peuvent être associées.":
        "كلاهما يعالج الورم. وتُفضَّل الجراحة حين يمكنها استئصاله كاملًا؛ والعلاج بالأشعة حين تكون العملية متعذّرة أو "
        "غير كاملة. ويمكن الجمع بينهما.",
    "Pourquoi commencer par la chimiothérapie ?": "لماذا البدء بالعلاج الكيميائي؟",
    "Pour réduire la tumeur, traiter d'éventuelles cellules cancéreuses invisibles et faciliter le traitement local.":
        "لتقليص الورم، ومعالجة الخلايا السرطانية غير المرئية المحتملة، وتسهيل العلاج الموضعي.",
    "Où se faire traiter ?": "أين أتعالج؟",
    "Dans un centre habitué aux sarcomes, qui réunit chirurgien, oncologue et radiothérapeute.":
        "في مركز متعوّد على الساركومات، يجمع الجرّاح وطبيب الأورام وطبيب العلاج بالأشعة.",
    "sarcome d'Ewing": NOM,
    "sarcome osseux agressif touchant souvent les enfants et jeunes adultes":
        "ساركوما عدوانية تنشأ غالبًا في العظم، وتصيب خاصة الأطفال والبالغين الشباب",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", SARCOMES, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(
             NOM, ["ورم يوينغ", "سركوما إيوينغ"],
             possibleTreatment=["العلاج الكيميائي التحريضي",
                                "الجراحة الاستئصالية الواسعة",
                                "العلاج بالأشعة الخارجي المعدَّل الشدة",
                                "العلاج الكيميائي التعزيزي",
                                "استئصال النقائل الرئوية القابلة للاستئصال"],
             typicalTest=["الرنين المغناطيسي للجزء المصاب",
                          "سكانير الصدر",
                          "التصوير المقطعي بالإصدار البوزيتروني",
                          "خزعة يخطّط لها فريق متعوّد على الساركومات",
                          "البحث عن الإزفاء الجيني المميّز للمرض",
                          "خزعة نخاع العظم الثنائية"])})
