#!/usr/bin/env python3
"""Page arabe « Cancer du testicule » (ar/cancer-testicule-casablanca.html).

Usage : python3 scripts/arabe/cancer_testicule_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, faq_pec,  # noqa: E402
                           maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "cancer-testicule-casablanca"
DATE = "2026-12-05"
NOM = "سرطان الخصية"
URO = "سرطانات المسالك البولية"
TITRE = f"{NOM} بالدار البيضاء: دليل المرضى | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: العلامات، والفحوصات، والجراحة، والمراقبة، والعلاج الكيميائي وحفظ الحيوانات "
               "المنوية. التكفّل عبر CNSS والتأمين الإجباري عن المرض وCNOPS والتعاضديات والتأمينات الخاصة.")
CH = "ما الذي تغيّره بالنسبة لك:"

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="cancers-urologiques-casablanca">Cancers urologiques</a> › '
     "Cancer du testicule</nav>",
     f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="cancers-urologiques-casablanca">{URO}</a> › '
     f"{NOM}</nav>"),
    ('<h1 class="pg-h1">Cancer du testicule à Casablanca : guide patient et options thérapeutiques</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المرضى والخيارات العلاجية</h1>'),
    ('<p class="pg-lead">Cancer du testicule à Casablanca : signes, examens, chirurgie, surveillance, chimiothérapie et '
     "conservation de sperme. Prise en charge CNSS, AMO, CNOPS, mutuelles et assurances privées.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: العلامات، والفحوصات، والجراحة، والمراقبة، والعلاج الكيميائي وحفظ '
     "الحيوانات المنوية. التكفّل عبر الصندوق الوطني للضمان الاجتماعي، والتأمين الإجباري عن المرض، والصندوق الوطني "
     "لمنظمات الاحتياط الاجتماعي، والتعاضديات والتأمينات الخاصة.</p>"),
    ('alt="Prise en charge du cancer du testicule à Casablanca par Dr Rita Bentahila"',
     f'alt="التكفّل بـ{NOM} بالدار البيضاء لدى الدكتورة غيثة بنتهيلة"'),
    ("<li><strong>Est-ce grave ?</strong> C'est l'un des cancers qui se guérissent le mieux : plus de 9 patients sur 10 "
     "guérissent, même aux stades avancés.</li>",
     "<li><strong>هل هو خطير؟</strong> إنه من أكثر السرطانات قابلية للشفاء: يُشفى أكثر من 9 مرضى من كل 10، حتى في "
     "المراحل المتقدمة.</li>"),
    ("<li><strong>Qui est concerné ?</strong> Surtout les hommes jeunes, entre 20 et 40 ans.</li>",
     "<li><strong>من المعني؟</strong> خاصة الرجال الشباب، بين 20 و40 سنة.</li>"),
    ("<li><strong>Quels traitements ?</strong> D'abord l'ablation du testicule atteint ; ensuite, selon le type et le "
     "stade, simple surveillance, chimiothérapie ou plus rarement radiothérapie.</li>",
     "<li><strong>ما العلاجات؟</strong> أولًا استئصال الخصية المصابة؛ ثم، حسب النوع والمرحلة، مراقبة بسيطة، أو علاج "
     "كيميائي، أو في حالات أندر علاج بالأشعة.</li>"),
    ("<li><strong>Et la fertilité ?</strong> Une conservation de sperme est proposée avant tout traitement.</li>",
     "<li><strong>وماذا عن الخصوبة؟</strong> يُقترح حفظ الحيوانات المنوية قبل أي علاج.</li>"),
    ("<li><strong>Par où commencer ?</strong> Une consultation rapide avec votre dossier (échographie, marqueurs sanguins, "
     "compte-rendu d'opération) à Casablanca.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة سريعة بملفك (الفحص بالصدى، والواسمات الدموية، وتقرير العملية) بالدار "
     "البيضاء.</li>"),
    ("<p>Le cancer du testicule se manifeste le plus souvent par une <strong>boule ou un durcissement du testicule</strong>, "
     "souvent indolore, parfois une sensation de lourdeur. Tout changement doit faire consulter rapidement.</p>",
     "<p>يظهر سرطان الخصية في الغالب بـ<strong>كتلة أو تصلّب في الخصية</strong>، غالبًا غير مؤلم، وأحيانًا بإحساس "
     "بالثقل. وكل تغيّر يستوجب الاستشارة بسرعة.</p>"),
    ("<li><strong>Le séminome</strong> : il évolue souvent lentement et est très sensible aux traitements.</li>",
     "<li><strong>الورم المنوي</strong>: يتطور غالبًا ببطء وهو شديد الحساسية للعلاجات.</li>"),
    ("<li><strong>Les autres tumeurs (non séminomateuses)</strong> : elles demandent souvent une chimiothérapie, mais se "
     "guérissent aussi très bien.</li>",
     "<li><strong>الأورام الأخرى (غير المنوية)</strong>: تتطلب غالبًا علاجًا كيميائيًا، لكنها تُشفى أيضًا بشكل جيد "
     "جدًا.</li>"),
    ("<li><strong>Une simple surveillance</strong> (marqueurs et scanners réguliers) est souvent proposée quand la maladie "
     "est limitée au testicule. Elle évite des traitements inutiles.</li>",
     "<li><strong>مراقبة بسيطة</strong> (واسمات وسكانير بانتظام) تُقترح غالبًا حين يكون المرض محصورًا في الخصية. وهي "
     "تجنّب علاجات غير ضرورية.</li>"),
    ('<li><strong>Une <a href="chimiotherapie-casablanca">chimiothérapie</a></strong> est utilisée en cas de risque de '
     "récidive ou quand la maladie s'est étendue. Elle est très efficace.</li>",
     '<li><strong><a href="chimiotherapie-casablanca">علاج كيميائي</a></strong> يُستعمل في حالة خطر الانتكاس أو حين يكون '
     "المرض قد انتشر. وهو فعّال جدًا.</li>"),
    ('<li><strong>Une <a href="radiotherapie-externe-casablanca">radiothérapie</a></strong> peut être proposée pour '
     "certains séminomes avec une atteinte limitée des ganglions.</li>",
     '<li><strong><a href="radiotherapie-externe-casablanca">علاج بالأشعة</a></strong> يمكن اقتراحه لبعض الأورام المنوية '
     "مع إصابة محدودة للعقد اللمفاوية.</li>"),
    ("<li><strong>Une chirurgie des ganglions</strong> est parfois nécessaire pour retirer des ganglions restants après la "
     "chimiothérapie.</li>",
     "<li><strong>جراحة العقد اللمفاوية</strong> تكون ضرورية أحيانًا لاستئصال عقد متبقية بعد العلاج الكيميائي.</li>"),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> avoir des enfants ?</span></summary>",
     "<summary>هل سأتمكن من الإنجاب؟</summary>"),
    ("<summary><span class=q>Ma vie sexuelle <span class=nw>sera-t-elle</span> touchée ?</span></summary>",
     "<summary>هل ستتأثر حياتي الجنسية؟</summary>"),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> continuer mes études ou mon travail ?</span></summary>",
     "<summary>هل سأتمكن من مواصلة دراستي أو عملي؟</summary>"),
    ("<summary><span class=q>Le suivi <span class=nw>est-il</span> important ?</span></summary>",
     "<summary>هل المتابعة مهمة؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre urologue et les "
     "autres médecins qui vous suivent.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع طبيب المسالك البولية والأطباء الآخرين الذين "
     "يتابعونك.</p>"),
    ("<li><strong>À apporter :</strong> compte-rendu d'opération et d'analyse, résultats des marqueurs sanguins (avant et "
     "après l'opération), scanner sur CD ou clé USB.</li>",
     "<li><strong>ما يجب إحضاره:</strong> تقرير العملية والتحليل، ونتائج الواسمات الدموية (قبل العملية وبعدها)، والسكانير "
     "على قرص مدمج أو مفتاح USB.</li>"),
    ("<summary><span class=q>Le cancer du testicule se <span class=nw>guérit-il</span> ?</span></summary>",
     "<summary>هل يُشفى سرطان الخصية؟</summary>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> toujours une chimiothérapie après l'opération ?</span></summary>",
     "<summary>هل يلزم دائمًا علاج كيميائي بعد العملية؟</summary>"),
    ("<summary><span class=q>L'autopalpation <span class=nw>est-elle</span> utile ?</span></summary>",
     "<summary>هل الفحص الذاتي باللمس مفيد؟</summary>"),
    faq_pec(feminin=False),
    ("<p>Certaines substances mesurées dans le sang (AFP, hCG, LDH) aident au diagnostic, au choix du traitement et à la "
     "surveillance. Ils sont dosés avant et après l'opération.</p>",
     "<p>تساعد بعض المواد التي تُقاس في الدم (<span class=nw><bdi>AFP, hCG, LDH</bdi></span>) على التشخيص، واختيار العلاج، والمراقبة. وتُقاس "
     "قبل العملية وبعدها.</p>"),
    # sources
    ("<li><strong>EAU — European Association of Urology Guidelines on Testicular Cancer.</strong> Ce qui change pour vous : "
     "cadre l'orchidectomie inguinale, le bilan d'extension et les options par stade pour séminome et TGNS.</li>",
     "<li><strong>الجمعية الأوروبية لطب المسالك البولية (EAU): إرشادات سرطان الخصية.</strong> "
     f"{CH} تؤطّر استئصال الخصية عبر الأُربية، وتقييم امتداد المرض، والخيارات حسب المرحلة للورم المنوي والأورام "
     "الجرثومية غير المنوية.</li>"),
    ("<li><strong>ESMO — Testicular Seminoma and Non-Seminoma Clinical Practice Guidelines.</strong> Ce qui change pour "
     "vous : actualise les stratégies adjuvantes (surveillance active, radiothérapie, chimiothérapie) et le calendrier de "
     "suivi.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية للأورام المنوية وغير المنوية "
     f"للخصية.</strong> {CH} تحيّن الاستراتيجيات المساعدة (المراقبة الفعّالة، والعلاج بالأشعة، والعلاج الكيميائي) "
     "وجدول المتابعة.</li>"),
    ("<li><strong>NCCN — Testicular Cancer Guidelines.</strong> Ce qui change pour vous : harmonise les décisions par stade "
     "et type histologique.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات سرطان الخصية.</strong> "
     f"{CH} توحّد القرارات حسب المرحلة والنوع النسيجي.</li>"),
    ("<li><strong>ESTRO — Guidelines on radiotherapy for seminoma.</strong> Ce qui change pour vous : cadre les volumes "
     "lombo-aortiques et la protection du testicule controlatéral.</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (ESTRO): إرشادات العلاج بالأشعة للورم المنوي.</strong> "
     f"{CH} تؤطّر الأحجام القطنية الأبهرية وحماية الخصية المقابلة.</li>"),
    ("<li><strong>WHO Classification of Tumours of the Urinary System and Male Genital Organs (5e édition).</strong> Ce qui "
     "change pour vous : harmonise la classification anatomopathologique séminome / TGNS.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الجهاز البولي والأعضاء التناسلية الذكرية (الطبعة "
     f"الخامسة).</strong> {CH} توحّد التصنيف التشريحي المرضي بين الورم المنوي والأورام الجرثومية غير المنوية.</li>"),
]

D = {
    "Comprendre le cancer du testicule": f"فهم {NOM}",
    "Deux grandes familles": "عائلتان كبيرتان",
    "Les marqueurs sanguins": "الواسمات الدموية",
    "Échographie des testicules": "الفحص بالصدى للخصيتين",
    "Décrire la boule et examiner l'autre testicule": "وصف الكتلة وفحص الخصية الأخرى",
    "Prise de sang (marqueurs)": "تحليل الدم (الواسمات)",
    "Aider au diagnostic, puis surveiller l'efficacité du traitement": "المساعدة على التشخيص، ثم مراقبة فعالية العلاج",
    "Scanner du thorax, de l'abdomen et du bassin": "سكانير الصدر والبطن والحوض",
    "Rechercher une atteinte des ganglions ou des poumons": "البحث عن إصابة العقد اللمفاوية أو الرئتين",
    "Conservation de sperme": "حفظ الحيوانات المنوية",
    "Préserver la possibilité d'avoir des enfants, avant tout traitement": "الحفاظ على إمكانية الإنجاب، قبل أي علاج",
    "L'opération, toujours en premier": "العملية، دائمًا أولًا",
    "Le testicule atteint est retiré par une petite incision au niveau de l'aine. Ce geste confirme le diagnostic et "
    "constitue souvent l'essentiel du traitement. Une prothèse peut être posée pour l'aspect.":
        "تُستأصل الخصية المصابة عبر شق صغير على مستوى الأُربية. ويؤكّد هذا الإجراء التشخيص ويشكّل غالبًا الجزء الأساسي من "
        "العلاج. ويمكن وضع خصية اصطناعية من أجل المظهر.",
    "Ensuite, selon le type et le stade": "بعد ذلك، حسب النوع والمرحلة",
    "Le plus souvent oui : avec un seul testicule, la fertilité est en général conservée. La chimiothérapie peut la "
    "diminuer, parfois durablement : c'est pourquoi une conservation de sperme est proposée avant tout traitement.":
        "في الغالب نعم: فبخصية واحدة، تُحفظ الخصوبة عادة. وقد يُضعفها العلاج الكيميائي، أحيانًا لمدة طويلة: لهذا يُقترح "
        "حفظ الحيوانات المنوية قبل أي علاج.",
    "En général non : l'autre testicule assure la production d'hormones. Si besoin, un traitement hormonal peut être "
    "prescrit.":
        "عادة لا: فالخصية الأخرى تضمن إنتاج الهرمونات. وعند الحاجة، يمكن وصف علاج هرموني.",
    "Souvent oui, en adaptant le rythme pendant une éventuelle chimiothérapie.":
        "غالبًا نعم، مع تكييف الوتيرة خلال علاج كيميائي محتمل.",
    "Oui, surtout en cas de surveillance seule : les prises de sang et scanners réguliers permettent de traiter très tôt "
    "une éventuelle récidive, avec d'excellents résultats.":
        "نعم، خاصة في حالة المراقبة وحدها: فتحاليل الدم والسكانير المنتظمة تتيح معالجة أي انتكاس محتمل مبكرًا جدًا، "
        "بنتائج ممتازة.",
    "Quels sont les signes du cancer du testicule ?": "ما علامات سرطان الخصية؟",
    "Une boule ou un durcissement du testicule, souvent indolore, parfois une sensation de lourdeur. Tout changement doit "
    "faire consulter rapidement.":
        "كتلة أو تصلّب في الخصية، غالبًا غير مؤلم، وأحيانًا إحساس بالثقل. وكل تغيّر يستوجب الاستشارة بسرعة.",
    "Oui, c'est l'un des cancers qui se guérissent le mieux, même quand il s'est étendu.":
        "نعم، إنه من أكثر السرطانات قابلية للشفاء، حتى حين يكون قد انتشر.",
    "Non. Quand la maladie est limitée au testicule, une surveillance rapprochée suffit souvent.":
        "لا. حين يكون المرض محصورًا في الخصية، تكفي غالبًا مراقبة دقيقة.",
    "Pourquoi conserver du sperme ?": "لماذا حفظ الحيوانات المنوية؟",
    "Parce que la chimiothérapie peut réduire la fertilité. La conservation, faite avant le traitement, préserve la "
    "possibilité d'avoir des enfants.":
        "لأن العلاج الكيميائي قد يُضعف الخصوبة. والحفظ، الذي يُجرى قبل العلاج، يحافظ على إمكانية الإنجاب.",
    "Oui. Examiner ses testicules de temps en temps permet de repérer tôt un changement.":
        "نعم. ففحص الخصيتين من حين لآخر يتيح اكتشاف أي تغيّر مبكرًا.",
    "Séminome": "الورم المنوي",
    "type de cancer du testicule (environ la moitié des cas), très sensible à la chimiothérapie et à la radiothérapie":
        "نوع من سرطان الخصية (نحو نصف الحالات)، شديد الحساسية للعلاج الكيميائي والعلاج بالأشعة",
    "alpha-fœtoprotéine, un marqueur mesuré dans le sang": "ألفا فيتوبروتين، واسم يُقاس في الدم",
    "lactate déshydrogénase, un marqueur sanguin qui reflète la quantité de maladie":
        "نازعة هيدروجين اللاكتات، واسم دموي يعكس حجم المرض",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", URO, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(NOM, ["الورم الجرثومي للخصية", "الورم المنوي",
                                                   "الأورام الجرثومية غير المنوية"],
             possibleTreatment=["استئصال الخصية عبر الأُربية", "المراقبة الفعّالة (المرحلة الأولى)",
                                "العلاج بالأشعة للمنطقة القطنية الأبهرية (الورم المنوي)", "العلاج الكيميائي المتعدد",
                                "تجريف العقد اللمفاوية خلف الصفاق"],
             typicalTest=["الفحص بالصدى لكيس الصفن من الجهتين", "الواسمات الورمية (AFP، β-hCG، LDH)",
                          "سكانير الصدر والبطن والحوض", "حفظ الحيوانات المنوية قبل العلاج"])})
