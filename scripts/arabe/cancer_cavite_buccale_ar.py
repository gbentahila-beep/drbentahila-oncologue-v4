#!/usr/bin/env python3
"""Page arabe « Cancer de la cavité buccale » (ar/cancer-cavite-buccale-casablanca.html).

Usage : python3 scripts/arabe/cancer_cavite_buccale_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, ORL, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           fil_orl, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "cancer-cavite-buccale-casablanca"
DATE = "2026-12-05"
NOM = "سرطان تجويف الفم"
TITRE = "سرطان الفم (تجويف الفم) بالدار البيضاء | د. بنتهيلة"
DESCRIPTION = ("سرطان الفم (اللسان، وقاع الفم، واللثة) بالدار البيضاء: العلامات، والجراحة، والعلاج بالأشعة. التكفّل عبر "
               "CNSS والتأمين الإجباري عن المرض وCNOPS والتعاضديات والتأمينات الخاصة.")

T = [
    redige(mois(DATE)),
    fil_orl("Cancer de la cavité buccale", NOM),
    ('<h1 class="pg-h1">Cancer de la cavité buccale à Casablanca : guide patient et options de traitement</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المرضى وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Cancer de la bouche (langue, plancher buccal, gencive) à Casablanca : signes, chirurgie, '
     "radiothérapie. Prise en charge CNSS, AMO, CNOPS, mutuelles et assurances privées.</p>",
     '<p class="pg-lead">سرطان الفم (اللسان، وقاع الفم، واللثة) بالدار البيضاء: العلامات، والجراحة، والعلاج بالأشعة. '
     "التكفّل عبر الصندوق الوطني للضمان الاجتماعي، والتأمين الإجباري عن المرض، والصندوق الوطني لمنظمات الاحتياط "
     "الاجتماعي، والتعاضديات والتأمينات الخاصة.</p>"),
    ('alt="Cancer de la cavité buccale à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ("<li><strong>Est-ce grave ?</strong> Découvert tôt, il se guérit très bien par la chirurgie. Les formes plus étendues "
     "demandent plusieurs traitements associés.</li>",
     "<li><strong>هل هو خطير؟</strong> إذا اكتُشف مبكرًا، يُشفى بشكل جيد جدًا بالجراحة. أما الأشكال الأكثر امتدادًا "
     "فتتطلب عدة علاجات مجتمعة.</li>"),
    ("<li><strong>Quels traitements ?</strong> La chirurgie est le traitement principal, souvent suivie d'une radiothérapie, "
     "parfois associée à une chimiothérapie.</li>",
     "<li><strong>ما العلاجات؟</strong> الجراحة هي العلاج الرئيسي، ويليها غالبًا علاج بالأشعة، يُقرن أحيانًا بعلاج "
     "كيميائي.</li>"),
    ("<li><strong>Pourrai-je parler et manger ?</strong> Préserver ces fonctions est un objectif central : chirurgie "
     "réparatrice et rééducation y contribuent.</li>",
     "<li><strong>هل سأتمكن من الكلام والأكل؟</strong> الحفاظ على هاتين الوظيفتين هدف محوري: وتُسهم في ذلك الجراحة "
     "الترميمية وإعادة التأهيل.</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation avec votre dossier complet (biopsie, IRM ou scanner) à "
     "Casablanca.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بملفك الكامل (الخزعة، والرنين المغناطيسي أو السكانير) بالدار البيضاء.</li>"),
    ("<p>Elle retire la tumeur avec une marge de tissu sain, ainsi que les ganglions du cou. Quand la zone retirée est "
     "importante, une <strong>chirurgie réparatrice</strong> (avec un tissu prélevé ailleurs dans le corps) permet de "
     "restaurer la forme et la fonction.</p>",
     "<p>تستأصل الورم مع هامش من النسيج السليم، وكذلك العقد اللمفاوية للعنق. وحين تكون المنطقة المستأصلة كبيرة، تتيح "
     "<strong>الجراحة الترميمية</strong> (بنسيج يؤخذ من مكان آخر في الجسم) استعادة الشكل والوظيفة.</p>"),
    ('<p>Une <a href="radiotherapie-apres-chirurgie-casablanca">radiothérapie</a> du cou est ajoutée quand le risque de '
     'récidive est élevé (marges limites, ganglions touchés…). Elle est souvent associée à une <a '
     'href="chimiotherapie-casablanca">chimiothérapie</a> quand le risque est le plus élevé. Les techniques modernes de <a '
     'href="radiotherapie-externe-casablanca">radiothérapie</a> protègent au mieux les glandes salivaires.</p>',
     '<p>يُضاف <a href="radiotherapie-apres-chirurgie-casablanca">علاج بالأشعة</a> للعنق حين يكون خطر الانتكاس مرتفعًا '
     '(هوامش على الحدّ، وعقد لمفاوية مصابة…). ويُقرن غالبًا بـ<a href="chimiotherapie-casablanca">علاج كيميائي</a> حين '
     'يكون الخطر في أعلى درجاته. وتحمي التقنيات الحديثة لـ<a href="radiotherapie-externe-casablanca">العلاج بالأشعة</a> '
     "الغدد اللعابية على أفضل وجه.</p>"),
    ('<p>Une radiothérapie associée à une chimiothérapie peut être proposée. Pour certaines petites lésions, une <a '
     'href="curietherapie-casablanca">curiethérapie</a> est parfois possible. Aux stades avancés, l\'<a '
     'href="immunotherapie-casablanca">immunothérapie</a> a aussi une place.</p>',
     '<p>يمكن اقتراح علاج بالأشعة مقرون بعلاج كيميائي. وبالنسبة لبعض الآفات الصغيرة، يكون <a '
     'href="curietherapie-casablanca">العلاج الإشعاعي الموضعي</a> ممكنًا أحيانًا. وفي المراحل المتقدمة، لـ<a '
     'href="immunotherapie-casablanca">العلاج المناعي</a> أيضًا مكانة.</p>'),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> parler et manger normalement ?</span></summary>",
     "<summary>هل سأتمكن من الكلام والأكل بشكل طبيعي؟</summary>"),
    ("<summary><span class=q><span class=nw>Aurai-je</span> la bouche sèche ?</span></summary>",
     "<summary>هل سيجفّ فمي؟</summary>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> arrêter de fumer et de boire ?</span></summary>",
     "<summary>هل يجب التوقف عن التدخين والكحول؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre chirurgien ORL, votre "
     "dentiste et les autres médecins qui vous suivent.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع جرّاح الأنف والأذن والحنجرة، وطبيب أسنانك، والأطباء "
     "الآخرين الذين يتابعونك.</p>"),
    ("<li><strong>À apporter :</strong> comptes-rendus de biopsie et d'opération si elle a eu lieu, imageries sur CD ou clé "
     "USB, derniers bilans sanguins.</li>",
     "<li><strong>ما يجب إحضاره:</strong> تقارير الخزعة والعملية إن أُجريت، وفحوصات التصوير على قرص مدمج أو مفتاح USB، "
     "وآخر تحاليل الدم.</li>"),
    ("<summary><span class=q>Le goût <span class=nw>reviendra-t-il</span> ?</span></summary>",
     "<summary>هل ستعود حاسة الذوق؟</summary>"),
    ("<summary><span class=q>Le cancer de la bouche <span class=nw>peut-il</span> être évité ?</span></summary>",
     "<summary>هل يمكن تجنّب سرطان الفم؟</summary>"),
    faq_pec(feminin=False),
    # sources
    ("<li><strong>ESMO — Squamous Cell Carcinoma of the Oral Cavity Clinical Practice Guidelines.</strong> Ce que ça "
     "change : encadre l'indication de la chirurgie première, du curage cervical et des indications de radiothérapie ou "
     "radio-chimiothérapie adjuvante selon les facteurs de risque.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO): إرشادات الممارسة السريرية للسرطانة الحرشفية لتجويف الفم."
     "</strong> ما الذي تغيّره: تؤطّر دواعي الجراحة أولًا، وتجريف العنق، ودواعي العلاج بالأشعة أو العلاج الإشعاعي "
     "الكيميائي المساعد حسب عوامل الخطر.</li>"),
    ("<li><strong>NCCN — Head and Neck Cancers Guidelines.</strong> Ce que ça change : actualise les critères de haut risque "
     "post-opératoires qui imposent la radio-chimiothérapie adjuvante, et les indications de l'immunothérapie en situation "
     "avancée.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات سرطانات الرأس والعنق.</strong> ما الذي تغيّره: تحيّن "
     "معايير الخطر المرتفع بعد الجراحة التي تفرض العلاج الإشعاعي الكيميائي المساعد، ودواعي العلاج المناعي في المرحلة "
     "المتقدمة.</li>"),
    ("<li><strong>ASCO — Recommendations on management of head and neck cancers.</strong> Ce que ça change : précise les "
     "indications de l'immunothérapie selon le profil de la tumeur et la séquence des traitements en récidive ou "
     "métastatique.</li>",
     "<li><strong>الجمعية الأمريكية لطب الأورام السريري (ASCO): توصيات حول التكفّل بسرطانات الرأس والعنق.</strong> ما "
     "الذي تغيّره: تحدّد دواعي العلاج المناعي حسب نمط الورم، وتسلسل العلاجات عند الانتكاس أو في المرحلة النقيلية.</li>"),
    ("<li><strong>ESTRO — ACROP guidelines on target volume delineation for head and neck.</strong> Ce que ça change : "
     "encadre les volumes cibles, les contraintes dosimétriques pour les organes à risque (parotides, moelle, mandibule) et "
     "l'optimisation IMRT/VMAT.</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (<span class=nw><bdi>ESTRO ACROP</bdi></span>): إرشادات تحديد الأحجام المستهدفة "
     "للرأس والعنق.</strong> ما الذي تغيّره: تؤطّر الأحجام المستهدفة، وحدود الجرعة للأعضاء المعرّضة للخطر (الغدتان "
     "النكفيتان، والنخاع الشوكي، والفك السفلي)، وتحسين تقنيات العلاج بالأشعة المعدَّلة الشدة (<bdi>IMRT/VMAT</bdi>).</li>"),
    ("<li><strong>OMS / WHO Classification of Head and Neck Tumours (5e édition).</strong> Ce que ça change : standardise la "
     "nomenclature anatomopathologique (carcinome épidermoïde, ses variantes, marqueurs comme p16) intégrée dans votre "
     "compte-rendu.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الرأس والعنق (الطبعة الخامسة).</strong> ما الذي تغيّره: توحّد "
     "المصطلحات التشريحية المرضية (السرطانة الحرشفية، وأشكالها، وواسمات مثل <bdi>p16</bdi>) المدرجة في تقريرك.</li>"),
]

D = {
    "Comprendre le cancer de la bouche": "فهم سرطان الفم",
    "Le cancer de la cavité buccale touche la langue, le plancher de la bouche (sous la langue), les gencives, l'intérieur "
    "des joues, le palais ou les lèvres. La langue et le plancher de la bouche sont les plus souvent atteints.":
        "يصيب سرطان تجويف الفم اللسان، وقاع الفم (تحت اللسان)، واللثة، وباطن الخدين، والحنك أو الشفتين. واللسان وقاع "
        "الفم هما الأكثر إصابة.",
    "Les causes": "الأسباب",
    "Le tabac (fumé ou chiqué) et l'alcool sont les principaux facteurs de risque, surtout quand ils sont associés. Une "
    "mauvaise hygiène dentaire et certaines lésions blanches de la bouche y contribuent aussi.":
        "التبغ (المدخَّن أو الممضوغ) والكحول هما أهم عوامل الخطر، خاصة حين يجتمعان. وتُسهم في ذلك أيضًا سوء نظافة الأسنان "
        "وبعض الآفات البيضاء في الفم.",
    "Les signes qui doivent faire consulter": "العلامات التي تستوجب الاستشارة",
    "Une plaie de la bouche qui ne guérit pas en deux à trois semaines, une tache blanche ou rouge, une boule, une douleur "
    "persistante, un saignement, une dent qui bouge sans raison ou un ganglion dans le cou.":
        "جرح في الفم لا يلتئم في أسبوعين إلى ثلاثة، أو بقعة بيضاء أو حمراء، أو كتلة، أو ألم مستمر، أو نزيف، أو سنّ تتحرك "
        "دون سبب أو عقدة لمفاوية في العنق.",
    "Examen de la bouche et du cou par un ORL": "فحص الفم والعنق لدى طبيب الأنف والأذن والحنجرة",
    "Repérer la lésion et les ganglions": "تحديد الآفة والعقد اللمفاوية",
    "Biopsie": "الخزعة",
    "Confirmer le cancer": "تأكيد السرطان",
    "IRM et scanner du cou": "الرنين المغناطيسي وسكانير العنق",
    "Mesurer la tumeur, voir si elle touche l'os de la mâchoire et les ganglions":
        "قياس الورم، ومعرفة ما إذا كان يمسّ عظم الفك والعقد اللمفاوية",
    "Scanner du thorax ou TEP-scanner": "سكانير الصدر أو التصوير المقطعي بالإصدار البوزيتروني",
    "Vérifier l'absence d'atteinte ailleurs": "التحقق من عدم وجود إصابة في مكان آخر",
    "Bilan dentaire": "فحص الأسنان",
    "Soigner les dents avant une éventuelle radiothérapie": "علاج الأسنان قبل علاج محتمل بالأشعة",
    "La chirurgie": "الجراحة",
    "La radiothérapie après la chirurgie": "العلاج بالأشعة بعد الجراحة",
    "Quand la chirurgie n'est pas possible": "حين لا تكون الجراحة ممكنة",
    "C'est un objectif central. La chirurgie réparatrice et une rééducation précoce (orthophonie, exercices d'ouverture de "
    "la bouche) permettent le plus souvent une récupération satisfaisante.":
        "هذا هدف محوري. وتتيح الجراحة الترميمية وإعادة التأهيل المبكرة (تقويم النطق، وتمارين فتح الفم) في الغالب تعافيًا "
        "مُرضيًا.",
    "La radiothérapie peut réduire la salive. Les techniques modernes protègent au mieux les glandes salivaires. Boire "
    "souvent et des produits adaptés soulagent cette gêne.":
        "قد يقلّل العلاج بالأشعة اللعاب. وتحمي التقنيات الحديثة الغدد اللعابية على أفضل وجه. ويخفّف الشرب المتكرر "
        "ومنتجات ملائمة هذا الانزعاج.",
    "Pourquoi soigner mes dents avant la radiothérapie ?": "لماذا أعالج أسناني قبل العلاج بالأشعة؟",
    "Parce que la radiothérapie fragilise l'os de la mâchoire. Des dents en bon état et des soins de fluor réguliers "
    "évitent des complications.":
        "لأن العلاج بالأشعة يُضعف عظم الفك. والأسنان السليمة والعناية المنتظمة بالفلور تجنّب المضاعفات.",
    "Oui : l'arrêt améliore l'efficacité du traitement, la cicatrisation et réduit le risque d'un nouveau cancer. Un "
    "accompagnement vous est proposé.":
        "نعم: فالتوقف يحسّن فعالية العلاج والتئام الجروح، ويقلّل خطر ظهور سرطان جديد. وتُقترح عليك مرافقة.",
    "Quels sont les premiers signes du cancer de la bouche ?": "ما العلامات الأولى لسرطان الفم؟",
    "Une plaie qui ne guérit pas en deux à trois semaines, une tache blanche ou rouge, une boule, une douleur, un "
    "saignement ou un ganglion dans le cou. Ces signes doivent faire consulter un ORL ou un dentiste.":
        "جرح لا يلتئم في أسبوعين إلى ثلاثة، أو بقعة بيضاء أو حمراء، أو كتلة، أو ألم، أو نزيف أو عقدة لمفاوية في العنق. "
        "وتستوجب هذه العلامات استشارة طبيب الأنف والأذن والحنجرة أو طبيب الأسنان.",
    "Quel est le traitement principal ?": "ما العلاج الرئيسي؟",
    "La chirurgie, qui retire la tumeur et les ganglions du cou. Une radiothérapie est ajoutée si le risque de récidive est "
    "élevé.":
        "الجراحة، التي تستأصل الورم والعقد اللمفاوية للعنق. ويُضاف علاج بالأشعة إذا كان خطر الانتكاس مرتفعًا.",
    "Combien de temps dure la radiothérapie ?": "كم يدوم العلاج بالأشعة؟",
    "Généralement 6 à 7 semaines, avec des séances du lundi au vendredi.":
        "عادة من 6 إلى 7 أسابيع، بجلسات من الاثنين إلى الجمعة.",
    "Oui, le plus souvent progressivement, dans les mois qui suivent la fin de la radiothérapie.":
        "نعم، في الغالب بشكل تدريجي، خلال الأشهر التي تلي نهاية العلاج بالأشعة.",
    "En grande partie : ne pas fumer ni chiquer, limiter l'alcool et faire examiner sa bouche régulièrement, surtout en cas "
    "de lésion qui persiste.":
        "إلى حد كبير: عدم التدخين أو مضغ التبغ، والحدّ من الكحول، وفحص الفم بانتظام، خاصة في حالة آفة مستمرة.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", ORL, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(NOM, ["سرطان الفم", "السرطانة الحرشفية لتجويف الفم", "سرطان اللسان",
                                                   "سرطان قاع الفم"],
             possibleTreatment=["الاستئصال الجراحي مع هوامش سليمة",
                                "تجريف العقد اللمفاوية للعنق (من جهة واحدة أو من الجهتين)",
                                "الترميم بسديلة حرة أو معنّقة",
                                "العلاج بالأشعة للعنق والوجه بعد الجراحة (IMRT/VMAT)",
                                "العلاج الإشعاعي الكيميائي المتزامن", "العلاج المناعي في المرحلة المتقدمة"],
             typicalTest=["فحص الأنف والأذن والحنجرة مع الجسّ بالإصبعين", "تنظير الأنف بالألياف", "خزعة الورم",
                          "الرنين المغناطيسي للعنق والوجه", "سكانير العنق والصدر",
                          "التصوير المقطعي بالإصدار البوزيتروني (FDG) في المرحلة المتقدمة",
                          "فحص الأسنان قبل العلاج مع صورة بانورامية"])})
