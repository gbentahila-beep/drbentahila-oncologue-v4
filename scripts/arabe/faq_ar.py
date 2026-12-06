#!/usr/bin/env python3
"""Page arabe « FAQ » (ar/faq-casablanca.html).

Usage : python3 scripts/arabe/faq_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige  # noqa: E402
from moteur import TEL, mois, page  # noqa: E402

SLUG = "faq-casablanca"
DATE = "2026-12-05"
NOM = "الأسئلة الشائعة"
TITRE = f"{NOM} في طب الأورام والعلاج بالأشعة بالدار البيضاء | د. غيثة بنتهيلة"
DESCRIPTION = ("الأسئلة الشائعة في طب الأورام بالدار البيضاء: الاستشارة، والعلاج بالأشعة، والعلاج الكيميائي، والحياة "
               "اليومية، والتكفّل والمرض المزمن طويل الأمد، والحالات المستعجلة.")


def q(fr, ar):
    """Résumé à <span class=q> : le français exact (avec ses <span class=nw>) devient une question arabe simple."""
    return (f"<summary><span class=q>{fr}</span></summary>", f"<summary>{ar}</summary>")


T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › FAQ</nav>',
     f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › {NOM}</nav>'),
    ('<h1 class="pg-h1">Questions fréquentes en oncologie et radiothérapie</h1>',
     f'<h1 class="pg-h1">{NOM} في طب الأورام والعلاج بالأشعة</h1>'),
    ('alt="FAQ oncologie radiothérapie à Casablanca par Dr Rita Bentahila"',
     'alt="الأسئلة الشائعة في طب الأورام والعلاج بالأشعة بالدار البيضاء، الدكتورة غيثة بنتهيلة"'),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle prescrit et suit la "
     "radiothérapie et les traitements médicaux du cancer (chimiothérapie, immunothérapie, thérapies ciblées, "
     "hormonothérapie), à l'Hôpital Universitaire International Cheikh Khalifa et à l'Hôpital Général de Casablanca "
     "(Sidi Bernoussi).</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تصف العلاج "
     "بالأشعة والعلاجات الدوائية للسرطان وتتابعها (العلاج الكيميائي، والعلاج المناعي، والعلاجات الموجّهة، والعلاج "
     "الهرموني)، في المستشفى الجامعي الدولي الشيخ خليفة والمستشفى العام بالدار البيضاء (سيدي البرنوصي).</p>"),
    # consultation
    q("<span class=nw>Qu'est-ce</span> qu'un oncologue-radiothérapeute ?", "من هو طبيب الأورام والعلاج بالأشعة؟"),
    ("Les cancers de l'adulte : sein, gynécologiques, prostate et urologiques, poumon, ORL, digestifs, tumeurs cérébrales, "
     'sarcomes et métastases. Voir <a href="cancers-casablanca">tous les cancers</a>.',
     "سرطانات البالغين: الثدي، والسرطانات النسائية، والبروستاتا والمسالك البولية، والرئة، والأنف والأذن والحنجرة، "
     'والجهاز الهضمي، وأورام الدماغ، والساركومات، والنقائل. اطّلع على <a href="cancers-casablanca">جميع السرطانات</a>.'),
    q("Les enfants <span class=nw>sont-ils</span> pris en charge ?", "هل يُتكفَّل بالأطفال؟"),
    q("Comment prendre <span class=nw>rendez-vous</span> ?", "كيف أحجز موعدًا؟"),
    ('Par téléphone ou WhatsApp au +212 7 82 42 68 08, par e-mail ou via la <a href="contact">page contact</a>. Une '
     "consultation rapide est proposée en cas de diagnostic récent.",
     f'عبر الهاتف أو واتساب على الرقم {TEL}، أو عبر البريد الإلكتروني، أو من خلال <a href="contact">صفحة الاتصال</a>. '
     "وتُقترح استشارة سريعة في حال تشخيص حديث."),
    q("Que <span class=nw>faut-il</span> apporter à la première consultation ?", "ماذا يجب أن أُحضر إلى الاستشارة الأولى؟"),
    q("Une téléconsultation <span class=nw>est-elle</span> possible ?", "هل الاستشارة عن بُعد ممكنة؟"),
    q("<span class=nw>Peut-on</span> demander un deuxième avis ?", "هل يمكن طلب رأي طبي ثانٍ؟"),
    ('Oui, c\'est un droit. Voir <a href="second-avis-cancer-maroc">le deuxième avis</a>.',
     'نعم، هذا حق. اطّلع على <a href="second-avis-cancer-maroc">الرأي الطبي الثاني</a>.'),
    # radiothérapie
    q("<span class=nw>Qu'est-ce</span> que la radiothérapie ?", "ما هو العلاج بالأشعة؟"),
    ("Un traitement qui utilise des rayons dirigés avec précision sur la tumeur, en protégeant au mieux les organes "
     'voisins. Voir <a href="radiotherapie-cancer-casablanca">la radiothérapie</a>.',
     "علاج يستعمل أشعة موجَّهة بدقة نحو الورم، مع حماية الأعضاء المجاورة قدر الإمكان. اطّلع على "
     '<a href="radiotherapie-cancer-casablanca">العلاج بالأشعة</a>.'),
    q("<span class=nw>Est-ce</span> douloureux ?", "هل هو مؤلم؟"),
    q("<span class=nw>Suis-je</span> radioactif après une séance ?", "هل أصبح مشعًّا بعد الجلسة؟"),
    ('La <a href="radiotherapie-externe-casablanca">radiothérapie externe</a>, la '
     '<a href="radiotherapie-stereotaxique-sbrt-casablanca">radiothérapie stéréotaxique</a>, la '
     '<a href="radiotherapie-igrt-casablanca">radiothérapie guidée par l\'image</a> et la '
     '<a href="curietherapie-casablanca">curiethérapie</a>. Le choix dépend du cancer.',
     '<a href="radiotherapie-externe-casablanca">العلاج بالأشعة الخارجية</a>، و'
     '<a href="radiotherapie-stereotaxique-sbrt-casablanca">العلاج بالأشعة التجسيمي</a>، و'
     '<a href="radiotherapie-igrt-casablanca">العلاج بالأشعة الموجَّه بالصور</a>، و'
     '<a href="curietherapie-casablanca">العلاج الإشعاعي الموضعي</a>. ويتوقف الاختيار على نوع السرطان.'),
    q("La radiothérapie <span class=nw>fait-elle</span> tomber les cheveux ?", "هل يُسقط العلاج بالأشعة الشعر؟"),
    ('Surtout de la fatigue et une rougeur de la peau, selon la zone. Voir <a href="effets-secondaires-radiotherapie-'
     'casablanca">les effets secondaires de la radiothérapie</a>.',
     'خاصة التعب واحمرار الجلد، حسب المنطقة. اطّلع على <a href="effets-secondaires-radiotherapie-casablanca">الآثار '
     "الجانبية للعلاج بالأشعة</a>."),
    q("La radiothérapie <span class=nw>peut-elle</span> soulager ?", "هل يمكن للعلاج بالأشعة أن يخفّف الأعراض؟"),
    # traitements médicaux
    ("La chimiothérapie détruit les cellules qui se multiplient vite ; l'immunothérapie aide le système immunitaire à "
     "attaquer le cancer ; la thérapie ciblée bloque une anomalie précise de la tumeur ; l'hormonothérapie bloque les "
     "hormones qui stimulent certains cancers. Voir <a href=\"traitements-medicaux-cancer-casablanca\">les traitements "
     "médicaux</a>.",
     "العلاج الكيميائي يدمّر الخلايا التي تتكاثر بسرعة؛ والعلاج المناعي يساعد جهاز المناعة على مهاجمة السرطان؛ "
     "والعلاج الموجَّه يوقف خللًا محددًا في الورم؛ والعلاج الهرموني يوقف الهرمونات التي تحفّز بعض السرطانات. اطّلع على "
     '<a href="traitements-medicaux-cancer-casablanca">العلاجات الدوائية</a>.'),
    ("Le plus souvent en perfusion en hôpital de jour, sans dormir à l'hôpital, parfois en comprimés. Voir "
     '<a href="chimiotherapie-casablanca">la chimiothérapie</a>.',
     "في الغالب بالتسريب الوريدي في مستشفى النهار، دون مبيت في المستشفى، وأحيانًا على شكل أقراص. اطّلع على "
     '<a href="chimiotherapie-casablanca">العلاج الكيميائي</a>.'),
    q("<span class=nw>Vais-je</span> perdre mes cheveux ?", "هل سأفقد شعري؟"),
    ("Ils dépendent du traitement : fatigue, nausées, baisse des globules pour la chimiothérapie, effets différents pour "
     'les autres. Voir <a href="effets-secondaires-chimiotherapie-casablanca">les effets secondaires de la chimiothérapie'
     "</a>.",
     "تتوقف على العلاج: التعب، والغثيان، وانخفاض الكريات بالنسبة للعلاج الكيميائي، وآثار مختلفة بالنسبة للعلاجات "
     'الأخرى. اطّلع على <a href="effets-secondaires-chimiotherapie-casablanca">الآثار الجانبية للعلاج الكيميائي</a>.'),
    ("La radiothérapie traite une zone précise ; la chimiothérapie agit dans tout le corps. Voir "
     '<a href="radiotherapie-vs-chimiotherapie-casablanca">la différence entre les deux</a>.',
     "العلاج بالأشعة يعالج منطقة محددة؛ والعلاج الكيميائي يعمل في الجسم كله. اطّلع على "
     '<a href="radiotherapie-vs-chimiotherapie-casablanca">الفرق بينهما</a>.'),
    # vie quotidienne
    q("<span class=nw>Puis-je</span> continuer à travailler ?", "هل يمكنني مواصلة العمل؟"),
    ('Souvent oui, avec des aménagements. Voir <a href="travailler-pendant-radiotherapie-casablanca">pendant la '
     'radiothérapie</a> et <a href="travailler-pendant-chimiotherapie-casablanca">pendant la chimiothérapie</a>.',
     'غالبًا نعم، مع بعض التعديلات. اطّلع على <a href="travailler-pendant-radiotherapie-casablanca">العمل خلال العلاج '
     'بالأشعة</a> و<a href="travailler-pendant-chimiotherapie-casablanca">العمل خلال العلاج الكيميائي</a>.'),
    q("<span class=nw>Puis-je</span> faire du sport ?", "هل يمكنني ممارسة الرياضة؟"),
    q("<span class=nw>Faut-il</span> suivre un régime ?", "هل يجب اتباع حمية؟"),
    ('Non, sauf adaptations selon la zone traitée. Voir <a href="radiotherapie-alimentation-casablanca">l\'alimentation '
     "pendant les traitements</a>.",
     'لا، باستثناء بعض التعديلات حسب المنطقة المعالَجة. اطّلع على <a href="radiotherapie-alimentation-casablanca">التغذية '
     "خلال العلاجات</a>."),
    q("<span class=nw>Puis-je</span> voyager ?", "هل يمكنني السفر؟"),
    ("Bouger un peu chaque jour, dormir régulièrement et bien manger. Voir "
     '<a href="fatigue-radiotherapie-conseils-casablanca">nos conseils contre la fatigue</a>.',
     "التحرك قليلًا كل يوم، والنوم بانتظام، والأكل الجيد. اطّلع على "
     '<a href="fatigue-radiotherapie-conseils-casablanca">نصائحنا لمواجهة التعب</a>.'),
    # prise en charge
    q("Le cancer <span class=nw>est-il</span> reconnu en ALD au Maroc ?",
      "هل يُعترف بالسرطان كمرض مزمن طويل الأمد في المغرب؟"),
    ("La radiothérapie et la chimiothérapie sont prises en charge après accord préalable, sans avance de frais, avec un "
     "taux qui dépend de votre caisse (CNSS, qui gère l'AMO, CNOPS, FAR, mutuelle ou assurance privée). En radiothérapie "
     "externe, la technique VMAT peut entraîner un supplément (parfois remboursé par les mutuelles privées ou "
     "complémentaires), et certains médicaments ne sont pas couverts. Voir <a href=\"radiotherapie-prix-maroc-casablanca\">"
     'la radiothérapie</a> et <a href="prix-chimiotherapie-casablanca-maroc">la chimiothérapie</a>.',
     "يُتكفَّل بالعلاج بالأشعة والعلاج الكيميائي بعد الموافقة المسبقة، دون دفع مسبق للمصاريف، بنسبة تتوقف على صندوقك "
     "(الصندوق الوطني للضمان الاجتماعي الذي يدبّر التأمين الإجباري عن المرض، أو الصندوق الوطني لمنظمات الاحتياط "
     "الاجتماعي، أو القوات المسلحة الملكية، أو التعاضدية، أو التأمين الخاص). وفي العلاج بالأشعة الخارجي، قد تستلزم تقنية "
     "VMAT مبلغًا إضافيًا (تسترجعه أحيانًا التعاضديات الخاصة أو التكميلية)، وبعض الأدوية غير مغطّاة. اطّلع على "
     '<a href="radiotherapie-prix-maroc-casablanca">تكلفة العلاج بالأشعة</a> و<a href="prix-chimiotherapie-casablanca-'
     'maroc">تكلفة العلاج الكيميائي</a>.'),
    q("L'immunothérapie <span class=nw>est-elle</span> prise en charge ?", "هل يُتكفَّل بالعلاج المناعي؟"),
    q("Y <span class=nw>a-t-il</span> des frais en plus ?", "هل هناك مصاريف إضافية؟"),
    # urgences
    ("À l'Hôpital Universitaire International Cheikh Khalifa (Casa Oum Rabii, Avenue Mohamed Taieb Naciri, Hay Hassani) "
     "et à l'Hôpital Général de Casablanca (boulevard du Maghreb Arabe, Sidi Bernoussi). Voir la "
     '<a href="contact">page contact</a>.',
     "في المستشفى الجامعي الدولي الشيخ خليفة (كازا أم الربيع، شارع محمد الطيب الناصري، الحي الحسني) والمستشفى العام "
     'بالدار البيضاء (شارع المغرب العربي، سيدي البرنوصي). اطّلع على <a href="contact">صفحة الاتصال</a>.'),
    ("<dfn>ALD</dfn>", "<dfn>المرض المزمن طويل الأمد (<bdi>ALD</bdi>)</dfn>"),
    ("<dfn>AMO</dfn>", "<dfn>التأمين الإجباري عن المرض (<bdi>AMO</bdi>)</dfn>"),
    ("<dfn>ANAM</dfn>", "<dfn>الوكالة الوطنية للتأمين الصحي (<bdi>ANAM</bdi>)</dfn>"),
]

D = {
    "FAQ oncologie radiothérapie": "أسئلة شائعة في طب الأورام والعلاج بالأشعة",
    "Cette page rassemble les questions les plus souvent posées en consultation. Les réponses sont volontairement "
    "courtes : chaque sujet est détaillé dans une page dédiée. Elles ne remplacent pas l'avis de votre médecin, qui tient "
    "compte de votre situation.":
        "تجمع هذه الصفحة الأسئلة الأكثر طرحًا في الاستشارة. والأجوبة قصيرة عن قصد: فكل موضوع مفصّل في صفحة خاصة به. وهي لا "
        "تعوّض رأي طبيبك، الذي يأخذ حالتك بعين الاعتبار.",
    "Le médecin qui répond à ces questions": "الطبيبة التي تجيب عن هذه الأسئلة",
    "La consultation": "الاستشارة",
    "Un médecin spécialiste du cancer. Le Dr Bentahila prescrit et suit à la fois la radiothérapie et les traitements "
    "médicaux du cancer, en lien avec votre chirurgien et vos autres médecins.":
        "طبيب مختص في السرطان. وتصف الدكتورة بنتهيلة العلاج بالأشعة والعلاجات الدوائية للسرطان معًا وتتابعها، بالتنسيق مع "
        "جرّاحك وأطبائك الآخرين.",
    "Quels cancers sont pris en charge ?": "ما السرطانات التي يُتكفَّل بها؟",
    "Non. Les consultations concernent les adultes ; les enfants sont orientés vers des centres pédiatriques.":
        "لا. الاستشارات تخص البالغين؛ ويُوجَّه الأطفال إلى مراكز طب الأطفال.",
    "Les comptes rendus de biopsie (anatomopathologie), d'opération et d'imagerie, les images sur CD ou clé USB, les "
    "prises de sang récentes, vos ordonnances, votre carte d'assurance et une pièce d'identité.":
        "تقارير الخزعة (التشريح المرضي)، والعملية، والتصوير، والصور على قرص مدمج أو مفتاح USB، وتحاليل الدم الحديثة، "
        "ووصفاتك الطبية، وبطاقة التأمين، ووثيقة الهوية.",
    "Combien de temps dure la première consultation ?": "كم تدوم الاستشارة الأولى؟",
    "Environ 30 minutes, parfois plus, pour relire le dossier, vous examiner et répondre à vos questions.":
        "نحو 30 دقيقة، وأحيانًا أكثر، لإعادة قراءة الملف، وفحصك، والإجابة عن أسئلتك.",
    "Aucun avis n'est donné à distance : la consultation a lieu à Casablanca. Le secrétariat vous aide à organiser le "
    "rendez-vous et vous indique les documents à apporter.":
        "لا يُقدَّم أي رأي عن بُعد: فالاستشارة تجري بالدار البيضاء. وتساعدك الكتابة على تنظيم الموعد وتخبرك بالوثائق التي "
        "يجب إحضارها.",
    "La radiothérapie": "العلاج بالأشعة",
    "Non. Les séances sont indolores et durent en général 15 à 30 minutes.":
        "لا. فالجلسات غير مؤلمة وتدوم عمومًا من 15 إلى 30 دقيقة.",
    "Non, avec la radiothérapie externe : vous pouvez être en contact avec vos proches, y compris les enfants et les "
    "femmes enceintes. Des consignes simples sont données seulement après une curiethérapie par grains permanents de la "
    "prostate.":
        "لا، مع العلاج بالأشعة الخارجية: يمكنك مخالطة أقاربك، بمن فيهم الأطفال والنساء الحوامل. ولا تُعطى تعليمات بسيطة إلا "
        "بعد العلاج الإشعاعي الموضعي للبروستاتا بالحبيبات الدائمة.",
    "Quelles techniques existent ?": "ما التقنيات المتوفرة؟",
    "Combien de temps entre la consultation et le début ?": "كم من الوقت بين الاستشارة وبداية العلاج؟",
    "En général quelques jours à une ou deux semaines, le temps du scanner de préparation, du calcul du traitement et de "
    "l'accord de prise en charge. En cas d'urgence, le traitement peut commencer plus vite.":
        "عمومًا من بضعة أيام إلى أسبوع أو أسبوعين، وهو الوقت اللازم لسكانير التحضير، وحساب العلاج، والحصول على موافقة "
        "التكفّل. وفي الحالات المستعجلة، يمكن أن يبدأ العلاج بسرعة أكبر.",
    "Seulement si la tête est traitée, et sur la zone traitée.": "فقط إذا عولج الرأس، وفي المنطقة المعالَجة.",
    "Quels sont les effets secondaires ?": "ما الآثار الجانبية؟",
    "Oui. Elle soulage souvent une douleur liée à une métastase osseuse, ou un saignement, en peu de séances.":
        "نعم. فهو يخفّف غالبًا الألم المرتبط بنقيلة عظمية، أو النزيف، في حصص قليلة.",
    "Chimiothérapie et autres traitements médicaux": "العلاج الكيميائي والعلاجات الدوائية الأخرى",
    "Quelle différence entre chimiothérapie, immunothérapie, thérapie ciblée et hormonothérapie ?":
        "ما الفرق بين العلاج الكيميائي، والعلاج المناعي، والعلاج الموجَّه، والعلاج الهرموني؟",
    "Comment se passe une chimiothérapie ?": "كيف يجري العلاج الكيميائي؟",
    "Cela dépend des médicaments. Quand ils tombent, ils repoussent quelques mois après la fin du traitement.":
        "يتوقف ذلك على الأدوية. وحين يتساقط الشعر، يعود إلى النمو بعد بضعة أشهر من نهاية العلاج.",
    "Radiothérapie ou chimiothérapie : quelle différence ?": "العلاج بالأشعة أم العلاج الكيميائي: ما الفرق؟",
    "La vie pendant le traitement": "الحياة خلال العلاج",
    "Oui, une activité physique douce et régulière est recommandée : elle réduit la fatigue.":
        "نعم، يُنصح بنشاط بدني خفيف ومنتظم: فهو يقلّل التعب.",
    "Et la vie intime ?": "وماذا عن الحياة الحميمية؟",
    "Elle est le plus souvent possible. Une contraception est nécessaire pendant les traitements. Parlez de vos questions "
    "en consultation : des solutions existent.":
        "هي ممكنة في أغلب الأحيان. ومنع الحمل ضروري خلال العلاجات. وتحدّث عن أسئلتك في الاستشارة: فالحلول موجودة.",
    "Les courts déplacements sont souvent possibles, mais il ne faut pas interrompre la radiothérapie. Parlez-en avant.":
        "التنقلات القصيرة ممكنة غالبًا، لكن لا ينبغي قطع العلاج بالأشعة. وتحدّث في الأمر مسبقًا.",
    "Comment gérer la fatigue ?": "كيف أتعامل مع التعب؟",
    "La prise en charge financière": "التكفّل المالي",
    "Oui, le cancer peut être reconnu en affection de longue durée (ALD). Ce n'est pas automatique : la demande se fait "
    "auprès de votre caisse, avec un dossier rempli par votre médecin. L'ALD réduit fortement la part restant à votre "
    "charge ; le pourcentage dépend de votre caisse, mutuelle ou assurance. Le secrétariat vous aide dans les démarches.":
        "نعم، يمكن الاعتراف بالسرطان كمرض مزمن طويل الأمد. وهذا ليس تلقائيًا: يُقدَّم الطلب إلى صندوقك، بملف يملؤه طبيبك. "
        "ويقلّل هذا الاعتراف بشكل كبير الجزء المتبقي على عاتقك؛ وتتوقف النسبة على صندوقك أو تعاضديتك أو تأمينك. وتساعدك "
        "الكتابة في الإجراءات.",
    "Que couvrent la CNSS, l'AMO, la CNOPS, les mutuelles et les assurances ?":
        "ماذا يغطي الضمان الاجتماعي، والتأمين الإجباري عن المرض، والصندوق الوطني لمنظمات الاحتياط الاجتماعي، والتعاضديات، "
        "والتأمينات؟",
    "Et les mutuelles et assurances privées ?": "وماذا عن التعاضديات والتأمينات الخاصة؟",
    "Elles prennent aussi en charge les soins, après accord préalable pour les traitements, avec un reste à charge qui "
    "dépend de votre contrat. Une mutuelle complémentaire peut rembourser ce reste à charge : vérifiez auprès de votre "
    "assureur.":
        "تتكفّل هي أيضًا بالعلاجات، بعد الموافقة المسبقة، مع جزء متبقٍّ على عاتقك يتوقف على عقدك. ويمكن لتعاضدية تكميلية أن "
        "تسترجع هذا الجزء: تحقّق من ذلك لدى مؤمّنك.",
    "Non, elle n'est pas prise en charge par les caisses. Une demande peut être faite auprès de l'ANAM, dont la réponse "
    "peut prendre plusieurs mois. Un autre traitement peut être commencé en attendant.":
        "لا، لا تتكفّل به الصناديق. ويمكن تقديم طلب إلى الوكالة الوطنية للتأمين الصحي، وقد يستغرق ردّها عدة أشهر. ويمكن "
        "بدء علاج آخر في انتظار ذلك.",
    "Selon l'établissement, un complément peut être demandé pour certaines techniques de radiothérapie. Il vous est "
    "indiqué avant le début du traitement.":
        "حسب المؤسسة، قد يُطلب مبلغ تكميلي لبعض تقنيات العلاج بالأشعة. ويُبلَّغ لك قبل بداية العلاج.",
    "Urgences": "الحالات المستعجلة",
    "Quand consulter en urgence ?": "متى يجب الاستشارة بشكل مستعجل؟",
    "En cas de fièvre à 38 °C ou plus pendant une chimiothérapie ou une immunothérapie, de douleur intense, de saignement "
    "important, d'essoufflement nouveau, de faiblesse ou d'engourdissement des jambes, de troubles de la parole ou de la "
    "vue. Rendez-vous aux urgences sans attendre.":
        "في حال حمّى بدرجة 38 مئوية أو أكثر خلال العلاج الكيميائي أو المناعي، أو ألم شديد، أو نزيف مهم، أو ضيق تنفس جديد، "
        "أو ضعف أو تنميل في الساقين، أو اضطرابات في الكلام أو الرؤية. توجّه إلى المستعجلات دون انتظار.",
    "Comment joindre le secrétariat en dehors des heures d'ouverture ?": "كيف أتواصل مع الكتابة خارج أوقات العمل؟",
    "Par e-mail ou via le formulaire de contact : la réponse arrive dès la réouverture. Pour une urgence, rendez-vous aux "
    "urgences de l'hôpital le plus proche.":
        "عبر البريد الإلكتروني أو استمارة الاتصال: يصل الرد فور إعادة الفتح. وفي الحالات المستعجلة، توجّه إلى مستعجلات "
        "أقرب مستشفى.",
    "Où consulter à Casablanca ?": "أين أستشير بالدار البيضاء؟",
    "Lexique : les mots techniques expliqués": "معجم: شرح المصطلحات التقنية",
    "Affection de longue durée — reconnaissance, à demander à votre caisse, qui réduit la part des frais restant à votre "
    "charge":
        "اعتراف يُطلب من صندوقك، يقلّل الجزء المتبقي على عاتقك من المصاريف",
    "Assurance maladie obligatoire — couverture de base gérée par votre caisse (CNSS ou CNOPS)":
        "التغطية الأساسية التي يدبّرها صندوقك (الضمان الاجتماعي أو الصندوق الوطني لمنظمات الاحتياط الاجتماعي)",
    "Agence Nationale de l'Assurance Maladie — examine les demandes spécifiques (immunothérapie notamment)":
        "تدرس الطلبات الخاصة (لا سيما العلاج المناعي)",
    "Curiethérapie": "العلاج الإشعاعي الموضعي",
    "Radiothérapie « de l'intérieur » : source radioactive au contact ou dans la tumeur (synonyme : brachythérapie)":
        "علاج بالأشعة «من الداخل»: مصدر مشعّ يوضع ملاصقًا للورم أو داخله (ويسمّى أيضًا المعالجة الكثبية)",
    "Accord préalable": "الموافقة المسبقة",
    "Procédure administrative à effectuer auprès de la caisse/mutuelle avant le démarrage du traitement":
        "إجراء إداري يُنجَز لدى الصندوق أو التعاضدية قبل بدء العلاج",
    "Site principal": "الموقع الرئيسي",
    "Profil": "الملف التعريفي",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
