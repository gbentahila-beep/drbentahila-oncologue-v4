#!/usr/bin/env python3
"""Page arabe « Chimiothérapie » (ar/chimiotherapie-casablanca.html).

Usage : python3 scripts/arabe/chimiotherapie_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige, therapie  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "chimiotherapie-casablanca"
DATE = "2026-12-05"
TITRE = "العلاج الكيميائي بالدار البيضاء: دليل المريض | د. بنتهيلة"
DESCRIPTION = ("العلاج الكيميائي بالدار البيضاء: كيف يعمل، ومراحل الجلسات، والآثار الجانبية، والتكفّل من طرف الصناديق "
               "(CNSS أو CNOPS) والتعاضديات والتأمينات الخاصة. د. غيثة بنتهيلة.")
LEAD = ("العلاج الكيميائي بالدار البيضاء: كيف يعمل، ومراحل الجلسات، والآثار الجانبية، والتكفّل من طرف الصناديق "
        "(CNSS أو CNOPS) والتعاضديات والتأمينات الخاصة.")

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="traitements-cancer-casablanca">Traitements</a> › '
     'Chimiothérapie</nav>',
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="traitements-cancer-casablanca">العلاجات</a> › '
     'العلاج الكيميائي</nav>'),
    ('<h1 class="pg-h1">Chimiothérapie à Casablanca : guide patient et prise en charge globale</h1>',
     '<h1 class="pg-h1">العلاج الكيميائي بالدار البيضاء: دليل المريض والتكفّل الشامل</h1>'),
    ('<p class="pg-lead">Chimiothérapie à Casablanca : comment elle fonctionne, déroulement des séances, effets secondaires et '
     'prise en charge CNSS, AMO, CNOPS, mutuelles et assurances privées.</p>', f'<p class="pg-lead">{LEAD}</p>'),
    ('alt="Chimiothérapie à Casablanca par Dr Rita Bentahila"', 'alt="العلاج الكيميائي بالدار البيضاء مع د. غيثة بنتهيلة"'),
    ("<strong>Une règle à retenir :</strong>", "<strong>قاعدة يجب تذكّرها:</strong>"),
    ("<h3>Par cycles</h3>", "<h3>على شكل دورات</h3>"),
    ("<p>Le traitement est donné par <strong>cycles</strong> : une séance, puis une période de repos de quelques jours à "
     "quelques semaines, pour laisser les cellules saines récupérer. Le nombre de cycles dépend du cancer et de votre "
     "situation.</p>",
     "<p>يُعطى العلاج على شكل <strong>دورات</strong>: جلسة، ثم فترة راحة تتراوح بين بضعة أيام وبضعة أسابيع، لتمنح "
     "الخلايا السليمة وقتًا للتعافي. ويتوقف عدد الدورات على نوع السرطان وعلى وضعيتك.</p>"),
    ("<h3>Perfusion ou comprimés</h3>", "<h3>التسريب الوريدي أو الأقراص</h3>"),
    ("<p>La chimiothérapie se donne le plus souvent par perfusion. Pour protéger les veines des bras, un petit boîtier peut "
     "être placé sous la peau, sous la clavicule : la <strong>chambre implantable</strong>. Il est posé sous anesthésie "
     "locale et retiré à la fin du traitement. Certaines chimiothérapies se prennent en comprimés, à la maison.</p>",
     "<p>يُعطى العلاج الكيميائي في أغلب الأحيان بالتسريب الوريدي. ولحماية أوردة الذراعين، يمكن وضع جهاز صغير تحت "
     "الجلد، أسفل عظم الترقوة: إنها <strong>الحجرة القابلة للزرع</strong>. وتُوضع تحت تخدير موضعي وتُزال في نهاية "
     "العلاج. وبعض أنواع العلاج الكيميائي تؤخذ على شكل أقراص في المنزل.</p>"),
    ('data-label="Moment"', 'data-label="التوقيت"'),
    ('data-label="Objectif"', 'data-label="الهدف"'),
    ('data-label="Effet"', 'data-label="الأثر"'),
    ('<p>Elle peut être associée à d\'autres traitements médicaux : <a href="immunotherapie-casablanca">immunothérapie</a>, '
     '<a href="therapies-ciblees-casablanca">thérapie ciblée</a> ou <a href="hormonotherapie-casablanca">hormonothérapie</a>. '
     "Le choix dépend du type de cancer, de son stade et de votre état de santé. Il vous est expliqué en consultation. Voir "
     'aussi <a href="chimiotherapie-adjuvante-neoadjuvante-palliative">chimiothérapie adjuvante, néoadjuvante, palliative : '
     "quelles différences ?</a></p>",
     '<p>ويمكن الجمع بينه وبين علاجات دوائية أخرى: <a href="immunotherapie-casablanca">العلاج المناعي</a>، أو <a '
     'href="therapies-ciblees-casablanca">العلاج الموجّه</a>، أو <a href="hormonotherapie-casablanca">العلاج الهرموني</a>. '
     "ويتوقف الاختيار على نوع السرطان ومرحلته وحالتك الصحية، ويُشرح لك خلال الاستشارة. اطّلع أيضًا على <a "
     'href="chimiotherapie-adjuvante-neoadjuvante-palliative">العلاج الكيميائي المساعد والمُمهِّد والتلطيفي: ما '
     "الفرق؟</a></p>"),
    ("<li><strong>Avant de commencer</strong> : prise de sang, parfois examen du cœur, contrôle dentaire. Si vous êtes jeune, "
     "une <strong>préservation de la fertilité</strong> peut être proposée : il faut en parler dès le début, avant le "
     "premier cycle.</li>",
     "<li><strong>قبل البدء</strong>: تحليل دم، وأحيانًا فحص للقلب، ومراقبة الأسنان. وإذا كنت شابًا، يمكن اقتراح "
     "<strong>الحفاظ على الخصوبة</strong>: يجب الحديث عن ذلك منذ البداية، قبل الدورة الأولى.</li>"),
    ("<li><strong>Le jour de la séance</strong> : vous venez en hôpital de jour. Une prise de sang récente est vérifiée, des "
     "médicaments contre les nausées sont donnés, puis la perfusion est faite. Elle dure de quelques minutes à quelques "
     "heures. Vous rentrez chez vous le soir.</li>",
     "<li><strong>يوم الجلسة</strong>: تأتي إلى مستشفى النهار. يُتحقق من تحليل دم حديث، وتُعطى أدوية مضادة للغثيان، ثم "
     "يُجرى التسريب الذي يدوم من بضع دقائق إلى بضع ساعات. وتعود إلى منزلك في المساء.</li>"),
    ("<li><strong>Entre deux séances</strong> : une prise de sang contrôle vos globules. Si nécessaire, la séance suivante est "
     "décalée de quelques jours ou la dose est adaptée, pour votre sécurité.</li>",
     "<li><strong>بين جلستين</strong>: يراقب تحليل دم كريات دمك. وعند الحاجة، تؤجَّل الجلسة التالية بضعة أيام أو تُعدَّل "
     "الجرعة، حفاظًا على سلامتك.</li>"),
    ("<li><strong>À la fin du traitement</strong> : des examens font le point sur l'efficacité et la suite du parcours "
     "(chirurgie, radiothérapie ou surveillance).</li>",
     "<li><strong>في نهاية العلاج</strong>: تقيّم فحوصات مدى فعالية العلاج والخطوات التالية (الجراحة، أو العلاج "
     "بالأشعة، أو المراقبة).</li>"),
    ('<div class="callout callout-urgence"><strong>Urgence : fièvre à 38 °C ou plus.</strong> La chimiothérapie peut faire '
     "baisser les globules blancs, qui protègent contre les infections. En cas de fièvre, contactez votre équipe ou "
     "rendez-vous aux urgences sans attendre.</div>",
     '<div class="callout callout-urgence"><strong>حالة مستعجلة: حمى بدرجة 38 أو أكثر.</strong> قد يُخفّض العلاج '
     "الكيميائي الكريات البيضاء التي تحمي من العدوى. في حالة الحمى، اتصل بفريقك الطبي أو توجّه إلى المستعجلات دون "
     "انتظار.</div>"),
    ("<p>Vous ne ressentirez pas forcément tous ces effets. Un accompagnement peut être proposé tout au long du traitement : "
     "nutrition, soutien psychologique, prise en charge de la douleur, activité physique adaptée. Pour plus de détails : <a "
     'href="effets-secondaires-chimiotherapie-casablanca">effets secondaires de la chimiothérapie</a>.</p>',
     "<p>لن تشعر بالضرورة بكل هذه الآثار. ويمكن اقتراح مرافقة طوال فترة العلاج: التغذية، والدعم النفسي، وعلاج الألم، "
     'والنشاط البدني الملائم. لمزيد من التفاصيل: <a href="effets-secondaires-chimiotherapie-casablanca">الآثار الجانبية '
     "للعلاج الكيميائي</a>.</p>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle prescrit et suit les "
     "traitements médicaux du cancer, dont la chimiothérapie, et coordonne votre parcours avec les autres médecins qui vous "
     "suivent. Lorsque chimiothérapie et radiothérapie sont associées, elle organise les deux traitements ensemble (voir la "
     '<a href="radiotherapie-vs-chimiotherapie-casablanca">différence entre radiothérapie et chimiothérapie</a>).</p>',
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. وهي تصف "
     "العلاجات الدوائية للسرطان وتتابعها، ومنها العلاج الكيميائي، وتنسّق مسارك مع الأطباء الآخرين الذين يتابعونك. "
     "وعندما يُجمع بين العلاج الكيميائي والعلاج بالأشعة، تنظّم العلاجين معًا (اطّلع على <a "
     'href="radiotherapie-vs-chimiotherapie-casablanca">الفرق بين العلاج بالأشعة والعلاج الكيميائي</a>).</p>'),
    ("<li><strong>À apporter :</strong> comptes-rendus de biopsie et d'opération, imageries sur CD ou clé USB, derniers "
     "bilans sanguins.</li>",
     "<li><strong>ما يجب إحضاره:</strong> تقارير الخزعة والعملية الجراحية، وفحوصات التصوير على قرص مدمج أو مفتاح "
     "USB، وآخر تحاليل الدم.</li>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> perdre mes cheveux ?</span></summary>",
     "<summary>هل سيتساقط شعري؟</summary>"),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> avoir des enfants après ?</span></summary>",
     "<summary>هل سأتمكن من الإنجاب بعد العلاج؟</summary>"),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> continuer à travailler ?</span></summary>",
     "<summary>هل سأتمكن من مواصلة العمل؟</summary>"),
    ("<summary><span class=q><span class=nw>Qu'est-ce</span> qu'une chambre implantable ?</span></summary>",
     "<summary>ما هي الحجرة القابلة للزرع؟</summary>"),
    # sources
    ("<li><strong>ESMO — Clinical Practice Guidelines (référentiels par cancer).</strong> Ce qui change pour vous : cadrent "
     "les indications et les protocoles selon le type de cancer et le stade.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية حسب نوع السرطان.</strong> ما الذي "
     "تغيّره بالنسبة لك: تؤطّر دواعي العلاج وبروتوكولاته حسب نوع السرطان ومرحلته.</li>"),
    ("<li><strong>NCCN — National Comprehensive Cancer Network Guidelines.</strong> Ce qui change pour vous : actualisent "
     "les standards internationaux de chimiothérapie par cancer.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان بالولايات المتحدة (NCCN): الإرشادات.</strong> ما الذي تغيّره بالنسبة "
     "لك: تحدّث المعايير الدولية للعلاج الكيميائي حسب نوع السرطان.</li>"),
    ("<li><strong>MASCC / ISOO — Multinational Association of Supportive Care in Cancer.</strong> Ce qui change pour vous : "
     "encadrent la prévention et la gestion des nausées, de la mucite et des soins de support.</li>",
     "<li><strong>الجمعية متعددة الجنسيات للرعاية الداعمة في السرطان (MASCC / ISOO).</strong> ما الذي تغيّره بالنسبة "
     "لك: تؤطّر الوقاية من الغثيان والتهاب الفم وعلاجهما، والرعاية الداعمة.</li>"),
    ("<li><strong>EONS — European Oncology Nursing Society — recommandations sur la gestion des chambres implantables et des "
     "soins de support.</strong> Ce qui change pour vous : harmonisent la prise en charge soignante au quotidien.</li>",
     "<li><strong>الجمعية الأوروبية لتمريض الأورام (EONS): توصيات حول تدبير الحجرات القابلة للزرع والرعاية "
     "الداعمة.</strong> ما الذي تغيّره بالنسبة لك: توحّد الرعاية التمريضية اليومية.</li>"),
    ("<li><strong>ASCO — Fertility Preservation in People With Cancer, guideline update (2025).</strong> Ce qui change pour vous : "
     "cadrent l'organisation de la préservation de fertilité avant tout traitement gonadotoxique.</li>",
     "<li><strong>الجمعية الأمريكية لطب الأورام السريري (ASCO): الحفاظ على الخصوبة لدى المصابين بالسرطان، تحديث الإرشادات (2025).</strong> ما الذي تغيّره بالنسبة لك: تؤطّر تنظيم الحفاظ "
     "على الخصوبة قبل أي علاج يضرّ بالغدد التناسلية.</li>"),
]

D = {
    # l'essentiel
    "Un traitement par médicaments qui agit dans tout le corps pour détruire les cellules cancéreuses ou freiner leur "
    "développement.": "علاج بالأدوية يؤثر في الجسم كله لتدمير الخلايا السرطانية أو إبطاء نموها.",
    "Le plus souvent en hôpital de jour, par perfusion ou en comprimés, avec des périodes de repos entre les séances. Vous "
    "rentrez chez vous le jour même.":
        "في أغلب الأحيان في مستشفى النهار، بالتسريب الوريدي أو بالأقراص، مع فترات راحة بين الجلسات. وتعود إلى منزلك في "
        "اليوم نفسه.",
    "Ils dépendent du traitement et varient d'une personne à l'autre. La plupart sont prévenus et bien contrôlés "
    "aujourd'hui.": "تتوقف على العلاج وتختلف من شخص لآخر. ويمكن اليوم الوقاية من أغلبها والتحكم فيها جيدًا.",
    "sous chimiothérapie, toute fièvre à 38 °C ou plus est une urgence.":
        "خلال العلاج الكيميائي، كل حمى بدرجة 38 أو أكثر حالة مستعجلة.",
    "Oui, selon votre couverture (CNSS, CNOPS, FAR, mutuelle ou assurance privée), après un accord préalable envoyé avant la "
    "première séance : vous n'avancez pas les frais. La reconnaissance en ALD, à demander, réduit la part restant à votre "
    "charge.":
        "نعم، حسب تغطيتك (CNSS أو CNOPS أو FAR أو التعاضدية أو التأمين الخاص)، بعد موافقة مسبقة تُرسل قبل الجلسة "
        "الأولى، فلا تدفع المصاريف مسبقًا. والاعتراف بالمرض المزمن طويل الأمد، الذي يجب طلبه، يقلّص المبلغ الباقي على "
        "عاتقك.",
    # comment
    "Comment fonctionne la chimiothérapie": "كيف يعمل العلاج الكيميائي",
    "La chimiothérapie utilise des médicaments qui s'attaquent aux cellules qui se multiplient vite, comme les cellules "
    "cancéreuses. Elle circule dans le sang et agit dans tout le corps : on parle de traitement « général ».":
        "يستعمل العلاج الكيميائي أدوية تهاجم الخلايا التي تتكاثر بسرعة، مثل الخلايا السرطانية. وهو ينتقل في الدم ويؤثر "
        "في الجسم كله، لذلك يُسمّى علاجًا «عامًا».",
    "Certaines cellules saines se renouvellent aussi rapidement : celles des cheveux, de la bouche, de l'intestin et de la "
    "moelle osseuse (qui fabrique les globules). C'est ce qui explique la plupart des effets secondaires. Ils sont "
    "temporaires et s'atténuent après le traitement.":
        "وبعض الخلايا السليمة تتجدد أيضًا بسرعة: خلايا الشعر، والفم، والأمعاء، ونخاع العظم (الذي يصنع كريات الدم). "
        "وهذا ما يفسّر أغلب الآثار الجانبية، وهي مؤقتة وتخفّ بعد العلاج.",
    # pourquoi
    "Pour quels cancers et à quel moment": "لأي سرطانات وفي أي توقيت",
    "La chimiothérapie est utilisée dans de nombreux cancers (sein, côlon, poumon, ORL, col de l'utérus, ovaire…). Selon la "
    "situation, elle peut être donnée :":
        "يُستعمل العلاج الكيميائي في سرطانات عديدة (الثدي، والقولون، والرئة، والأنف والأذن والحنجرة، وعنق الرحم، "
        "والمبيض…). وحسب الحالة، يمكن إعطاؤه:",
    "Moment": "التوقيت",
    "Objectif": "الهدف",
    "Avant la chirurgie": "قبل الجراحة",
    "Réduire la taille de la tumeur pour faciliter l'opération": "تصغير حجم الورم لتسهيل العملية",
    "Après la chirurgie": "بعد الجراحة",
    "Diminuer le risque que la maladie revienne": "تقليل خطر عودة المرض",
    "En même temps que la radiothérapie": "بالتزامن مع العلاج بالأشعة",
    "Rendre la radiothérapie plus efficace": "زيادة فعالية العلاج بالأشعة",
    "Quand le cancer s'est étendu": "عندما ينتشر السرطان",
    "Contrôler la maladie et préserver la qualité de vie": "السيطرة على المرض والحفاظ على جودة الحياة",
    # déroulement
    "Le déroulement, étape par étape": "مراحل العلاج خطوة بخطوة",
    "Une chimiothérapie vous a été proposée ?": "هل اقتُرح عليك علاج كيميائي؟",
    # effets
    "Effet": "الأثر",
    "Fatigue (le plus fréquent)": "التعب (الأكثر شيوعًا)",
    "Rythme adapté, sommeil, activité physique douce et régulière": "وتيرة ملائمة، ونوم، ونشاط بدني خفيف ومنتظم",
    "Nausées": "الغثيان",
    "Médicaments donnés avant chaque séance et à la maison ; petits repas fractionnés":
        "أدوية تُعطى قبل كل جلسة وفي المنزل؛ ووجبات صغيرة مقسّمة",
    "Chute des cheveux (selon le traitement)": "تساقط الشعر (حسب العلاج)",
    "Elle est presque toujours réversible ; perruque ou foulard en attendant":
        "يكون مؤقتًا في أغلب الأحيان؛ ويمكن استعمال شعر مستعار أو وشاح في الأثناء",
    "Bouche douloureuse (mucite)": "ألم الفم (التهاب الغشاء المخاطي)",
    "Hygiène de la bouche, bains de bouche prescrits, aliments tièdes et doux":
        "نظافة الفم، وغسول الفم الموصوف، وأطعمة فاترة ولينة",
    "Baisse des globules": "انخفاض الكريات",
    "Prises de sang régulières, précautions contre les infections": "تحاليل دم منتظمة، واحتياطات ضد العدوى",
    "Fourmillements des mains et des pieds": "تنميل اليدين والقدمين",
    "À signaler rapidement : le traitement peut être adapté": "يجب الإبلاغ عنه بسرعة: يمكن تعديل العلاج",
    # questions fréquentes
    "Comment se déroule une séance de chimiothérapie ?": "كيف تجري جلسة العلاج الكيميائي؟",
    "Le plus souvent en hôpital de jour. Après une vérification de la prise de sang et des médicaments contre les nausées, la "
    "perfusion dure de quelques minutes à quelques heures. Vous rentrez chez vous le jour même.":
        "في أغلب الأحيان في مستشفى النهار. بعد التحقق من تحليل الدم وإعطاء أدوية مضادة للغثيان، يدوم التسريب من بضع "
        "دقائق إلى بضع ساعات. وتعود إلى منزلك في اليوم نفسه.",
    "Pas forcément : cela dépend des médicaments utilisés. Quand la chute survient, elle est presque toujours réversible à la "
    "fin du traitement.":
        "ليس بالضرورة، فذلك يتوقف على الأدوية المستعملة. وعندما يحدث التساقط، يكون مؤقتًا في أغلب الأحيان وينتهي بنهاية "
        "العلاج.",
    "Que faire en cas de fièvre ?": "ماذا أفعل في حالة الحمى؟",
    "Toute fièvre à 38 °C ou plus pendant une chimiothérapie est une urgence. Contactez votre équipe ou rendez-vous "
    "immédiatement aux urgences.":
        "كل حمى بدرجة 38 أو أكثر خلال العلاج الكيميائي حالة مستعجلة. اتصل بفريقك الطبي أو توجّه فورًا إلى المستعجلات.",
    "La chimiothérapie peut réduire la fertilité. Si vous avez un projet de grossesse, parlez-en dès la première "
    "consultation : une préservation de la fertilité peut être organisée avant le début du traitement.":
        "قد يُضعف العلاج الكيميائي الخصوبة. إذا كان لديك مشروع إنجاب، تحدّث عنه منذ الاستشارة الأولى: يمكن تنظيم الحفاظ "
        "على الخصوبة قبل بدء العلاج.",
    "C'est souvent possible en adaptant votre rythme, surtout entre les séances. La fatigue est l'effet le plus gênant. Un "
    "arrêt de travail peut être prescrit si besoin.":
        "يكون ذلك ممكنًا في الغالب مع تكييف وتيرتك، خاصة بين الجلسات. والتعب هو الأثر الأكثر إزعاجًا. ويمكن وصف عطلة "
        "مرضية عند الحاجة.",
    "Un petit boîtier placé sous la peau et relié à une veine. Il évite de piquer les veines des bras à chaque séance. Il est "
    "posé sous anesthésie locale et retiré à la fin du traitement.":
        "جهاز صغير يوضع تحت الجلد ويُوصل بوريد. وهو يغني عن وخز أوردة الذراعين في كل جلسة. ويُوضع تحت تخدير موضعي ويُزال "
        "في نهاية العلاج.",
    # lexique
    "Chimiothérapie": "العلاج الكيميائي",
    "traitement par des médicaments qui détruisent les cellules qui se multiplient vite":
        "علاج بأدوية تدمّر الخلايا التي تتكاثر بسرعة",
    "Cycle": "الدورة",
    "Une séance puis une période de repos, répétée plusieurs fois": "جلسة ثم فترة راحة، تتكرر عدة مرات",
    "Chambre implantable (PAC)": "الحجرة القابلة للزرع",
    "Petit boîtier sous la peau relié à une grosse veine": "جهاز صغير تحت الجلد موصول بوريد كبير",
    "Hôpital de jour": "مستشفى النهار",
    "Service où le traitement se fait sans hospitalisation, retour à la maison le jour même":
        "مصلحة يتم فيها العلاج دون مبيت، مع العودة إلى المنزل في اليوم نفسه",
    "Mucite": "التهاب الغشاء المخاطي للفم",
    "Inflammation de la muqueuse de la bouche": "التهاب يصيب بطانة الفم",
    # navigation
    "Immunothérapie": "العلاج المناعي",
    "Traitements médicaux": "العلاجات الدوائية",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "العلاجات", "العلاج الكيميائي"],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalTherapy": therapie("العلاج الكيميائي", ["العلاج الكيميائي المتعدد", "العلاج الكيميائي الجهازي"])})
