#!/usr/bin/env python3
"""Page arabe « Cancer de l'ovaire » (ar/cancer-ovaire-casablanca.html).

Usage : python3 scripts/arabe/cancer_ovaire_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, GYNECO, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           fil_gyneco, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "cancer-ovaire-casablanca"
DATE = "2026-12-05"
NOM = "سرطان المبيض"
TITRE = f"{NOM} بالدار البيضاء: دليل المريضات | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: العلامات، والفحوصات، والجراحة، والعلاج الكيميائي، وعلاج الصيانة والفحص "
               "الجيني. التكفّل عبر CNSS والتأمين الإجباري عن المرض وCNOPS والتعاضديات والتأمينات الخاصة.")

T = [
    redige(mois(DATE)),
    fil_gyneco("Cancer de l'ovaire", NOM),
    ('<h1 class="pg-h1">Cancer de l\'ovaire à Casablanca : guide patiente et options de traitement</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المريضات وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Cancer de l\'ovaire à Casablanca : signes, examens, chirurgie, chimiothérapie, traitement '
     "d'entretien et test génétique. Prise en charge CNSS, AMO, CNOPS, mutuelles et assurances privées.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: العلامات، والفحوصات، والجراحة، والعلاج الكيميائي، وعلاج الصيانة '
     "والفحص الجيني. التكفّل عبر الصندوق الوطني للضمان الاجتماعي، والتأمين الإجباري عن المرض، والصندوق الوطني "
     "لمنظمات الاحتياط الاجتماعي، والتعاضديات والتأمينات الخاصة.</p>"),
    ('alt="Cancer de l\'ovaire à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ("<li><strong>Est-ce grave ?</strong> Il est souvent découvert tard, car ses signes sont discrets. Mais les progrès "
     "récents permettent des rémissions de plus en plus longues.</li>",
     "<li><strong>هل هو خطير؟</strong> غالبًا ما يُكتشف متأخرًا، لأن علاماته خفية. لكن التقدّم الحديث يتيح فترات هدوء "
     "للمرض أطول فأطول.</li>"),
    ("<li><strong>Quels traitements ?</strong> Une chirurgie la plus complète possible et une chimiothérapie, souvent "
     "suivies d'un traitement d'entretien.</li>",
     "<li><strong>ما العلاجات؟</strong> جراحة أشمل ما يمكن وعلاج كيميائي، يليهما غالبًا علاج صيانة.</li>"),
    ("<li><strong>Un test génétique ?</strong> Oui, il est proposé systématiquement : il oriente le traitement et peut "
     "concerner votre famille.</li>",
     "<li><strong>فحص جيني؟</strong> نعم، يُقترح بشكل منهجي: فهو يوجّه العلاج وقد يهمّ عائلتك.</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (imageries, marqueurs, biopsie) "
     "à Casablanca.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بملفك الكامل (فحوصات التصوير، والواسمات، والخزعة) بالدار البيضاء.</li>"),
    ("<p>Elle est presque toujours nécessaire. Selon l'étendue de la maladie, elle est donnée <strong>après la "
     "chirurgie</strong>, ou en partie <strong>avant</strong>, pour réduire la maladie et rendre l'opération plus complète. "
     'Elle peut être associée à une <a href="therapies-ciblees-casablanca">thérapie ciblée</a>.</p>',
     "<p>هو ضروري في جميع الحالات تقريبًا. وحسب امتداد المرض، يُعطى <strong>بعد الجراحة</strong>، أو جزئيًا "
     "<strong>قبلها</strong>، لتقليص المرض وجعل العملية أشمل. ويمكن أن يُقرن ب<a href=\"therapies-ciblees-casablanca\">علاج "
     "موجّه</a>.</p>"),
    ("<p>Plusieurs traitements restent possibles, choisis selon le délai écoulé depuis le dernier traitement. La <a "
     'href="radiotherapie-cancer-casablanca">radiothérapie</a> a une place limitée, surtout pour soulager une douleur ou '
     "un saignement.</p>",
     "<p>تظل عدة علاجات ممكنة، تُختار حسب المدة التي مرّت منذ آخر علاج. ول<a href=\"radiotherapie-cancer-casablanca\">لعلاج "
     "بالأشعة</a> مكانة محدودة، خاصة لتخفيف ألم أو نزيف.</p>"),
    ("<summary><span class=q>Pourquoi <span class=nw>n'a-t-on</span> pas découvert ce cancer plus tôt ?</span></summary>",
     "<summary>لماذا لم يُكتشف هذا السرطان مبكرًا؟</summary>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> perdre mes cheveux ?</span></summary>",
     "<summary>هل سأفقد شعري؟</summary>"),
    ("<summary><span class=q>Ma famille <span class=nw>est-elle</span> concernée ?</span></summary>",
     "<summary>هل عائلتي معنية؟</summary>"),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> continuer à travailler ?</span></summary>",
     "<summary>هل سأتمكن من مواصلة العمل؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre gynécologue, votre "
     "chirurgien et les autres médecins qui vous suivent.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع طبيب النساء، وجرّاحك، والأطباء الآخرين الذين "
     "يتابعونك.</p>"),
    ("<li><strong>À apporter :</strong> comptes-rendus de biopsie et d'opération si elle a eu lieu, imageries sur CD ou clé "
     "USB, derniers bilans sanguins.</li>",
     "<li><strong>ما يجب إحضاره:</strong> تقارير الخزعة والعملية إن أُجريت، وفحوصات التصوير على قرص مدمج أو مفتاح USB، "
     "وآخر تحاليل الدم.</li>"),
    ("<summary><span class=q>Pourquoi le test génétique <span class=nw>est-il</span> systématique ?</span></summary>",
     "<summary>لماذا يُجرى الفحص الجيني بشكل منهجي؟</summary>"),
    ("<summary><span class=q>La chirurgie <span class=nw>est-elle</span> toujours faite en premier ?</span></summary>",
     "<summary>هل تُجرى الجراحة دائمًا أولًا؟</summary>"),
    ("<summary><span class=q><span class=nw>Qu'est-ce</span> qu'un traitement d'entretien ?</span></summary>",
     "<summary>ما هو علاج الصيانة؟</summary>"),
    faq_pec(feminin=True),
    # sources
    ("<li><strong>ESMO — Newly Diagnosed and Relapsed Epithelial Ovarian Cancer Clinical Practice Guidelines.</strong> Ce "
     "que ça change : encadre la séquence chirurgie + chimio, le rôle de la thérapie ciblée et l'indication du traitement "
     "d'entretien par thérapie ciblée d'entretien selon BRCA/HRD.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية لسرطان المبيض الظهاري المشخَّص حديثًا "
     "والمنتكس.</strong> ما الذي تغيّره: تؤطّر تسلسل الجراحة والعلاج الكيميائي، ودور العلاج الموجّه، ودواعي علاج "
     "الصيانة بالعلاج الموجّه حسب الحالة الجينية (<bdi>BRCA/HRD</bdi>).</li>"),
    ("<li><strong>NCCN — Ovarian Cancer Including Fallopian Tube Cancer and Primary Peritoneal Cancer Guidelines.</strong> "
     "Ce que ça change : actualise les schémas thérapeutiques de 1ère ligne et de la récidive, les indications du test HRD "
     "et l'enchaînement des entretiens.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات سرطان المبيض، بما فيه سرطان قناة فالوب وسرطان الصفاق "
     "الأولي.</strong> ما الذي تغيّره: تحيّن البروتوكولات العلاجية للخط الأول وللانتكاس، ودواعي فحص HRD، وتتابع علاجات "
     "الصيانة.</li>"),
    ("<li><strong>ASCO — Recommendations on PARP Inhibitors in Advanced Ovarian Cancer.</strong> Ce que ça change : précise "
     "les indications, durées et critères d'éligibilité au traitement d'entretien par thérapie ciblée d'entretien.</li>",
     "<li><strong>الجمعية الأمريكية لطب الأورام السريري (ASCO): توصيات حول مثبطات PARP في سرطان المبيض المتقدم.</strong> "
     "ما الذي تغيّره: تحدّد دواعي علاج الصيانة بالعلاج الموجّه ومدّته ومعايير الأهلية له.</li>"),
    ("<li><strong>ESGO — Quality Indicators for Ovarian Cancer Surgery.</strong> Ce que ça change : encadre les critères de "
     "qualité de la chirurgie de cytoréduction (résection R0, expertise du centre, volumes annuels).</li>",
     "<li><strong>الجمعية الأوروبية لأورام النساء (ESGO): مؤشرات جودة جراحة سرطان المبيض.</strong> ما الذي تغيّره: تؤطّر "
     "معايير جودة جراحة الاستئصال الخلوي (استئصال كامل دون بقايا مرئية، وخبرة المركز، وعدد العمليات السنوية).</li>"),
    ("<li><strong>OMS / WHO Classification of Female Genital Tumours (5e édition).</strong> Ce que ça change : standardise la "
     "nomenclature anatomopathologique (carcinome séreux haut grade, bas grade, endométrioïde, à cellules claires, "
     "mucineux) et l'intégration des biomarqueurs.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الجهاز التناسلي الأنثوي (الطبعة الخامسة).</strong> ما الذي "
     "تغيّره: توحّد المصطلحات التشريحية المرضية (السرطانة المصلية عالية الدرجة ومنخفضة الدرجة، والشبيهة ببطانة الرحم، "
     "وذات الخلايا الصافية، والمخاطية) وإدراج الواسمات الحيوية.</li>"),
]

D = {
    "Comprendre le cancer de l'ovaire": f"فهم {NOM}",
    "Les ovaires sont deux petits organes situés de chaque côté de l'utérus. Le cancer de l'ovaire se développe souvent "
    "sans bruit : ses premiers signes (ventre gonflé, sensation d'être vite rassasiée, douleurs du bas-ventre, envies "
    "fréquentes d'uriner) ressemblent à des troubles digestifs banals. C'est pourquoi il est souvent découvert à un stade "
    "avancé.":
        "المبيضان عضوان صغيران يقعان على جانبي الرحم. وكثيرًا ما يتطور سرطان المبيض بصمت: فعلاماته الأولى (انتفاخ "
        "البطن، والإحساس بالشبع بسرعة، وآلام أسفل البطن، والرغبة المتكررة في التبول) تشبه اضطرابات هضمية عادية. لهذا "
        "يُكتشف غالبًا في مرحلة متقدمة.",
    "Le rôle de la génétique": "دور الوراثة",
    "Une partie des cancers de l'ovaire est liée à une anomalie génétique héréditaire (gènes BRCA). Un test est donc "
    "proposé à toutes les patientes. Son résultat aide à choisir le traitement d'entretien, et peut conduire à proposer un "
    "dépistage aux membres de la famille.":
        "يرتبط جزء من سرطانات المبيض بخلل جيني وراثي (جينات BRCA). لذلك يُقترح فحص جيني على جميع المريضات. وتساعد نتيجته على "
        "اختيار علاج الصيانة، وقد تؤدي إلى اقتراح الكشف على أفراد العائلة.",
    "Le cancer de l'ovaire s'étend souvent à la membrane qui tapisse l'intérieur du ventre (le péritoine). Le stade décrit "
    "cette extension et guide le choix entre une chirurgie d'emblée ou une chimiothérapie d'abord.":
        "كثيرًا ما يمتد سرطان المبيض إلى الغشاء الذي يكسو داخل البطن (الصفاق). وتصف المرحلة هذا الامتداد وتوجّه الاختيار "
        "بين الجراحة مباشرة أو العلاج الكيميائي أولًا.",
    "Échographie du bassin": "الفحص بالصدى للحوض",
    "Repérer et décrire la masse de l'ovaire": "تحديد كتلة المبيض ووصفها",
    "IRM du bassin et scanner": "الرنين المغناطيسي للحوض والسكانير",
    "Préciser l'étendue de la maladie dans le ventre et ailleurs": "تحديد امتداد المرض في البطن وفي أماكن أخرى",
    "Prise de sang (marqueur CA 125)": "تحليل الدم (الواسم CA 125)",
    "Aider au diagnostic puis suivre l'efficacité du traitement": "المساعدة على التشخيص ثم تتبّع فعالية العلاج",
    "Cœlioscopie avec biopsies": "تنظير البطن مع أخذ خزعات",
    "Confirmer le cancer et évaluer si une chirurgie complète est possible":
        "تأكيد السرطان وتقييم إمكانية إجراء جراحة كاملة",
    "Test génétique": "الفحص الجيني",
    "Rechercher une anomalie héréditaire qui oriente le traitement": "البحث عن خلل وراثي يوجّه العلاج",
    "La chirurgie": "الجراحة",
    "Son objectif est de retirer toute la maladie visible : c'est l'un des éléments les plus importants pour le pronostic. "
    "Elle est réalisée par un chirurgien spécialisé, à l'hôpital, et retire en général l'utérus, les ovaires et les zones "
    "atteintes dans le ventre.":
        "هدفها استئصال كل المرض المرئي: وهذا من أهم العناصر في مآل المرض. يُجريها جرّاح متخصص في المستشفى، وتستأصل عادة "
        "الرحم والمبيضين والمناطق المصابة في البطن.",
    "La chimiothérapie": "العلاج الكيميائي",
    "Le traitement d'entretien": "علاج الصيانة",
    "Quand la chimiothérapie a bien fonctionné, un traitement d'entretien, souvent en comprimés, peut être proposé pendant "
    "plusieurs mois pour prolonger la rémission. Son choix dépend du résultat du test génétique.":
        "حين ينجح العلاج الكيميائي، يمكن اقتراح علاج صيانة، غالبًا على شكل أقراص، لعدة أشهر لإطالة فترة هدوء المرض. "
        "ويتوقف اختياره على نتيجة الفحص الجيني.",
    "En cas de récidive": "في حالة الانتكاس",
    "Ses premiers signes sont discrets et ressemblent à des troubles digestifs courants. Il n'existe pas de dépistage "
    "efficace pour toutes les femmes. Ce n'est la faute de personne.":
        "علاماته الأولى خفية وتشبه اضطرابات هضمية شائعة. ولا يوجد كشف مبكر فعّال لجميع النساء. وليس ذلك خطأ أحد.",
    "La chimiothérapie utilisée fait souvent tomber les cheveux, de façon temporaire. Ils repoussent après le traitement.":
        "يُسقط العلاج الكيميائي المستعمل الشعر في الغالب، بشكل مؤقت. ثم ينبت من جديد بعد العلاج.",
    "Si le test génétique montre une anomalie héréditaire, une consultation de génétique peut être proposée à vos proches "
    "pour organiser une surveillance adaptée.":
        "إذا أظهر الفحص الجيني خللًا وراثيًا، يمكن اقتراح استشارة في علم الوراثة على أقاربك لتنظيم مراقبة ملائمة.",
    "Après la convalescence de la chirurgie, c'est souvent possible en adaptant le rythme, surtout entre les séances de "
    "chimiothérapie.":
        "بعد فترة النقاهة من الجراحة، يكون ذلك ممكنًا غالبًا مع تكييف الوتيرة، خاصة بين جلسات العلاج الكيميائي.",
    "Quels sont les premiers signes du cancer de l'ovaire ?": "ما العلامات الأولى لسرطان المبيض؟",
    "Un ventre gonflé qui persiste, une sensation d'être vite rassasiée, des douleurs du bas-ventre ou des envies "
    "fréquentes d'uriner. Ces signes sont souvent banals, mais s'ils durent plusieurs semaines, il faut consulter.":
        "انتفاخ في البطن يستمر، وإحساس بالشبع بسرعة، وآلام أسفل البطن أو رغبة متكررة في التبول. هذه العلامات غالبًا "
        "عادية، لكن إن دامت عدة أسابيع، وجبت الاستشارة.",
    "Parce qu'une partie de ces cancers est liée à une anomalie héréditaire. Le résultat oriente le traitement d'entretien "
    "et peut concerner votre famille.":
        "لأن جزءًا من هذه السرطانات مرتبط بخلل وراثي. والنتيجة توجّه علاج الصيانة وقد تهمّ عائلتك.",
    "Non. Si la maladie est très étendue, une chimiothérapie est souvent donnée d'abord pour la réduire, puis la chirurgie "
    "est réalisée, suivie de la fin de la chimiothérapie.":
        "لا. إذا كان المرض ممتدًا جدًا، يُعطى غالبًا علاج كيميائي أولًا لتقليصه، ثم تُجرى الجراحة، ويليها إتمام العلاج "
        "الكيميائي.",
    "C'est un traitement, souvent en comprimés, donné après la chimiothérapie pour prolonger la rémission.":
        "هو علاج، غالبًا على شكل أقراص، يُعطى بعد العلاج الكيميائي لإطالة فترة هدوء المرض.",
    "Combien de temps dure le traitement ?": "كم يدوم العلاج؟",
    "En général plusieurs mois : la chirurgie, environ 6 séances de chimiothérapie espacées de 3 semaines, puis "
    "éventuellement un traitement d'entretien.":
        "عادة عدة أشهر: الجراحة، ونحو 6 جلسات من العلاج الكيميائي بفاصل 3 أسابيع بين كل جلسة وأخرى، ثم علاج صيانة عند الاقتضاء.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", GYNECO, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(NOM, ["سرطان المبايض", "السرطانة المصلية عالية الدرجة"],
             possibleTreatment=["جراحة تحديد المرحلة الكاملة", "جراحة الاستئصال الخلوي (دون بقايا مرئية)",
                                "العلاج الكيميائي", "العلاج الموجّه", "علاج الصيانة بالعلاجات الموجّهة",
                                "العلاج الكيميائي من الخط الثاني (انتكاس متأخر أو مبكر)"],
             typicalTest=["الفحص بالصدى للحوض وعبر المهبل", "الرنين المغناطيسي للحوض وسكانير الصدر والبطن والحوض",
                          "الواسمات الورمية (CA 125، HE4، مؤشر ROMA)", "التقييم الجيني BRCA1/BRCA2", "الحالة HRD"])})
