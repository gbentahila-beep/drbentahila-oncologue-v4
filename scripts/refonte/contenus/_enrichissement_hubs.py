"""Sections ajoutées aux pages carrefour (audit SEO technique, décembre 2026), FR + AR.

Ces pages ne comptaient que 480 à 560 mots. Chaque entrée ajoute 2 ou 3 sections placées avant « Le rôle du
Dr Bentahila ». Une seule source pour :
  - les fichiers de contenu FR (contenus/*.py : avant=[...] + sections_fr(fichier)) ;
  - les scripts arabes (scripts/arabe/*_ar.py : T += paires_ar(fichier)) ;
  - l'insertion directe dans les pages publiées (scripts/seo/contenu/p45_enrichissement_hubs.py).
Les liens sont relatifs, comme dans les fichiers de contenu ; ils prennent le préfixe /ar/ dans les pages arabes.
"""

ENRICHI = {
    # ------------------------------------------------------------------ cancer du poumon
    "cancer-poumon-casablanca.html": [
        {"id": "facteurs-risque", "titre": "Les facteurs de risque", "titre_ar": "عوامل الخطر",
         "html": "<p>Le <strong>tabac</strong> est de loin la première cause du cancer du poumon : cigarette, mais aussi "
                 "chicha, cigare ou tabac à rouler. Le risque augmente avec le nombre d'années de tabagisme et diminue "
                 "progressivement après l'arrêt, à tout âge.</p>"
                 "<p>D'autres facteurs existent :</p>"
                 "<ul><li>le <strong>tabagisme passif</strong> ;</li>"
                 "<li>certaines <strong>expositions professionnelles</strong> : amiante, silice, fumées de diesel, "
                 "certains produits chimiques ;</li>"
                 "<li>le <strong>radon</strong>, un gaz radioactif naturel présent dans certains sols ;</li>"
                 "<li>la <strong>pollution de l'air</strong> ;</li>"
                 "<li>un cancer du poumon chez un parent proche, ou une radiothérapie du thorax dans le passé.</li></ul>"
                 "<p>Le cancer du poumon touche aussi des personnes qui n'ont jamais fumé, plus souvent des femmes. Chez "
                 "elles, la tumeur porte plus souvent une anomalie génétique accessible à une "
                 "<a href=\"therapies-ciblees-casablanca\">thérapie ciblée</a>.</p>",
         "html_ar": "<p><strong>التدخين</strong> هو السبب الأول لسرطان الرئة بفارق كبير: السجائر، وكذلك الشيشة والسيجار "
                    "والتبغ الملفوف يدويًا. ويزداد الخطر مع عدد سنوات التدخين، ثم ينخفض تدريجيًا بعد الإقلاع عنه، في أي "
                    "سن.</p>"
                    "<p>وتوجد عوامل أخرى:</p>"
                    "<ul><li><strong>التدخين السلبي</strong>؛</li>"
                    "<li>بعض <strong>التعرّضات المهنية</strong>: الأميانت، والسيليكا، وعوادم الديزل، وبعض المواد "
                    "الكيميائية؛</li>"
                    "<li><strong>الرادون</strong>، وهو غاز مشعّ طبيعي يوجد في بعض أنواع التربة؛</li>"
                    "<li><strong>تلوّث الهواء</strong>؛</li>"
                    "<li>إصابة أحد الأقارب المقرّبين بسرطان الرئة، أو علاج سابق للصدر بالأشعة.</li></ul>"
                    "<p>ويصيب سرطان الرئة أيضًا أشخاصًا لم يدخّنوا قط، والنساء بينهم أكثر من الرجال. ولدى غير المدخّنين، يحمل الورم في كثير من الأحيان "
                    "خللًا جينيًا يمكن علاجه <a href=\"therapies-ciblees-casablanca\">بعلاج موجّه</a>.</p>"},
        {"id": "signes", "titre": "Les signes qui doivent faire consulter", "titre_ar": "العلامات التي تستدعي الاستشارة",
         "html": "<p>Au début, le cancer du poumon ne donne souvent aucun symptôme. Consultez votre médecin si l'un de ces "
                 "signes dure plus de trois semaines ou s'aggrave :</p>"
                 "<ul><li>une <a href=\"toux-persistante-cancer-casablanca\">toux qui dure</a>, ou qui change chez un "
                 "fumeur ;</li>"
                 "<li>des crachats de sang, même en petite quantité ;</li>"
                 "<li>un <a href=\"essoufflement-fatigue-cancer-casablanca\">essoufflement</a> inhabituel ou une fatigue "
                 "qui persiste ;</li>"
                 "<li>une <a href=\"douleur-thoracique-oncologue-casablanca\">douleur dans la poitrine</a> ou "
                 "l'épaule ;</li>"
                 "<li>une <a href=\"perte-poids-cancer-casablanca\">perte de poids</a> sans raison ;</li>"
                 "<li>une voix enrouée, ou des bronchites et des pneumonies qui reviennent.</li></ul>"
                 "<p>Ces signes ont le plus souvent une autre cause, mais ils doivent être vérifiés, en général par un "
                 "scanner du thorax.</p>"
                 "<p><strong>Dépistage :</strong> il n'existe pas de programme organisé au Maroc. Pour les gros fumeurs "
                 "ou anciens gros fumeurs de plus de 50 ans, un scanner du thorax à faible dose peut se discuter avec "
                 "le médecin.</p>",
         "html_ar": "<p>في البداية، لا يسبّب سرطان الرئة في الغالب أي عرض. استشر طبيبك إذا استمرت إحدى هذه العلامات أكثر "
                    "من ثلاثة أسابيع أو ازدادت سوءًا:</p>"
                    "<ul><li><a href=\"toux-persistante-cancer-casablanca\">سعال مستمر</a>، أو سعال يتغيّر لدى "
                    "المدخّن؛</li>"
                    "<li>بصق الدم، ولو بكمية قليلة؛</li>"
                    "<li><a href=\"essoufflement-fatigue-cancer-casablanca\">ضيق تنفس</a> غير معتاد أو تعب "
                    "مستمر؛</li>"
                    "<li><a href=\"douleur-thoracique-oncologue-casablanca\">ألم في الصدر</a> أو الكتف؛</li>"
                    "<li><a href=\"perte-poids-cancer-casablanca\">فقدان الوزن</a> دون سبب؛</li>"
                    "<li>بحّة في الصوت، أو التهابات متكررة في القصبات أو الرئة.</li></ul>"
                    "<p>لهذه العلامات في أغلب الأحيان سبب آخر، لكن يجب التحقق منها، وعادةً بسكانير للصدر.</p>"
                    "<p><strong>الكشف المبكر:</strong> لا يوجد برنامج منظَّم في المغرب. بالنسبة للمدخنين بكثرة أو "
                    "الذين دخّنوا بكثرة في الماضي، ممن تجاوزوا 50 سنة، يمكن مناقشة سكانير للصدر بجرعة منخفضة مع "
                    "الطبيب.</p>"},
        {"id": "diagnostic", "titre": "Comment se fait le diagnostic", "titre_ar": "كيف يتم التشخيص",
         "html": "<p>Le bilan suit plusieurs étapes, en général en quelques semaines :</p>"
                 "<ul><li><strong>le scanner du thorax</strong>, qui montre la tumeur et les ganglions ;</li>"
                 "<li><strong>la biopsie</strong>, indispensable pour confirmer le cancer et son type : par fibroscopie "
                 "bronchique, par ponction guidée par le scanner, ou au cours d'une écho-endoscopie ;</li>"
                 "<li><strong>le TEP-scanner</strong> et, selon les cas, une <strong>IRM du cerveau</strong>, pour "
                 "connaître l'étendue de la maladie (le stade) ;</li>"
                 "<li><strong>les analyses de la tumeur</strong> pour les cancers non à petites cellules (anomalies "
                 "comme EGFR ou ALK, marqueur PD-L1) : elles orientent vers une thérapie ciblée ou une "
                 "immunothérapie ;</li>"
                 "<li><strong>des examens du cœur et de la respiration</strong>, pour savoir si une chirurgie est "
                 "possible.</li></ul>"
                 "<p>Le dossier est ensuite discuté en <strong>réunion de concertation pluridisciplinaire</strong>, "
                 "avec pneumologue, chirurgien, oncologue et radiothérapeute, pour proposer le traitement le plus "
                 "adapté à votre situation.</p>",
         "html_ar": "<p>يمرّ التشخيص بعدة مراحل، تستغرق عادةً بضعة أسابيع:</p>"
                    "<ul><li><strong>سكانير الصدر</strong>، الذي يُظهر الورم والعقد اللمفاوية؛</li>"
                    "<li><strong>الخزعة</strong>، وهي ضرورية لتأكيد السرطان ونوعه: بتنظير القصبات، أو بوخزة موجَّهة "
                    "بالسكانير، أو أثناء تنظير بالموجات فوق الصوتية؛</li>"
                    "<li><strong>التصوير المقطعي بالإصدار البوزيتروني</strong>، وحسب الحالة <strong>الرنين "
                    "المغناطيسي للدماغ</strong>، لمعرفة مدى انتشار المرض (المرحلة)؛</li>"
                    "<li><strong>تحاليل الورم</strong> بالنسبة للسرطانات غير صغيرة الخلايا (خلل مثل EGFR أو ALK، "
                    "ومؤشر PD-L1): توجّه نحو علاج موجّه أو علاج مناعي؛</li>"
                    "<li><strong>فحوصات القلب والتنفس</strong>، لمعرفة ما إذا كانت الجراحة ممكنة.</li></ul>"
                    "<p>ثم يُناقَش الملف في <strong>اجتماع تشاوري متعدد التخصصات</strong>، يضم طبيب الأمراض الصدرية "
                    "والجرّاح وطبيب الأورام والطبيب المختص في العلاج بالأشعة، لاقتراح العلاج الأنسب لحالتك.</p>"},
        {"id": "radiotherapie", "titre": "La place de la radiothérapie", "titre_ar": "مكانة العلاج بالأشعة",
         "html": "<ul><li><strong>Petite tumeur qui ne peut pas être opérée</strong> : la radiothérapie stéréotaxique "
                 "la traite en quelques séances (en général 1 à 5), avec un très bon contrôle de la tumeur.</li>"
                 "<li><strong>Cancer étendu aux ganglions du thorax</strong> : une radiothérapie d'environ six semaines, "
                 "associée à une chimiothérapie, souvent suivie d'une immunothérapie d'entretien.</li>"
                 "<li><strong>Après une chirurgie</strong>, dans certaines situations seulement.</li>"
                 "<li><strong>Cancer à petites cellules</strong> : radiothérapie du thorax associée à la chimiothérapie, "
                 "et parfois une irradiation préventive du cerveau.</li>"
                 "<li><strong>Métastases</strong> : radiothérapie pour soulager une douleur ou une gêne "
                 "(<a href=\"radiotherapie-palliative-casablanca\">radiothérapie palliative</a>), ou radiothérapie "
                 "stéréotaxique de <a href=\"metastases-cerebrales-casablanca\">métastases cérébrales</a> peu "
                 "nombreuses.</li></ul>"
                 "<p>Les séances sont guidées par l'imagerie (<a href=\"radiotherapie-igrt-casablanca\">radiothérapie "
                 "guidée par l'image</a>) et tiennent compte des mouvements de la respiration, pour viser la tumeur en "
                 "protégeant le poumon sain, le cœur et l'œsophage.</p>",
         "html_ar": "<ul><li><strong>ورم صغير لا يمكن استئصاله جراحيًا</strong>: يعالجه العلاج بالأشعة التجسيمي في بضع "
                    "جلسات (عادةً من 1 إلى 5)، مع تحكّم جيد جدًا في الورم.</li>"
                    "<li><strong>سرطان امتدّ إلى العقد اللمفاوية في الصدر</strong>: علاج بالأشعة لمدة ستة أسابيع "
                    "تقريبًا، مع علاج كيميائي، يليه في الغالب علاج مناعي للصيانة.</li>"
                    "<li><strong>بعد الجراحة</strong>، في بعض الحالات فقط.</li>"
                    "<li><strong>السرطان صغير الخلايا</strong>: علاج الصدر بالأشعة مع العلاج الكيميائي، وأحيانًا علاج "
                    "وقائي للدماغ بالأشعة.</li>"
                    "<li><strong>النقائل</strong>: علاج بالأشعة لتخفيف ألم أو انزعاج (<a "
                    "href=\"radiotherapie-palliative-casablanca\">العلاج بالأشعة التلطيفي</a>)، أو علاج تجسيمي <a "
                    "href=\"metastases-cerebrales-casablanca\">لنقائل دماغية</a> قليلة العدد.</li></ul>"
                    "<p>تُوجَّه الجلسات بالتصوير (<a href=\"radiotherapie-igrt-casablanca\">العلاج بالأشعة الموجَّه "
                    "بالصور</a>) وتأخذ في الحسبان حركات التنفس، لاستهداف الورم مع حماية الرئة السليمة والقلب "
                    "والمريء.</p>"},
    ],
    # ------------------------------------------------------------------ cancers digestifs
    "cancers-digestifs-casablanca.html": [
        {"id": "signes", "titre": "Les signes qui doivent faire consulter", "titre_ar": "العلامات التي تستدعي الاستشارة",
         "html": "<p>Les cancers digestifs donnent peu de signes au début. Consultez si l'un de ces signes apparaît et "
                 "dure plus de quelques semaines :</p>"
                 "<ul><li>du sang dans les selles, ou des selles noires ;</li>"
                 "<li>un changement récent et durable du transit (constipation ou diarrhée) ;</li>"
                 "<li>des douleurs du ventre qui persistent, une sensation de ventre plein après peu de nourriture ;</li>"
                 "<li>une gêne ou une douleur pour avaler ;</li>"
                 "<li>des vomissements répétés ;</li>"
                 "<li>une <a href=\"perte-poids-cancer-casablanca\">perte de poids</a> sans raison, une fatigue liée à "
                 "une anémie ;</li>"
                 "<li>une jaunisse (peau ou yeux jaunes), qui peut révéler une atteinte du foie ou du pancréas.</li></ul>"
                 "<p>Ces signes ont souvent une cause bénigne (hémorroïdes, ulcère, calculs…), mais ils justifient un "
                 "examen, le plus souvent une endoscopie.</p>",
         "html_ar": "<p>لا تعطي السرطانات الهضمية علامات كثيرة في البداية. استشر الطبيب إذا ظهرت إحدى هذه العلامات واستمرت "
                    "أكثر من بضعة أسابيع:</p>"
                    "<ul><li>دم في البراز، أو براز أسود؛</li>"
                    "<li>تغيّر حديث ومستمر في عادات التغوّط (إمساك أو إسهال)؛</li>"
                    "<li>آلام مستمرة في البطن، أو إحساس بالامتلاء بعد تناول كمية قليلة من الطعام؛</li>"
                    "<li>انزعاج أو ألم عند البلع؛</li>"
                    "<li>تقيّؤ متكرر؛</li>"
                    "<li><a href=\"perte-poids-cancer-casablanca\">فقدان الوزن</a> دون سبب، أو تعب ناتج عن فقر "
                    "الدم؛</li>"
                    "<li>اليرقان (اصفرار الجلد أو العينين)، الذي قد يكشف عن إصابة الكبد أو البنكرياس.</li></ul>"
                    "<p>لهذه العلامات في الغالب سبب حميد (البواسير، أو القرحة، أو الحصى…)، لكنها تستدعي فحصًا، وفي "
                    "أغلب الأحيان تنظيرًا.</p>"},
        {"id": "prevention", "titre": "Prévention et dépistage", "titre_ar": "الوقاية والكشف المبكر",
         "html": "<ul><li><strong>Côlon et rectum</strong> : un dépistage est recommandé à partir de 50 ans, par un test "
                 "de recherche de sang dans les selles, suivi d'une coloscopie s'il est positif. En cas de cancer du "
                 "côlon chez un parent proche, une coloscopie est proposée plus tôt. Parlez-en à votre médecin.</li>"
                 "<li><strong>Estomac</strong> : traiter la bactérie <em>Helicobacter pylori</em> lorsqu'elle est "
                 "découverte réduit le risque.</li>"
                 "<li><strong>Foie</strong> : la vaccination contre l'hépatite B, le dépistage et le traitement des "
                 "hépatites B et C, et une échographie du foie tous les six mois en cas de cirrhose.</li>"
                 "<li><strong>Œsophage</strong> : ne pas fumer, limiter l'alcool, faire surveiller un reflux "
                 "ancien.</li></ul>"
                 "<p>Pour tous : une alimentation riche en fibres (légumes, fruits, légumineuses), moins de viande rouge "
                 "et de charcuterie, une activité physique régulière et un poids stable. Voir aussi la page "
                 "<a href=\"prevention-cancer-casablanca\">prévention du cancer</a>.</p>",
         "html_ar": "<ul><li><strong>القولون والمستقيم</strong>: يُنصح بالكشف المبكر ابتداءً من 50 سنة، باختبار البحث عن "
                    "الدم في البراز، يليه تنظير القولون إذا كانت النتيجة إيجابية. وفي حالة إصابة أحد الأقارب المقرّبين "
                    "بسرطان القولون، يُقترح تنظير القولون في سن أبكر. تحدّث في ذلك مع طبيبك.</li>"
                    "<li><strong>المعدة</strong>: علاج بكتيريا <em>الملوية البوابية</em> عند اكتشافها يقلّل "
                    "الخطر.</li>"
                    "<li><strong>الكبد</strong>: التلقيح ضد التهاب الكبد B، والكشف عن التهاب الكبد B والتهاب الكبد C وعلاجهما، "
                    "وفحص الكبد بالصدى كل ستة أشهر في حالة تشمّع الكبد.</li>"
                    "<li><strong>المريء</strong>: عدم التدخين، والتقليل من الكحول، ومتابعة ارتجاع قديم.</li></ul>"
                    "<p>للجميع: تغذية غنية بالألياف (الخضر والفواكه والقطاني)، والتقليل من اللحوم الحمراء واللحوم "
                    "المصنّعة، ونشاط بدني منتظم، ووزن مستقر. انظر أيضًا صفحة <a "
                    "href=\"prevention-cancer-casablanca\">الوقاية من السرطان</a>.</p>"},
        {"id": "diagnostic-traitements", "titre": "Le diagnostic et les traitements",
         "titre_ar": "التشخيص والعلاجات",
         "html": "<p>Le diagnostic repose sur une <strong>endoscopie</strong> (gastroscopie ou coloscopie) avec des "
                 "biopsies, ou sur une biopsie guidée par l'imagerie pour le foie et le pancréas. Le bilan d'extension "
                 "comprend un scanner et, selon l'organe, une IRM (rectum, foie) ou un TEP-scanner. Le dossier est "
                 "discuté en réunion de concertation pluridisciplinaire.</p>"
                 "<p>La <strong>chirurgie</strong> reste le traitement principal de la plupart des cancers digestifs "
                 "découverts à temps. Elle est souvent associée à :</p>"
                 "<ul><li>une <strong>chimiothérapie</strong> avant ou après l'opération "
                 "(<a href=\"chimiotherapie-adjuvante-neoadjuvante-palliative\">chimiothérapie adjuvante ou "
                 "néoadjuvante</a>) ;</li>"
                 "<li>une <strong>radiothérapie</strong>, surtout pour le <a href=\"cancer-rectum-casablanca\">cancer "
                 "du rectum</a> (avant la chirurgie), l'œsophage et le canal anal, et dans certains cas l'estomac, le "
                 "pancréas ou le foie (radiothérapie stéréotaxique) ;</li>"
                 "<li>une <strong>immunothérapie</strong> ou une <strong>thérapie ciblée</strong>, selon les analyses "
                 "de la tumeur, surtout aux stades avancés.</li></ul>"
                 "<p>Vous vivez à l'étranger ? La page <a href=\"cancers-digestifs-traitement-maroc-afrique\">venir se "
                 "faire traiter à Casablanca</a> explique l'organisation pratique.</p>",
         "html_ar": "<p>يعتمد التشخيص على <strong>التنظير</strong> (تنظير المعدة أو القولون) مع أخذ خزعات، أو على خزعة "
                    "موجَّهة بالتصوير بالنسبة للكبد والبنكرياس. ويشمل تقييم الانتشار سكانير، وحسب العضو، رنينًا "
                    "مغناطيسيًا (المستقيم، والكبد) أو تصويرًا مقطعيًا بالإصدار البوزيتروني. ثم يُناقَش الملف في اجتماع "
                    "تشاوري متعدد التخصصات.</p>"
                    "<p>تبقى <strong>الجراحة</strong> العلاج الرئيسي لأغلب السرطانات الهضمية المكتشفة في الوقت "
                    "المناسب. وغالبًا ما تُقرَن بـ:</p>"
                    "<ul><li><strong>علاج كيميائي</strong> قبل العملية أو بعدها (<a "
                    "href=\"chimiotherapie-adjuvante-neoadjuvante-palliative\">العلاج الكيميائي المساعد أو "
                    "المُمهِّد</a>)؛</li>"
                    "<li><strong>علاج بالأشعة</strong>، خاصةً <a href=\"cancer-rectum-casablanca\">لسرطان "
                    "المستقيم</a> (قبل الجراحة)، والمريء، والقناة الشرجية، وفي بعض الحالات للمعدة أو البنكرياس أو "
                    "الكبد (العلاج بالأشعة التجسيمي)؛</li>"
                    "<li><strong>علاج مناعي</strong> أو <strong>علاج موجّه</strong>، حسب تحاليل الورم، خاصةً في "
                    "المراحل المتقدمة.</li></ul>"
                    "<p>تعيش خارج المغرب؟ تشرح صفحة <a href=\"cancers-digestifs-traitement-maroc-afrique\">القدوم "
                    "للعلاج بالدار البيضاء</a> التنظيم العملي.</p>"},
    ],
    # ------------------------------------------------------------------ métastases
    "metastases-casablanca.html": [
        {"id": "comprendre", "titre": "Qu'est-ce qu'une métastase ?", "titre_ar": "ما هي النقيلة؟",
         "html": "<p>Une <strong>métastase</strong> est un foyer de cancer né de cellules qui ont quitté la tumeur "
                 "d'origine, par le sang ou la lymphe, pour se fixer dans un autre organe. Les plus fréquentes "
                 "touchent les os, les poumons, le foie et le cerveau.</p>"
                 "<p>Une métastase garde la nature du cancer d'origine : un cancer du sein qui atteint un os reste un "
                 "cancer du sein, et se soigne comme tel. Elle peut être découverte au moment du diagnostic, ou des "
                 "années plus tard.</p>"
                 "<p>On parle alors de cancer « métastatique » ou de stade 4. Cela ne veut pas dire qu'il n'y a plus "
                 "de traitement : beaucoup de patients vivent des années avec une maladie contrôlée, en particulier "
                 "dans les cancers du sein et de la prostate.</p>",
         "html_ar": "<p><strong>النقيلة</strong> بؤرة سرطانية تنشأ من خلايا غادرت الورم الأصلي، عبر الدم أو اللمف، لتستقر "
                    "في عضو آخر. وأكثرها شيوعًا تصيب العظام والرئتين والكبد والدماغ.</p>"
                    "<p>تحتفظ النقيلة بطبيعة السرطان الأصلي: فسرطان الثدي الذي يصيب عظمًا يبقى سرطان ثدي، ويُعالَج "
                    "على هذا الأساس. وقد تُكتشف عند التشخيص، أو بعد سنوات.</p>"
                    "<p>نتحدث حينها عن سرطان «نقيلي» أو عن المرحلة الرابعة. ولا يعني ذلك انعدام العلاج: كثير من "
                    "المرضى يعيشون سنوات مع مرض متحكَّم فيه، خاصةً في سرطانات الثدي والبروستاتا.</p>"},
        {"id": "signes", "titre": "Les signes qui doivent alerter", "titre_ar": "العلامات التي يجب أن تنبّه",
         "html": "<p>Chez une personne qui a ou a eu un cancer, signalez rapidement à votre médecin :</p>"
                 "<ul><li>une douleur d'un os qui persiste, qui augmente ou qui réveille la nuit ;</li>"
                 "<li>des maux de tête inhabituels, des troubles de la vue, de la parole ou de l'équilibre, une "
                 "faiblesse d'un bras ou d'une jambe ;</li>"
                 "<li>un essoufflement ou une toux qui s'installent ;</li>"
                 "<li>une jaunisse, une perte d'appétit ou de poids.</li></ul>"
                 "<p><strong>Urgence :</strong> une douleur du dos associée à une faiblesse des jambes, des fourmillements "
                 "ou des troubles pour uriner peut révéler une compression de la moelle épinière. Il faut consulter aux "
                 "urgences le jour même (voir <a href=\"metastases-vertebrales-casablanca\">métastases de la "
                 "colonne</a>).</p>",
         "html_ar": "<p>لدى شخص مصاب بالسرطان أو أُصيب به سابقًا، أخبر طبيبك بسرعة في حالة:</p>"
                    "<ul><li>ألم في عظم يستمر أو يزداد أو يوقظ من النوم ليلًا؛</li>"
                    "<li>صداع غير معتاد، أو اضطراب في الرؤية أو الكلام أو التوازن، أو ضعف في ذراع أو ساق؛</li>"
                    "<li>ضيق تنفس أو سعال يستقرّ؛</li>"
                    "<li>يرقان، أو فقدان الشهية أو الوزن.</li></ul>"
                    "<p><strong>حالة مستعجلة:</strong> ألم في الظهر مصحوب بضعف في الساقين أو تنميل أو اضطرابات في "
                    "التبوّل قد يكشف عن ضغط على النخاع الشوكي. يجب التوجه إلى المستعجلات في اليوم نفسه (انظر <a "
                    "href=\"metastases-vertebrales-casablanca\">النقائل الفقرية</a>).</p>"},
        {"id": "vivre", "titre": "Vivre avec des métastases", "titre_ar": "العيش مع النقائل",
         "html": "<p>Le traitement est réévalué régulièrement par des examens d'imagerie, et adapté à l'évolution de la "
                 "maladie et à vos priorités.</p>"
                 "<p>Les <strong>soins de support</strong> font partie du traitement dès le début : traitement de la "
                 "douleur, conseils de nutrition, kinésithérapie, soutien psychologique pour vous et vos proches. Les "
                 "soins palliatifs ne sont pas réservés à la fin de vie : ils visent à vous permettre de vivre le "
                 "mieux possible, aussi longtemps que possible.</p>"
                 "<p>Un doute sur la stratégie proposée ? Un <a href=\"second-avis-cancer-maroc\">second avis</a> peut "
                 "vous aider à décider en confiance.</p>",
         "html_ar": "<p>يُعاد تقييم العلاج بانتظام بفحوصات التصوير، ويُكيَّف حسب تطور المرض وأولوياتك.</p>"
                    "<p>تُعدّ <strong>العلاجات الداعمة</strong> جزءًا من العلاج منذ البداية: علاج الألم، ونصائح "
                    "التغذية، والترويض الطبي، والدعم النفسي لك ولأقاربك. والرعاية التلطيفية ليست مقتصرة على نهاية "
                    "الحياة: هدفها أن تعيش بأفضل حال ممكن، لأطول مدة ممكنة.</p>"
                    "<p>لديك شك في الخطة المقترحة؟ يمكن أن يساعدك <a href=\"second-avis-cancer-maroc\">رأي طبي "
                    "ثانٍ</a> على اتخاذ القرار بثقة.</p>"},
    ],
    # ------------------------------------------------------------------ sarcomes
    "sarcome-casablanca.html": [
        {"id": "comprendre", "titre": "Qu'est-ce qu'un sarcome ?", "titre_ar": "ما هي الساركوما؟",
         "html": "<p>Un <strong>sarcome</strong> est un cancer rare, qui naît des tissus de soutien du corps : graisse, "
                 "muscles, os, cartilage, vaisseaux, nerfs. Il représente environ 1 % des cancers de l'adulte, mais une "
                 "part plus importante chez l'enfant et l'adolescent.</p>"
                 "<p>On distingue deux grandes familles :</p>"
                 "<ul><li>les <strong>sarcomes des tissus mous</strong>, le plus souvent dans un membre (surtout la "
                 "cuisse), le ventre ou l'arrière du ventre ;</li>"
                 "<li>les <strong>sarcomes des os</strong>, comme l'ostéosarcome, le sarcome d'Ewing ou le "
                 "chondrosarcome.</li></ul>"
                 "<p>Il en existe plus de 50 sous-types, qui ne se soignent pas tous de la même façon. C'est pourquoi "
                 "le diagnostic précis est essentiel.</p>",
         "html_ar": "<p><strong>الساركوما</strong> سرطان نادر ينشأ من الأنسجة الداعمة للجسم: الدهون، والعضلات، والعظام، "
                    "والغضاريف، والأوعية، والأعصاب. ويمثّل نحو 1% من سرطانات البالغين، لكن نسبته أكبر لدى الأطفال "
                    "والمراهقين.</p>"
                    "<p>نميّز بين عائلتين كبيرتين:</p>"
                    "<ul><li><strong>ساركومات الأنسجة الرخوة</strong>، وتظهر في الغالب في أحد الأطراف (خاصةً الفخذ)، "
                    "أو في البطن أو خلف البطن؛</li>"
                    "<li><strong>ساركومات العظام</strong>، مثل الساركوما العظمية، وساركوما يوينغ، والساركوما "
                    "الغضروفية.</li></ul>"
                    "<p>يوجد منها أكثر من 50 نوعًا فرعيًا، لا تُعالَج كلها بالطريقة نفسها. لذلك يُعدّ التشخيص الدقيق "
                    "أساسيًا.</p>"},
        {"id": "diagnostic", "titre": "Le diagnostic, une étape décisive", "titre_ar": "التشخيص، مرحلة حاسمة",
         "html": "<ul><li><strong>L'IRM</strong> de la zone, avant tout geste, pour voir la taille de la tumeur et ses "
                 "rapports avec les muscles, les vaisseaux et les nerfs.</li>"
                 "<li><strong>La biopsie à l'aiguille</strong>, réalisée sous imagerie et planifiée avec l'équipe qui "
                 "opérera : le trajet de l'aiguille doit pouvoir être retiré lors de la chirurgie.</li>"
                 "<li><strong>La relecture des lames</strong> par un pathologiste habitué aux sarcomes : elle confirme "
                 "le sous-type, ce qui change souvent le traitement.</li>"
                 "<li><strong>Le scanner du thorax</strong>, car les poumons sont le site le plus fréquent de "
                 "métastases.</li></ul>"
                 "<p>Une tumeur retirée sans bilan préalable (« énucléée ») expose à un risque plus élevé de récidive "
                 "et oblige souvent à réopérer. Si c'est votre cas, un <a href=\"second-avis-cancer-maroc\">second "
                 "avis</a> rapide est utile.</p>",
         "html_ar": "<ul><li><strong>الرنين المغناطيسي</strong> للمنطقة، قبل أي تدخل، لمعرفة حجم الورم وعلاقته بالعضلات "
                    "والأوعية والأعصاب.</li>"
                    "<li><strong>الخزعة بالإبرة</strong>، تُجرى تحت التصوير وتُخطَّط مع الفريق الذي سيُجري العملية: "
                    "يجب أن يكون مسار الإبرة قابلًا للاستئصال أثناء الجراحة.</li>"
                    "<li><strong>إعادة قراءة الشرائح</strong> من طرف طبيب تشريح مرضي متمرّس في الساركومات: تؤكد النوع "
                    "الفرعي، وهو ما يغيّر العلاج في كثير من الأحيان.</li>"
                    "<li><strong>سكانير الصدر</strong>، لأن الرئتين هما الموضع الأكثر شيوعًا للنقائل.</li></ul>"
                    "<p>الورم الذي يُستأصل دون تقييم مسبق يعرّض لخطر أكبر للانتكاس، ويستدعي في الغالب إعادة العملية. "
                    "إذا كانت هذه حالتك، فإن <a href=\"second-avis-cancer-maroc\">رأيًا طبيًا ثانيًا</a> سريعًا "
                    "مفيد.</p>"},
        {"id": "traitements", "titre": "Les traitements", "titre_ar": "العلاجات",
         "html": "<ul><li><strong>La chirurgie</strong> est le traitement principal : elle retire la tumeur avec une marge "
                 "de tissu sain, en préservant autant que possible le membre et sa fonction.</li>"
                 "<li><strong>La radiothérapie</strong>, avant ou après la chirurgie, réduit le risque de récidive "
                 "locale des sarcomes des tissus mous. Faite avant l'opération, elle dure en général cinq semaines.</li>"
                 "<li><strong>La chimiothérapie</strong> est essentielle dans l'ostéosarcome et le sarcome d'Ewing, "
                 "avant et après la chirurgie. Elle est utilisée au cas par cas dans les autres sarcomes.</li>"
                 "<li><strong>Le chondrosarcome</strong> répond peu à la chimiothérapie : la chirurgie y tient la "
                 "première place.</li></ul>"
                 "<p>Après le traitement, une <strong>surveillance</strong> régulière (IRM de la zone traitée, scanner "
                 "du thorax) est poursuivie pendant plusieurs années.</p>",
         "html_ar": "<ul><li><strong>الجراحة</strong> هي العلاج الرئيسي: تستأصل الورم مع هامش من النسيج السليم، مع الحفاظ "
                    "قدر الإمكان على الطرف ووظيفته.</li>"
                    "<li><strong>العلاج بالأشعة</strong>، قبل الجراحة أو بعدها، يقلّل خطر الانتكاس الموضعي لساركومات "
                    "الأنسجة الرخوة. وعندما يُجرى قبل العملية، يدوم عادةً خمسة أسابيع.</li>"
                    "<li><strong>العلاج الكيميائي</strong> أساسي في الساركوما العظمية وساركوما يوينغ، قبل الجراحة "
                    "وبعدها. ويُستعمل حسب كل حالة في الساركومات الأخرى.</li>"
                    "<li><strong>الساركوما الغضروفية</strong> قليلة الاستجابة للعلاج الكيميائي: تحتل فيها الجراحة "
                    "المرتبة الأولى.</li></ul>"
                    "<p>بعد العلاج، تستمر <strong>المراقبة</strong> المنتظمة (رنين مغناطيسي للمنطقة المعالَجة، وسكانير "
                    "للصدر) لعدة سنوات.</p>"},
    ],
    # ------------------------------------------------------------------ traitements
    "traitements-cancer-casablanca.html": [
        {"id": "objectifs", "titre": "Les objectifs d'un traitement", "titre_ar": "أهداف العلاج",
         "html": "<p>Un même traitement peut être proposé avec des objectifs différents :</p>"
                 "<ul><li><strong>guérir</strong> : c'est l'objectif lorsque le cancer est localisé ;</li>"
                 "<li><strong>réduire le risque de récidive</strong>, par un traitement donné après l'opération "
                 "(adjuvant), ou <strong>faciliter l'opération</strong> par un traitement donné avant (néoadjuvant) : "
                 "voir <a href=\"chimiotherapie-adjuvante-neoadjuvante-palliative\">chimiothérapie adjuvante, "
                 "néoadjuvante ou palliative</a> ;</li>"
                 "<li><strong>contrôler la maladie</strong> le plus longtemps possible lorsqu'elle s'est étendue ;</li>"
                 "<li><strong>soulager</strong> une douleur ou une gêne, par exemple par une "
                 "<a href=\"radiotherapie-palliative-casablanca\">radiothérapie palliative</a>.</li></ul>"
                 "<p>L'objectif vous est expliqué clairement en consultation : il guide le choix du traitement et "
                 "l'équilibre entre efficacité et effets secondaires.</p>",
         "html_ar": "<p>قد يُقترح العلاج نفسه بأهداف مختلفة:</p>"
                    "<ul><li><strong>الشفاء</strong>: وهو الهدف عندما يكون السرطان موضعيًا؛</li>"
                    "<li><strong>تقليل خطر الانتكاس</strong> بعلاج يُعطى بعد العملية (مساعد)، أو <strong>تسهيل "
                    "العملية</strong> بعلاج يُعطى قبلها (مُمهِّد): انظر <a "
                    "href=\"chimiotherapie-adjuvante-neoadjuvante-palliative\">العلاج الكيميائي المساعد والمُمهِّد "
                    "والتلطيفي</a>؛</li>"
                    "<li><strong>التحكّم في المرض</strong> لأطول مدة ممكنة عندما يكون قد انتشر؛</li>"
                    "<li><strong>التخفيف</strong> من ألم أو انزعاج، مثلًا <a "
                    "href=\"radiotherapie-palliative-casablanca\">بالعلاج بالأشعة التلطيفي</a>.</li></ul>"
                    "<p>يُشرح لك الهدف بوضوح في الاستشارة: فهو يوجّه اختيار العلاج والتوازن بين الفعالية والآثار "
                    "الجانبية.</p>"},
        {"id": "familles", "titre": "Des traitements souvent associés", "titre_ar": "علاجات تُقرَن في الغالب",
         "html": "<ul><li><strong>La chirurgie</strong> retire la tumeur. Elle est réalisée par le chirurgien "
                 "spécialiste de l'organe.</li>"
                 "<li><strong>La radiothérapie</strong> traite une zone précise : <a "
                 "href=\"radiotherapie-externe-casablanca\">radiothérapie externe</a>, <a "
                 "href=\"radiotherapie-stereotaxique-sbrt-casablanca\">radiothérapie stéréotaxique</a> en quelques "
                 "séances, ou <a href=\"curietherapie-casablanca\">curiethérapie</a> au contact de la tumeur.</li>"
                 "<li><strong>Les traitements médicaux</strong> agissent dans tout le corps : <a "
                 "href=\"chimiotherapie-casablanca\">chimiothérapie</a>, <a "
                 "href=\"immunotherapie-casablanca\">immunothérapie</a>, <a href=\"therapies-ciblees-casablanca\">thérapies "
                 "ciblées</a> et <a href=\"hormonotherapie-casablanca\">hormonothérapie</a>.</li></ul>"
                 "<p>Ils sont souvent combinés. Par exemple : radiothérapie et chimiothérapie en même temps pour les "
                 "cancers du col de l'utérus, du rectum ou ORL ; chirurgie, radiothérapie et hormonothérapie pour "
                 "beaucoup de cancers du sein ; radiothérapie et hormonothérapie pour certains cancers de la "
                 "prostate.</p>",
         "html_ar": "<ul><li><strong>الجراحة</strong> تستأصل الورم، ويُجريها الجرّاح المختص في العضو المعني.</li>"
                    "<li><strong>العلاج بالأشعة</strong> يعالج منطقة محددة: <a "
                    "href=\"radiotherapie-externe-casablanca\">العلاج بالأشعة الخارجية</a>، أو <a "
                    "href=\"radiotherapie-stereotaxique-sbrt-casablanca\">العلاج بالأشعة التجسيمي</a> في بضع جلسات، أو "
                    "<a href=\"curietherapie-casablanca\">العلاج الإشعاعي الموضعي</a> بملامسة الورم.</li>"
                    "<li><strong>العلاجات الدوائية</strong> تعمل في الجسم كله: <a "
                    "href=\"chimiotherapie-casablanca\">العلاج الكيميائي</a>، و<a "
                    "href=\"immunotherapie-casablanca\">العلاج المناعي</a>، و<a "
                    "href=\"therapies-ciblees-casablanca\">العلاجات الموجّهة</a>، و<a "
                    "href=\"hormonotherapie-casablanca\">العلاج الهرموني</a>.</li></ul>"
                    "<p>وغالبًا ما تُجمع هذه العلاجات. مثلًا: العلاج بالأشعة والعلاج الكيميائي في الوقت نفسه لسرطانات "
                    "عنق الرحم أو المستقيم أو الأنف والأذن والحنجرة؛ والجراحة والعلاج بالأشعة والعلاج الهرموني لكثير "
                    "من سرطانات الثدي؛ والعلاج بالأشعة والعلاج الهرموني لبعض سرطانات البروستاتا.</p>"},
        {"id": "parcours", "titre": "Le parcours de soins, étape par étape", "titre_ar": "مسار العلاج، خطوة بخطوة",
         "html": "<ol><li><strong>La consultation</strong> : relecture de votre dossier, examen, réponses à vos "
                 "questions.</li>"
                 "<li><strong>Le bilan</strong> : examens complémentaires si nécessaire, pour préciser le type et le "
                 "stade du cancer.</li>"
                 "<li><strong>La réunion de concertation pluridisciplinaire</strong> : les spécialistes concernés "
                 "discutent ensemble de votre dossier.</li>"
                 "<li><strong>Le plan de traitement</strong> : il vous est expliqué, avec son calendrier, ses effets "
                 "secondaires possibles et les démarches de prise en charge.</li>"
                 "<li><strong>Le traitement et le suivi</strong> : consultations régulières pendant et après les soins, "
                 "puis surveillance adaptée.</li></ol>"
                 "<p>Pendant tout le parcours, les soins de support vous aident à mieux vivre le traitement : <a "
                 "href=\"effets-secondaires-radiotherapie-casablanca\">effets secondaires de la radiothérapie</a>, <a "
                 "href=\"effets-secondaires-chimiotherapie-casablanca\">de la chimiothérapie</a>, <a "
                 "href=\"fatigue-radiotherapie-conseils-casablanca\">fatigue</a>, alimentation, et <a "
                 "href=\"travailler-pendant-radiotherapie-casablanca\">travail pendant les traitements</a>.</p>",
         "html_ar": "<ol><li><strong>الاستشارة</strong>: قراءة ملفك، والفحص، والإجابة عن أسئلتك.</li>"
                    "<li><strong>التقييم</strong>: فحوصات تكميلية عند الحاجة، لتحديد نوع السرطان ومرحلته.</li>"
                    "<li><strong>الاجتماع التشاوري متعدد التخصصات</strong>: يناقش الأطباء المختصون المعنيون ملفك "
                    "معًا.</li>"
                    "<li><strong>خطة العلاج</strong>: تُشرح لك مع جدولها الزمني، وآثارها الجانبية المحتملة، وإجراءات "
                    "التكفّل.</li>"
                    "<li><strong>العلاج والمتابعة</strong>: استشارات منتظمة أثناء العلاج وبعده، ثم مراقبة "
                    "ملائمة.</li></ol>"
                    "<p>طوال المسار، تساعدك العلاجات الداعمة على تحمّل العلاج بشكل أفضل: <a "
                    "href=\"effets-secondaires-radiotherapie-casablanca\">الآثار الجانبية للعلاج بالأشعة</a>، و<a "
                    "href=\"effets-secondaires-chimiotherapie-casablanca\">للعلاج الكيميائي</a>، و<a "
                    "href=\"fatigue-radiotherapie-conseils-casablanca\">التعب</a>، والتغذية، و<a "
                    "href=\"travailler-pendant-radiotherapie-casablanca\">العمل أثناء العلاج</a>.</p>"},
    ],
}


def sections_fr(fichier):
    """Sections au format des fichiers de contenu (modèle D : avant=[...])."""
    return [{"id": s["id"], "titre": s["titre"], "blocs": [("html", s["html"])]} for s in ENRICHI.get(fichier, [])]


def section_html(s, ar=False):
    """HTML publié d'une section, tel que build_page.py le produit."""
    titre, corps = (s["titre_ar"], s["html_ar"]) if ar else (s["titre"], s["html"])
    return f'<section class="blk"><h2 id="{s["id"]}">{titre}</h2>{corps}</section>'


def paires_ar(fichier):
    """Paires (FR → AR) pour les scripts arabes (liste T), titre et corps de chaque section."""
    return [(f'<h2 id="{s["id"]}">{s["titre"]}</h2>{s["html"]}', f'<h2 id="{s["id"]}">{s["titre_ar"]}</h2>{s["html_ar"]}')
            for s in ENRICHI.get(fichier, [])]
