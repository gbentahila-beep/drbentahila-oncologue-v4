#!/usr/bin/env python3
"""Page arabe « Consultation d'oncologie » (ar/quand-consulter-oncologue-casablanca.html).

Usage : python3 scripts/arabe/quand_consulter_oncologue_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige  # noqa: E402
from moteur import TEL, mois, page  # noqa: E402

SLUG = "quand-consulter-oncologue-casablanca"
DATE = "2026-12-13"
NOM = "استشارة طب الأورام"
TITRE = f"{NOM} بالدار البيضاء | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: متى تستشير طبيب الأورام، وكيف تجد أفضل طبيب أورام لحالتك، والاستشارة الأولى، "
               "والوثائق التي يجب إحضارها. د. غيثة بنتهيلة.")

T = [
    redige(mois(DATE), date_fr="décembre 2026"),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="articles-cancer-casablanca">Articles</a> › Consultation '
     "d'oncologie</nav>",
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="articles-cancer-casablanca">مقالات</a> › '
     f"{NOM}</nav>"),
    ('<h1 class="pg-h1">Consultation d\'oncologie à Casablanca : quand consulter et comment se préparer</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: متى تستشير الطبيب وكيف تستعد</h1>'),
    ('<p class="pg-lead"><strong>On consulte un oncologue surtout quand un cancer est confirmé ou fortement '
     "suspecté</strong> (image anormale, biopsie en cours), pour un second avis, ou pour le suivi après un cancer. Devant "
     "un simple symptôme, la première étape est en général votre médecin traitant ou le spécialiste de l'organe concerné. "
     "Consulter un oncologue ne veut pas dire que vous avez un cancer.</p>",
     '<p class="pg-lead"><strong>نستشير طبيب الأورام خاصة حين يتأكد السرطان أو يُشتبه فيه بقوة</strong> (صورة غير '
     "طبيعية، أو خزعة قيد الإنجاز)، أو للحصول على رأي ثانٍ، أو للمتابعة بعد السرطان. وأمام عرض بسيط، تكون الخطوة الأولى "
     "عمومًا طبيبك المعالج أو الطبيب المختص في العضو المعني. واستشارة طبيب الأورام لا تعني أنك مصاب بالسرطان.</p>"),
    ('alt="Consultation d\'oncologie à Casablanca avec le Dr Rita Bentahila"',
     f'alt="{NOM} بالدار البيضاء لدى الدكتورة غيثة بنتهيلة"'),
    ("<li><strong>Un cancer vient d'être diagnostiqué</strong> : pour comprendre la maladie et organiser les "
     "traitements.</li>",
     "<li><strong>شُخّص السرطان للتو</strong>: لفهم المرض وتنظيم العلاجات.</li>"),
    ("<li><strong>Un cancer est fortement suspecté</strong> : image anormale, biopsie en attente, examen sanguin anormal. "
     "La consultation peut accélérer le bilan.</li>",
     "<li><strong>يُشتبه في السرطان بقوة</strong>: صورة غير طبيعية، أو خزعة في انتظار نتيجتها، أو تحليل دم غير طبيعي. "
     "ويمكن للاستشارة أن تسرّع الفحوصات التقييمية.</li>"),
    ("<li><strong>Une récidive est suspectée</strong> lors du suivi d'un cancer déjà traité.</li>",
     "<li><strong>يُشتبه في عودة المرض</strong> خلال متابعة سرطان سبق علاجه.</li>"),
    ("<li><strong>Vous souhaitez un second avis</strong> sur un traitement proposé. Voir "
     '<a href="second-avis-cancer-maroc">le second avis en cancérologie</a>.</li>',
     "<li><strong>ترغب في رأي ثانٍ</strong> حول علاج مقترح. اطّلع على "
     '<a href="second-avis-cancer-maroc">الرأي الطبي الثاني في علم الأورام</a>.</li>'),
    ("<p>L'<strong>oncologue radiothérapeute</strong>, comme le Dr Bentahila, traite les cancers par "
     '<a href="radiotherapie-cancer-casablanca">radiothérapie</a> et <a href="curietherapie-casablanca">curiethérapie</a>, '
     'et prescrit aussi les <a href="traitements-medicaux-cancer-casablanca">traitements médicaux</a> : chimiothérapie, '
     "immunothérapie, thérapies ciblées, hormonothérapie. Vous gardez ainsi le même médecin tout au long du parcours.</p>",
     "<p>أما <strong>طبيب الأورام والعلاج بالأشعة</strong>، مثل الدكتورة بنتهيلة، فيعالج السرطانات "
     '<a href="radiotherapie-cancer-casablanca">بالعلاج بالأشعة</a> و<a href="curietherapie-casablanca">العلاج الإشعاعي '
     'الموضعي</a>، ويصف أيضًا <a href="traitements-medicaux-cancer-casablanca">العلاجات الدوائية</a>: العلاج الكيميائي، '
     "والعلاج المناعي، والعلاجات الموجَّهة، والعلاج الهرموني. وبذلك تحتفظ بالطبيب نفسه طوال مسارك.</p>"),
    ("<thead><tr><th>Médecin</th><th>Son rôle</th></tr></thead>", "<thead><tr><th>الطبيب</th><th>دوره</th></tr></thead>"),
    ('data-label="Médecin"', 'data-label="الطبيب"'),
    ('data-label="Son rôle"', 'data-label="دوره"'),
    ('<p>Selon votre symptôme : <a href="symptomes-cancer-sein-casablanca">sein</a>, '
     '<a href="cancer-prostate-symptomes-casablanca">prostate</a>, <a href="symptomes-cancer-poumon-casablanca">poumon</a>, '
     '<a href="toux-persistante-cancer-casablanca">toux qui dure</a>, <a href="ganglion-gonfle-cancer-casablanca">ganglion'
     '</a>, <a href="perte-poids-cancer-casablanca">perte de poids</a>.</p>',
     '<p>حسب العرض لديك: <a href="symptomes-cancer-sein-casablanca">الثدي</a>، '
     '<a href="cancer-prostate-symptomes-casablanca">البروستاتا</a>، <a href="symptomes-cancer-poumon-casablanca">الرئة'
     '</a>، <a href="toux-persistante-cancer-casablanca">السعال الذي يدوم</a>، <a href="ganglion-gonfle-cancer-casablanca">'
     'العقدة اللمفاوية</a>، <a href="perte-poids-cancer-casablanca">فقدان الوزن</a>.</p>'),
    # Section « Comment trouver le meilleur oncologue à Casablanca ? » (scripts/seo/contenu/p56_choisir_oncologue.py)
    ('<section class="blk"><h2 id="choisir">Comment trouver le meilleur oncologue à Casablanca ?</h2>'
     "<p>Il n'existe pas de classement officiel des oncologues. Le meilleur oncologue pour vous est celui qui connaît bien "
     "votre type de cancer, travaille en lien avec vos autres médecins et prend le temps de vous expliquer. Quelques "
     "repères pour choisir :</p>"
     "<ul>"
     "<li><strong>La bonne spécialité</strong> : selon votre cancer et son traitement, vous serez suivi par un oncologue "
     "médical, un oncologue radiothérapeute ou un chirurgien spécialisé. Ces médecins travaillent ensemble.</li>"
     "<li><strong>Le travail en équipe</strong> : votre plan de traitement est décidé avec votre chirurgien et les autres "
     "médecins qui vous suivent, pas par un médecin seul.</li>"
     "<li><strong>Un centre bien équipé</strong> : pour la radiothérapie, des techniques précises (IMRT, VMAT, "
     '<a href="radiotherapie-igrt-casablanca">radiothérapie guidée par l\'image</a>) protègent mieux les organes '
     "voisins.</li>"
     "<li><strong>Un rendez-vous sans long délai</strong> : quand un cancer est suspecté ou confirmé, la première "
     "consultation ne doit pas attendre des semaines.</li>"
     "<li><strong>Des explications claires</strong> : vous devez comprendre votre maladie, le traitement proposé, ses "
     "effets secondaires et son calendrier, et pouvoir poser vos questions.</li>"
     "<li><strong>La prise en charge</strong> : renseignez-vous sur le remboursement par votre organisme (CNSS, CNOPS, "
     "FAR, mutuelle ou assurance privée).</li>"
     "<li><strong>Le second avis</strong> : un bon oncologue accepte que vous demandiez un "
     '<a href="second-avis-cancer-maroc">second avis</a>.</li>'
     "</ul>"
     "<p>Méfiez-vous des promesses de guérison garantie et des traitements miracles proposés en dehors d'un suivi "
     "médical.</p></section>",
     '<section class="blk"><h2 id="choisir">كيف تجد أفضل طبيب أورام في الدار البيضاء؟</h2>'
     "<p>لا يوجد ترتيب رسمي لأطباء الأورام. أفضل طبيب أورام بالنسبة لك هو الذي يعرف جيدًا نوع السرطان الذي لديك، "
     "ويعمل بتنسيق مع أطبائك الآخرين، ويأخذ الوقت الكافي ليشرح لك. إليك بعض المعايير للاختيار:</p>"
     "<ul>"
     "<li><strong>التخصص المناسب</strong>: حسب نوع السرطان وعلاجه، يتابعك طبيب أورام مختص في العلاجات الدوائية، أو "
     "طبيب أورام مختص في العلاج بالأشعة، أو جرّاح متخصص. وهؤلاء الأطباء يعملون معًا.</li>"
     "<li><strong>العمل المشترك</strong>: يُقرَّر مخطط علاجك مع الجرّاح والأطباء الآخرين الذين يتابعونك، لا من طرف طبيب "
     "واحد بمفرده.</li>"
     "<li><strong>مركز مجهّز جيدًا</strong>: في العلاج بالأشعة، تحمي التقنيات الدقيقة (<bdi>IMRT</bdi>، "
     '<bdi>VMAT</bdi>، <a href="radiotherapie-igrt-casablanca">العلاج بالأشعة الموجَّه بالصور</a>) الأعضاء المجاورة '
     "بشكل أفضل.</li>"
     "<li><strong>موعد دون انتظار طويل</strong>: عند الاشتباه في السرطان أو تأكّده، لا ينبغي أن تتأخر الاستشارة الأولى "
     "لأسابيع.</li>"
     "<li><strong>شرح واضح</strong>: يجب أن تفهم مرضك، والعلاج المقترح، وآثاره الجانبية، وجدوله الزمني، وأن تتمكن من "
     "طرح أسئلتك.</li>"
     "<li><strong>التغطية الصحية</strong>: استفسر عن التعويض لدى صندوقك (CNSS أو CNOPS أو FAR أو تعاضدية أو تأمين "
     "خاص).</li>"
     "<li><strong>الرأي الثاني</strong>: طبيب الأورام الجيد يقبل أن تطلب "
     '<a href="second-avis-cancer-maroc">رأيًا ثانيًا</a>.</li>'
     "</ul>"
     "<p>احذر من الوعود بالشفاء المضمون ومن العلاجات «المعجزة» المقترحة خارج المتابعة الطبية.</p></section>"),
    ("<li><strong>Le rendez-vous</strong> : par téléphone, WhatsApp ou formulaire. Le secrétariat vous propose une date et "
     "vous dit quels documents apporter.</li>",
     "<li><strong>الموعد</strong>: عبر الهاتف، أو واتساب، أو الاستمارة. وتقترح عليك الكتابة تاريخًا وتخبرك بالوثائق التي "
     "يجب إحضارها.</li>"),
    ("<li><strong>La consultation</strong>, d'environ 30 minutes : le Dr Bentahila relit votre dossier et vos images, vous "
     "examine, puis vous explique la situation et les traitements possibles avec des mots simples.</li>",
     "<li><strong>الاستشارة</strong>، ومدتها نحو 30 دقيقة: تعيد الدكتورة بنتهيلة قراءة ملفك وصورك، وتفحصك، ثم تشرح لك "
     "الوضع والعلاجات الممكنة بكلمات بسيطة.</li>"),
    ("<li><strong>Le plan</strong> : vous repartez en sachant ce qui va se passer (examens complémentaires, traitement, "
     "calendrier) ; un compte rendu est adressé à votre médecin.</li>",
     "<li><strong>الخطة</strong>: تغادر وأنت تعرف ما سيحدث (الفحوصات التكميلية، والعلاج، والجدول الزمني)؛ ويُرسَل تقرير "
     "إلى طبيبك.</li>"),
    ('<p><strong>Où et quand ?</strong> À l\'Hôpital Universitaire International Cheikh Khalifa (Hay Hassani) et à '
     "l'Hôpital Général de Casablanca (Sidi Bernoussi), du lundi au vendredi, sur rendez-vous. Voir "
     '<a href="contact">contact et accès</a>.</p>',
     "<p><strong>أين ومتى؟</strong> في المستشفى الجامعي الدولي الشيخ خليفة (الحي الحسني) والمستشفى العام بالدار البيضاء "
     '(سيدي البرنوصي)، من الاثنين إلى الجمعة، بموعد مسبق. اطّلع على <a href="contact">الاتصال والوصول</a>.</p>'),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle vous reçoit dès qu'un "
     "cancer est suspecté ou confirmé, organise le bilan avec vos autres médecins, puis assure les traitements médicaux, la "
     "radiothérapie et le suivi.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تستقبلك منذ "
     "الاشتباه في السرطان أو تأكّده، وتنظّم الفحوصات التقييمية مع أطبائك الآخرين، ثم تتولّى العلاجات الدوائية والعلاج "
     "بالأشعة والمتابعة.</p>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> une lettre de mon médecin pour consulter un oncologue ?</span>"
     "</summary>",
     "<summary>هل أحتاج إلى رسالة من طبيبي لاستشارة طبيب الأورام؟</summary>"),
    ("<summary><span class=q>Consulter un oncologue <span class=nw>veut-il</span> dire que j'ai un cancer ?</span>"
     "</summary>",
     "<summary>هل تعني استشارة طبيب الأورام أنني مصاب بالسرطان؟</summary>"),
    ("<summary><span class=q>Comment prendre <span class=nw>rendez-vous</span> ?</span></summary>",
     "<summary>كيف أحجز موعدًا؟</summary>"),
    ('<div class="acc-body">Par téléphone ou WhatsApp au +212 7 82 42 68 08, ou par le <a href="contact">formulaire de '
     "contact</a>. Le secrétariat vous propose une date à l'Hôpital Cheikh Khalifa ou à l'Hôpital Général de "
     "Casablanca.</div>",
     f'<div class="acc-body">عبر الهاتف أو واتساب على الرقم {TEL}، أو عبر <a href="contact">استمارة الاتصال</a>. '
     "وتقترح عليك الكتابة تاريخًا في مستشفى الشيخ خليفة أو في المستشفى العام بالدار البيضاء.</div>"),
    ("<summary><span class=q><span class=nw>Puis-je</span> venir accompagné ?</span></summary>",
     "<summary>هل يمكنني الحضور مع مرافق؟</summary>"),
    ("<li><strong>Institut National du Cancer (INCa)</strong> — Le parcours de soins en cancérologie.</li>",
     "<li><strong>المعهد الوطني للسرطان بفرنسا (INCa)</strong>: مسار العلاج في علم الأورام.</li>"),
    ("<li><strong>ESMO</strong> — Guides pour les patients.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO)</strong>: أدلة للمرضى.</li>"),
]

D = {
    "Les situations où il ne faut pas attendre": "الحالات التي لا ينبغي فيها الانتظار",
    "Les situations importantes mais non urgentes": "الحالات المهمة لكن غير المستعجلة",
    "le suivi après un cancer traité ;": "المتابعة بعد علاج السرطان؛",
    "plusieurs cancers dans la famille (sein, ovaire, côlon, prostate), pour discuter d'un dépistage adapté ou d'une "
    "consultation de génétique ;":
        "عدة إصابات بالسرطان في العائلة (الثدي، أو المبيض، أو القولون، أو البروستاتا)، لمناقشة كشف مناسب أو استشارة في "
        "علم الوراثة؛",
    "des effets à long terme d'un traitement reçu il y a des années.": "آثار طويلة المدى لعلاج تلقّيته منذ سنوات.",
    "Que fait un oncologue radiothérapeute ?": "ماذا يفعل طبيب الأورام والعلاج بالأشعة؟",
    "Un oncologue, ou cancérologue, est le médecin spécialiste du cancer. Il établit le plan de traitement avec les autres "
    "médecins (chirurgien, spécialiste de l'organe) et vous suit pendant et après les traitements.":
        "طبيب الأورام هو الطبيب المختص في السرطان. يضع خطة العلاج مع الأطباء الآخرين (الجرّاح، والطبيب المختص في العضو) "
        "ويتابعك خلال العلاجات وبعدها.",
    "Qui consulter en premier ?": "من أستشير أولًا؟",
    "Comment trouver le meilleur oncologue à Casablanca ?": "كيف تجد أفضل طبيب أورام في الدار البيضاء؟",
    "Médecin traitant": "الطبيب المعالج",
    "Première étape devant un symptôme : examen, premiers examens, orientation":
        "الخطوة الأولى أمام أي عرض: الفحص السريري، والفحوصات الأولى، والتوجيه",
    "Spécialiste de l'organe (gynécologue, urologue, pneumologue, gastro-entérologue…)":
        "الطبيب المختص في العضو (أمراض النساء، أو المسالك البولية، أو أمراض الرئة، أو أمراض الجهاز الهضمي…)",
    "Explore le symptôme et réalise souvent la biopsie": "يستكشف العرض ويُجري غالبًا الخزعة",
    "Oncologue-radiothérapeute": "طبيب الأورام والعلاج بالأشعة",
    "Intervient quand un cancer est suspecté ou confirmé : bilan, traitements médicaux, radiothérapie, suivi":
        "يتدخل حين يُشتبه في السرطان أو يتأكد: الفحوصات التقييمية، والعلاجات الدوائية، والعلاج بالأشعة، والمتابعة",
    "Ces médecins travaillent ensemble. Vous pouvez aussi prendre directement rendez-vous avec un oncologue si vous avez "
    "déjà des examens anormaux.":
        "يعمل هؤلاء الأطباء معًا. ويمكنك أيضًا حجز موعد مباشرة لدى طبيب الأورام إذا كانت لديك فحوصات غير طبيعية.",
    "Comment se passe la première consultation ?": "كيف تجري الاستشارة الأولى؟",
    "Aucun avis médical n'est donné à distance, ni par téléphone ni par WhatsApp : un avis fiable demande de relire tout "
    "le dossier et de vous examiner. Si vous habitez une autre ville ou un autre pays, la consultation a lieu à "
    "Casablanca.":
        "لا يُقدَّم أي رأي طبي عن بُعد، لا عبر الهاتف ولا عبر واتساب: فالرأي الموثوق يتطلب إعادة قراءة الملف كاملًا "
        "وفحصك. وإذا كنت تقيم في مدينة أخرى أو بلد آخر، فإن الاستشارة تجري بالدار البيضاء.",
    "Préparer la consultation": "التحضير للاستشارة",
    "La première consultation": "الاستشارة الأولى",
    "tous vos comptes rendus : imagerie, biopsie (anatomopathologie), opération, prises de sang ;":
        "جميع تقاريرك: التصوير، والخزعة (التشريح المرضي)، والعملية، وتحاليل الدم؛",
    "les images (CD ou clé USB) si possible ;": "الصور (قرص مدمج أو مفتاح USB) إن أمكن؛",
    "la liste de vos médicaments et de vos antécédents ;": "قائمة أدويتك وسوابقك المرضية؛",
    "vos questions, notées à l'avance ;": "أسئلتك، مدوَّنة مسبقًا؛",
    "un proche, si vous le souhaitez.": "أحد أقاربك، إذا رغبت في ذلك.",
    "Vous pouvez envoyer vos comptes rendus au secrétariat avant la consultation.":
        "يمكنك إرسال تقاريرك إلى الكتابة قبل الاستشارة.",
    "Vous avez des examens anormaux ?": "لديك فحوصات غير طبيعية؟",
    "Questions fréquentes sur la consultation d'oncologie": f"أسئلة شائعة حول {NOM}",
    "Que soigne un oncologue ?": "ماذا يعالج طبيب الأورام؟",
    "Les cancers. L'oncologue établit le plan de traitement et le suit ; l'oncologue radiothérapeute réalise en plus la "
    "radiothérapie et la curiethérapie, et prescrit les traitements médicaux du cancer.":
        "السرطانات. يضع طبيب الأورام خطة العلاج ويتابعها؛ أما طبيب الأورام والعلاج بالأشعة فيُجري إضافة إلى ذلك العلاج "
        "بالأشعة والعلاج الإشعاعي الموضعي، ويصف العلاجات الدوائية للسرطان.",
    "Ce n'est pas obligatoire, mais elle est utile. Apportez surtout tous vos comptes rendus d'examens.":
        "ليست إلزامية، لكنها مفيدة. وأحضر خاصة جميع تقارير فحوصاتك.",
    "Non. La consultation permet aussi de clarifier une situation douteuse ou de donner un second avis.":
        "لا. فالاستشارة تتيح أيضًا توضيح وضع غير واضح أو تقديم رأي ثانٍ.",
    "Quels documents apporter ?": "ما الوثائق التي يجب إحضارها؟",
    "Comptes rendus d'imagerie, de biopsie, d'opération et prises de sang, les images si possible, et la liste de vos "
    "médicaments.":
        "تقارير التصوير، والخزعة، والعملية، وتحاليل الدم، والصور إن أمكن، وقائمة أدويتك.",
    "Combien de temps dure une première consultation ?": "كم تدوم الاستشارة الأولى؟",
    "Environ 30 minutes : le temps de relire le dossier, de vous examiner et de répondre à vos questions.":
        "نحو 30 دقيقة: وقت كافٍ لإعادة قراءة الملف، وفحصك، والإجابة عن أسئلتك.",
    "Oui, c'est même conseillé : un proche peut vous aider à retenir les informations.":
        "نعم، بل يُنصح بذلك: فقد يساعدك أحد أقاربك على تذكّر المعلومات.",
    "Parcours du Dr Bentahila": "مسار الدكتورة بنتهيلة",
    "Médecin": "الطبيبة",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "مقالات", NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
