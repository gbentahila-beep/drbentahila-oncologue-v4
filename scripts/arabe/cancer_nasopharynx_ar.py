#!/usr/bin/env python3
"""Page arabe « Cancer du nasopharynx (cavum) » (ar/cancer-nasopharynx-casablanca.html).

Usage : python3 scripts/arabe/cancer_nasopharynx_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, ORL, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           fil_orl, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "cancer-nasopharynx-casablanca"
DATE = "2026-12-05"
NOM = "سرطان البلعوم الأنفي"
EBV = "فيروس إبشتاين-بار"
TITRE = f"{NOM} (الكافوم) بالدار البيضاء | د. بنتهيلة"
DESCRIPTION = (f"{NOM} (الكافوم) بالدار البيضاء: الأعراض، والفحوصات، والعلاج بالأشعة، والعلاج الكيميائي، والتكفّل عبر "
               "CNSS والتأمين الإجباري عن المرض وCNOPS والتعاضديات والتأمينات الخاصة. د. بنتهيلة.")

T = [
    redige(mois(DATE)),
    fil_orl("Cancer du nasopharynx (cavum)", NOM),
    ('<h1 class="pg-h1">Cancer du cavum (nasopharynx) à Casablanca : symptômes et traitements</h1>',
     f'<h1 class="pg-h1">{NOM} (الكافوم) بالدار البيضاء: الأعراض والعلاجات</h1>'),
    ('<p class="pg-lead">Cancer du cavum (nasopharynx) à Casablanca : signes, examens, radiothérapie et chimiothérapie. '
     "Prise en charge CNSS, AMO, CNOPS, mutuelles et assurances privées.</p>",
     f'<p class="pg-lead">{NOM} (الكافوم) بالدار البيضاء: العلامات، والفحوصات، والعلاج بالأشعة والعلاج الكيميائي. التكفّل '
     "عبر الصندوق الوطني للضمان الاجتماعي، والتأمين الإجباري عن المرض، والصندوق الوطني لمنظمات الاحتياط الاجتماعي، "
     "والتعاضديات والتأمينات الخاصة.</p>"),
    ('alt="Cancer du nasopharynx (cavum) à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue radiothérapeute"',
     f'alt="{NOM} (الكافوم) بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ("<li><strong>Est-ce grave ?</strong> C'est un cancer sérieux, mais qui répond généralement très bien à la "
     "radiothérapie, avec de bonnes chances de guérison.</li>",
     "<li><strong>هل هو خطير؟</strong> إنه سرطان جدّي، لكنه يستجيب عادة بشكل جيد جدًا للعلاج بالأشعة، مع فرص جيدة للشفاء."
     "</li>"),
    ("<li><strong>Quels traitements ?</strong> La radiothérapie est le traitement principal, le plus souvent associée à une "
     "chimiothérapie. La chirurgie a peu de place.</li>",
     "<li><strong>ما العلاجات؟</strong> العلاج بالأشعة هو العلاج الرئيسي، ويُقرن في الغالب بعلاج كيميائي. وللجراحة مكانة "
     "محدودة.</li>"),
    ("<li><strong>Un cancer particulier</strong> : plus fréquent au Maghreb, lié à un virus courant (Epstein-Barr) plus "
     "qu'au tabac ou à l'alcool.</li>",
     f"<li><strong>سرطان خاص</strong>: أكثر شيوعًا في المغرب العربي، ومرتبط بفيروس شائع ({EBV}) أكثر من ارتباطه "
     "بالتدخين أو الكحول.</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (biopsie, IRM, scanner) à "
     "Casablanca.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بملفك الكامل (الخزعة، والرنين المغناطيسي، والسكانير) بالدار البيضاء.</li>"),
    ("<p>Le <strong>cavum</strong>, aussi appelé nasopharynx ou rhinopharynx, est la partie située en arrière du nez, "
     "au-dessus du palais. On parle indifféremment de cancer ou de tumeur du cavum. C'est une zone profonde, difficile à "
     "opérer : c'est pourquoi la radiothérapie y joue le rôle principal.</p>",
     "<p><strong>الكافوم</strong>، ويُسمّى أيضًا البلعوم الأنفي، هو الجزء الواقع خلف الأنف، فوق الحنك. ويُتحدَّث دون فرق "
     "عن سرطان الكافوم أو ورم الكافوم. وهي منطقة عميقة، تصعب الجراحة فيها: لهذا يؤدي العلاج بالأشعة فيها الدور "
     "الرئيسي.</p>"),
    ("<p>Souvent un <strong>ganglion dans le cou</strong>, qui ne fait pas mal (voir <a "
     'href="ganglion-gonfle-cancer-casablanca">ganglion gonflé : quand consulter</a>). Mais aussi une oreille bouchée ou '
     "qui bourdonne d'un seul côté, un nez bouché ou qui saigne, des maux de tête ou une vision double.</p>",
     "<p>غالبًا <strong>عقدة لمفاوية في العنق</strong>، لا تؤلم (انظر <a href=\"ganglion-gonfle-cancer-casablanca\">العقدة "
     "اللمفاوية المنتفخة: متى تجب الاستشارة</a>). وأيضًا انسداد الأذن أو طنينها من جهة واحدة، أو انسداد الأنف أو نزيفه، "
     "أو آلام الرأس أو ازدواج الرؤية.</p>"),
    ("<p>Ces signes sont le plus souvent dus à une simple inflammation du nez et de la gorge. Ils doivent faire consulter un "
     "ORL <strong>s'ils durent plus de trois semaines</strong>, surtout s'ils ne touchent qu'un seul côté : l'ORL examine "
     "le cavum avec une petite caméra, en consultation.</p>",
     "<p>ترجع هذه العلامات في الغالب إلى التهاب بسيط في الأنف والحلق. وتستوجب استشارة طبيب الأنف والأذن والحنجرة "
     "<strong>إذا دامت أكثر من ثلاثة أسابيع</strong>، خاصة إذا كانت تمسّ جهة واحدة فقط: ويفحص الطبيب الكافوم بكاميرا "
     "صغيرة، خلال الاستشارة.</p>"),
    ('<p>Une <a href="radiotherapie-externe-casablanca">radiothérapie de haute précision</a> traite la tumeur et les '
     "ganglions du cou, en protégeant au mieux les glandes salivaires, l'oreille interne et les nerfs voisins. Les séances "
     "ont lieu tous les jours de la semaine pendant environ 7 semaines, avec un masque sur mesure qui garantit la "
     "précision.</p>",
     '<p>يعالج <a href="radiotherapie-externe-casablanca">العلاج بالأشعة عالي الدقة</a> الورم والعقد اللمفاوية للعنق، مع '
     "حماية الغدد اللعابية والأذن الداخلية والأعصاب المجاورة على أفضل وجه. وتُجرى الجلسات من الاثنين إلى الجمعة لمدة 7 أسابيع "
     "تقريبًا، بقناع مصنوع على المقاس يضمن الدقة.</p>"),
    ('<p>Sauf pour les formes très débutantes, une <a href="chimiotherapie-casablanca">chimiothérapie</a> est donnée en même '
     "temps que la radiothérapie pour la rendre plus efficace. Pour les formes plus étendues, une chimiothérapie est souvent "
     "donnée aussi avant la radiothérapie.</p>",
     '<p>باستثناء الأشكال المبكرة جدًا، يُعطى <a href="chimiotherapie-casablanca">علاج كيميائي</a> في الوقت نفسه مع العلاج '
     "بالأشعة لجعله أكثر فعالية. وبالنسبة للأشكال الأكثر امتدادًا، يُعطى غالبًا علاج كيميائي أيضًا قبل العلاج "
     "بالأشعة.</p>"),
    ('<p>La chimiothérapie, associée à une <a href="immunotherapie-casablanca">immunothérapie</a>, permet de contrôler la '
     "maladie. Une nouvelle radiothérapie très précise ou une chirurgie peuvent être discutées pour une récidive "
     "limitée.</p>",
     '<p>يتيح العلاج الكيميائي، مقرونًا ب<a href="immunotherapie-casablanca">علاج مناعي</a>، السيطرة على المرض. ويمكن مناقشة '
     "علاج جديد بالأشعة دقيق جدًا أو جراحة لانتكاس محدود.</p>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> perdre l'audition ?</span></summary>",
     "<summary>هل سأفقد السمع؟</summary>"),
    ("<summary><span class=q><span class=nw>Aurai-je</span> la bouche sèche ?</span></summary>",
     "<summary>هل سيجفّ فمي؟</summary>"),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> manger pendant le traitement ?</span></summary>",
     "<summary>هل سأتمكن من الأكل خلال العلاج؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre ORL, votre dentiste "
     "et les autres médecins qui vous suivent.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع طبيب الأنف والأذن والحنجرة، وطبيب أسنانك، والأطباء "
     "الآخرين الذين يتابعونك.</p>"),
    ("<li><strong>À apporter :</strong> comptes-rendus de biopsie et d'opération si elle a eu lieu, imageries sur CD ou clé "
     "USB, derniers bilans sanguins.</li>",
     "<li><strong>ما يجب إحضاره:</strong> تقارير الخزعة والعملية إن أُجريت، وفحوصات التصوير على قرص مدمج أو مفتاح USB، "
     "وآخر تحاليل الدم.</li>"),
    ("<summary><span class=q>Une inflammation du cavum <span class=nw>est-elle</span> un cancer ?</span></summary>",
     "<summary>هل التهاب الكافوم سرطان؟</summary>"),
    ("<summary><span class=q>Pourquoi ce cancer <span class=nw>est-il</span> plus fréquent au Maroc ?</span></summary>",
     "<summary>لماذا هذا السرطان أكثر شيوعًا في المغرب؟</summary>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> opérer ?</span></summary>",
     "<summary>هل يجب إجراء الجراحة؟</summary>"),
    ("<summary><span class=q>Les chances de guérison <span class=nw>sont-elles</span> bonnes ?</span></summary>",
     "<summary>هل فرص الشفاء جيدة؟</summary>"),
    faq_pec(feminin=False),
    # sources
    ("<li><strong>ESMO — Nasopharyngeal Carcinoma Clinical Practice Guidelines.</strong> Ce que ça change : encadre les "
     "indications de la radio-chimiothérapie concomitante et de la chimiothérapie d'induction selon le stade.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية لسرطانة البلعوم الأنفي.</strong> ما الذي "
     "تغيّره: تؤطّر دواعي العلاج الإشعاعي الكيميائي المتزامن والعلاج الكيميائي التحريضي حسب المرحلة.</li>"),
    ("<li><strong>NCCN — Head and Neck Cancers Guidelines (section Nasopharynx).</strong> Ce que ça change : actualise les "
     "indications de la chimiothérapie d'induction, du protocole concomitant et de l'immunothérapie en stade avancé.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات سرطانات الرأس والعنق (قسم البلعوم الأنفي).</strong> ما "
     "الذي تغيّره: تحيّن دواعي العلاج الكيميائي التحريضي، والبروتوكول المتزامن، والعلاج المناعي في المرحلة المتقدمة.</li>"),
    ("<li><strong>ASCO — Recommendations on locally advanced nasopharyngeal carcinoma.</strong> Ce que ça change : précise "
     "les critères de sélection pour la chimiothérapie d'induction et les standards de surveillance post-traitement.</li>",
     "<li><strong>الجمعية الأمريكية لطب الأورام السريري (ASCO): توصيات حول سرطانة البلعوم الأنفي المتقدمة موضعيًا."
     "</strong> ما الذي تغيّره: تحدّد معايير اختيار المرضى للعلاج الكيميائي التحريضي ومعايير المراقبة بعد العلاج.</li>"),
    ("<li><strong>ESTRO — ACROP guidelines on target volume delineation for nasopharyngeal cancers.</strong> Ce que ça "
     "change : encadre les volumes cibles et les contraintes dosimétriques pour les organes à risque (parotides, tronc "
     "cérébral, nerfs optiques, hypophyse, cochlées).</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (<span class=nw><bdi>ESTRO ACROP</bdi></span>): إرشادات تحديد "
     "الأحجام المستهدفة لسرطانات البلعوم الأنفي.</strong> ما الذي تغيّره: تؤطّر الأحجام المستهدفة وحدود الجرعة للأعضاء "
     "المعرّضة للخطر (الغدتان النكفيتان، وجذع الدماغ، والعصبان البصريان، والغدة النخامية، والقوقعتان).</li>"),
    ("<li><strong>OMS / WHO Classification of Head and Neck Tumours (5e édition).</strong> Ce que ça change : standardise la "
     "nomenclature anatomopathologique (carcinome non kératinisant indifférencié, lien EBV) intégrée dans votre "
     "compte-rendu.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الرأس والعنق (الطبعة الخامسة).</strong> ما الذي تغيّره: توحّد "
     "المصطلحات التشريحية المرضية (السرطانة غير المتقرّنة غير المتمايزة، والارتباط بفيروس EBV) المدرجة في تقريرك.</li>"),
]

D = {
    "Comprendre le cancer du cavum (nasopharynx)": f"فهم {NOM} (الكافوم)",
    "Un cancer plus fréquent au Maghreb": "سرطان أكثر شيوعًا في المغرب العربي",
    "Il est lié au virus Epstein-Barr, un virus très répandu et le plus souvent bénin, qui peut favoriser ce cancer chez "
    "certaines personnes. Des facteurs génétiques et alimentaires (aliments très salés ou conservés) jouent aussi un rôle. "
    "Il peut toucher des adultes jeunes.":
        f"يرتبط ب{EBV}، وهو فيروس واسع الانتشار وحميد في الغالب، قد يُسهم في ظهور هذا السرطان لدى بعض الأشخاص. وتؤدي "
        "عوامل وراثية وغذائية (أطعمة مالحة جدًا أو محفوظة) دورًا أيضًا. وقد يصيب بالغين شبابًا.",
    "Les symptômes du cancer du cavum": "أعراض سرطان الكافوم",
    "Examen du nez avec une petite caméra (nasofibroscopie)": "فحص الأنف بكاميرا صغيرة (تنظير الأنف بالألياف)",
    "Voir la tumeur au fond du nez": "رؤية الورم في عمق الأنف",
    "Biopsie": "الخزعة",
    "Confirmer le cancer": "تأكيد السرطان",
    "IRM de la tête et du cou": "الرنين المغناطيسي للرأس والعنق",
    "Mesurer la tumeur et voir si elle touche la base du crâne": "قياس الورم ومعرفة ما إذا كان يمسّ قاعدة الجمجمة",
    "Scanner ou TEP-scanner": "السكانير أو التصوير المقطعي بالإصدار البوزيتروني",
    "Vérifier l'atteinte des ganglions et l'absence d'atteinte ailleurs":
        "التحقق من إصابة العقد اللمفاوية وعدم وجود إصابة في مكان آخر",
    "Audiogramme et bilan dentaire": "تخطيط السمع وفحص الأسنان",
    "Avoir une référence avant la radiothérapie et préparer la bouche": "الحصول على مرجع قبل العلاج بالأشعة وتهيئة الفم",
    "La radiothérapie, traitement principal": "العلاج بالأشعة، العلاج الرئيسي",
    "La chimiothérapie": "العلاج الكيميائي",
    "Quand le cancer s'est étendu ou en cas de récidive": "حين يكون السرطان قد انتشر أو في حالة الانتكاس",
    "La radiothérapie peut réduire l'audition ou provoquer une sensation d'oreille bouchée. Un audiogramme est fait avant le "
    "traitement puis répété ; des solutions existent si besoin.":
        "قد يُضعف العلاج بالأشعة السمع أو يُسبّب إحساسًا بانسداد الأذن. ويُجرى تخطيط للسمع قبل العلاج ثم يُعاد؛ وتوجد حلول "
        "عند الحاجة.",
    "C'est l'effet à long terme le plus fréquent. Les techniques modernes protègent au mieux les glandes salivaires, et la "
    "salive revient en partie avec le temps.":
        "هذا هو الأثر طويل الأمد الأكثر شيوعًا. وتحمي التقنيات الحديثة الغدد اللعابية على أفضل وجه، ويعود اللعاب جزئيًا مع "
        "الوقت.",
    "Pourquoi un bilan dentaire avant ?": "لماذا فحص الأسنان قبل العلاج؟",
    "La radiothérapie fragilise les dents et l'os de la mâchoire. Des dents soignées et des soins au fluor réguliers évitent "
    "des complications.":
        "يُضعف العلاج بالأشعة الأسنان وعظم الفك. والأسنان المعالَجة والعناية المنتظمة بالفلور تجنّب المضاعفات.",
    "Une irritation de la bouche et de la gorge peut gêner l'alimentation vers la fin du traitement. Une alimentation "
    "adaptée et un suivi diététique vous aident à garder du poids.":
        "قد يعيق تهيّج الفم والحلق الأكل قرب نهاية العلاج. وتساعدك تغذية ملائمة ومتابعة غذائية على الحفاظ على وزنك.",
    "Quels sont les premiers signes du cancer du cavum ?": "ما العلامات الأولى لسرطان الكافوم؟",
    "Souvent un ganglion dans le cou qui ne fait pas mal. Aussi : oreille bouchée d'un côté, nez bouché ou qui saigne, maux "
    "de tête. Ces signes doivent faire consulter un ORL.":
        "غالبًا عقدة لمفاوية في العنق لا تؤلم. وأيضًا: انسداد الأذن من جهة واحدة، أو انسداد الأنف أو نزيفه، أو آلام الرأس. "
        "وتستوجب هذه العلامات استشارة طبيب الأنف والأذن والحنجرة.",
    "Non, le plus souvent. L'inflammation du cavum (rhinopharyngite) est très fréquente et sans gravité. Un signe qui dure "
    "plus de trois semaines, surtout d'un seul côté (oreille bouchée, nez qui saigne, ganglion du cou), doit en revanche "
    "faire consulter un ORL.":
        "لا، في الغالب. فالتهاب الكافوم (التهاب الأنف والبلعوم) شائع جدًا ودون خطورة. لكن العلامة التي تدوم أكثر من ثلاثة "
        "أسابيع، خاصة من جهة واحدة (انسداد الأذن، أو نزيف الأنف، أو عقدة في العنق)، تستوجب استشارة طبيب الأنف والأذن "
        "والحنجرة.",
    "Il est plus fréquent au Maghreb et en Asie, en lien avec le virus Epstein-Barr, des facteurs génétiques et certaines "
    "habitudes alimentaires.":
        f"هو أكثر شيوعًا في المغرب العربي وآسيا، لارتباطه ب{EBV}، وبعوامل وراثية وبعض العادات الغذائية.",
    "Rarement. La zone est difficile d'accès et le cancer répond bien à la radiothérapie, qui est le traitement principal.":
        "نادرًا. فالوصول إلى المنطقة صعب، والسرطان يستجيب جيدًا للعلاج بالأشعة، وهو العلاج الرئيسي.",
    "Combien de temps dure le traitement ?": "كم يدوم العلاج؟",
    "La radiothérapie dure environ 7 semaines, du lundi au vendredi. Une chimiothérapie est souvent associée, parfois "
    "commencée avant la radiothérapie.":
        "يدوم العلاج بالأشعة نحو 7 أسابيع، من الاثنين إلى الجمعة. ويُقرن به غالبًا علاج كيميائي، يبدأ أحيانًا قبل العلاج "
        "بالأشعة.",
    "Oui, surtout quand le cancer est découvert tôt. Ce cancer est particulièrement sensible à la radiothérapie.":
        "نعم، خاصة حين يُكتشف السرطان مبكرًا. فهذا السرطان حساس بشكل خاص للعلاج بالأشعة.",
    "nasofibroscopie": "تنظير الأنف بالألياف",
    "examen avec une fine caméra souple par le nez": "فحص بكاميرا رفيعة مرنة عبر الأنف",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", ORL, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(NOM, ["سرطان الكافوم", "سرطانة البلعوم الأنفي"],
             possibleTreatment=["العلاج بالأشعة المعدَّل الشدة الحصري للعنق والوجه (IMRT/VMAT)",
                                "العلاج الإشعاعي الكيميائي المتزامن", "العلاج الكيميائي التحريضي",
                                "العلاج الكيميائي المساعد بعد العلاج بالأشعة",
                                "العلاج الكيميائي الجهازي في المرحلة النقيلية",
                                "العلاج المناعي في المرحلة المتقدمة"],
             typicalTest=["تنظير الأنف بالألياف مع خزعة من الكافوم",
                          "البحث عن فيروس EBV في الخزعة (الكيمياء المناعية النسيجية EBER)",
                          "الرنين المغناطيسي للعنق والوجه وقاعدة الجمجمة", "سكانير الصدر",
                          "التصوير المقطعي بالإصدار البوزيتروني (FDG) لامتداد المرض إلى العقد وأماكن بعيدة",
                          "تخطيط السمع المرجعي", "فحص الأسنان قبل العلاج مع صورة بانورامية"])})
