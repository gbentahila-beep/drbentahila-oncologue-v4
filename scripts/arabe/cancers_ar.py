#!/usr/bin/env python3
"""Page arabe « Cancers pris en charge » (ar/cancers-casablanca.html).

Usage : python3 scripts/arabe/cancers_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ATTRIBUTS, ETIQUETTES, GABARIT  # noqa: E402
from moteur import NOM, page  # noqa: E402

SLUG = "cancers-casablanca"
DATE = "2026-12-05"
TITRE = "السرطانات التي نتكفّل بها بالدار البيضاء | د. غيثة بنتهيلة، طبيبة الأورام"
DESCRIPTION = ("السرطانات التي تتكفّل بها الدكتورة غيثة بنتهيلة بالدار البيضاء: الثدي، والسرطانات النسائية، والأنف "
               "والأذن والحنجرة، والهضمية، والرئة، والبولية، والدماغ، والساركوما، والنقائل.")

T = ATTRIBUTS + [
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › Cancers pris en charge</nav>',
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › السرطانات التي نتكفّل بها</nav>'),
    ('<h1 class="pg-h1">Cancers pris en charge à Casablanca</h1>',
     '<h1 class="pg-h1">السرطانات التي نتكفّل بها بالدار البيضاء</h1>'),
    ("<p class=\"pg-lead\">Le <strong>Dr Rita Bentahila</strong>, oncologue-radiothérapeute à Casablanca, prend en charge "
     "l'ensemble des cancers solides : <strong>sein, prostate, gynécologiques, ORL, digestifs, poumon, urologiques, tumeurs "
     "cérébrales et métastases</strong>. Trouvez ci-dessous votre localisation pour accéder à toutes les informations sur "
     "les symptômes, le diagnostic et les traitements adaptés.</p>",
     "<p class=\"pg-lead\">تتكفّل <strong>الدكتورة غيثة بنتهيلة</strong>، طبيبة الأورام والعلاج بالأشعة بالدار البيضاء، "
     "بجميع السرطانات الصلبة: <strong>الثدي، والبروستاتا، والسرطانات النسائية، وسرطانات الأنف والأذن والحنجرة، "
     "والسرطانات الهضمية، والرئة، والسرطانات البولية، وأورام الدماغ، والنقائل</strong>. ابحث أسفله عن موضع "
     "السرطان الذي يهمّك للوصول إلى كل المعلومات حول الأعراض والتشخيص والعلاجات الملائمة.</p>"),
    ('<summary><span class=q><span class=nw>Faut-il</span> consulter rapidement ?</span></summary>',
     "<summary>هل يجب الاستشارة بسرعة؟</summary>"),
    ('<summary><span class=q><span class=nw>Puis-je</span> demander un second avis ?</span></summary>',
     "<summary>هل يمكنني طلب رأي طبي ثانٍ؟</summary>"),
]

D = {
    # sections et sommaire
    "Cancer du sein": "سرطان الثدي",
    "Cancers gynécologiques": "السرطانات النسائية",
    "Cancers ORL &amp; thyroïde": "سرطانات الأنف والأذن والحنجرة والغدة الدرقية",
    "Cancers digestifs": "السرطانات الهضمية",
    "Cancer du poumon": "سرطان الرئة",
    "Tumeurs cérébrales": "أورام الدماغ",
    "Cancers urologiques": "السرطانات البولية",
    "Métastases": "النقائل",
    "Sarcomes": "الساركوما",
    "Prévention &amp; Dépistage": "الوقاية والكشف المبكر",
    "Vous ne trouvez pas votre type de cancer ?": "لم تجد نوع السرطان الذي تبحث عنه؟",
    "Voir la page": "عرض الصفحة",
    # sein
    "Diagnostic, stades, traitements adaptés à votre situation.": "التشخيص، والمراحل، والعلاجات الملائمة لحالتك.",
    "Symptômes du cancer du sein": "أعراض سرطان الثدي",
    "Signes qui doivent amener à consulter rapidement.": "علامات تستدعي استشارة الطبيب بسرعة.",
    "Dépistage du cancer du sein": "الكشف المبكر عن سرطان الثدي",
    "Mammographie, échographie : quand et pourquoi.": "التصوير الشعاعي للثدي والفحص بالصدى: متى ولماذا.",
    # gynécologie
    "Tous les cancers gynécologiques": "جميع السرطانات النسائية",
    "5 localisations : col, endomètre, ovaire, vulve, vagin.":
        "5 مواضع: عنق الرحم، وبطانة الرحم، والمبيض، والفرج، والمهبل.",
    "Cancer du col de l'utérus": "سرطان عنق الرحم",
    "Presque toujours lié au HPV. Le dépistage et le vaccin le préviennent.":
        "يرتبط في أغلب الأحيان بفيروس الورم الحليمي البشري. ويقي منه الكشف المبكر واللقاح.",
    "Cancer de l'endomètre": "سرطان بطانة الرحم",
    "Un saignement après la ménopause doit toujours faire consulter.":
        "أي نزيف بعد انقطاع الطمث يستدعي دائمًا استشارة الطبيب.",
    "Cancer de l'ovaire": "سرطان المبيض",
    "Des signes discrets, comme des ballonnements qui durent.": "علامات خفيّة، مثل انتفاخ البطن الذي يدوم.",
    "Cancer de la vulve": "سرطان الفرج",
    "Rare. Une démangeaison ou une plaie qui persiste doit faire consulter.":
        "نادر. وأي حكّة أو جرح يستمر يستدعي استشارة الطبيب.",
    "Cancer du vagin": "سرطان المهبل",
    "Cancer rare, souvent lié au HPV.": "سرطان نادر، يرتبط غالبًا بفيروس الورم الحليمي البشري.",
    # ORL
    "Tous les cancers ORL": "جميع سرطانات الأنف والأذن والحنجرة",
    "5 localisations : bouche, oropharynx, larynx, nasopharynx, thyroïde.":
        "5 مواضع: الفم، والبلعوم الفموي، والحنجرة، والبلعوم الأنفي، والغدة الدرقية.",
    "Cancer de la cavité buccale": "سرطان تجويف الفم",
    "Langue, gencive, joue : une plaie qui ne guérit pas doit alerter.":
        "اللسان، واللثة، والخد: الجرح الذي لا يلتئم يجب أن يثير الانتباه.",
    "Cancer de l'oropharynx": "سرطان البلعوم الفموي",
    "Amygdale, base de la langue : souvent lié au HPV.":
        "اللوزة وقاعدة اللسان: يرتبط غالبًا بفيروس الورم الحليمي البشري.",
    "Cancer du larynx": "سرطان الحنجرة",
    "Voix rauque persistante : à ne pas négliger.": "بحّة صوت مستمرة: لا ينبغي إهمالها.",
    "Cancer du nasopharynx": "سرطان البلعوم الأنفي",
    "L'arrière du nez. Fréquent au Maghreb, traité surtout par radiothérapie.":
        "الجزء الخلفي من الأنف. شائع في بلدان المغرب العربي، ويُعالَج أساسًا بالأشعة.",
    "Cancer de la thyroïde": "سرطان الغدة الدرقية",
    "Excellent pronostic dans la majorité des cas.": "مآل ممتاز في أغلب الحالات.",
    # digestif
    "Tous les cancers digestifs": "جميع السرطانات الهضمية",
    "6 localisations : côlon, rectum, œsophage, foie, pancréas, estomac.":
        "6 مواضع: القولون، والمستقيم، والمريء، والكبد، والبنكرياس، والمعدة.",
    "Cancer du côlon": "سرطان القولون",
    "Le plus fréquent des cancers digestifs au Maroc.": "أكثر السرطانات الهضمية شيوعًا في المغرب.",
    "Cancer du rectum": "سرطان المستقيم",
    "La radiothérapie y est souvent faite avant la chirurgie.": "غالبًا ما يُجرى فيه العلاج بالأشعة قبل الجراحة.",
    "Cancer de l'œsophage": "سرطان المريء",
    "Premier signe fréquent : une gêne pour avaler.": "أول علامة شائعة: صعوبة في البلع.",
    "Cancer du foie": "سرطان الكبد",
    "Souvent lié à une hépatite ou une cirrhose. Plusieurs traitements possibles.":
        "يرتبط غالبًا بالتهاب الكبد أو تليّفه. وتوجد علاجات متعددة ممكنة.",
    "Cancer du pancréas": "سرطان البنكرياس",
    "Plus rare, il demande une prise en charge rapide.": "أقل شيوعًا، ويتطلب تكفّلًا سريعًا.",
    "Cancer de l'estomac": "سرطان المعدة",
    "Souvent favorisé par une bactérie de l'estomac.": "تساعد على ظهوره غالبًا بكتيريا تعيش في المعدة.",
    # poumon
    "Vue d'ensemble : les deux types, les examens et les traitements.": "نظرة عامة: النوعان، والفحوصات، والعلاجات.",
    "Cancer du poumon non à petites cellules (CBNPC)": "سرطان الرئة ذو الخلايا غير الصغيرة",
    "La forme la plus fréquente, environ 85 % des cas.": "الشكل الأكثر شيوعًا، نحو 85٪ من الحالات.",
    "Cancer du poumon à petites cellules (CBPC)": "سرطان الرئة ذو الخلايا الصغيرة",
    "Une forme plus rapide, très liée au tabac.": "شكل أسرع تطورًا، مرتبط بشدة بالتدخين.",
    "Symptômes du cancer du poumon": "أعراض سرطان الرئة",
    "Toux, essoufflement, douleur : quand s'inquiéter.": "السعال، وضيق التنفس، والألم: متى يجب القلق.",
    # cerveau
    "Toutes les tumeurs cérébrales": "جميع أورام الدماغ",
    "Bénignes ou malignes : les différents types.": "حميدة أو خبيثة: الأنواع المختلفة.",
    "Glioblastome": "الورم الأرومي الدبقي",
    "La tumeur maligne du cerveau la plus fréquente chez l'adulte.": "أكثر أورام الدماغ الخبيثة شيوعًا لدى البالغين.",
    "Méningiome": "الورم السحائي",
    "Le plus souvent bénin, parfois simplement surveillé.": "حميد في أغلب الأحيان، ويُكتفى أحيانًا بمراقبته.",
    "Gliomes de bas grade": "الأورام الدبقية منخفضة الدرجة",
    "Des tumeurs d'évolution plus lente.": "أورام أبطأ تطورًا.",
    "Craniopharyngiome": "الورم القحفي البلعومي",
    "Tumeur bénigne rare, proche de l'hypophyse.": "ورم حميد نادر، قريب من الغدة النخامية.",
    "Adénome hypophysaire": "الورم الغدي النخامي",
    "Tumeur bénigne de la glande qui règle les hormones.": "ورم حميد في الغدة التي تنظّم الهرمونات.",
    "Schwannome (neurinome)": "الورم الشفاني (ورم العصب)",
    "Tumeur bénigne d'un nerf, souvent celui de l'audition.": "ورم حميد يصيب أحد الأعصاب، غالبًا عصب السمع.",
    "Métastases cérébrales": "النقائل الدماغية",
    "Tumeurs venant d'un cancer situé ailleurs dans le corps.": "أورام ناتجة عن سرطان موجود في مكان آخر من الجسم.",
    # urologie
    "Tous les cancers urologiques": "جميع السرطانات البولية",
    "Prostate, vessie, rein, testicule.": "البروستاتا، والمثانة، والكلية، والخصية.",
    "Cancer de la prostate": "سرطان البروستاتا",
    "Radiothérapie, curiethérapie, hormonothérapie.": "العلاج بالأشعة، والعلاج الإشعاعي الموضعي، والعلاج الهرموني.",
    "Symptômes du cancer de la prostate": "أعراض سرطان البروستاتا",
    "Signes à surveiller après 50 ans.": "علامات يجب الانتباه إليها بعد سن الخمسين.",
    "Cancer du rein": "سرطان الكلية",
    "Souvent découvert par hasard lors d'une imagerie.": "يُكتشف غالبًا بالصدفة أثناء فحص بالتصوير.",
    "Cancer de la vessie": "سرطان المثانة",
    "Souvent lié au tabac. Premier signe : du sang dans les urines.":
        "يرتبط غالبًا بالتدخين. أول علامة: وجود دم في البول.",
    "Cancer du testicule": "سرطان الخصية",
    "Touche surtout l'homme jeune et se guérit dans la grande majorité des cas.":
        "يصيب خاصة الرجال الشباب، ويُشفى منه في الغالبية العظمى من الحالات.",
    # métastases
    "Toutes les métastases": "جميع النقائل",
    "Comprendre les métastases et leurs traitements.": "فهم النقائل وعلاجاتها.",
    "Métastases osseuses": "النقائل العظمية",
    "La radiothérapie soulage très efficacement la douleur.": "يخفّف العلاج بالأشعة الألم بفعالية كبيرة.",
    "Métastases vertébrales": "النقائل الفقرية",
    "Une attention particulière pour protéger la moelle épinière.": "عناية خاصة لحماية النخاع الشوكي.",
    "Une radiothérapie de précision protège le reste du cerveau.": "علاج دقيق بالأشعة يحمي باقي الدماغ.",
    "Métastases pulmonaires": "النقائل الرئوية",
    "Quand elles sont peu nombreuses, une radiothérapie précise est possible.":
        "عندما يكون عددها قليلًا، يمكن علاجها بالأشعة بدقة.",
    "Oligométastases": "النقائل قليلة العدد",
    "Peu de métastases : les traiter toutes peut permettre un contrôle durable.":
        "عدد قليل من النقائل: علاجها كلها قد يسمح بالسيطرة على المرض لمدة طويلة.",
    # sarcomes
    "Tous les sarcomes": "جميع أنواع الساركوما",
    "Tumeurs rares des tissus mous, des os et de l'utérus.": "أورام نادرة تصيب الأنسجة الرخوة والعظام والرحم.",
    "Liposarcome": "الساركوما الشحمية",
    "Sarcome des tissus mous le plus fréquent, à partir des cellules graisseuses.":
        "أكثر أنواع ساركوما الأنسجة الرخوة شيوعًا، تنشأ من الخلايا الدهنية.",
    "Sarcome utérin": "ساركوما الرحم",
    "Tumeur rare du muscle utérin, distincte du cancer de l'endomètre.":
        "ورم نادر في عضلة الرحم، يختلف عن سرطان بطانة الرحم.",
    "Ostéosarcome": "الساركوما العظمية",
    "Sarcome osseux le plus fréquent chez l'adolescent et le jeune adulte.":
        "أكثر أنواع ساركوما العظام شيوعًا لدى المراهقين والشباب.",
    "Sarcome d'Ewing": "ساركوما يوينغ",
    "Cancer de l'os rare, surtout chez l'enfant et le jeune adulte.": "سرطان عظام نادر، يصيب خاصة الأطفال والشباب.",
    "Chondrosarcome": "الساركوما الغضروفية",
    "Cancer du cartilage, plus fréquent après 40 ans.": "سرطان الغضروف، أكثر شيوعًا بعد سن الأربعين.",
    # prévention
    "Les cancers les plus fréquents au Maroc": "السرطانات الأكثر شيوعًا في المغرب",
    "Sein, poumon, côlon-rectum, prostate : les chiffres 2024.":
        "الثدي، والرئة، والقولون والمستقيم، والبروستاتا: أرقام 2024.",
    "Prévention du cancer": "الوقاية من السرطان",
    "Les bons réflexes au quotidien pour réduire le risque.": "العادات اليومية الصحيحة للحد من خطر الإصابة.",
    "Dépistage cancer du sein": "الكشف المبكر عن سرطان الثدي",
    "Mammographie : à quel âge et à quel rythme.": "التصوير الشعاعي للثدي: في أي سن وبأي وتيرة.",
    "Quand consulter un oncologue ?": "متى تستشير طبيب الأورام؟",
    "Les situations où un avis spécialisé est utile.": "الحالات التي يكون فيها رأي الطبيب المختص مفيدًا.",
    "Second avis oncologique": "الرأي الطبي الثاني في الأورام",
    "Faire relire son dossier avant de commencer un traitement.": "مراجعة ملفك من طرف طبيب آخر قبل بدء العلاج.",
    # autre cancer
    "Le Dr Bentahila prend en charge tous les cancers solides. Contactez le secrétariat pour une évaluation personnalisée.":
        "تتكفّل الدكتورة بنتهيلة بجميع السرطانات الصلبة. اتصل بالكتابة من أجل تقييم شخصي.",
    # questions fréquentes
    "Quels cancers sont pris en charge ?": "ما هي السرطانات التي تتكفّل بها الدكتورة؟",
    "Tous les cancers solides de l'adulte : sein, gynécologiques, ORL, digestifs, poumon, urologiques, tumeurs cérébrales, "
    "sarcomes et métastases.":
        "جميع السرطانات الصلبة لدى البالغين: الثدي، والسرطانات النسائية، وسرطانات الأنف والأذن والحنجرة، والسرطانات "
        "الهضمية، والرئة، والسرطانات البولية، وأورام الدماغ، والساركوما، والنقائل.",
    "Comment savoir de quel type de cancer il s'agit ?": "كيف نعرف نوع السرطان؟",
    "C'est la biopsie, analysée au microscope, qui précise le type de cancer. L'imagerie (scanner, IRM, TEP-scanner) montre "
    "son étendue. Le Dr Bentahila vous explique ces résultats.":
        "الخزعة، بعد تحليلها تحت المجهر، هي التي تحدد نوع السرطان. أما التصوير (السكانير، والرنين المغناطيسي، والتصوير "
        "المقطعي بالإصدار البوزيتروني) فيبيّن مدى انتشاره. وتشرح لك الدكتورة بنتهيلة هذه النتائج.",
    "Oui, dès qu'un cancer est diagnostiqué ou fortement suspecté. Le secrétariat organise des consultations rapides.":
        "نعم، بمجرد تشخيص السرطان أو الاشتباه القوي فيه. وتنظّم الكتابة استشارات سريعة.",
    "Oui, c'est un droit.": "نعم، هذا حق من حقوقك.",
    "Demander un second avis": "اطلب رأيًا طبيًا ثانيًا",
    # navigation et pages liées
    "Traitements du cancer": "علاج السرطان",
    "Tous les traitements du cancer": "جميع علاجات السرطان",
    "Radiothérapie du cancer": "العلاج بالأشعة للسرطان",
    "Guides patients": "أدلة المرضى",
    "Dr Rita Bentahila": NOM,
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "السرطانات التي نتكفّل بها"],
         optionnels=dict(GABARIT, **ETIQUETTES))
