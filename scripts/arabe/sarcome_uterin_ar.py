#!/usr/bin/env python3
"""Page arabe « Sarcome utérin » (ar/sarcome-uterin-casablanca.html).

Usage : python3 scripts/arabe/sarcome_uterin_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (SARCOMES, ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           fil_sarcome, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "sarcome-uterin-casablanca"
DATE = "2026-12-05"
NOM = "ساركوما الرحم"
TITRE = f"{NOM} بالدار البيضاء: دليل المريضات | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: فهم هذا التشخيص الذي يُكتشف غالبًا بعد العملية، والفحوصات، والعلاجات. "
               "التكفّل عبر الضمان الاجتماعي، والتأمين الإجباري، والتعاضديات، والتأمينات الخاصة.")
CHANGE = "ما الذي تغيّره:"

T = [
    redige(mois(DATE)),
    fil_sarcome("Sarcome utérin", NOM),
    ('<h1 class="pg-h1">Sarcome utérin à Casablanca : guide patiente et options de traitement</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المريضات وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Sarcome utérin à Casablanca : comprendre ce diagnostic souvent fait après l\'opération, les '
     "examens et les traitements. Prise en charge CNSS, AMO, CNOPS, mutuelles et assurances privées.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: فهم هذا التشخيص الذي يُكتشف غالبًا بعد العملية، والفحوصات، والعلاجات. '
     "التكفّل عبر الضمان الاجتماعي، والتأمين الإجباري، والتعاضديات، والتأمينات الخاصة.</p>"),
    ('alt="Sarcome utérin à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue-radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ("<li><strong>De quoi s'agit-il ?</strong> Une tumeur rare qui naît du muscle ou du tissu de soutien de l'utérus. Elle "
     "est différente du cancer de l'endomètre.</li>",
     "<li><strong>ما هي؟</strong> ورم نادر ينشأ من عضلة الرحم أو من نسيجه الداعم. وهو مختلف عن سرطان بطانة الرحم.</li>"),
    ("<li><strong>Pourquoi l'a-t-on découvert après l'opération ?</strong> C'est fréquent : avant l'opération, un sarcome "
     "ressemble souvent à un fibrome bénin.</li>",
     "<li><strong>لماذا اكتُشف بعد العملية؟</strong> هذا أمر شائع: فقبل العملية، كثيرًا ما تشبه الساركوما ورمًا ليفيًا "
     "حميدًا.</li>"),
    ("<li><strong>Quels traitements ?</strong> La chirurgie est le traitement principal. Selon le type, une chimiothérapie, "
     "une hormonothérapie ou une radiothérapie peuvent s'y ajouter.</li>",
     "<li><strong>ما العلاجات؟</strong> الجراحة هي العلاج الرئيسي. وحسب النوع، يمكن أن يُضاف إليها علاج كيميائي، أو علاج "
     "هرموني، أو علاج بالأشعة.</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation avec le compte-rendu de l'opération et de l'analyse à "
     "Casablanca.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بتقرير العملية وتقرير التحليل بالدار البيضاء.</li>"),
    ('<li><strong>Une <a href="hormonotherapie-casablanca">hormonothérapie</a></strong> pour les sarcomes sensibles aux '
     "hormones.</li>",
     '<li><strong><a href="hormonotherapie-casablanca">علاج هرموني</a></strong> للساركومات الحساسة للهرمونات.</li>'),
    ('<li><strong>Une <a href="chimiotherapie-casablanca">chimiothérapie</a></strong> pour certains sarcomes agressifs ou '
     "étendus.</li>",
     '<li><strong><a href="chimiotherapie-casablanca">علاج كيميائي</a></strong> لبعض الساركومات العدوانية أو الممتدة.</li>'),
    ('<li><strong>Une <a href="radiotherapie-externe-casablanca">radiothérapie</a></strong> dans des situations précises, '
     "par exemple si la tumeur n'a pas pu être retirée avec une marge suffisante.</li>",
     '<li><strong><a href="radiotherapie-externe-casablanca">علاج بالأشعة</a></strong> في حالات محددة، مثلًا إذا تعذّر '
     "استئصال الورم بهامش كافٍ.</li>"),
    ("<p>Le traitement vise à contrôler la maladie le plus longtemps possible. Des lésions peu nombreuses peuvent parfois "
     'être traitées par chirurgie ou par <a href="radiotherapie-stereotaxique-sbrt-casablanca">radiothérapie '
     "stéréotaxique</a>.</p>",
     "<p>يهدف العلاج إلى التحكم في المرض أطول مدة ممكنة. ويمكن أحيانًا علاج الآفات القليلة العدد بالجراحة أو "
     '<a href="radiotherapie-stereotaxique-sbrt-casablanca">بالعلاج بالأشعة التجسيمي</a>.</p>'),
    ("<summary><span class=q>Pourquoi <span class=nw>n'a-t-on</span> pas vu ce sarcome avant l'opération ?</span>"
     "</summary>",
     "<summary>لماذا لم تُكتشف هذه الساركوما قبل العملية؟</summary>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> être ménopausée ?</span></summary>",
     "<summary>هل سأدخل سنّ اليأس؟</summary>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> perdre mes cheveux ?</span></summary>",
     "<summary>هل سأفقد شعري؟</summary>"),
    ("<summary><span class=q>Le suivi <span class=nw>est-il</span> important ?</span></summary>",
     "<summary>هل المتابعة مهمة؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre gynécologue, votre "
     "chirurgien et les autres médecins qui vous suivent.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع طبيبك المختص في أمراض النساء، وجرّاحك، والأطباء "
     "الآخرين الذين يتابعونك.</p>"),
    ("<li><strong>À apporter :</strong> compte-rendu de l'opération et de l'analyse de l'utérus, IRM et scanner sur CD ou "
     "clé USB, derniers bilans sanguins.</li>",
     "<li><strong>ما يجب إحضاره:</strong> تقرير العملية وتقرير تحليل الرحم، والرنين المغناطيسي والسكانير على قرص مدمج أو "
     "مفتاح USB، وآخر تحاليل الدم.</li>"),
    ("<summary><span class=q>Comment <span class=nw>fait-on</span> la différence avec un fibrome ?</span></summary>",
     "<summary>كيف نميّزها عن الورم الليفي؟</summary>"),
    ("<summary><span class=q>Le sarcome utérin <span class=nw>est-il</span> un cancer de l'endomètre ?</span></summary>",
     f"<summary>هل {NOM} سرطان في بطانة الرحم؟</summary>"),
    faq_pec(feminin=True),
    # sources
    ("<li><strong>ESMO — Uterine Sarcomas Clinical Practice Guidelines.</strong> Ce que ça change : encadre la prise en "
     "charge chirurgicale (voie abdominale privilégiée pour éviter la morcellation), les indications de chimiothérapie pour "
     "le léiomyosarcome et d'hormonothérapie pour le sarcome stromal endométrial.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية لساركومات الرحم.</strong> "
     f"{CHANGE} تؤطّر التكفّل الجراحي (تفضيل الشق البطني لتجنّب تقطيع الورم)، ودواعي العلاج الكيميائي في الساركوما "
     "العضلية الملساء، والعلاج الهرموني في ساركوما سدى بطانة الرحم.</li>"),
    ("<li><strong>NCCN — Uterine Neoplasms Clinical Practice Guidelines in Oncology.</strong> Ce que ça change : précise la "
     "place de la radiothérapie selon le sous-type, le rôle de l'immunohistochimie et la stratégie en cas de récidive.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات الممارسة السريرية لأورام الرحم.</strong> "
     f"{CHANGE} تحدّد مكانة العلاج بالأشعة حسب النوع الفرعي، ودور الكيمياء النسيجية المناعية، والاستراتيجية في حال عودة "
     "المرض.</li>"),
    ("<li><strong>ASCO — Educational Resources on Uterine Sarcomas.</strong> Ce que ça change : actualise les indications "
     "de métastasectomie pulmonaire et la stratégie de surveillance.</li>",
     "<li><strong>الجمعية الأمريكية لطب الأورام السريري (ASCO): موارد تثقيفية حول ساركومات الرحم.</strong> "
     f"{CHANGE} تحيّن دواعي استئصال النقائل الرئوية واستراتيجية المراقبة.</li>"),
    ("<li><strong>ESGO–ESTRO–ESP — Guidelines for the Management of Patients with Endometrial Carcinoma (with section on "
     "uterine sarcomas).</strong> Ce que ça change : standardise la classification FIGO 2009 et l'analyse "
     "anatomopathologique.</li>",
     "<li><strong>الجمعيات الأوروبية لأورام النساء، والعلاج بالأشعة، وعلم الأمراض "
     "(<span class=nw><bdi>ESGO–ESTRO–ESP</bdi></span>): إرشادات التكفّل بمريضات سرطان بطانة الرحم (مع فصل عن ساركومات "
     f"الرحم).</strong> {CHANGE} توحّد تصنيف الاتحاد الدولي لأمراض النساء والتوليد (FIGO 2009) والتحليل التشريحي المرضي."
     "</li>"),
    ("<li><strong>OMS / WHO Classification of Female Genital Tumours (5e édition).</strong> Ce que ça change : standardise "
     "la nomenclature des sous-types (léiomyosarcome, sarcome stromal endométrial bas/haut grade, adénosarcome) et intègre "
     "les marqueurs moléculaires.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الأعضاء التناسلية الأنثوية (الطبعة الخامسة).</strong> "
     f"{CHANGE} توحّد مصطلحات الأنواع الفرعية (الساركوما العضلية الملساء، وساركوما سدى بطانة الرحم منخفضة الدرجة أو "
     "عالية الدرجة، والساركوما الغدية) وتدمج الواسمات الجزيئية.</li>"),
]

D = {
    "Sarcomes": SARCOMES,
    "Comprendre le sarcome utérin": f"فهم {NOM}",
    "Le sarcome utérin est une tumeur rare de l'utérus. Il se développe le plus souvent dans la paroi musculaire de "
    "l'utérus, et non dans sa muqueuse comme le cancer de l'endomètre.":
        f"{NOM} ورم نادر في الرحم. يتطور في الغالب في الجدار العضلي للرحم، لا في بطانته كما هو الحال في سرطان بطانة "
        "الرحم.",
    "Un diagnostic souvent fait après l'opération": "تشخيص يُكتشف غالبًا بعد العملية",
    "Avant l'opération, un sarcome ressemble beaucoup à un fibrome, une tumeur bénigne très fréquente. C'est souvent "
    "l'analyse de l'utérus retiré qui révèle le diagnostic. Cette situation est fréquente et ne signifie pas qu'une erreur "
    "a été commise.":
        "قبل العملية، تشبه الساركوما كثيرًا الورم الليفي، وهو ورم حميد شائع جدًا. وغالبًا ما يكشف تحليلُ الرحم المستأصل "
        "التشخيصَ. وهذا الوضع شائع ولا يعني أن خطأ قد ارتُكب.",
    "Plusieurs types": "عدة أنواع",
    "Il existe plusieurs sortes de sarcomes utérins. Ils n'évoluent pas de la même façon et ne se traitent pas de la même "
    "manière. Certains sont sensibles aux hormones, ce qui permet un traitement par hormonothérapie.":
        "توجد عدة أصناف من ساركومات الرحم. لا تتطور بالطريقة نفسها ولا تُعالَج بالأسلوب نفسه. وبعضها حساس للهرمونات، "
        "مما يتيح العلاج الهرموني.",
    "IRM du bassin": "الرنين المغناطيسي للحوض",
    "Décrire la masse de l'utérus et orienter le diagnostic": "وصف كتلة الرحم وتوجيه التشخيص",
    "Analyse de l'utérus retiré": "تحليل الرحم المستأصل",
    "Confirmer le sarcome et préciser son type": "تأكيد الساركوما وتحديد نوعها",
    "Scanner du thorax, de l'abdomen et du bassin": "سكانير الصدر والبطن والحوض",
    "Vérifier l'absence d'atteinte ailleurs, notamment aux poumons": "التحقق من عدم وجود إصابة في مواضع أخرى، لا سيما الرئتين",
    "Relecture par un spécialiste des sarcomes": "إعادة القراءة من قِبل مختص في الساركومات",
    "Confirmer le type exact, car le traitement en dépend": "تأكيد النوع بدقة، لأن العلاج يتوقف عليه",
    "La chirurgie": "الجراحة",
    "Elle retire l'utérus, et souvent les ovaires selon l'âge et le type de sarcome. Elle se fait de préférence par une "
    "incision classique, pour retirer la tumeur en un seul bloc. Si le diagnostic a été fait après une première "
    "opération, un complément de chirurgie est parfois discuté.":
        "تستأصل الرحم، وغالبًا المبيضين حسب السن ونوع الساركوما. ويُفضَّل أن تُجرى عبر شق تقليدي، لاستئصال الورم كتلة واحدة. "
        "وإذا كان التشخيص قد تم بعد عملية أولى، فقد تُناقَش جراحة تكميلية أحيانًا.",
    "Les traitements complémentaires": "العلاجات التكميلية",
    "Quand la maladie s'est étendue": "حين يكون المرض قد امتد",
    "On vient de vous annoncer un sarcome utérin ?": f"أُخبرتِ للتو بإصابتك بـ{NOM}؟",
    "Parce qu'il ressemble beaucoup à un fibrome bénin, à l'échographie comme à l'IRM. C'est l'analyse de l'utérus retiré "
    "qui permet de faire la différence.":
        "لأنها تشبه كثيرًا الورم الليفي الحميد، في التصوير بالصدى كما في الرنين المغناطيسي. وتحليل الرحم المستأصل هو ما "
        "يتيح التمييز بينهما.",
    "Si les ovaires sont retirés avant la ménopause, oui. Votre médecin vous explique les conséquences et les solutions "
    "possibles.":
        "إذا استُؤصل المبيضان قبل سن اليأس، نعم. ويشرح لك طبيبك العواقب والحلول الممكنة.",
    "Seulement si une chimiothérapie est nécessaire, et de façon temporaire. La chirurgie, l'hormonothérapie et la "
    "radiothérapie ne font pas tomber les cheveux.":
        "فقط إذا كان العلاج الكيميائي ضروريًا، وبشكل مؤقت. فالجراحة والعلاج الهرموني والعلاج بالأشعة لا تُسقط الشعر.",
    "Oui. Des examens réguliers, notamment un scanner, permettent de détecter tôt une éventuelle récidive.":
        "نعم. فالفحوصات المنتظمة، ولا سيما السكانير، تتيح الكشف المبكر عن عودة محتملة للمرض.",
    "Quels sont les signes d'un sarcome utérin ?": f"ما علامات {NOM}؟",
    "Des saignements anormaux, surtout après la ménopause, un utérus qui grossit rapidement, des douleurs ou une masse "
    "dans le bas-ventre. Ces signes ressemblent à ceux d'un fibrome.":
        "نزيف غير طبيعي، خاصة بعد سن اليأس، ورحم يكبر بسرعة، وآلام أو كتلة في أسفل البطن. وتشبه هذه العلامات علامات "
        "الورم الليفي.",
    "L'IRM peut orienter, mais la différence est souvent difficile à faire avant l'opération. C'est l'analyse de l'utérus "
    "retiré qui confirme le diagnostic.":
        "يمكن للرنين المغناطيسي أن يوجّه التشخيص، لكن التمييز يكون غالبًا صعبًا قبل العملية. وتحليل الرحم المستأصل هو ما "
        "يؤكد التشخيص.",
    "Quel est le traitement principal ?": "ما العلاج الرئيسي؟",
    "La chirurgie. Selon le type de sarcome, elle peut être complétée par une hormonothérapie, une chimiothérapie ou une "
    "radiothérapie.":
        "الجراحة. وحسب نوع الساركوما، يمكن استكمالها بعلاج هرموني، أو علاج كيميائي، أو علاج بالأشعة.",
    "Pourquoi faire relire l'analyse par un spécialiste ?": "لماذا أطلب إعادة قراءة التحليل من قِبل مختص؟",
    "Parce que les sarcomes sont rares et de plusieurs types, et que le traitement dépend du type exact.":
        "لأن الساركومات نادرة ومتعددة الأنواع، ولأن العلاج يتوقف على النوع بدقة.",
    "Non. Il naît du muscle ou du tissu de soutien de l'utérus, alors que le cancer de l'endomètre naît de sa muqueuse. "
    "Leurs traitements sont différents.":
        "لا. فهي تنشأ من عضلة الرحم أو من نسيجه الداعم، بينما ينشأ سرطان بطانة الرحم من بطانته. وعلاجاتهما مختلفة.",
    "sarcome utérin": NOM,
    "sarcome qui se développe dans le muscle ou le tissu de soutien de l'utérus":
        "ساركوما تتطور في عضلة الرحم أو في نسيجه الداعم",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", SARCOMES, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(
             NOM, ["الساركوما العضلية الملساء الرحمية", "ساركوما سدى بطانة الرحم", "سركوما الرحم"],
             possibleTreatment=["استئصال الرحم الكلي مع استئصال الملحقات أو دونه",
                                "العلاج بالأشعة الخارجي المعدَّل الشدة (دواعٍ محددة)",
                                "العلاج الكيميائي (الأشكال عالية الدرجة أو النقيلية)",
                                "العلاج الهرموني (ساركوما سدى بطانة الرحم منخفضة الدرجة)",
                                "استئصال النقائل الرئوية القابلة للاستئصال"],
             typicalTest=["الرنين المغناطيسي للحوض",
                          "سكانير الصدر والبطن والحوض",
                          "التحليل التشريحي المرضي مع تحديد النوع الفرعي",
                          "الكيمياء النسيجية المناعية والتحليل الجزيئي",
                          "مستقبلات الهرمونات (الإستروجين والبروجسترون)"])})
