#!/usr/bin/env python3
"""Page arabe « Méningiome » (ar/meningiome-casablanca.html).

Usage : python3 scripts/arabe/meningiome_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (CERVEAU, ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, ESSENTIEL_PEC, faq_pec,  # noqa: E402
                           fil_cerveau, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "meningiome-casablanca"
DATE = "2026-12-05"
NOM = "الورم السحائي"
TITRE = f"{NOM} بالدار البيضاء: دليل المرضى | د. بنتهيلة"
DESCRIPTION = (f"{NOM} بالدار البيضاء: ورم حميد في أغلب الحالات. المراقبة، أو الجراحة، أو العلاج بالأشعة التجسيمي. "
               "د. غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة.")
CHANGE = "ما الذي تغيّره:"

T = [
    redige(mois(DATE)),
    fil_cerveau("Méningiome", NOM),
    ('<h1 class="pg-h1">Méningiome à Casablanca : guide patient et options de traitement</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المرضى وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Méningiome à Casablanca : tumeur le plus souvent bénigne. Surveillance, chirurgie ou radiothérapie '
     "stéréotaxique. Dr Rita Bentahila, oncologue-radiothérapeute.</p>",
     f'<p class="pg-lead">{NOM} بالدار البيضاء: ورم حميد في أغلب الحالات. المراقبة، أو الجراحة، أو العلاج بالأشعة '
     "التجسيمي. الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة.</p>"),
    ('alt="Méningiome à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ("<li><strong>Est-ce un cancer ?</strong> Non, dans la grande majorité des cas : environ 95 % des méningiomes sont "
     "bénins et grossissent lentement.</li>",
     "<li><strong>هل هو سرطان؟</strong> لا، في الغالبية العظمى من الحالات: فنحو 95 % من الأورام السحائية حميدة وتكبر "
     "ببطء.</li>"),
    ("<li><strong>Faut-il toujours traiter ?</strong> Non. Un petit méningiome sans symptôme est souvent simplement "
     "surveillé par IRM.</li>",
     "<li><strong>هل يجب علاجه دائمًا؟</strong> لا. فالورم السحائي الصغير دون أعراض يُكتفى غالبًا بمراقبته بالرنين "
     "المغناطيسي.</li>"),
    ("<li><strong>Quels traitements ?</strong> Quand c'est nécessaire : la chirurgie, ou une radiothérapie très précise "
     "(stéréotaxie) qui stoppe la croissance de la tumeur.</li>",
     "<li><strong>ما العلاجات؟</strong> عند الضرورة: الجراحة، أو علاج بالأشعة دقيق جدًا (تجسيمي) يوقف نمو الورم.</li>"),
    ESSENTIEL_PEC,
    ("<li><strong>Par où commencer ?</strong> Une consultation avec vos IRM (et les comptes-rendus) à Casablanca.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بفحوصات الرنين المغناطيسي (وتقاريرها) بالدار البيضاء.</li>"),
    ("<p>Le méningiome naît des méninges, les membranes qui enveloppent le cerveau et la moelle épinière. Il pousse <strong>"
     "à l'extérieur du cerveau</strong> et peut, en grossissant, appuyer sur les structures voisines. C'est la tumeur la "
     "plus fréquente à l'intérieur du crâne ; il touche plus souvent les femmes.</p>",
     f"<p>ينشأ {NOM} من السحايا، وهي الأغشية التي تغلّف الدماغ والنخاع الشوكي. وهو ينمو <strong>خارج الدماغ</strong> "
     "وقد يضغط، حين يكبر، على البُنى المجاورة. وهو الورم الأكثر شيوعًا داخل الجمجمة؛ ويصيب النساء أكثر.</p>"),
    ('<li><strong>La <a href="radiotherapie-stereotaxique-sbrt-casablanca">radiothérapie stéréotaxique</a></strong> traite '
     "les petits méningiomes difficiles à opérer, avec une très grande précision et en peu de séances. Elle stoppe la "
     "croissance de la tumeur dans la grande majorité des cas.</li>",
     '<li><strong><a href="radiotherapie-stereotaxique-sbrt-casablanca">العلاج بالأشعة التجسيمي</a></strong> يعالج '
     "الأورام السحائية الصغيرة التي يصعب استئصالها، بدقة عالية جدًا وفي جلسات قليلة. ويوقف نمو الورم في الغالبية العظمى "
     "من الحالات.</li>"),
    ('<li><strong>Une <a href="radiotherapie-externe-casablanca">radiothérapie</a> après la chirurgie</strong> est proposée '
     "quand une partie de la tumeur n'a pas pu être retirée ou pour les formes de grade 2 ou 3.</li>",
     '<li><strong><a href="radiotherapie-externe-casablanca">العلاج بالأشعة</a> بعد الجراحة</strong> يُقترح حين يتعذّر '
     "استئصال جزء من الورم أو بالنسبة للأشكال من الدرجة 2 أو 3.</li>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> vraiment opérer un méningiome découvert par hasard ?</span>"
     "</summary>",
     "<summary>هل يجب حقًا استئصال ورم سحائي اكتُشف بالصدفة؟</summary>"),
    ("<summary><span class=q>La radiothérapie stéréotaxique <span class=nw>est-elle</span> douloureuse ?</span></summary>",
     "<summary>هل العلاج بالأشعة التجسيمي مؤلم؟</summary>"),
    ("<summary><span class=q>Le méningiome <span class=nw>peut-il</span> revenir ?</span></summary>",
     f"<summary>هل يمكن أن يعود {NOM}؟</summary>"),
    ("<summary><span class=q><span class=nw>Puis-je</span> conduire ?</span></summary>",
     "<summary>هل يمكنني قيادة السيارة؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre neurochirurgien et "
     "les autres médecins qui vous suivent.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع جرّاح الأعصاب والأطباء الآخرين الذين يتابعونك.</p>"),
    ("<li><strong>À apporter :</strong> IRM (avec les images sur CD ou clé USB) et leurs comptes-rendus, compte-rendu "
     "d'opération et d'analyse si elle a eu lieu.</li>",
     "<li><strong>ما يجب إحضاره:</strong> فحوصات الرنين المغناطيسي (مع الصور على قرص مدمج أو مفتاح USB) وتقاريرها، "
     "وتقرير العملية والتحليل إن أُجريت.</li>"),
    ("<summary><span class=q>Le méningiome <span class=nw>est-il</span> un cancer ?</span></summary>",
     f"<summary>هل {NOM} سرطان؟</summary>"),
    ("<summary><span class=q>Le méningiome <span class=nw>est-il</span> héréditaire ?</span></summary>",
     f"<summary>هل {NOM} وراثي؟</summary>"),
    faq_pec(feminin=False),
    # sources
    ("<li><strong>EANO — European Association of Neuro-Oncology Guidelines on the diagnosis and treatment of meningiomas."
     "</strong> Ce que ça change : encadre les indications de la surveillance, de la chirurgie et de la radiothérapie "
     "selon la taille, la localisation et le grade.</li>",
     "<li><strong>الجمعية الأوروبية لطب أورام الجهاز العصبي (EANO): إرشادات تشخيص وعلاج الأورام السحائية.</strong> "
     f"{CHANGE} تؤطّر دواعي المراقبة والجراحة والعلاج بالأشعة حسب الحجم والموضع والدرجة.</li>"),
    ("<li><strong>NCCN — Central Nervous System Cancers Guidelines (méningiomes).</strong> Ce que ça change : actualise "
     "les schémas de prise en charge multimodale pour les grades 2 et 3.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات سرطانات الجهاز العصبي المركزي (الأورام السحائية)."
     f"</strong> {CHANGE} تحيّن بروتوكولات التكفّل متعدد الوسائل بالنسبة للدرجتين 2 و3.</li>"),
    ("<li><strong>ESTRO — Recommendations on stereotactic radiotherapy and radiosurgery for meningiomas.</strong> Ce que "
     "ça change : encadre les indications, les volumes cibles et les contraintes dosimétriques pour la radiothérapie "
     "stéréotaxique cérébrale.</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (ESTRO): توصيات حول العلاج بالأشعة التجسيمي والجراحة "
     f"الإشعاعية للأورام السحائية.</strong> {CHANGE} تؤطّر الدواعي، والأحجام المستهدفة، وحدود الجرعة في العلاج بالأشعة "
     "التجسيمي للدماغ.</li>"),
    ("<li><strong>OMS / WHO Classification of Tumours of the Central Nervous System (5e édition, 2021).</strong> Ce que "
     "ça change : standardise la classification des méningiomes (grades 1, 2, 3) intégrée dans votre compte-rendu "
     "anatomopathologique.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الجهاز العصبي المركزي (الطبعة الخامسة، 2021).</strong> "
     f"{CHANGE} توحّد تصنيف الأورام السحائية (الدرجات 1 و2 و3) المُدرج في تقرير التشريح المرضي.</li>"),
    ("<li><strong>RANO — Response Assessment in Neuro-Oncology criteria for meningiomas.</strong> Ce que ça change : "
     "encadre l'évaluation de la réponse au traitement et le rythme du suivi par IRM.</li>",
     "<li><strong>معايير RANO لتقييم الاستجابة في طب أورام الجهاز العصبي، الخاصة بالأورام السحائية.</strong> "
     f"{CHANGE} تؤطّر تقييم الاستجابة للعلاج ووتيرة المتابعة بالرنين المغناطيسي.</li>"),
]

D = {
    "Tumeurs cérébrales": CERVEAU,
    "Comprendre le méningiome": f"فهم {NOM}",
    "Souvent découvert par hasard": "يُكتشف غالبًا بالصدفة",
    "Beaucoup de méningiomes sont découverts lors d'une IRM faite pour une autre raison. D'autres se manifestent par des "
    "maux de tête, une crise d'épilepsie, des troubles de la vision ou une faiblesse, selon leur position.":
        "كثير من الأورام السحائية تُكتشف أثناء فحص بالرنين المغناطيسي أُجري لسبب آخر. وتظهر أخرى بالصداع، أو نوبة صرع، أو "
        "اضطرابات في البصر، أو ضعف، حسب موضعها.",
    "Le grade": "الدرجة",
    "La grande majorité sont de grade 1 (bénins). Les formes de grade 2 ou 3, plus rares, ont tendance à récidiver et "
    "demandent un suivi plus attentif.":
        "الغالبية العظمى من الدرجة 1 (حميدة). أما الأشكال من الدرجة 2 أو 3، وهي أندر، فتميل إلى العودة وتتطلب متابعة أدق.",
    "IRM du cerveau": "الرنين المغناطيسي للدماغ",
    "Voir la tumeur, sa taille, sa position et ses rapports avec les structures voisines":
        "رؤية الورم، وحجمه، وموضعه، وعلاقته بالبُنى المجاورة",
    "IRM de contrôle": "الرنين المغناطيسي للمراقبة",
    "Surveiller son évolution dans le temps": "مراقبة تطوره مع مرور الوقت",
    "Examen de la vision": "فحص البصر",
    "Si la tumeur est proche des nerfs optiques": "إذا كان الورم قريبًا من الأعصاب البصرية",
    "Analyse de la tumeur": "تحليل الورم",
    "Après une opération, préciser son grade": "بعد العملية، تحديد درجته",
    "Ces examens sont demandés selon la taille et la position du méningiome.":
        "تُطلب هذه الفحوصات حسب حجم الورم السحائي وموضعه.",
    "La surveillance": "المراقبة",
    "Pour un petit méningiome sans symptôme, une IRM de contrôle est faite après quelques mois, puis de façon plus espacée "
    "si la tumeur ne bouge pas. Un traitement n'est proposé que si elle grossit ou donne des symptômes.":
        "بالنسبة لورم سحائي صغير دون أعراض، يُجرى فحص مراقبة بالرنين المغناطيسي بعد بضعة أشهر، ثم بشكل أكثر تباعدًا إذا لم "
        "يتغير الورم. ولا يُقترح العلاج إلا إذا كبر أو سبّب أعراضًا.",
    "La chirurgie": "الجراحة",
    "Elle est proposée pour les méningiomes qui grossissent, donnent des symptômes ou appuient sur le cerveau, quand ils "
    "sont accessibles. Une ablation complète permet souvent la guérison.":
        "تُقترح للأورام السحائية التي تكبر، أو تسبب أعراضًا، أو تضغط على الدماغ، حين يمكن الوصول إليها. ويتيح الاستئصال "
        "الكامل الشفاء في الغالب.",
    "La radiothérapie": "العلاج بالأشعة",
    "On vous a découvert un méningiome ?": "اكتُشف لديك ورم سحائي؟",
    "Pas toujours. Un petit méningiome sans symptôme est souvent simplement surveillé par IRM, ce qui évite un traitement "
    "inutile.":
        "ليس دائمًا. فالورم السحائي الصغير دون أعراض يُكتفى غالبًا بمراقبته بالرنين المغناطيسي، مما يجنّب علاجًا غير "
        "ضروري.",
    "Non. Les séances sont indolores et se font sans hospitalisation, avec un masque sur mesure qui garantit la précision.":
        "لا. فالجلسات غير مؤلمة وتُجرى دون استشفاء، مع قناع مصنوع على المقاس يضمن الدقة.",
    "Après une ablation complète d'un méningiome bénin, c'est rare. Une surveillance par IRM permet de le vérifier.":
        "بعد الاستئصال الكامل لورم سحائي حميد، يكون ذلك نادرًا. وتتيح المراقبة بالرنين المغناطيسي التحقق منه.",
    "Oui, en l'absence de crise d'épilepsie ou de trouble de la vision. Parlez-en avec votre médecin.":
        "نعم، في غياب نوبة صرع أو اضطراب في البصر. تحدّث عن ذلك مع طبيبك.",
    "Non, dans la grande majorité des cas. C'est une tumeur bénigne des membranes qui entourent le cerveau, qui grossit "
    "lentement.":
        "لا، في الغالبية العظمى من الحالات. إنه ورم حميد في الأغشية التي تحيط بالدماغ، ويكبر ببطء.",
    "Quels sont les symptômes d'un méningiome ?": f"ما أعراض {NOM}؟",
    "Souvent aucun. Selon sa taille et sa position : maux de tête, crise d'épilepsie, troubles de la vision, faiblesse "
    "d'un membre, troubles de la mémoire.":
        "غالبًا لا شيء. وحسب حجمه وموضعه: صداع، أو نوبة صرع، أو اضطرابات في البصر، أو ضعف في أحد الأطراف، أو اضطرابات في "
        "الذاكرة.",
    "Chirurgie ou radiothérapie : que choisir ?": "الجراحة أم العلاج بالأشعة: ماذا نختار؟",
    "La chirurgie est souvent préférée pour les méningiomes volumineux et accessibles ; la radiothérapie stéréotaxique "
    "pour les petits méningiomes difficiles à opérer. Le choix se fait avec vous.":
        "تُفضَّل الجراحة غالبًا للأورام السحائية الكبيرة التي يمكن الوصول إليها؛ والعلاج بالأشعة التجسيمي للأورام السحائية "
        "الصغيرة التي يصعب استئصالها. ويتم الاختيار معك.",
    "À quel rythme faire les IRM de surveillance ?": "بأي وتيرة تُجرى فحوصات المراقبة بالرنين المغناطيسي؟",
    "Généralement après quelques mois, puis chaque année, puis de façon plus espacée si la tumeur reste stable.":
        "عمومًا بعد بضعة أشهر، ثم كل سنة، ثم بشكل أكثر تباعدًا إذا بقي الورم مستقرًا.",
    "Très rarement. La plupart des méningiomes ne sont pas héréditaires.":
        "نادرًا جدًا. فمعظم الأورام السحائية ليست وراثية.",
    "méninges": "السحايا",
    "les trois membranes qui enveloppent le cerveau et la moelle épinière":
        "الأغشية الثلاثة التي تغلّف الدماغ والنخاع الشوكي",
    "Second avis": "الرأي الطبي الثاني",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", CERVEAU, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(
             NOM, ["ورم السحايا"],
             possibleTreatment=["المراقبة الفعّالة بالرنين المغناطيسي (الانتظار والمراقبة)",
                                "الجراحة الاستئصالية",
                                "العلاج بالأشعة التجسيمي (الجراحة الإشعاعية)",
                                "العلاج بالأشعة المجزّأ المعدَّل الشدة",
                                "الإصمام قبل الجراحة إذا كان الورم غنيًا بالأوعية"],
             typicalTest=["الرنين المغناطيسي للدماغ مع الحقن",
                          "سكانير الدماغ",
                          "تصوير الأوعية الدماغية بالرنين المغناطيسي",
                          "فحص العيون",
                          "فحص السمع حسب الموضع",
                          "التقييم المعرفي قبل الجراحة"])})
