#!/usr/bin/env python3
"""Accueil arabe (ar/index.html), construit à partir de l'accueil français (index.html).

Usage : python3 scripts/arabe/accueil_ar.py && python3 scripts/arabe/langue.py

Le script reprend la mise en page de l'accueil français et remplace les textes par
leur traduction en arabe standard. Le menu et le pied de page sont posés ensuite par
langue.py. Si un texte français a changé, le script s'arrête en le signalant.
Les avis Google restent dans leur langue d'origine (ce sont des citations).
"""
import html
import json
import re
import sys

SITE = "https://drbentahila-oncologue.ma"
DATE = "2026-12-05"  # date de dernière modification de l'accueil arabe
NOM = "د. غيثة بنتهيلة"
TITRE = "طبيبة أورام بالدار البيضاء: د. غيثة بنتهيلة، اختصاصية العلاج بالأشعة"
DESCRIPTION = ("طبيبة أورام بالدار البيضاء: الدكتورة غيثة بنتهيلة، اختصاصية في الأورام والعلاج بالأشعة، "
               "تعالج السرطان بالأشعة والعلاج الإشعاعي الموضعي والعلاجات الدوائية.")
WA_FR = ("https://wa.me/212782426808?text=Bonjour%20Dr%20Bentahila%2C%20je%20souhaite%20prendre%20rendez-vous."
         "%0A%D8%A7%D9%84%D8%B3%D9%84%D8%A7%D9%85%20%D8%B9%D9%84%D9%8A%D9%83%D9%85%20%D8%AF%D9%83%D8%AA%D9%88"
         "%D8%B1%D8%A9%20%D8%A8%D9%86%D8%AA%D9%87%D9%8A%D9%84%D8%A9%D8%8C%20%D8%A3%D9%88%D8%AF%20%D8%AD%D8%AC"
         "%D8%B2%20%D9%85%D9%88%D8%B9%D8%AF.")
WA_AR = ("https://wa.me/212782426808?text=%D8%A7%D9%84%D8%B3%D9%84%D8%A7%D9%85%20%D8%B9%D9%84%D9%8A%D9%83%D9%85"
         "%20%D8%AF%D9%83%D8%AA%D9%88%D8%B1%D8%A9%20%D8%A8%D9%86%D8%AA%D9%87%D9%8A%D9%84%D8%A9%D8%8C%20%D8%A3"
         "%D9%88%D8%AF%20%D8%AD%D8%AC%D8%B2%20%D9%85%D9%88%D8%B9%D8%AF.%0ABonjour%20Dr%20Bentahila%2C%20je%20"
         "souhaite%20prendre%20rendez-vous.")
TEL = '<span dir=ltr>+212 7 82 42 68 08</span>'
ARIA_TEL = 'aria-label="اتصال بالرقم ‎+212 7 82 42 68 08"'

# --- Questions fréquentes (texte visible et données structurées) -----------------
FAQ = [
    ("من هي الدكتورة غيثة بنتهيلة؟",
     "<p>الدكتورة غيثة بنتهيلة طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. حصلت على الدكتوراه في الطب "
     "وعلى شهادة التخصص في الأورام والعلاج بالأشعة من جامعة السوربون، وأجرت فترة الإقامة في معهد غوستاف روسي، "
     "ومعهد كوري، والمستشفى الأوروبي جورج بومبيدو، ومستشفى سان لوي، ومستشفى بيتييه سالبيتريير، والمستشفى الجامعي "
     "بلوزان (CHUV)، ثم مارست في معهد بيرغونيي ببوردو. تُجري العلاج بالأشعة وتصف العلاجات الدوائية للسرطان.</p>"),
    ("ماذا يعالج طبيب الأورام؟",
     "<p>طبيب الأورام هو الطبيب المختص في السرطان: يضع خطة العلاج ويتابع تنفيذها. أما طبيب الأورام المختص في "
     "العلاج بالأشعة، مثل الدكتورة بنتهيلة، فيعالج السرطان بالأشعة وبالعلاج الإشعاعي الموضعي، ويصف أيضًا العلاجات "
     "الدوائية (العلاج الكيميائي، العلاج المناعي، العلاجات الموجّهة، العلاج الهرموني)، بالتنسيق مع الجرّاح.</p>"),
    ("أين تستقبل الدكتورة بنتهيلة المرضى بالدار البيضاء؟",
     "<p>في المستشفى الجامعي الدولي الشيخ خليفة بن زايد (الحي الحسني) وفي المستشفى العام بالدار البيضاء "
     "(سيدي البرنوصي)، من الاثنين إلى الجمعة، بموعد مسبق.</p>"),
    ("ما هي أنواع السرطان التي تعالجها؟",
     "<p>سرطانات البالغين: الثدي، البروستاتا، الرئة، السرطانات النسائية، سرطانات الأنف والأذن والحنجرة، السرطانات "
     "الهضمية والبولية، أورام الدماغ، الساركوما والنقائل.</p>"),
    ("ما هي العلاجات التي تقترحها؟",
     "<p>العلاج بالأشعة بجميع أشكاله (الخارجي، التجسيمي، الموجَّه بالصور، العلاج الإشعاعي الموضعي) والعلاجات "
     "الدوائية (العلاج الكيميائي، العلاج المناعي، العلاجات الموجّهة، العلاج الهرموني)، بالتنسيق مع الجرّاح "
     "وباقي أطبائك.</p>"),
    ("كيف أحجز موعدًا؟",
     f"<p>بالهاتف على الرقم {TEL}، أو عبر واتساب على الرقم نفسه، أو من خلال الاستمارة في صفحة الاتصال. تقترح "
     "عليك الكتابة موعدًا وتخبرك بالوثائق التي يجب إحضارها.</p>"),
    ("ماذا أُحضر في الاستشارة الأولى؟",
     "<p>تقرير الخزعة، وفحوصات التصوير مع الصور (قرص مدمج أو مفتاح USB)، وتقارير العمليات الجراحية إن وُجدت، "
     "وتحليل دم حديث، وقائمة أدويتك.</p>"),
    ("هل العلاج مشمول بالتكفل؟",
     "<p>العلاج بالأشعة والعلاج الكيميائي مشمولان بالتكفل حسب صندوقك (CNSS أو CNOPS أو FAR أو تعاضدية أو تأمين "
     "خاص)، بعد الموافقة المسبقة ودون تسبيق للمصاريف. والاعتراف بالمرض كمرض مزمن طويل الأمد (ALD)، وهو طلب يجب "
     "تقديمه، يقلّص بشكل كبير الجزء الذي يبقى على عاتقك. "
     '<a href=/radiotherapie-prix-maroc-casablanca>التكلفة والتكفل</a></p>'),
    ("هل يمكنني طلب رأي طبي ثانٍ؟",
     "<p>نعم. تراجع الدكتورة بنتهيلة ملفك كاملًا وتخبرك إن كان العلاج المقترح يبدو لها مناسبًا أو يمكن مناقشته. "
     '<a href=/second-avis-cancer-maroc>المزيد عن الرأي الطبي الثاني</a></p>'),
    ("أنا قادم من بلد آخر: كيف أتصرف؟",
     "<p>احجز موعدًا لدى الكتابة، وستخبرك بالوثائق التي يجب إحضارها. تتم الاستشارة بالدار البيضاء: لا يُعطى أي "
     'رأي طبي عبر الهاتف أو واتساب. <a href=/patients-internationaux>المرضى الدوليون</a></p>'),
]

# --- Textes de la page : (français, arabe) -------------------------------------------
T = [
    # héros
    ('<span class=eyebrow>Oncologue-radiothérapeute · Casablanca</span>',
     '<span class=eyebrow>طبيبة الأورام والعلاج بالأشعة · الدار البيضاء</span>'),
    ('<h1 class=hero-t>Dr Rita <span class=ton>Bentahila</span> <span class=h1-role>Oncologue et Radiothérapeute à Casablanca</span></h1>',
     '<h1 class=hero-t>د. غيثة <span class=ton>بنتهيلة</span> <span class=h1-role>طبيبة أورام واختصاصية في العلاج بالأشعة بالدار البيضاء</span></h1>'),
    ("<p class=h-promesse>Prise en charge de tous les cancers solides : <strong>sein</strong>, <strong>prostate</strong>, "
     "<strong>poumon</strong>, <strong>digestifs</strong>, <strong>gynécologiques</strong>, <strong>ORL</strong>, "
     "<strong>urologiques</strong>, <strong>tumeurs cérébrales</strong> et <strong>métastases</strong> — à l'<strong>Hôpital "
     "Cheikh Khalifa</strong> et à l'<strong>Hôpital Général de Casablanca</strong> (Sidi Bernoussi).</p>",
     "<p class=h-promesse>التكفل بجميع السرطانات الصلبة: <strong>الثدي</strong>، <strong>البروستاتا</strong>، "
     "<strong>الرئة</strong>، <strong>السرطانات الهضمية</strong>، <strong>السرطانات النسائية</strong>، <strong>الأنف والأذن "
     "والحنجرة</strong>، <strong>السرطانات البولية</strong>، <strong>أورام الدماغ</strong> و<strong>النقائل</strong>، في "
     "<strong>مستشفى الشيخ خليفة</strong> و<strong>المستشفى العام بالدار البيضاء</strong> (سيدي البرنوصي).</p>"),
    ("<p class=h-second>Déjà un diagnostic ? <a href=second-avis-cancer-maroc>Demander un second avis</a></p>",
     "<p class=h-second>هل لديك تشخيص بالفعل؟ <a href=/second-avis-cancer-maroc>اطلب رأيًا طبيًا ثانيًا</a></p>"),
    ("Hôpital Cheikh Khalifa et Hôpital Général de Casablanca</li>",
     "مستشفى الشيخ خليفة والمستشفى العام بالدار البيضاء</li>"),
    ("Formée à Paris et à Lausanne : Sorbonne, Gustave Roussy, Institut Curie, Georges-Pompidou, Pitié-Salpêtrière, "
     "Saint-Louis, CHUV ; puis médecin à l'Institut Bergonié (Bordeaux)</li>",
     "تكوين في باريس ولوزان: السوربون، غوستاف روسي، معهد كوري، جورج بومبيدو، بيتييه سالبيتريير، سان لوي، "
     "المستشفى الجامعي بلوزان؛ ثم طبيبة في معهد بيرغونيي (بوردو)</li>"),
    ("Avis patients : 5,0 sur Google</li>", "تقييم المرضى: 5.0 على Google</li>"),
    ('alt="Dr Rita Bentahila, oncologue radiothérapeute à Casablanca"',
     'alt="الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة بالدار البيضاء"'),
    ("<figcaption><b>Dr Rita Bentahila</b><span>Oncologue-radiothérapeute</span></figcaption>",
     f"<figcaption><b>{NOM}</b><span>طبيبة الأورام والعلاج بالأشعة</span></figcaption>"),
    # situations
    ("<span class=eyebrow>Par où commencer</span>", "<span class=eyebrow>من أين أبدأ</span>"),
    ("<h2>Vous êtes dans l'une de ces situations ?</h2>", "<h2>هل أنت في إحدى هذه الحالات؟</h2>"),
    ("<h3>On vient de vous annoncer un cancer</h3><p>Vous avez un compte rendu de biopsie et beaucoup de questions. Une "
     "consultation pour comprendre votre maladie et les traitements possibles.</p><span class=lien>Prendre rendez-vous →</span>",
     "<h3>تم إخبارك للتو بإصابتك بالسرطان</h3><p>لديك تقرير خزعة وكثير من الأسئلة. استشارة لفهم مرضك والعلاجات "
     "الممكنة.</p><span class=lien>احجز موعدًا ←</span>"),
    ("<h3>Vous souhaitez un second avis</h3><p>Un traitement vous a été proposé et vous voulez être sûr qu'il est le bon. "
     "Le Dr Bentahila relit votre dossier complet.</p><span class=lien>Demander un second avis →</span>",
     "<h3>تريد رأيًا طبيًا ثانيًا</h3><p>اقتُرح عليك علاج وتريد التأكد من أنه المناسب. تراجع الدكتورة بنتهيلة ملفك "
     "كاملًا.</p><span class=lien>اطلب رأيًا ثانيًا ←</span>"),
    ("<h3>On vous a prescrit une radiothérapie</h3><p>Le déroulement des séances, les effets à attendre, la prise en "
     "charge : ce qu'il faut savoir avant de commencer.</p><span class=lien>Comprendre la radiothérapie →</span>",
     "<h3>وُصف لك علاج بالأشعة</h3><p>سير الجلسات، والآثار المتوقعة، والتكفل: ما يجب معرفته قبل البدء.</p>"
     "<span class=lien>فهم العلاج بالأشعة ←</span>"),
    ("<h3>Vous vivez à l'étranger</h3><p>Marocains du monde ou patients d'autres pays : préparez votre venue et votre "
     "consultation à Casablanca.</p><span class=lien>Préparer votre venue →</span>",
     "<h3>تعيش خارج المغرب</h3><p>مغاربة العالم أو مرضى من بلدان أخرى: حضّر قدومك واستشارتك بالدار البيضاء.</p>"
     "<span class=lien>حضّر قدومك ←</span>"),
    ("<p class=sec-pied>Un symptôme vous inquiète ? <a href=quand-consulter-oncologue-casablanca>Quand consulter un oncologue</a></p>",
     "<p class=sec-pied>هل يقلقك عرض ما؟ <a href=/quand-consulter-oncologue-casablanca>متى تستشير طبيب الأورام</a></p>"),
    # étapes
    ("<span class=\"eyebrow eyebrow-clair\">Votre première consultation</span>",
     "<span class=\"eyebrow eyebrow-clair\">استشارتك الأولى</span>"),
    ("<h2>Comment se passe votre prise en charge</h2>", "<h2>كيف يتم التكفل بك</h2>"),
    ("<li><h3>Vous prenez contact</h3><p>Par téléphone, WhatsApp ou formulaire. Le secrétariat vous propose un rendez-vous "
     "et vous dit quoi apporter.</p></li>",
     "<li><h3>تتواصل معنا</h3><p>بالهاتف أو واتساب أو عبر الاستمارة. تقترح عليك الكتابة موعدًا وتخبرك بما يجب "
     "إحضاره.</p></li>"),
    ("<li><h3>Vous rassemblez votre dossier</h3><p>Biopsie, imageries, comptes rendus, prise de sang. S'il manque un "
     "document, on s'organise.</p></li>",
     "<li><h3>تجمع ملفك</h3><p>الخزعة، فحوصات التصوير، التقارير، تحليل الدم. وإذا نقصت وثيقة، نتدبّر الأمر معًا.</p></li>"),
    ("<li><h3>La consultation</h3><p>Le Dr Bentahila étudie votre dossier, vous examine et vous explique avec des mots "
     "simples les traitements possibles. Vous repartez avec un plan clair.</p></li>",
     "<li><h3>الاستشارة</h3><p>تدرس الدكتورة بنتهيلة ملفك، وتفحصك، وتشرح لك بكلمات بسيطة العلاجات الممكنة. وتغادر "
     "بخطة واضحة.</p></li>"),
    ("<li><h3>Le traitement et le suivi</h3><p>Radiothérapie et traitements médicaux sont organisés à Casablanca, en lien "
     "avec votre chirurgien et votre médecin traitant. Les demandes d'accord préalable et d'ALD sont préparées avec vous.</p></li>",
     "<li><h3>العلاج والمتابعة</h3><p>يُنظَّم العلاج بالأشعة والعلاجات الدوائية بالدار البيضاء، بالتنسيق مع جرّاحك "
     "وطبيبك المعالج. وتُحضَّر معك طلبات الموافقة المسبقة وطلب ALD.</p></li>"),
    # accompagnement
    ("alt=\"Le Dr Rita Bentahila valide le plan de traitement d'une radiothérapie (dosimétrie)\"",
     "alt=\"الدكتورة غيثة بنتهيلة تصادق على خطة علاج بالأشعة (قياس الجرعات)\""),
    ("<figcaption>Validation d'un plan de radiothérapie : chaque traitement est calculé et vérifié avant la première séance.</figcaption>",
     "<figcaption>المصادقة على خطة علاج بالأشعة: يُحسب كل علاج ويُراجَع قبل الجلسة الأولى.</figcaption>"),
    ("<span class=eyebrow>Votre accompagnement</span><h2>Vous n'êtes pas seul face à la maladie.</h2>",
     "<span class=eyebrow>مرافقتك</span><h2>لست وحدك في مواجهة المرض.</h2>"),
    ("<p>« Quand on vous annonce un cancer, le plus important est de <strong>savoir que vous êtes soutenu et écouté</strong>. "
     "Je prends le temps de vous expliquer chaque étape, et chaque décision est prise <strong>avec vous</strong>. »</p>"
     "<span class=cit-sign>Dr Rita Bentahila · Oncologue Radiothérapeute</span>",
     "<p>«عندما يُعلَن لك عن إصابتك بالسرطان، فأهم شيء هو أن <strong>تعرف أنك مدعوم وأن هناك من يُصغي إليك</strong>. "
     "أخصّص الوقت لأشرح لك كل مرحلة، وكل قرار يُتَّخذ <strong>معك</strong>.»</p>"
     f"<span class=cit-sign>{NOM} · طبيبة الأورام والعلاج بالأشعة</span>"),
    ("<h3>Une expertise scientifique internationale</h3><p>Une pratique médicale fondée sur les recommandations des "
     "sociétés savantes internationales (ESMO, ESTRO, NCCN).</p>",
     "<h3>خبرة علمية دولية</h3><p>ممارسة طبية مبنية على توصيات الجمعيات العلمية الدولية مثل ESMO و ESTRO و NCCN.</p>"),
    ("<h3>Un interlocuteur unique pour coordonner vos soins</h3><p>Qu'il s'agisse de traitements médicaux (chimiothérapie, "
     "immunothérapie, thérapies ciblées, hormonothérapie) ou de radiothérapie de précision, vous gardez <strong>un repère "
     "fixe</strong> qui centralise et supervise l'ensemble de votre parcours.</p>",
     "<h3>محاور واحد لتنسيق علاجك</h3><p>سواء تعلّق الأمر بالعلاجات الدوائية (العلاج الكيميائي، العلاج المناعي، "
     "العلاجات الموجّهة، العلاج الهرموني) أو بالعلاج الدقيق بالأشعة، يبقى لديك <strong>مرجع ثابت</strong> يجمع "
     "مسارك العلاجي كاملًا ويشرف عليه.</p>"),
    ("<h3>Du temps pour vous, à chaque consultation</h3><p>Parce que l'angoisse naît de l'inconnu, nous prenons le temps "
     "nécessaire pour traduire le jargon médical en mots simples, analyser vos examens et répondre à <strong>toutes vos "
     "questions</strong>, sans jamais presser la consultation.</p>",
     "<h3>وقت مخصّص لك في كل استشارة</h3><p>لأن القلق يولد من المجهول، نأخذ الوقت اللازم لتبسيط المصطلحات الطبية، "
     "وتحليل فحوصاتك، والإجابة عن <strong>جميع أسئلتك</strong>، دون استعجال الاستشارة أبدًا.</p>"),
    ("<p class=formations-t>Formation et expérience dans des centres de référence, en France et en Suisse :</p>",
     "<p class=formations-t>تكوين وخبرة في مراكز مرجعية بفرنسا وسويسرا:</p>"),
    ("<ul class=formations><li>Sorbonne Université</li><li>Institut Gustave Roussy</li><li>Institut Curie</li><li>Hôpital "
     "Européen Georges-Pompidou</li><li>Pitié-Salpêtrière</li><li>Hôpital Saint-Louis</li><li>CHUV Lausanne</li><li>Institut "
     "Bergonié</li></ul>",
     "<ul class=formations><li>جامعة السوربون</li><li>معهد غوستاف روسي</li><li>معهد كوري</li><li>المستشفى الأوروبي "
     "جورج بومبيدو</li><li>مستشفى بيتييه سالبيتريير</li><li>مستشفى سان لوي</li><li>المستشفى الجامعي بلوزان (CHUV)</li>"
     "<li>معهد بيرغونيي</li></ul>"),
    ("<p class=pq-lien><a class=btn-lien href=a-propos-casablanca>Voir le parcours du Dr Bentahila</a></p>",
     "<p class=pq-lien><a class=btn-lien href=/a-propos-casablanca>اكتشف مسار الدكتورة بنتهيلة</a></p>"),
    # cancers
    ("<span class=eyebrow>Cancers traités</span>\n<h2>Cancers pris en charge</h2><p>Choisissez votre cancer pour découvrir "
     "les examens, les traitements et le déroulement de la prise en charge. Voir aussi <a href=\"cancers-plus-frequents-maroc\">"
     "les cancers les plus fréquents au Maroc</a>.</p>",
     "<span class=eyebrow>السرطانات التي نعالجها</span>\n<h2>السرطانات المشمولة بالتكفل</h2><p>اختر نوع السرطان لتتعرّف "
     "على الفحوصات والعلاجات وسير التكفل. انظر أيضًا <a href=\"/cancers-plus-frequents-maroc\">السرطانات الأكثر شيوعًا "
     "في المغرب</a>.</p>"),
    ("href=cancers-casablanca>Voir tous les cancers</a>", "href=/cancers-casablanca>جميع السرطانات</a>"),
    ("<b>Cancer du sein</b><small>Chirurgie conservatrice, radiothérapie, traitements médicaux</small>",
     "<b>سرطان الثدي</b><small>الجراحة المحافظة، العلاج بالأشعة، العلاجات الدوائية</small>"),
    ("<b>Cancer de la prostate</b><small>Radiothérapie, curiethérapie, hormonothérapie</small>",
     "<b>سرطان البروستاتا</b><small>العلاج بالأشعة، العلاج الإشعاعي الموضعي، العلاج الهرموني</small>"),
    ("<b>Cancer du poumon</b><small>Non à petites cellules · À petites cellules</small>",
     "<b>سرطان الرئة</b><small>غير صغير الخلايا · صغير الخلايا</small>"),
    ("<b>Cancers gynécologiques</b><small>Col de l'utérus · Endomètre · Ovaire · Vulve · Vagin</small>",
     "<b>السرطانات النسائية</b><small>عنق الرحم · بطانة الرحم · المبيض · الفرج · المهبل</small>"),
    ("<b>Cancers digestifs</b><small>Côlon · Rectum · Estomac · Œsophage · Foie · Pancréas</small>",
     "<b>السرطانات الهضمية</b><small>القولون · المستقيم · المعدة · المريء · الكبد · البنكرياس</small>"),
    ("<b>Cancers ORL</b><small>Bouche · Larynx · Pharynx · Cavum · Thyroïde</small>",
     "<b>سرطانات الأنف والأذن والحنجرة</b><small>الفم · الحنجرة · البلعوم · البلعوم الأنفي · الغدة الدرقية</small>"),
    ("<b>Cancers urologiques</b><small>Vessie · Rein · Testicule</small>",
     "<b>السرطانات البولية</b><small>المثانة · الكلية · الخصية</small>"),
    ("<b>Tumeurs cérébrales</b><small>Glioblastome · Méningiome · Métastases cérébrales</small>",
     "<b>أورام الدماغ</b><small>الورم الأرومي الدبقي · الورم السحائي · النقائل الدماغية</small>"),
    ("<b>Métastases</b><small>Osseuses · Vertébrales · Cérébrales · Pulmonaires</small>",
     "<b>النقائل</b><small>العظمية · الفقرية · الدماغية · الرئوية</small>"),
    ("<b>Sarcomes</b><small>Tumeurs rares des os et des tissus mous</small>",
     "<b>الساركوما</b><small>أورام نادرة في العظام والأنسجة الرخوة</small>"),
    # traitements
    ("<span class=eyebrow>Traitements</span><h2>Quel traitement pour votre situation ?</h2>",
     "<span class=eyebrow>العلاجات</span><h2>أي علاج يناسب حالتك؟</h2>"),
    ("<p class=trt-intro>Deux grandes familles de traitements, souvent associées. Le choix est fait <strong>avec vous</strong>, "
     "selon votre cas.</p>",
     "<p class=trt-intro>عائلتان كبيرتان من العلاجات، وغالبًا ما يُجمع بينهما. ويُتَّخذ الاختيار <strong>معك</strong> حسب "
     "حالتك.</p>"),
    ("<p class=trt-intro>Le Dr Bentahila réalise notamment la <a href=curietherapie-casablanca>curiethérapie</a> à haut débit "
     "des cancers du <a href=cancer-col-uterus-casablanca>col de l'utérus</a>, de l'<a href=cancer-endometre-casablanca>"
     "endomètre</a> et de la <a href=cancer-prostate-casablanca>prostate</a> : à l'Hôpital Cheikh Khalifa, et dans une "
     "clinique partenaire pour les patients suivis à l'Hôpital Général. Voir aussi les <a href=cancers-gynecologiques-casablanca>"
     "cancers gynécologiques</a>.</p>",
     "<p class=trt-intro>تُجري الدكتورة بنتهيلة على الخصوص <a href=/curietherapie-casablanca>العلاج الإشعاعي الموضعي</a> "
     "عالي الجرعة لسرطانات <a href=/cancer-col-uterus-casablanca>عنق الرحم</a> و<a href=/cancer-endometre-casablanca>"
     "بطانة الرحم</a> و<a href=/cancer-prostate-casablanca>البروستاتا</a>: في مستشفى الشيخ خليفة، وفي مصحة شريكة "
     "للمرضى الذين يُتابَعون في المستشفى العام. انظر أيضًا <a href=/cancers-gynecologiques-casablanca>السرطانات "
     "النسائية</a>.</p>"),
    ("<b>Radiothérapie</b><p>Radiothérapie externe, stéréotaxique, guidée par l'image, curiethérapie : un traitement local "
     "précis et indolore.</p>",
     "<b>العلاج بالأشعة</b><p>العلاج بالأشعة الخارجية، والتجسيمي، والموجَّه بالصور، والعلاج الإشعاعي الموضعي: علاج "
     "موضعي دقيق وغير مؤلم.</p>"),
    ("<b>Traitements médicaux</b><p>Chimiothérapie, immunothérapie, thérapies ciblées, hormonothérapie : ils agissent dans "
     "tout le corps.</p>",
     "<b>العلاجات الدوائية</b><p>العلاج الكيميائي، العلاج المناعي، العلاجات الموجّهة، العلاج الهرموني: تعمل في الجسم "
     "كله.</p>"),
    ("<b>Second avis oncologique</b><p>Confirmation ou ajustement de votre plan de traitement par un oncologue-radiothérapeute.</p>",
     "<b>رأي طبي ثانٍ في الأورام</b><p>تأكيد خطة علاجك أو تعديلها من طرف طبيبة الأورام والعلاج بالأشعة.</p>"),
    ("<p class=pq-lien><a class=btn-lien href=traitements-cancer-casablanca>Voir tous les traitements en détail</a></p>",
     "<p class=pq-lien><a class=btn-lien href=/traitements-cancer-casablanca>جميع العلاجات بالتفصيل</a></p>"),
    ("alt=\"Le Dr Rita Bentahila réalise une curiethérapie au bloc opératoire, à Casablanca\"",
     "alt=\"الدكتورة غيثة بنتهيلة تُجري علاجًا إشعاعيًا موضعيًا في غرفة العمليات بالدار البيضاء\""),
    ("<figcaption>Curiethérapie au bloc opératoire : le traitement est guidé en direct par l'échographie.</figcaption>",
     "<figcaption>العلاج الإشعاعي الموضعي في غرفة العمليات: يوجَّه العلاج مباشرة بالفحص بالصدى.</figcaption>"),
    # avis
    ("<span class=eyebrow>Avis patients</span>\n<h2>Ce que disent les patients sur Google</h2>",
     "<span class=eyebrow>آراء المرضى</span>\n<h2>ماذا يقول المرضى على Google</h2>"),
    ("<span class=avis-note>5,0</span><span><span class=etoiles aria-label=\"Note de 5 sur 5\">★★★★★</span><br><small>Note "
     "moyenne sur Google</small></span>",
     "<span class=avis-note>5.0</span><span><span class=etoiles aria-label=\"تقييم 5 من 5\">★★★★★</span><br><small>متوسط "
     "التقييم على Google</small></span>"),
    ("rel=noopener target=_blank>Donner mon avis sur Google</a>", "rel=noopener target=_blank>أضف تقييمك على Google</a>"),
    ("rel=noopener target=_blank>Voir tous les avis sur Google</a>", "rel=noopener target=_blank>جميع التقييمات على Google</a>"),
    # guides
    ("<span class=eyebrow>Guides patients</span>\n<h2>L'essentiel à savoir avant votre consultation</h2><p>Les réponses "
     "claires aux questions les plus fréquentes.</p>",
     "<span class=eyebrow>أدلة المرضى</span>\n<h2>ما يجب معرفته قبل استشارتك</h2><p>أجوبة واضحة عن الأسئلة الأكثر "
     "تكرارًا.</p>"),
    ("href=articles-cancer-casablanca>Voir tous les guides patients</a>", "href=/articles-cancer-casablanca>جميع أدلة المرضى</a>"),
    ("<small>Cancer du sein</small><b>Symptômes du cancer du sein : les signes à ne pas ignorer</b>",
     "<small>سرطان الثدي</small><b>أعراض سرطان الثدي: العلامات التي لا يجب تجاهلها</b>"),
    ("<small>Consultation</small><b>Quand consulter un oncologue ?</b>",
     "<small>الاستشارة</small><b>متى تستشير طبيب الأورام؟</b>"),
    ("<small>Effets secondaires</small><b>Effets secondaires de la radiothérapie : à quoi s'attendre</b>",
     "<small>الآثار الجانبية</small><b>الآثار الجانبية للعلاج بالأشعة: ماذا تتوقع</b>"),
    ("<small>Prise en charge</small><b>Coût de la radiothérapie : CNSS, CNOPS et mutuelles</b>",
     "<small>التكفل</small><b>تكلفة العلاج بالأشعة: التكفل من CNSS أو CNOPS أو التعاضديات</b>"),
    # lieux
    ("<span class=eyebrow>Lieux de consultation</span>\n<h2>Deux établissements à Casablanca</h2><p>Consultations du "
     "<strong>lundi au vendredi</strong>, sur rendez-vous. Un seul numéro pour les deux sites : <a href=tel:+212782426808>"
     "+212 7 82 42 68 08</a>.</p>",
     "<span class=eyebrow>أماكن الاستشارة</span>\n<h2>مؤسستان بالدار البيضاء</h2><p>الاستشارات من <strong>الاثنين إلى "
     f"الجمعة</strong>، بموعد مسبق. رقم واحد للمؤسستين: <a href=tel:+212782426808>{TEL}</a>.</p>"),
    ("alt=\"Hôpital Universitaire International Cheikh Khalifa Ibn Zaid à Casablanca, où consulte et traite le Dr Rita Bentahila\"",
     "alt=\"المستشفى الجامعي الدولي الشيخ خليفة بن زايد بالدار البيضاء، حيث تستقبل الدكتورة غيثة بنتهيلة مرضاها وتعالجهم\""),
    ("Hay Hassani</span><h3>Hôpital Universitaire International Cheikh Khalifa Ibn Zaid</h3><p>Consultations, "
     "radiothérapie et traitements médicaux du cancer.</p>",
     "الحي الحسني</span><h3>المستشفى الجامعي الدولي الشيخ خليفة بن زايد</h3><p>الاستشارات، والعلاج "
     "بالأشعة، والعلاجات الدوائية للسرطان.</p>"),
    ("Casa Oum Rabii, Avenue Mohamed Taieb Naciri, Hay Hassani, Casablanca</p>",
     "كازا أم الربيع، شارع محمد الطيب الناصري، الحي الحسني، الدار البيضاء</p>"),
    ("alt=\"Façade de l'Hôpital Général de Casablanca (HGC) à Sidi Bernoussi, où consulte et traite le Dr Rita Bentahila\"",
     "alt=\"واجهة المستشفى العام بالدار البيضاء بسيدي البرنوصي، حيث تستقبل الدكتورة غيثة بنتهيلة مرضاها وتعالجهم\""),
    ("Sidi Bernoussi</span><h3>Hôpital Général de Casablanca</h3><p>Consultations, radiothérapie et "
     "traitements médicaux du cancer.</p>",
     "سيدي البرنوصي</span><h3>المستشفى العام بالدار البيضاء</h3><p>الاستشارات، والعلاج بالأشعة، "
     "والعلاجات الدوائية للسرطان.</p>"),
    ("Boulevard du Maghreb Arabe, Sidi Bernoussi, Casablanca</p>",
     "شارع المغرب العربي، سيدي البرنوصي، الدار البيضاء</p>"),
    ("rel=noopener target=_blank>Itinéraire</a>", "rel=noopener target=_blank>الاتجاهات</a>"),
    # FAQ (titre)
    ("<span class=eyebrow>Questions fréquentes</span>\n<h2>Vos questions avant de prendre <span class=nw>rendez-vous</span></h2>",
     "<span class=eyebrow>أسئلة شائعة</span>\n<h2>أسئلتك قبل حجز الموعد</h2>"),
    ("<p class=sec-pied><a href=faq-casablanca>Toutes les questions fréquentes</a></p>",
     "<p class=sec-pied><a href=/faq-casablanca>جميع الأسئلة الشائعة</a></p>"),
    # bande finale
    ("<h2>Parlons de votre dossier</h2>\n<p>Le secrétariat vous répond du lundi au vendredi et vous propose un rendez-vous à "
     "Casablanca.</p>",
     "<h2>لنتحدث عن ملفك</h2>\n<p>تجيبك الكتابة من الاثنين إلى الجمعة وتقترح عليك موعدًا بالدار البيضاء.</p>"),
    ("<p class=bande-form><a href=contact#rdvForm>Ou faire une demande en ligne</a></p>",
     "<p class=bande-form><a href=/contact#rdvForm>أو قدّم طلبًا عبر الإنترنت</a></p>"),
    # liens des cartes (relatifs → absolus)
    ("<a class=situ href=contact>", "<a class=situ href=/contact>"),
]


def remplacer(s, avant, apres, n=None):
    c = s.count(avant)
    if c == 0 or (n is not None and c != n):
        sys.exit(f"Texte introuvable ou modifié dans l'accueil français ({c}×) : {avant[:90]}")
    return s.replace(avant, apres)


def faq_html():
    out = ["<div class=acc-list>"]
    for i, (q, r) in enumerate(FAQ):
        out.append(f"<details class=acc-it{' open' if i == 0 else ''}><summary>{q}</summary><div class=acc-body>{r}</div></details>")
    return "".join(out) + "</div>"


def faq_jsonld():
    def txt(h):
        return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", h))).strip()
    return {"@type": "FAQPage", "@id": f"{SITE}/ar/#faq", "inLanguage": "ar-MA",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": txt(r)}}
                           for q, r in FAQ]}


def main():
    fr = open("index.html", encoding="utf-8").read()
    i, j = fr.index("<main"), fr.index("</main>") + len("</main>")
    main_ = fr[i:j].replace("\xa0", " ").replace("\u202f", " ")
    for avant, apres in T:
        main_ = remplacer(main_, avant, apres)
    # questions fréquentes
    a = main_.index("<div class=acc-list>")
    b = main_.index("</div>\n<p class=sec-pied><a href=/faq-casablanca>")
    main_ = main_[:a] + faq_html() + main_[b + len("</div>"):]
    # textes répétés
    main_ = main_.replace(WA_FR, WA_AR)
    main_ = main_.replace('aria-label="Appeler le +212 7 82 42 68 08"', ARIA_TEL)
    main_ = re.sub(r"(</svg>)?Appeler</a>", lambda m: (m.group(1) or "") + "اتصال</a>", main_)
    main_ = re.sub(r"(</svg>)?WhatsApp</a>", lambda m: (m.group(1) or "") + "واتساب</a>", main_)
    main_ = main_.replace('aria-label="5 étoiles sur 5"', 'aria-label="5 نجوم من 5"')
    main_ = main_.replace("<figcaption><span class=ini aria-hidden=true>", "<figcaption><span class=ini aria-hidden=true>")
    main_ = re.sub(r"(<span class=ini aria-hidden=true>\w</span>)Avis Google", r"\1تقييم على Google", main_)
    # avis Google : citations dans leur langue d'origine ; l'avis en arabe passe en premier
    main_ = re.sub(r"<blockquote>(?=[^<]*[A-Za-z])", "<blockquote dir=ltr lang=fr>", main_)
    avis = re.findall(r"<figure class=avis>.*?</figure>", main_, re.S)
    ar = [x for x in avis if "lang=ar" in x]
    if ar:
        k = main_.index(avis[0])
        main_ = main_.replace(ar[0], "", 1)
        main_ = main_[:k] + ar[0] + main_[k:]
    # liens internes et images : chemins absolus (la page est servie sous /ar/)
    main_ = re.sub(r'href=("?)(?!/|https?:|tel:|mailto:|#)([a-z0-9][\w.-]*(?:#[\w-]+)?)',
                   lambda m: f"href={m.group(1)}/{m.group(2)}", main_)
    main_ = re.sub(r'(src|srcset)=("?)(?!/|https?:)([\w-]+\.(?:jpg|webp|avif|png|svg))', r"\1=\2/\3", main_)
    main_ = re.sub(r'srcset="([^"]+)"', lambda m: 'srcset="' + re.sub(r"(^|, )(?!/)([\w-]+\.\w+)", r"\1/\2", m.group(1)) + '"', main_)

    # en-tête du document
    head = fr[:fr.index("<body")]
    head = head.replace("<html lang=fr>", "<html dir=rtl lang=ar>", 1)
    head = re.sub(r"<title>.*?</title>", f"<title>{TITRE}</title>", head)
    head = re.sub(r'<meta content="[^"]*" name=description>', f'<meta content="{DESCRIPTION}" name=description>', head)
    head = re.sub(r'<meta content="[^"]*" name=keywords>', "", head)
    head = head.replace("<meta content=fr_MA property=og:locale><meta content=ar_MA property=og:locale:alternate>",
                        "<meta content=ar_MA property=og:locale><meta content=fr_MA property=og:locale:alternate>")
    head = re.sub(r'<meta content="[^"]*" property=og:site_name>',
                  f'<meta content="{NOM} — طبيبة الأورام والعلاج بالأشعة بالدار البيضاء" property=og:site_name>', head)
    for p in ("og:title", "twitter:title"):
        head = re.sub(rf'<meta content="[^"]*" (property|name)={p}>', rf'<meta content="{TITRE}" \1={p}>', head)
    for p in ("og:description", "twitter:description"):
        head = re.sub(rf'<meta content="[^"]*" (property|name)={p}>', rf'<meta content="{DESCRIPTION}" \1={p}>', head)
    head = head.replace(f"<meta content={SITE}/ property=og:url>", f"<meta content={SITE}/ar/ property=og:url>")
    head = re.sub(r'<meta content="[^"]*" property=og:image:alt>',
                  '<meta content="الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة بالدار البيضاء" property=og:image:alt>', head)
    head = head.replace(f'<link rel="canonical" href="{SITE}/">', f'<link rel="canonical" href="{SITE}/ar/">')
    head = re.sub(r'(href|src)=(?!["/]|https?:)([\w./-]+)', r"\1=/\2", head)
    # polices latines non préchargées en arabe (le texte est en Cairo ; audit SEO technique, déc. 2026)
    head = re.sub(r"<link rel=preload href=/fonts/(?:PlusJakartaSans|Inter2)-[\w-]+\.woff2 as=font type=font/woff2 crossorigin>", "", head)
    head = head.replace('<link href=/css/ds.css', '<link rel=preload href=/fonts/Cairo-arabic-695c59aa.woff2 as=font '
                        'type=font/woff2 crossorigin><link href=/css/ds.css')
    # données structurées : page et FAQ en arabe, le reste (médecin, hôpitaux) identique
    m = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', head, re.S)
    d = json.loads(m.group(2))
    g = []
    for n in d["@graph"]:
        if n.get("@type") == "WebPage":
            n = dict(n, **{"@id": f"{SITE}/ar/#webpage", "url": f"{SITE}/ar/", "name": f"{NOM}، طبيبة أورام واختصاصية في العلاج بالأشعة بالدار البيضاء",
                            "description": DESCRIPTION, "inLanguage": "ar-MA", "dateModified": DATE})
        elif n.get("@type") == "FAQPage":
            n = faq_jsonld()
        g.append(n)
    d["@graph"] = g
    head = head[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + head[m.end(2):]

    # corps : en-tête et pied de page provisoires (remplacés par langue.py)
    k = fr.index(">", fr.index("<body")) + 1
    corps = fr[fr.index("<body"):k] + fr[k:i] + main_ + fr[j:]
    out = head + corps

    # contrôle : plus de français visible dans le contenu
    reste = []
    for t in re.findall(r">([^<>]+)<", main_):
        t = t.strip()
        if t and re.search(r"[A-Za-zÀ-ÿ]{4,}", t) and not re.search(r"[؀-ۿ]", t):
            reste.append(t[:60])
    avis_txt = " ".join(re.findall(r"<blockquote dir=ltr lang=fr>(.*?)</blockquote>", main_, re.S))
    reste = [t for t in reste if t not in avis_txt and t not in ("Google",)]
    if reste:
        sys.exit("Textes encore en français : " + repr(reste))
    open("ar/index.html", "w", encoding="utf-8").write(out)
    print("ar/index.html écrit")


if __name__ == "__main__":
    main()
