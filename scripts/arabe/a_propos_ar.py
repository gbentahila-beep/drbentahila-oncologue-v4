#!/usr/bin/env python3
"""Page arabe « À propos » (ar/a-propos-casablanca.html).

Usage : python3 scripts/arabe/a_propos_ar.py && python3 scripts/arabe/langue.py
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from moteur import (NOM, SITE, TEL, avis_arabe_en_premier, chemins_absolus, communs, controle, entete,  # noqa: E402
                    faq_jsonld, fil_ariane, mois, remplacer)

SLUG = "a-propos-casablanca"
DATE = "2026-12-13"
TITRE = "د. غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة بالدار البيضاء: المسار"
DESCRIPTION = ("الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة بالدار البيضاء، تكوّنت في باريس (السوربون، "
               "معهد كوري، غوستاف روسي) وبوردو ولوزان.")

T = [
    # en-tête de page
    ('<nav class=breadcrumb><a href="/">Accueil</a> › À propos</nav>',
     '<nav class=breadcrumb><a href="/">الرئيسية</a> › من نحن</nav>'),
    ("<span class=eyebrow>Parcours et expertise</span>", "<span class=eyebrow>المسار والخبرة</span>"),
    ("<h1 class=pg-h1>Dr Rita Bentahila <span class=ton>Oncologue Radiothérapeute à Casablanca</span></h1>",
     f"<h1 class=pg-h1>{NOM} <span class=ton>طبيبة الأورام والعلاج بالأشعة بالدار البيضاء</span></h1>"),
    ("<p>« Parce que chaque étape du traitement contre le cancer exige une précision scientifique absolue mais aussi "
     "une présence humaine de chaque instant, ma priorité est de vous offrir le temps, l'écoute et l'expertise que votre "
     "santé mérite. »</p><span class=cit-sign>— Dr Rita Bentahila</span>",
     "<p>«لأن كل مرحلة من مراحل علاج السرطان تتطلب دقة علمية مطلقة وحضورًا إنسانيًا في كل لحظة، فإن أولويتي هي "
     "أن أمنحك الوقت والإصغاء والخبرة التي تستحقها صحتك.»</p>"
     f"<span class=cit-sign>— {NOM}</span>"),
    ("<span>Rédigé par le <strong>Dr Rita Bentahila</strong> (Oncologue Radiothérapeute)<br>Mis à jour en décembre 2026</span>",
     f"<span>بقلم <strong>الدكتورة غيثة بنتهيلة</strong> (طبيبة الأورام والعلاج بالأشعة)<br>آخر تحديث: {mois(DATE)}</span>"),
    ('alt="Dr Rita Bentahila, oncologue radiothérapeute à Casablanca — Hôpital Universitaire International Cheikh Khalifa Ibn Zaid"',
     'alt="الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة بالدار البيضاء، المستشفى الجامعي الدولي الشيخ خليفة بن زايد"'),
    ("<figcaption><b>Dr Rita Bentahila</b><span>Oncologue-radiothérapeute à Casablanca</span></figcaption>",
     f"<figcaption><b>{NOM}</b><span>طبيبة الأورام والعلاج بالأشعة بالدار البيضاء</span></figcaption>"),
    # sommaire et encadré
    ('<summary>Sur cette page</summary><nav aria-label="Sur cette page"><a href="#essentiel">En bref</a><a href="#parcours">'
     'Parcours et formation</a><a href="#expertise">Ce que je fais</a><a href="#philosophie">Ma philosophie</a><a '
     'href="#publications">Recherche et publications</a><a href="#temoignages">Avis patients</a><a href="#infos-pratiques">'
     'Informations pratiques</a><a href="#faq">Questions fréquentes</a></nav>',
     '<summary>في هذه الصفحة</summary><nav aria-label="في هذه الصفحة"><a href="#essentiel">باختصار</a><a href="#parcours">'
     'المسار والتكوين</a><a href="#expertise">ما أقوم به</a><a href="#philosophie">فلسفتي</a><a href="#publications">'
     'البحث والمنشورات</a><a href="#temoignages">آراء المرضى</a><a href="#infos-pratiques">معلومات عملية</a><a '
     'href="#faq">أسئلة شائعة</a></nav>'),
    ("<div class=aside-rdv><p>Prendre rendez-vous</p><small>Du lundi au vendredi, de 9 h à 17 h, à Casablanca.</small>",
     "<div class=aside-rdv><p>احجز موعدًا</p><small>من الاثنين إلى الجمعة، من 9 صباحًا إلى 5 مساءً، بالدار البيضاء.</small>"),
    # en bref
    ('<h2 id="essentiel">En bref</h2>', '<h2 id="essentiel">باختصار</h2>'),
    ("<li><strong>Formation</strong> : Docteur en médecine et spécialiste en oncologie-radiothérapie (Sorbonne Université, "
     "Paris) · Internat à l'Institut Gustave Roussy, l'Institut Curie, l'Hôpital Européen Georges-Pompidou, l'Hôpital "
     "Saint-Louis, la Pitié-Salpêtrière et au CHUV (Lausanne) · Médecin à l'Institut Bergonié (Bordeaux).</li>",
     "<li><strong>التكوين</strong>: دكتوراه في الطب وتخصص في الأورام والعلاج بالأشعة (جامعة السوربون، باريس) · الإقامة "
     "في معهد غوستاف روسي، ومعهد كوري، والمستشفى الأوروبي جورج بومبيدو، ومستشفى سان لوي، ومستشفى بيتييه سالبيتريير، "
     "والمستشفى الجامعي بلوزان (CHUV) · طبيبة في معهد بيرغونيي (بوردو).</li>"),
    ("<li><strong>Consultations</strong> : Hôpital Universitaire International Cheikh Khalifa Ibn Zaid (Hay Hassani) et "
     "Hôpital Général de Casablanca (Sidi Bernoussi).</li>",
     "<li><strong>الاستشارات</strong>: المستشفى الجامعي الدولي الشيخ خليفة بن زايد (الحي الحسني) والمستشفى العام "
     "بالدار البيضاء (سيدي البرنوصي).</li>"),
    ("<li><strong>Contact</strong> : ", "<li><strong>الاتصال</strong>: "),
    # parcours
    ('<h2 id="parcours">Parcours et formation</h2>', '<h2 id="parcours">المسار والتكوين</h2>'),
    ("<li><b>2012 – 2018 · Études de médecine</b><span>Faculté de médecine de l'<strong>Université François-Rabelais</strong> "
     "(Tours). Master 1 de biologie cellulaire, physiologie et pathologie (2016) et stage de recherche clinique à "
     "l'Université Thammasat (Bangkok, 2016).</span></li>",
     "<li><b>2012 – 2018 · دراسة الطب</b><span>كلية الطب ب<strong>جامعة فرانسوا رابليه</strong> (تور). ماستر 1 في "
     "البيولوجيا الخلوية وعلم وظائف الأعضاء وعلم الأمراض (2016)، وتدريب في البحث السريري بجامعة ثاماسات (بانكوك، "
     "2016).</span></li>"),
    ("<li><b>2018 – 2023 · Internat en oncologie-radiothérapie, Sorbonne Université</b><span>Une formation dans les grands "
     "centres de référence :",
     "<li><b>2018 – 2023 · الإقامة في الأورام والعلاج بالأشعة، جامعة السوربون</b><span>تكوين في كبريات المراكز "
     "المرجعية:"),
    ("<li><strong>Institut Gustave Roussy</strong> (Villejuif) :<ul class=\"frise-l2\"><li>oncologie médicale</li><li>imagerie "
     "médicale</li><li>curiethérapie gynécologique et urologique</li><li>radiothérapie</li></ul></li>",
     "<li><strong>معهد غوستاف روسي</strong> (فيلجويف):<ul class=\"frise-l2\"><li>طب الأورام</li><li>التصوير الطبي</li>"
     "<li>العلاج الإشعاعي الموضعي للسرطانات النسائية والبولية</li><li>العلاج بالأشعة</li></ul></li>"),
    ("<li><strong>Institut Curie</strong> (Saint-Cloud) et centre de protonthérapie d'Orsay</li>",
     "<li><strong>معهد كوري</strong> (سان كلو) ومركز العلاج بالبروتونات في أورساي</li>"),
    ("<li><strong>Hôpital Européen Georges-Pompidou</strong> et <strong>Hôpital Saint-Louis</strong>, Paris</li>",
     "<li><strong>المستشفى الأوروبي جورج بومبيدو</strong> و<strong>مستشفى سان لوي</strong>، باريس</li>"),
    ("<li><strong>Centre Hospitalier Universitaire Vaudois (CHUV)</strong>, Lausanne : radiothérapie stéréotaxique</li>",
     "<li><strong>المستشفى الجامعي لكانتون فو (CHUV)</strong>، لوزان: العلاج بالأشعة التجسيمي</li>"),
    ("<li><strong>Hôpital de la Pitié-Salpêtrière</strong>, Paris</li>",
     "<li><strong>مستشفى بيتييه سالبيتريير</strong>، باريس</li>"),
    ("<li><b>2022 · Docteur en médecine, Sorbonne Université</b><span>Thèse réalisée à l'<strong>Institut Curie</strong> sur "
     "la radiothérapie de rattrapage guidée par l'imagerie après chirurgie du cancer de la prostate.</span></li>",
     "<li><b>2022 · دكتوراه في الطب، جامعة السوربون</b><span>أطروحة أُنجزت في <strong>معهد كوري</strong> حول العلاج "
     "بالأشعة الاستدراكي الموجَّه بالتصوير بعد جراحة سرطان البروستاتا.</span></li>"),
    ("<li><b>2022 · Certification aux bonnes pratiques de la recherche clinique</b><span>Centre Hospitalier Universitaire "
     "Vaudois (CHUV), Lausanne.</span></li>",
     "<li><b>2022 · شهادة الممارسات الجيدة في البحث السريري</b><span>المستشفى الجامعي لكانتون فو (CHUV)، لوزان."
     "</span></li>"),
    ("<li><b>2023 · Diplôme d'études spécialisées (DES) d'oncologie-radiothérapie</b><span>Sorbonne Université.</span></li>",
     "<li><b>2023 · شهادة الدراسات المتخصصة (DES) في الأورام والعلاج بالأشعة</b><span>جامعة السوربون.</span></li>"),
    ("<li><b>2023 · Formation nationale à la radioprotection des patients</b><span>Paris.</span></li>",
     "<li><b>2023 · التكوين الوطني في الوقاية من الإشعاع لحماية المرضى</b><span>باريس.</span></li>"),
    ("<li><b>2023 – 2024 · Médecin à l'Institut Bergonié</b><span>Centre de lutte contre le cancer de Bordeaux, service "
     "d'oncologie-radiothérapie.</span></li>",
     "<li><b>2023 – 2024 · طبيبة في معهد بيرغونيي</b><span>مركز مكافحة السرطان ببوردو، مصلحة الأورام والعلاج "
     "بالأشعة.</span></li>"),
    ("<li><b>Aujourd'hui · Casablanca</b><span>Hôpital Universitaire International Cheikh Khalifa Ibn Zaid et Hôpital "
     "Général de Casablanca.</span></li>",
     "<li><b>اليوم · الدار البيضاء</b><span>المستشفى الجامعي الدولي الشيخ خليفة بن زايد والمستشفى العام بالدار "
     "البيضاء.</span></li>"),
    ("<h3>Sociétés savantes</h3>", "<h3>الجمعيات العلمية</h3>"),
    ("<p>Membre de la <strong>SFjRO</strong> (Société Française des Jeunes Radiothérapeutes Oncologues), de l'<strong>AERIO"
     "</strong> (Association d'Enseignement et de Recherche des Internes en Oncologie), de l'<strong>ESTRO</strong> (European "
     "Society for Radiotherapy and Oncology) et de la <strong>SSRO</strong> (Société Suisse de Radio-Oncologie).</p>",
     "<p>عضوة في <strong>SFjRO</strong> (الجمعية الفرنسية لشباب أطباء العلاج بالأشعة)، و<strong>AERIO</strong> (جمعية "
     "التعليم والبحث للأطباء المقيمين في الأورام)، و<strong>ESTRO</strong> (الجمعية الأوروبية للعلاج بالأشعة والأورام)، "
     "و<strong>SSRO</strong> (الجمعية السويسرية للعلاج بالأشعة).</p>"),
    # ce que je fais
    ('<h2 id="expertise">Ce que je fais concrètement</h2><p>Je prends en charge <strong>tous les stades de cancer</strong>, du '
     "diagnostic initial au suivi à long terme.</p><p>Mon expertise inclut la <strong>radiothérapie</strong> (externe, "
     "stéréotaxique, curiethérapie) ainsi que la prescription et le suivi des <strong>traitements médicaux</strong> "
     "(chimiothérapie, immunothérapie, thérapies ciblées, hormonothérapie).</p>",
     '<h2 id="expertise">ما أقوم به عمليًا</h2><p>أتكفّل <strong>بجميع مراحل السرطان</strong>، من التشخيص الأول إلى '
     "المتابعة على المدى الطويل.</p><p>تشمل خبرتي <strong>العلاج بالأشعة</strong> (الخارجي، والتجسيمي، والعلاج "
     "الإشعاعي الموضعي)، وكذلك وصف <strong>العلاجات الدوائية</strong> ومتابعتها (العلاج الكيميائي، العلاج المناعي، "
     "العلاجات الموجّهة، العلاج الهرموني).</p>"),
    ('alt="Le Dr Rita Bentahila réalise une curiethérapie au bloc opératoire"',
     'alt="الدكتورة غيثة بنتهيلة تُجري علاجًا إشعاعيًا موضعيًا في غرفة العمليات"'),
    ("<figcaption>Curiethérapie au bloc opératoire, guidée par l'échographie.</figcaption>",
     "<figcaption>العلاج الإشعاعي الموضعي في غرفة العمليات، موجَّه بالفحص بالصدى.</figcaption>"),
    ("alt=\"Le Dr Rita Bentahila valide le plan de traitement d'une radiothérapie (dosimétrie)\"",
     "alt=\"الدكتورة غيثة بنتهيلة تصادق على خطة علاج بالأشعة (قياس الجرعات)\""),
    ("<figcaption>Validation d'un plan de radiothérapie avant la première séance.</figcaption>",
     "<figcaption>المصادقة على خطة علاج بالأشعة قبل الجلسة الأولى.</figcaption>"),
    ('alt="Le Dr Rita Bentahila surveille une séance de radiothérapie stéréotaxique depuis le poste de commande"',
     'alt="الدكتورة غيثة بنتهيلة تراقب جلسة علاج بالأشعة التجسيمي من غرفة التحكم"'),
    ("<figcaption>Surveillance d'une séance de radiothérapie stéréotaxique depuis le poste de commande.</figcaption>",
     "<figcaption>مراقبة جلسة علاج بالأشعة التجسيمي من غرفة التحكم.</figcaption>"),
    ("<h3>Votre situation, le bon point de départ</h3>", "<h3>حالتك، ونقطة الانطلاق المناسبة</h3>"),
    ("<thead><tr><th>Votre situation</th><th>Où commencer</th></tr></thead>",
     "<thead><tr><th>حالتك</th><th>من أين تبدأ</th></tr></thead>"),
    ("<td>On vient de vous annoncer un cancer</td><td><a href=contact>Prendre un premier rendez-vous →</a></td>",
     "<td>تم إخبارك للتو بإصابتك بالسرطان</td><td><a href=contact>احجز موعدًا أول ←</a></td>"),
    ("<td>Un traitement vous a été proposé et vous avez un doute</td><td><a href=second-avis-cancer-maroc>Demander un second "
     "avis →</a></td>",
     "<td>اقتُرح عليك علاج ولديك شك</td><td><a href=second-avis-cancer-maroc>اطلب رأيًا طبيًا ثانيًا ←</a></td>"),
    ("<td>Vous devez commencer une radiothérapie</td><td><a href=radiotherapie-cancer-casablanca>Comprendre la radiothérapie "
     "→</a></td>",
     "<td>ستبدأ علاجًا بالأشعة</td><td><a href=radiotherapie-cancer-casablanca>فهم العلاج بالأشعة ←</a></td>"),
    ("<td>Une chimiothérapie ou une immunothérapie est prévue</td><td><a href=traitements-medicaux-cancer-casablanca>Les "
     "traitements médicaux →</a></td>",
     "<td>من المقرر أن تخضع لعلاج كيميائي أو مناعي</td><td><a href=traitements-medicaux-cancer-casablanca>العلاجات "
     "الدوائية ←</a></td>"),
    ("<td>Vous venez d'un autre pays</td><td><a href=patients-internationaux>Préparer votre venue à Casablanca →</a></td>",
     "<td>تأتي من بلد آخر</td><td><a href=patients-internationaux>حضّر قدومك إلى الدار البيضاء ←</a></td>"),
    # philosophie
    ('<h2 id="philosophie">Ma philosophie</h2><p>Environ <strong>30 minutes</strong> sont dédiées à chaque consultation pour '
     "relire minutieusement votre dossier, examiner vos images, vous expliquer la situation et répondre à toutes vos "
     "questions. Par sécurité, aucune prescription n'est faite à distance.</p>",
     '<h2 id="philosophie">فلسفتي</h2><p>تُخصَّص حوالي <strong>30 دقيقة</strong> لكل استشارة من أجل مراجعة ملفك بدقة، '
     "وفحص صورك، وشرح وضعيتك، والإجابة عن جميع أسئلتك. ولأسباب تتعلق بالسلامة، لا تُوصف أي أدوية عن بُعد.</p>"),
    # publications
    ('<h2 id="publications">Recherche &amp; publications internationales</h2><p>Autrice de <strong>7 articles scientifiques'
     "</strong> publiés dans des revues internationales à comité de lecture, notamment <em>Cancers (Basel)</em>, <em>Cancer "
     "Medicine</em>, <em>Neuro-Oncology</em> et <em>European Urology Oncology</em>.</p>",
     '<h2 id="publications">البحث والمنشورات الدولية</h2><p>مؤلفة <strong>7 مقالات علمية</strong> منشورة في مجلات '
     "دولية محكَّمة، منها <em dir=ltr>Cancers (Basel)</em>، و<em dir=ltr>Cancer Medicine</em>، و<em dir=ltr>Neuro-Oncology</em>، "
     "و<em dir=ltr>European Urology Oncology</em>.</p>"),
    ("<b>Cancers du col de l'utérus localement avancés : expérience d'un réseau de soins pour les patientes des départements "
     "d'outre-mer</b>",
     "<b>سرطانات عنق الرحم المتقدمة موضعيًا: تجربة شبكة علاجية لمريضات أقاليم ما وراء البحار الفرنسية</b>"),
    ("<b>Impact de la sarcopénie sur la survie et la tolérance du traitement dans les cancers ORL traités par "
     "radiochimiothérapie</b>",
     "<b>تأثير ضمور العضلات على البقاء وتحمّل العلاج في سرطانات الأنف والأذن والحنجرة المعالَجة بالعلاج الكيميائي "
     "والإشعاعي</b>"),
    ("<b>Protonthérapie des craniopharyngiomes de l'adulte : expérience sur 91 patients</b>",
     "<b>العلاج بالبروتونات للورم القحفي البلعومي لدى البالغين: تجربة على 91 مريضًا</b>"),
    ("<b>Ré-irradiation des métastases vertébrales récidivantes après deux irradiations de la moelle épinière</b>",
     "<b>إعادة التشعيع للنقائل الفقرية المتكررة بعد تشعيعين سابقين للنخاع الشوكي</b>"),
    ("<b>Rectite radique après radiochimiothérapie des cancers du col de l'utérus localement avancés</b>",
     "<b>التهاب المستقيم الإشعاعي بعد العلاج الكيميائي والإشعاعي لسرطانات عنق الرحم المتقدمة موضعيًا</b>"),
    ("<b>Radiothérapie stéréotaxique du cancer du rein : revue pour le comité de cancérologie de l'Association Française "
     "d'Urologie</b>",
     "<b>العلاج بالأشعة التجسيمي لسرطان الكلية: مراجعة للجنة الأورام بالجمعية الفرنسية لطب المسالك البولية</b>"),
    ("<b>Darolutamide de courte durée associé à la radiothérapie dans le cancer de la prostate de risque intermédiaire "
     "défavorable : justification et protocole de l'essai de phase II DARIUS</b>",
     "<b>الدارولوتاميد لمدة قصيرة مع العلاج بالأشعة في سرطان البروستاتا ذي الخطر المتوسط غير الملائم: مبررات "
     "وبروتوكول التجربة السريرية من المرحلة الثانية DARIUS</b>"),
    ("rel=noopener target=_blank>lire l'article</a>", "rel=noopener target=_blank>قراءة المقال</a>"),
    ("<li><b>Communications en congrès</b><span>Société Française de Radiothérapie Oncologique (2020, 2022, 2023) et congrès "
     "américain de radiothérapie ASTRO (2021)</span></li>",
     "<li><b>مداخلات في المؤتمرات</b><span>الجمعية الفرنسية للعلاج بالأشعة (2020، 2022، 2023) والمؤتمر الأمريكي "
     "للعلاج بالأشعة ASTRO (2021)</span></li>"),
    ('rel="noopener" target="_blank">Consulter mes publications sur Google Scholar</a>',
     'rel="noopener" target="_blank">منشوراتي على Google Scholar</a>'),
    # avis
    ('<h2 id="temoignages">Ce qu\'en disent les patients</h2><div class=avis-tete><span class=avis-note>5,0</span><span><span '
     "class=etoiles>★★★★★</span><br><small>Avis vérifiés Google</small></span></div>",
     '<h2 id="temoignages">ماذا يقول المرضى</h2><div class=avis-tete><span class=avis-note>5.0</span><span><span '
     "class=etoiles>★★★★★</span><br><small>تقييمات موثّقة على Google</small></span></div>"),
    # infos pratiques
    ('<h2 id="infos-pratiques">Informations pratiques</h2>', '<h2 id="infos-pratiques">معلومات عملية</h2>'),
    ("<li><strong>Lieux</strong> : Hôpital Universitaire International Cheikh Khalifa Ibn Zaid (Hay Hassani) et Hôpital "
     "Général de Casablanca (Sidi Bernoussi).</li>",
     "<li><strong>الأماكن</strong>: المستشفى الجامعي الدولي الشيخ خليفة بن زايد (الحي الحسني) والمستشفى العام "
     "بالدار البيضاء (سيدي البرنوصي).</li>"),
    ("<li><strong>Prise en charge</strong> : radiothérapie et chimiothérapie couvertes selon votre caisse (<strong>CNSS, "
     "CNOPS, FAR</strong>) ou votre mutuelle privée (AXA, RMA, Wafa Assurance, Sanlam…), après accord préalable. La demande "
     "d'<strong>ALD</strong> réduit votre reste à charge.</li>",
     "<li><strong>التكفل</strong>: العلاج بالأشعة والعلاج الكيميائي مشمولان بالتكفل حسب صندوقك (<strong>CNSS أو "
     "CNOPS أو FAR</strong>) أو تأمينك الخاص (AXA، RMA، Wafa Assurance، Sanlam…)، بعد الموافقة المسبقة. وطلب "
     "<strong>ALD</strong> يقلّص ما يبقى على عاتقك.</li>"),
    ("<li><strong>Langues</strong> : consultations en français, arabe et anglais.</li>",
     "<li><strong>اللغات</strong>: الاستشارات بالعربية والفرنسية والإنجليزية.</li>"),
    ("<div class=cta-medical><div><div>Prendre rendez-vous</div><div>Hôpital Universitaire International Cheikh Khalifa &amp; "
     "Hôpital Général de Casablanca</div></div>",
     "<div class=cta-medical><div><div>احجز موعدًا</div><div>المستشفى الجامعي الدولي الشيخ خليفة والمستشفى العام "
     "بالدار البيضاء</div></div>"),
    ("<p class=cta-form><a href=contact#rdvForm>Ou faire une demande en ligne</a></p>",
     "<p class=cta-form>تفضّل الكتابة؟ <a href=contact#rdvForm>اطلب موعدًا عبر الإنترنت</a></p>"),
    # FAQ
    ('<h2 id="faq">Questions fréquentes</h2>', '<h2 id="faq">أسئلة شائعة</h2>'),
    ("<summary>Qui est le Dr Rita Bentahila ?</summary><div class=acc-body><p>Le Dr Rita Bentahila est oncologue-radiothérapeute "
     "à Casablanca. Docteur en médecine et spécialiste en oncologie-radiothérapie de Sorbonne Université, elle a fait son "
     "internat à l'Institut Gustave Roussy, à l'Institut Curie, à l'Hôpital Européen Georges-Pompidou, à l'Hôpital "
     "Saint-Louis, à la Pitié-Salpêtrière et au CHUV de Lausanne, puis a exercé comme médecin à l'Institut Bergonié de "
     "Bordeaux. Elle est membre de la SFjRO, de l'AERIO, de l'ESTRO et de la SSRO.</p>",
     "<summary>من هي الدكتورة غيثة بنتهيلة؟</summary><div class=acc-body><p>الدكتورة غيثة بنتهيلة طبيبة اختصاصية في "
     "الأورام والعلاج بالأشعة بالدار البيضاء. حصلت على الدكتوراه في الطب وعلى شهادة التخصص في الأورام والعلاج "
     "بالأشعة من جامعة السوربون، وأجرت فترة الإقامة في معهد غوستاف روسي، ومعهد كوري، والمستشفى الأوروبي جورج "
     "بومبيدو، ومستشفى سان لوي، ومستشفى بيتييه سالبيتريير، والمستشفى الجامعي بلوزان، ثم مارست كطبيبة في معهد "
     "بيرغونيي ببوردو. وهي عضوة في <bdi>SFjRO</bdi>، و<bdi>AERIO</bdi>، و<bdi>ESTRO</bdi>، و<bdi>SSRO</bdi>.</p>"),
    ("<summary><span class=q>Quelles langues <span class=nw>parle-t-elle</span> ?</span></summary><div class=acc-body><p>Les "
     "consultations se font en français, en arabe et en anglais.</p>",
     "<summary>ما هي اللغات التي تتحدثها؟</summary><div class=acc-body><p>تتم الاستشارات بالعربية والفرنسية "
     "والإنجليزية.</p>"),
    ("<summary>Où consulter le Dr Bentahila à Casablanca ?</summary><div class=acc-body><p>À l'Hôpital Universitaire "
     "International Cheikh Khalifa Ibn Zaid (Hay Hassani) et à l'Hôpital Général de Casablanca (Sidi Bernoussi), du lundi "
     "au vendredi, de 9 h à 17 h, sur rendez-vous au +212 7 82 42 68 08. <a href=contact>Prendre rendez-vous</a></p>",
     "<summary>أين تستقبل الدكتورة بنتهيلة المرضى بالدار البيضاء؟</summary><div class=acc-body><p>في المستشفى الجامعي "
     "الدولي الشيخ خليفة بن زايد (الحي الحسني) وفي المستشفى العام بالدار البيضاء (سيدي البرنوصي)، من الاثنين إلى "
     f"الجمعة، من 9 صباحًا إلى 5 مساءً، بموعد مسبق على الرقم {TEL}. <a href=contact>احجز موعدًا</a></p>"),
    ("<summary>Quelles assurances et mutuelles sont acceptées ?</summary><div class=acc-body><p>La radiothérapie et la "
     "chimiothérapie sont prises en charge par la CNSS, l'AMO et la CNOPS, par votre mutuelle (FAR, MGPAP, OMFAM, CMIM, "
     "MUPRAS…) ou par votre assurance privée (Wafa Assurance, AXA, RMA, Sanlam, MAMDA…), après accord préalable et sans "
     "avance de frais. La reconnaissance en ALD, à demander à votre caisse, réduit fortement le reste à charge. Le "
     "secrétariat vous aide à préparer les demandes.</p>",
     "<summary>ما هي صناديق التأمين والتعاضديات المقبولة؟</summary><div class=acc-body><p>العلاج بالأشعة والعلاج "
     "الكيميائي مشمولان بالتكفل من طرف CNSS (التي تدبّر AMO) أو CNOPS، أو تعاضديتك (FAR، MGPAP، OMFAM، CMIM، MUPRAS…) "
     "أو تأمينك الخاص (Wafa Assurance، AXA، RMA، Sanlam، MAMDA…)، بعد الموافقة المسبقة ودون تسبيق للمصاريف. "
     "والاعتراف بـ ALD، وهو طلب يُقدَّم لدى صندوقك، يقلّص بشكل كبير ما يبقى على عاتقك. وتساعدك الكتابة في تحضير "
     "الطلبات.</p>"),
    ("<summary><span class=q>Le Dr Bentahila <span class=nw>propose-t-elle</span> un second avis ?</span></summary><div "
     "class=acc-body><p>Oui. Le Dr Bentahila relit votre dossier complet et vous dit si le traitement proposé lui paraît "
     "adapté ou s'il peut être discuté. <a href=second-avis-cancer-maroc>En savoir plus sur le second avis</a></p>",
     "<summary>هل تقدّم الدكتورة بنتهيلة رأيًا طبيًا ثانيًا؟</summary><div class=acc-body><p>نعم. تراجع الدكتورة "
     "بنتهيلة ملفك كاملًا وتخبرك إن كان العلاج المقترح يبدو لها مناسبًا أو يمكن مناقشته. <a "
     "href=second-avis-cancer-maroc>المزيد عن الرأي الطبي الثاني</a></p>"),
    ("<summary>Comment se passe la première consultation ?</summary><div class=acc-body><p>Elle dure environ 30 minutes : le "
     "Dr Bentahila relit votre dossier, regarde vos images, vous explique la situation et les options de traitement. Aucune "
     "prescription n'est faite à distance. <a href=faq-casablanca>Toutes les questions fréquentes</a></p>",
     "<summary>كيف تجري الاستشارة الأولى؟</summary><div class=acc-body><p>تدوم حوالي 30 دقيقة: تراجع الدكتورة بنتهيلة "
     "ملفك، وتطّلع على صورك، وتشرح لك وضعيتك وخيارات العلاج. ولا تُوصف أي أدوية عن بُعد. <a href=faq-casablanca>جميع "
     "الأسئلة الشائعة</a></p>"),
    # pages liées
    ('<section aria-label="Articles connexes" class=related-articles><h2 class=related-h>Approfondir — pages liées</h2>',
     '<section aria-label="صفحات ذات صلة" class=related-articles><h2 class=related-h>لمزيد من المعلومات</h2>'),
    ("<span class=rel-card-label>Catégorie</span><span class=rel-card-title>Cancers pris en charge</span>",
     "<span class=rel-card-label>محور</span><span class=rel-card-title>السرطانات المشمولة بالتكفل</span>"),
    ("<span class=rel-card-label>Catégorie</span><span class=rel-card-title>Traitements du cancer</span>",
     "<span class=rel-card-label>محور</span><span class=rel-card-title>علاجات السرطان</span>"),
    ("<span class=rel-card-label>Service</span><span class=rel-card-title>Second avis cancer</span>",
     "<span class=rel-card-label>خدمة</span><span class=rel-card-title>رأي طبي ثانٍ في السرطان</span>"),
    ("<span class=rel-card-label>FAQ</span><span class=rel-card-title>Questions fréquentes</span>",
     "<span class=rel-card-label>أسئلة</span><span class=rel-card-title>أسئلة شائعة</span>"),
    ("<span class=rel-card-label>Contact</span><span class=rel-card-title>Prendre rendez-vous</span>",
     "<span class=rel-card-label>اتصال</span><span class=rel-card-title>احجز موعدًا</span>"),
]


def main():
    fr = open(f"{SLUG}.html", encoding="utf-8").read()
    i, j = fr.index("<main"), fr.index("</main>") + len("</main>")
    c = fr[i:j].replace("&nbsp;", " ").replace("\xa0", " ").replace(" ", " ")
    for avant, apres in T:
        c = remplacer(c, avant, apres)
    c = communs(c)
    c = avis_arabe_en_premier(c)
    c = chemins_absolus(c)
    controle(c, permis=("SFjRO", "AERIO", "ESTRO", "SSRO", "Cancers (Basel), 2022", "Cancer Medicine", "Neuro-Oncology",
                        "Frontiers in Oncology, 2022", "American Journal of Clinical Oncology, 2024",
                        "French Journal of Urology, 2024", "European Urology Oncology, 2024", "Cancers (Basel)",
                        "European Urology Oncology"))
    url = f"{SITE}/ar/{SLUG}"
    head = entete(fr[:fr.index("<body")], SLUG, TITRE, DESCRIPTION, DATE,
                  noeuds={"BreadcrumbList": fil_ariane(["الرئيسية", "من نحن"]),
                          "FAQPage": lambda n: faq_jsonld(c, url)})
    out = head + fr[fr.index("<body"):i] + c + fr[j:]
    open(f"ar/{SLUG}.html", "w", encoding="utf-8").write(out)
    print(f"ar/{SLUG}.html écrit")


if __name__ == "__main__":
    main()
