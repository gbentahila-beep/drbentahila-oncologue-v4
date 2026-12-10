#!/usr/bin/env python3
"""Page arabe « Schwannome » (ar/schwannome-casablanca.html).

Usage : python3 scripts/arabe/schwannome_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (CERVEAU, ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, faq_pec,  # noqa: E402
                           fil_cerveau, maladie, redige)
from moteur import mois, page  # noqa: E402

SLUG = "schwannome-casablanca"
DATE = "2026-12-05"
NOM = "الورم الشفاني"
VESTIB = "الورم الشفاني الدهليزي"
ACOUST = "الورم العصبي السمعي"
TITRE = f"{NOM} بالدار البيضاء: دليل المرضى | د. بنتهيلة"
DESCRIPTION = (f"{NOM} ({ACOUST}) بالدار البيضاء: ورم حميد. المراقبة، أو العلاج بالأشعة التجسيمي، أو الجراحة. "
               "الحفاظ على السمع.")
CHANGE = "ما الذي تغيّره:"

T = [
    redige(mois(DATE)),
    fil_cerveau("Schwannome", NOM),
    ('<h1 class="pg-h1">Schwannome à Casablanca : guide patient et options de traitement</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: دليل المرضى وخيارات العلاج</h1>'),
    ('<p class="pg-lead">Schwannome (neurinome de l\'acoustique) à Casablanca : tumeur bénigne. Surveillance, radiothérapie '
     "stéréotaxique ou chirurgie. Préserver l'audition.</p>",
     f'<p class="pg-lead">{NOM} ({ACOUST}) بالدار البيضاء: ورم حميد. المراقبة، أو العلاج بالأشعة التجسيمي، أو الجراحة. '
     "الحفاظ على السمع.</p>"),
    ('alt="Schwannome à Casablanca, prise en charge par le Dr Rita Bentahila, oncologue radiothérapeute"',
     f'alt="{NOM} بالدار البيضاء، التكفّل لدى الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة"'),
    ("<li><strong>Est-ce un cancer ?</strong> Non. C'est une tumeur bénigne qui grossit lentement, à partir de la gaine "
     "d'un nerf.</li>",
     "<li><strong>هل هو سرطان؟</strong> لا. إنه ورم حميد يكبر ببطء، انطلاقًا من غمد أحد الأعصاب.</li>"),
    ("<li><strong>Le plus fréquent</strong> touche le nerf de l'audition et de l'équilibre (schwannome vestibulaire, ou "
     "« neurinome de l'acoustique »).</li>",
     f"<li><strong>الأكثر شيوعًا</strong> يصيب عصب السمع والتوازن ({VESTIB}، أو «{ACOUST}»).</li>"),
    ("<li><strong>Quels traitements ?</strong> Simple surveillance pour les petites tumeurs ; radiothérapie stéréotaxique "
     "ou chirurgie si elle grossit ou gêne.</li>",
     "<li><strong>ما العلاجات؟</strong> مراقبة بسيطة للأورام الصغيرة؛ وعلاج بالأشعة التجسيمي أو جراحة إذا كبر الورم أو "
     "سبّب إزعاجًا.</li>"),
    ("<li><strong>L'objectif</strong> : préserver l'audition et la mobilité du visage.</li>",
     "<li><strong>الهدف</strong>: الحفاظ على السمع وعلى حركة الوجه.</li>"),
    ("<li><strong>Par où commencer ?</strong> Une consultation avec vos IRM et votre audiogramme à Casablanca.</li>",
     "<li><strong>من أين أبدأ؟</strong> استشارة بفحوصات الرنين المغناطيسي وتخطيط السمع بالدار البيضاء.</li>"),
    ("<p>Une <strong>baisse d'audition d'une seule oreille</strong>, souvent progressive, des sifflements (acouphènes), des "
     "vertiges ou un déséquilibre. Plus rarement, quand la tumeur est volumineuse, une gêne du visage ou des maux de "
     "tête.</p>",
     "<p><strong>ضعف السمع في أذن واحدة</strong>، غالبًا بشكل تدريجي، أو صفير (طنين الأذن)، أو دوار أو اختلال في التوازن. "
     "وبشكل أندر، حين يكون الورم كبيرًا، انزعاج في الوجه أو صداع.</p>"),
    ("<p>Pour les tumeurs petites à moyennes qui grossissent, la <a href=\"radiotherapie-stereotaxique-sbrt-casablanca\">"
     "radiothérapie stéréotaxique</a> stoppe la croissance dans la grande majorité des cas. Elle se fait en une ou "
     "quelques séances, sans hospitalisation, et préserve au mieux le nerf du visage.</p>",
     "<p>بالنسبة للأورام الصغيرة إلى المتوسطة التي تكبر، يوقف <a href=\"radiotherapie-stereotaxique-sbrt-casablanca\">"
     "العلاج بالأشعة التجسيمي</a> النمو في الغالبية العظمى من الحالات. ويُجرى في جلسة واحدة أو بضع جلسات، دون استشفاء، "
     "ويحافظ قدر الإمكان على عصب الوجه.</p>"),
    ("<summary><span class=q><span class=nw>Vais-je</span> devenir sourd de cette oreille ?</span></summary>",
     "<summary>هل سأفقد السمع في هذه الأذن؟</summary>"),
    ("<summary><span class=q>Mon visage <span class=nw>risque-t-il</span> d'être paralysé ?</span></summary>",
     "<summary>هل يُخشى أن يُصاب وجهي بالشلل؟</summary>"),
    ("<summary><span class=q>La radiothérapie stéréotaxique <span class=nw>est-elle</span> douloureuse ?</span></summary>",
     "<summary>هل العلاج بالأشعة التجسيمي مؤلم؟</summary>"),
    ("<summary><span class=q>Les vertiges <span class=nw>vont-ils</span> disparaître ?</span></summary>",
     "<summary>هل سيختفي الدوار؟</summary>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle relit votre dossier, vous "
     "explique les options de traitement avec des mots simples et coordonne votre parcours avec votre ORL, votre "
     "neurochirurgien et les autres médecins qui vous suivent.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تعيد قراءة "
     "ملفك، وتشرح لك خيارات العلاج بكلمات بسيطة، وتنسّق مسارك مع طبيب الأنف والأذن والحنجرة، وجرّاح الأعصاب، والأطباء "
     "الآخرين الذين يتابعونك.</p>"),
    ("<li><strong>À apporter :</strong> IRM (avec les images sur CD ou clé USB), audiogrammes, compte-rendu d'opération si "
     "elle a eu lieu.</li>",
     "<li><strong>ما يجب إحضاره:</strong> فحوصات الرنين المغناطيسي (مع الصور على قرص مدمج أو مفتاح USB)، وتخطيطات السمع، "
     "وتقرير العملية إن أُجريت.</li>"),
    ("<summary><span class=q>Le schwannome <span class=nw>est-il</span> un cancer ?</span></summary>",
     f"<summary>هل {NOM} سرطان؟</summary>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> toujours le traiter ?</span></summary>",
     "<summary>هل يجب علاجه دائمًا؟</summary>"),
    faq_pec(feminin=False),
    # sources
    ("<li><strong>EANO — European Association of Neuro-Oncology Guidelines on vestibular schwannomas.</strong> Ce que ça "
     "change : encadre les indications de la surveillance, de la radiothérapie stéréotaxique et de la chirurgie selon la "
     "taille et les symptômes.</li>",
     "<li><strong>الجمعية الأوروبية لطب أورام الجهاز العصبي (EANO): إرشادات حول الأورام الشفانية الدهليزية.</strong> "
     f"{CHANGE} تؤطّر دواعي المراقبة، والعلاج بالأشعة التجسيمي، والجراحة حسب الحجم والأعراض.</li>"),
    ("<li><strong>NCCN — Central Nervous System Cancers Guidelines (schwannomes).</strong> Ce que ça change : actualise la "
     "stratégie multimodale et la place de la radiothérapie stéréotaxique.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN): إرشادات سرطانات الجهاز العصبي المركزي (الأورام الشفانية)."
     f"</strong> {CHANGE} تحيّن الاستراتيجية متعددة الوسائل ومكانة العلاج بالأشعة التجسيمي.</li>"),
    ("<li><strong>ESTRO — Recommendations on stereotactic radiotherapy and radiosurgery for vestibular schwannomas."
     "</strong> Ce que ça change : encadre les indications, les volumes cibles et les contraintes dosimétriques pour "
     "préserver l'audition et la fonction faciale.</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (ESTRO): توصيات حول العلاج بالأشعة التجسيمي والجراحة "
     f"الإشعاعية للأورام الشفانية الدهليزية.</strong> {CHANGE} تؤطّر الدواعي، والأحجام المستهدفة، وحدود الجرعة للحفاظ "
     "على السمع ووظيفة الوجه.</li>"),
    ("<li><strong>OMS / WHO Classification of Tumours of the Central Nervous System (5<sup>e</sup> édition, 2021)."
     "</strong> Ce que ça change : standardise la classification des schwannomes et leur grade OMS.</li>",
     "<li><strong>منظمة الصحة العالمية (WHO): تصنيف أورام الجهاز العصبي المركزي (الطبعة الخامسة، 2021).</strong> "
     f"{CHANGE} توحّد تصنيف الأورام الشفانية ودرجتها حسب منظمة الصحة العالمية.</li>"),
    ("<li><strong>Congress of Neurological Surgeons — Guidelines on the Treatment of Adults With Vestibular Schwannomas (2018).</strong> Ce que ça change : "
     "harmonise les critères de décision entre surveillance, radiothérapie et chirurgie selon la taille (système "
     "Koos).</li>",
     "<li><strong>مؤتمر جرّاحي الأعصاب (CNS): إرشادات علاج البالغين المصابين بالأورام الشفانية الدهليزية (2018).</strong> "
     f"{CHANGE} يوحّد معايير الاختيار بين المراقبة والعلاج بالأشعة والجراحة حسب الحجم (تصنيف كوس).</li>"),
]

D = {
    "Tumeurs cérébrales": CERVEAU,
    "Comprendre le schwannome": f"فهم {NOM}",
    "Les schwannomes naissent des cellules qui entourent et protègent les nerfs. Ils peuvent toucher différents nerfs, "
    "mais le plus fréquent concerne le nerf de l'audition et de l'équilibre, à l'intérieur du crâne, près de l'oreille.":
        "تنشأ الأورام الشفانية من الخلايا التي تحيط بالأعصاب وتحميها. وقد تصيب أعصابًا مختلفة، لكن أكثرها شيوعًا يخص عصب "
        "السمع والتوازن، داخل الجمجمة، قرب الأذن.",
    "Les signes": "العلامات",
    "Une forme particulière": "شكل خاص",
    "Quand des schwannomes touchent les deux oreilles, une maladie génétique rare doit être recherchée.":
        "حين تصيب الأورام الشفانية الأذنين معًا، يجب البحث عن مرض وراثي نادر.",
    "IRM centrée sur les oreilles": "الرنين المغناطيسي المركّز على الأذنين",
    "Voir la tumeur et mesurer sa taille": "رؤية الورم وقياس حجمه",
    "Audiogramme": "تخطيط السمع",
    "Mesurer l'audition de chaque oreille": "قياس السمع في كل أذن",
    "Examen de l'équilibre et du visage": "فحص التوازن والوجه",
    "Évaluer les nerfs voisins": "تقييم الأعصاب المجاورة",
    "IRM de contrôle": "الرنين المغناطيسي للمراقبة",
    "Surveiller la croissance de la tumeur": "مراقبة نمو الورم",
    "Ces examens servent aussi de référence pour le suivi.": "تُستعمل هذه الفحوصات أيضًا مرجعًا للمتابعة.",
    "La surveillance": "المراقبة",
    "Pour un petit schwannome qui gêne peu, une IRM et un audiogramme réguliers suffisent souvent. Beaucoup de "
    "schwannomes grossissent très peu ou pas du tout.":
        "بالنسبة لورم شفاني صغير قليل الإزعاج، يكفي غالبًا رنين مغناطيسي وتخطيط سمع منتظمان. فكثير من الأورام الشفانية "
        "تكبر قليلًا جدًا أو لا تكبر إطلاقًا.",
    "La radiothérapie stéréotaxique": "العلاج بالأشعة التجسيمي",
    "La chirurgie": "الجراحة",
    "Elle est proposée pour les tumeurs volumineuses qui appuient sur le cerveau, ou chez certains patients jeunes. Elle "
    "est réalisée par un neurochirurgien ou un ORL spécialisé.":
        "تُقترح للأورام الكبيرة التي تضغط على الدماغ، أو لدى بعض المرضى الشباب. ويُجريها جرّاح أعصاب أو طبيب أنف وأذن "
        "وحنجرة متخصص.",
    "On vous a découvert un schwannome ?": "اكتُشف لديك ورم شفاني؟",
    "L'audition est souvent déjà diminuée au moment du diagnostic. L'objectif du traitement est de préserver l'audition "
    "restante le plus longtemps possible.":
        "يكون السمع غالبًا قد ضعف عند التشخيص. وهدف العلاج هو الحفاظ على ما تبقّى من السمع أطول مدة ممكنة.",
    "Le nerf du visage passe tout près de la tumeur. Les techniques modernes de chirurgie et de radiothérapie permettent "
    "de le préserver dans la grande majorité des cas.":
        "يمرّ عصب الوجه قريبًا جدًا من الورم. وتتيح التقنيات الحديثة في الجراحة والعلاج بالأشعة الحفاظ عليه في الغالبية "
        "العظمى من الحالات.",
    "Non. Elle est indolore, sans incision et sans hospitalisation.": "لا. فهو غير مؤلم، دون شقّ ودون استشفاء.",
    "Ils s'améliorent souvent avec le temps, grâce à une rééducation de l'équilibre si nécessaire.":
        "يتحسّن غالبًا مع مرور الوقت، بفضل إعادة تأهيل التوازن عند الحاجة.",
    "Non. C'est une tumeur bénigne qui grossit lentement. L'enjeu est de préserver les nerfs voisins.":
        "لا. إنه ورم حميد يكبر ببطء. والرهان هو الحفاظ على الأعصاب المجاورة.",
    "Quels sont les signes d'un schwannome de l'oreille ?": "ما علامات الورم الشفاني في الأذن؟",
    "Une baisse d'audition d'une seule oreille, des sifflements, des vertiges ou un déséquilibre.":
        "ضعف السمع في أذن واحدة، أو صفير، أو دوار أو اختلال في التوازن.",
    "Non. Un petit schwannome qui ne grossit pas est simplement surveillé par IRM et audiogramme.":
        "لا. فالورم الشفاني الصغير الذي لا يكبر يُكتفى بمراقبته بالرنين المغناطيسي وتخطيط السمع.",
    "Radiothérapie ou chirurgie ?": "العلاج بالأشعة أم الجراحة؟",
    "La radiothérapie stéréotaxique est souvent préférée pour les tumeurs petites à moyennes ; la chirurgie pour les "
    "tumeurs volumineuses. Le choix se fait avec vous, selon votre audition et votre âge.":
        "يُفضَّل العلاج بالأشعة التجسيمي غالبًا للأورام الصغيرة إلى المتوسطة؛ والجراحة للأورام الكبيرة. ويتم الاختيار معك، "
        "حسب سمعك وسنّك.",
    "Combien de séances de radiothérapie ?": "كم عدد جلسات العلاج بالأشعة؟",
    "Une ou quelques séances seulement, selon la taille de la tumeur.": "جلسة واحدة أو بضع جلسات فقط، حسب حجم الورم.",
    "schwannome vestibulaire": VESTIB,
    "schwannome du nerf de l'audition et de l'équilibre (autrefois appelé « neurinome de l'acoustique »)":
        f"ورم شفاني في عصب السمع والتوازن (كان يُسمّى سابقًا «{ACOUST}»)",
    "acouphènes": "طنين الأذن",
    "sifflements ou bourdonnements dans l'oreille": "صفير أو أزيز في الأذن",
    "audiogramme": "تخطيط السمع",
    "test qui mesure l'audition": "اختبار يقيس السمع",
    "Adénome hypophysaire": "الورم الغدي النخامي",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", CERVEAU, NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"MedicalCondition": maladie(
             NOM, [VESTIB, ACOUST, "الشوانوما"],
             possibleTreatment=["المراقبة الفعّالة بالرنين المغناطيسي (الانتظار والمراقبة)",
                                "العلاج بالأشعة التجسيمي (الجراحة الإشعاعية)",
                                "جراحة قاعدة الجمجمة"],
             typicalTest=["الرنين المغناطيسي للدماغ مركّزًا على الزاوية الجسرية المخيخية",
                          "فحص شامل للأنف والأذن والحنجرة وللسمع",
                          "فحص الجهاز الدهليزي في حالة الدوار"])})
