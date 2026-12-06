#!/usr/bin/env python3
"""Page arabe « Cancer de l'oropharynx » (ar/cancer-oropharynx-casablanca.html).

Usage : python3 scripts/arabe/cancer_oropharynx_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, ORL, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           fil_orl, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "cancer-oropharynx-casablanca"
DATE = "2026-12-05"
NOM = "سرطان البلعوم الفموي"
HPVP = "<span class=nw><bdi>HPV+</bdi></span>"
TITRE = f"{NOM} بالدار البيضاء: دليل المرضى | د. بنتهيلة"
DESCRIPTION = (f"{NOM} (اللوزة، وقاعدة اللسان) بالدار البيضاء: دور فيروس الورم الحليمي، والعلاج بالأشعة، والعلاج "
               "الكيميائي، والجراحة. التكفّل في إطار الأمراض طويلة الأمد.")

T = [
    redige(mois(DATE)),
    fil_orl("Cancer de l'oropharynx", NOM),
    ('<h1 class="pg-h1">Cancer de l\'oropharynx à Casablanca : guide patient, statut HPV et options de traitement</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المرضى، وحالة فيروس HPV وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Cancer de l\'oropharynx (amygdale, base de langue) à Casablanca : rôle du papillomavirus, '
     "radiothérapie, chimiothérapie, chirurgie. Prise en charge ALD.</p>",
     f'<p class="pg-lead">{NOM} (اللوزة، وقاعدة اللسان) بالدار البيضاء: دور فيروس الورم الحليمي، والعلاج بالأشعة، '
     "والعلاج الكيميائي، والجراحة. التكفّل في إطار الأمراض طويلة الأمد.</p>"),
    ('alt="Cancer de l\'oropharynx à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ("<li><strong>Est-ce grave ?</strong> Cela dépend surtout de sa cause. Les formes liées au papillomavirus (HPV) ont en "
     "général un bon pronostic ; celles liées au tabac et à l'alcool demandent un traitement plus soutenu.</li>",
     "<li><strong>هل هو خطير؟</strong> يتوقف ذلك خاصة على سببه. فالأشكال المرتبطة بفيروس الورم الحليمي البشري (HPV) لها "
     "عادة مآل جيد؛ أما المرتبطة بالتدخين والكحول فتتطلب علاجًا أكثف.</li>"),
    ("<li><strong>Quels traitements ?</strong> Le plus souvent une radiothérapie, associée ou non à une chimiothérapie ; "
     "parfois une chirurgie.</li>",
     "<li><strong>ما العلاجات؟</strong> في الغالب علاج بالأشعة، مقرون أحيانًا بعلاج كيميائي؛ وأحيانًا جراحة.</li>"),
    ("<li><strong>Avaler et parler ?</strong> Préserver ces fonctions est un objectif central du traitement.</li>",
     "<li><strong>البلع والكلام؟</strong> الحفاظ على هاتين الوظيفتين هدف محوري للعلاج.</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (biopsie, IRM, scanner) à "
     "Casablanca.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بملفك الكامل (الخزعة، والرنين المغناطيسي، والسكانير) بالدار البيضاء.</li>"),
    ("<li><strong>Le papillomavirus (HPV)</strong> : de plus en plus fréquent, souvent chez des personnes plus jeunes et non "
     "fumeuses. Ces cancers répondent généralement très bien au traitement.</li>",
     "<li><strong>فيروس الورم الحليمي البشري (HPV)</strong>: يزداد شيوعًا، غالبًا لدى أشخاص أصغر سنًا وغير مدخّنين. "
     "وتستجيب هذه السرطانات عادة بشكل جيد جدًا للعلاج.</li>"),
    ("<li><strong>Le tabac et l'alcool</strong> : ces cancers sont souvent plus difficiles à traiter.</li>",
     "<li><strong>التدخين والكحول</strong>: هذه السرطانات غالبًا أصعب علاجًا.</li>"),
    ('<p>Plusieurs options sont possibles : une <a href="radiotherapie-externe-casablanca">radiothérapie</a> seule, ou une '
     "chirurgie peu invasive par la bouche (parfois assistée par robot), éventuellement suivie d'une radiothérapie selon "
     "l'analyse. Le choix tient compte de la taille de la tumeur, de votre état de santé et des fonctions à préserver.</p>",
     '<p>عدة خيارات ممكنة: <a href="radiotherapie-externe-casablanca">علاج بالأشعة</a> وحده، أو جراحة طفيفة التوغّل عبر '
     "الفم (بمساعدة روبوت أحيانًا)، يليها عند الاقتضاء علاج بالأشعة حسب التحليل. ويراعي الاختيار حجم الورم، وحالتك "
     "الصحية، والوظائف التي يجب الحفاظ عليها.</p>"),
    ('<p>Le traitement de référence associe une radiothérapie et une <a href="chimiotherapie-casablanca">chimiothérapie</a> '
     "données en même temps, pendant environ 7 semaines. Les techniques modernes protègent au mieux les glandes salivaires "
     "et les muscles de la déglutition.</p>",
     '<p>يجمع العلاج المرجعي بين العلاج بالأشعة و<a href="chimiotherapie-casablanca">العلاج الكيميائي</a> في الوقت نفسه، '
     "لمدة 7 أسابيع تقريبًا. وتحمي التقنيات الحديثة الغدد اللعابية وعضلات البلع على أفضل وجه.</p>"),
    ('<p>Les traitements médicaux, dont l\'<a href="immunotherapie-casablanca">immunothérapie</a>, visent à contrôler la '
     "maladie et à préserver la qualité de vie.</p>",
     '<p>تهدف العلاجات الدوائية، ومنها <a href="immunotherapie-casablanca">العلاج المناعي</a>، إلى السيطرة على المرض '
     "والحفاظ على جودة الحياة.</p>"),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> avaler et parler normalement ?</span></summary>",
     "<summary>هل سأتمكن من البلع والكلام بشكل طبيعي؟</summary>"),
    ("<summary><span class=q>Le papillomavirus, <span class=nw>qu'est-ce</span> que ça change pour mes proches ?</span>"
     "</summary>",
     "<summary>فيروس الورم الحليمي: ما الذي يغيّره بالنسبة لأقاربي؟</summary>"),
    ("<summary><span class=q><span class=nw>Aurai-je</span> la bouche sèche ?</span></summary>",
     "<summary>هل سيجفّ فمي؟</summary>"),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> manger pendant le traitement ?</span></summary>",
     "<summary>هل سأتمكن من الأكل خلال العلاج؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre chirurgien ORL, votre "
     "orthophoniste et les autres médecins qui vous suivent.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع جرّاح الأنف والأذن والحنجرة، وأخصائي النطق، والأطباء "
     "الآخرين الذين يتابعونك.</p>"),
    ("<li><strong>À apporter :</strong> comptes-rendus de biopsie et d'opération si elle a eu lieu, imageries sur CD ou clé "
     "USB, derniers bilans sanguins.</li>",
     "<li><strong>ما يجب إحضاره:</strong> تقارير الخزعة والعملية إن أُجريت، وفحوصات التصوير على قرص مدمج أو مفتاح USB، "
     "وآخر تحاليل الدم.</li>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> opérer ?</span></summary>",
     "<summary>هل يجب إجراء الجراحة؟</summary>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> arrêter de fumer ?</span></summary>",
     "<summary>هل يجب التوقف عن التدخين؟</summary>"),
    faq_pec(feminin=False),
    # sources
    ("<li><strong>ESMO — Squamous Cell Carcinoma of the Head and Neck Clinical Practice Guidelines.</strong> Ce que ça "
     "change : encadre l'indication de la radio-chimiothérapie concomitante, la place de la chirurgie mini-invasive par "
     "robot pour les stades précoces sélectionnés et les protocoles de désescalade pour les HPV+ (sous protocoles "
     "encadrés).</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية للسرطانة الحرشفية للرأس والعنق."
     "</strong> ما الذي تغيّره: تؤطّر دواعي العلاج الإشعاعي الكيميائي المتزامن، ومكانة الجراحة طفيفة التوغّل بالروبوت "
     f"للمراحل المبكرة المختارة، وبروتوكولات تخفيف العلاج للأورام الإيجابية لفيروس HPV ({HPVP}) في إطار بروتوكولات "
     "مؤطّرة.</li>"),
    ("<li><strong>NCCN — Head and Neck Cancers Guidelines.</strong> Ce que ça change : actualise les classifications TNM 8e "
     "édition distinguant HPV+ et HPV−, et les indications de l'immunothérapie en situation avancée.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات سرطانات الرأس والعنق.</strong> ما الذي تغيّره: تحيّن "
     "تصنيف TNM (الطبعة الثامنة) الذي يميّز بين الأورام الإيجابية والسلبية لفيروس HPV، ودواعي العلاج المناعي في المرحلة "
     "المتقدمة.</li>"),
    ("<li><strong>ASCO — Recommendations on management of HPV-related oropharyngeal cancer.</strong> Ce que ça change : "
     "précise les standards de prise en charge et les protocoles de désescalade à l'étude pour les HPV+.</li>",
     "<li><strong>الجمعية الأمريكية لطب الأورام السريري (ASCO): توصيات حول التكفّل بسرطان البلعوم الفموي المرتبط بفيروس "
     "HPV.</strong> ما الذي تغيّره: تحدّد معايير التكفّل وبروتوكولات تخفيف العلاج قيد الدراسة للأورام الإيجابية لفيروس "
     "HPV.</li>"),
    ("<li><strong>ESTRO — ACROP guidelines on target volume delineation for head and neck cancers.</strong> Ce que ça "
     "change : encadre les volumes cibles, les contraintes dosimétriques pour les organes à risque (parotides, "
     "constricteurs pharyngés, moelle, mandibule) et l'optimisation IMRT/VMAT.</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (<span class=nw><bdi>ESTRO ACROP</bdi></span>): إرشادات تحديد "
     "الأحجام المستهدفة لسرطانات الرأس والعنق.</strong> ما الذي تغيّره: تؤطّر الأحجام المستهدفة، وحدود الجرعة للأعضاء "
     "المعرّضة للخطر (الغدتان النكفيتان، والعضلات العاصرة للبلعوم، والنخاع الشوكي، والفك السفلي)، وتحسين تقنيات العلاج "
     "بالأشعة المعدَّلة الشدة (<bdi>IMRT/VMAT</bdi>).</li>"),
    ("<li><strong>OMS / WHO Classification of Head and Neck Tumours (5e édition).</strong> Ce que ça change : standardise la "
     "nomenclature anatomopathologique et l'intégration du statut p16 dans votre compte-rendu.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الرأس والعنق (الطبعة الخامسة).</strong> ما الذي تغيّره: توحّد "
     "المصطلحات التشريحية المرضية وإدراج حالة الواسم <bdi>p16</bdi> في تقريرك.</li>"),
]

D = {
    "Comprendre le cancer de l'oropharynx (amygdale, base de la langue)": f"فهم {NOM} (اللوزة، وقاعدة اللسان)",
    "L'oropharynx est la partie de la gorge située juste derrière la bouche : les amygdales, la base de la langue, le voile "
    "du palais et le fond de la gorge.":
        "البلعوم الفموي هو جزء الحلق الواقع خلف الفم مباشرة: اللوزتان، وقاعدة اللسان، والحنك الرخو، وعمق الحلق.",
    "Deux causes, deux profils": "سببان، ونمطان",
    "Un examen de la biopsie permet de savoir si le cancer est lié au virus : ce résultat oriente le traitement.":
        "يتيح فحص للخزعة معرفة ما إذا كان السرطان مرتبطًا بالفيروس: وهذه النتيجة توجّه العلاج.",
    "Les signes": "العلامات",
    "Souvent un ganglion dans le cou, mais aussi une gêne ou une douleur pour avaler, une douleur d'oreille, une angine qui "
    "ne guérit pas ou un changement de la voix.":
        "غالبًا عقدة لمفاوية في العنق، وأيضًا صعوبة أو ألم عند البلع، أو ألم في الأذن، أو التهاب لوزتين لا يُشفى، أو تغيّر "
        "في الصوت.",
    "Examen ORL et biopsie": "فحص الأنف والأذن والحنجرة والخزعة",
    "Voir la tumeur et confirmer le cancer": "رؤية الورم وتأكيد السرطان",
    "Recherche du papillomavirus sur la biopsie": "البحث عن فيروس الورم الحليمي في الخزعة",
    "Connaître la cause, qui oriente le traitement": "معرفة السبب، الذي يوجّه العلاج",
    "IRM et scanner du cou": "الرنين المغناطيسي وسكانير العنق",
    "Mesurer la tumeur et l'atteinte des ganglions": "قياس الورم وإصابة العقد اللمفاوية",
    "TEP-scanner": "التصوير المقطعي بالإصدار البوزيتروني",
    "Vérifier l'absence d'atteinte ailleurs, selon le stade": "التحقق من عدم وجود إصابة في مكان آخر، حسب المرحلة",
    "Bilan dentaire": "فحص الأسنان",
    "Préparer la bouche avant la radiothérapie": "تهيئة الفم قبل العلاج بالأشعة",
    "Quand le cancer est débutant": "حين يكون السرطان في بدايته",
    "Quand le cancer est plus étendu": "حين يكون السرطان أكثر امتدادًا",
    "Quand le cancer s'est étendu à distance": "حين يكون السرطان قد انتشر إلى أماكن بعيدة",
    "C'est l'objectif de tout le traitement. Une rééducation avec un orthophoniste, commencée tôt, aide à retrouver une "
    "déglutition et une voix aussi normales que possible.":
        "هذا هو هدف العلاج كله. وتساعد إعادة التأهيل مع أخصائي النطق، إذا بدأت مبكرًا، على استعادة بلع وصوت طبيعيين قدر "
        "الإمكان.",
    "Pour vous, c'est plutôt un élément favorable. Pour vos proches, ce n'est pas une source d'inquiétude particulière ; la "
    "vaccination des jeunes contre le papillomavirus protège contre ce risque.":
        "بالنسبة لك، هو بالأحرى عنصر إيجابي. وبالنسبة لأقاربك، ليس مصدر قلق خاص؛ وتلقيح الشباب ضد فيروس الورم الحليمي "
        "يحمي من هذا الخطر.",
    "C'est possible après la radiothérapie. Les techniques modernes protègent au mieux les glandes salivaires et la gêne "
    "diminue souvent avec le temps.":
        "هذا ممكن بعد العلاج بالأشعة. وتحمي التقنيات الحديثة الغدد اللعابية على أفضل وجه، ويتراجع الانزعاج غالبًا مع الوقت.",
    "Une irritation de la gorge peut gêner l'alimentation en fin de traitement. Un suivi diététique vous aide à garder du "
    "poids ; une sonde d'alimentation temporaire est parfois proposée.":
        "قد يعيق تهيّج الحلق الأكل في نهاية العلاج. وتساعدك متابعة غذائية على الحفاظ على وزنك؛ ويُقترح أحيانًا أنبوب تغذية "
        "مؤقت.",
    "Quels sont les signes du cancer de l'oropharynx ?": "ما علامات سرطان البلعوم الفموي؟",
    "Un ganglion dans le cou, une gêne ou une douleur pour avaler, une douleur d'oreille, une angine qui ne guérit pas. Ces "
    "signes doivent faire consulter un ORL.":
        "عقدة لمفاوية في العنق، أو صعوبة أو ألم عند البلع، أو ألم في الأذن، أو التهاب لوزتين لا يُشفى. وتستوجب هذه العلامات "
        "استشارة طبيب الأنف والأذن والحنجرة.",
    "Pourquoi rechercher le papillomavirus ?": "لماذا البحث عن فيروس الورم الحليمي؟",
    "Parce que les cancers liés au virus répondent mieux au traitement. Ce résultat aide à choisir la stratégie la plus "
    "adaptée.":
        "لأن السرطانات المرتبطة بالفيروس تستجيب للعلاج بشكل أفضل. وتساعد هذه النتيجة على اختيار الاستراتيجية الأنسب.",
    "Pas toujours. Pour les formes débutantes, une chirurgie peu invasive est une option ; pour les formes plus étendues, "
    "la radiothérapie associée à la chimiothérapie est le plus souvent préférée.":
        "ليس دائمًا. بالنسبة للأشكال المبكرة، الجراحة طفيفة التوغّل خيار؛ وبالنسبة للأشكال الأكثر امتدادًا، يُفضَّل في الغالب "
        "العلاج بالأشعة المقرون بالعلاج الكيميائي.",
    "Combien de temps dure la radiothérapie ?": "كم يدوم العلاج بالأشعة؟",
    "Environ 6 à 7 semaines, avec des séances du lundi au vendredi.": "نحو 6 إلى 7 أسابيع، بجلسات من الاثنين إلى الجمعة.",
    "Oui. L'arrêt du tabac améliore l'efficacité du traitement, même pour les cancers liés au papillomavirus.":
        "نعم. فالتوقف عن التدخين يحسّن فعالية العلاج، حتى بالنسبة للسرطانات المرتبطة بفيروس الورم الحليمي.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", ORL, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(NOM, ["السرطانة الحرشفية للبلعوم الفموي", "سرطان اللوزة",
                                                   "سرطان قاعدة اللسان"],
             possibleTreatment=["العلاج بالأشعة المعدَّل الشدة للعنق والوجه (IMRT/VMAT)",
                                "العلاج الإشعاعي الكيميائي المتزامن",
                                "الجراحة طفيفة التوغّل عبر الفم بمساعدة الروبوت في مراحل مبكرة مختارة",
                                "تجريف العقد اللمفاوية للعنق", "العلاج الكيميائي الجهازي",
                                "العلاج المناعي في المرحلة المتقدمة", "العلاج الموجّه"],
             typicalTest=["فحص الأنف والأذن والحنجرة وتنظير الأنف بالألياف", "الخزعة مع حالة p16 (فيروس HPV)",
                          "الرنين المغناطيسي للعنق والوجه", "سكانير العنق والصدر",
                          "التصوير المقطعي بالإصدار البوزيتروني (FDG) في المرحلة المتقدمة",
                          "فحص الأسنان قبل العلاج مع صورة بانورامية"])})
