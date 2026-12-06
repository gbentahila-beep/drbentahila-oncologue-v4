#!/usr/bin/env python3
"""Page arabe « Curiethérapie gynécologique » (ar/curietherapie-gynecologique-casablanca.html).

Usage : python3 scripts/arabe/curietherapie_gynecologique_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import (ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, PRISE_EN_CHARGE_CURIE, OU_CURIE,  # noqa: E402
                           redige, therapie)
from moteur import mois, page  # noqa: E402

SLUG = "curietherapie-gynecologique-casablanca"
DATE = "2026-12-05"
NOM = "العلاج الإشعاعي الموضعي النسائي"
TITRE = f"{NOM} بالدار البيضاء: عنق الرحم وبطانة الرحم"
DESCRIPTION = ("العلاج الإشعاعي الموضعي عالي الجرعة لعنق الرحم وبطانة الرحم بالدار البيضاء: لمن، ومراحل الجلسات، "
               "والآثار، والحياة الحميمة. د. غيثة بنتهيلة.")
FIG = "د. غيثة بنتهيلة في غرفة العمليات خلال علاج إشعاعي موضعي موجَّه بالموجات فوق الصوتية"

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="traitements-cancer-casablanca">Traitements</a> › <a '
     'href="curietherapie-casablanca">Curiethérapie</a> › Curiethérapie gynécologique</nav>',
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="traitements-cancer-casablanca">العلاجات</a> › <a '
     f'href="curietherapie-casablanca">العلاج الإشعاعي الموضعي</a> › {NOM}</nav>'),
    ('<h1 class="pg-h1">Curiethérapie gynécologique à Casablanca : col de l\'utérus et endomètre</h1>',
     f'<h1 class="pg-h1">{NOM} بالدار البيضاء: عنق الرحم وبطانة الرحم</h1>'),
    ('<p class="pg-lead"><strong>La curiethérapie est une étape clé du traitement de nombreux cancers du col de l\'utérus '
     "et de l'endomètre.</strong> Elle délivre une dose élevée au plus près de la tumeur ou de la cicatrice vaginale, en "
     "protégeant la vessie et le rectum. Le Dr Rita Bentahila la réalise à haut débit, à Casablanca.</p>",
     '<p class="pg-lead"><strong>العلاج الإشعاعي الموضعي مرحلة أساسية في علاج كثير من سرطانات عنق الرحم وبطانة '
     "الرحم.</strong> فهو يوجّه جرعة عالية في أقرب نقطة من الورم أو من الندبة المهبلية، مع حماية المثانة والمستقيم. "
     "وتُجريه د. غيثة بنتهيلة بجرعة عالية، بالدار البيضاء.</p>"),
    ('alt="Le Dr Rita Bentahila au bloc opératoire pendant une curiethérapie guidée par échographie"', f'alt="{FIG}"'),
    ("<strong>Combien de séances ?</strong>", "<strong>كم عدد الجلسات؟</strong>"),
    ("<strong>Où ?</strong>", "<strong>أين؟</strong>"),
    ('<p>Quand un <a href="cancer-col-uterus-casablanca">cancer du col de l\'utérus</a> est traité par radiothérapie (formes '
     "localement avancées, ou quand la chirurgie n'est pas possible), le traitement se fait en deux temps : une "
     "radio-chimiothérapie externe d'environ cinq semaines, puis la curiethérapie. Les recommandations internationales la "
     "jugent <strong>indispensable</strong> : aucune autre technique, même très précise, n'atteint une dose aussi élevée sur "
     "la tumeur en protégeant autant les organes voisins.</p>",
     '<p>عندما يُعالَج <a href="cancer-col-uterus-casablanca">سرطان عنق الرحم</a> بالأشعة (في الأشكال المتقدمة موضعيًا، '
     "أو عندما تكون الجراحة غير ممكنة)، يتم العلاج على مرحلتين: علاج بالأشعة الخارجية مع العلاج الكيميائي لمدة خمسة "
     "أسابيع تقريبًا، ثم العلاج الإشعاعي الموضعي. وتعتبره التوصيات الدولية <strong>لا غنى عنه</strong>: فلا توجد تقنية "
     "أخرى، مهما كانت دقيقة، تصل إلى جرعة بهذا الارتفاع على الورم مع حماية الأعضاء المجاورة بالقدر نفسه.</p>"),
    ("<li><strong>La mise en place</strong> : sous anesthésie (générale ou rachianesthésie), un applicateur est placé dans "
     "l'utérus et le vagin ; de fines aiguilles sont parfois ajoutées pour couvrir toute la tumeur.</li>",
     "<li><strong>الوضع</strong>: تحت التخدير (العام أو النصفي)، يُوضع مِطباق في الرحم والمهبل؛ وتُضاف أحيانًا إبر "
     "دقيقة لتغطية الورم بالكامل.</li>"),
    ("<li><strong>L'imagerie</strong> : un scanner ou une IRM est réalisé avec l'applicateur en place. Le plan de "
     "traitement est calculé au millimètre, pour vous seule.</li>",
     "<li><strong>التصوير</strong>: يُجرى سكانير أو تصوير بالرنين المغناطيسي والمِطباق في مكانه. وتُحسب خطة العلاج "
     "بدقة المليمتر، خصيصًا لك.</li>"),
    ("<li><strong>L'irradiation</strong> : quelques minutes, dans une salle protégée, sous surveillance permanente. La source "
     "est ensuite retirée : vous n'êtes pas radioactive.</li>",
     "<li><strong>التشعيع</strong>: بضع دقائق، في قاعة محمية، تحت مراقبة دائمة. ثم يُسحب المصدر: فلا تصبحين مشعّة.</li>"),
    ("<li><strong>Le retrait</strong> de l'applicateur, puis le retour à domicile le jour même ou après une courte "
     "hospitalisation.</li>",
     "<li><strong>سحب</strong> المِطباق، ثم العودة إلى المنزل في اليوم نفسه أو بعد مبيت قصير في المستشفى.</li>"),
    ("<p>Après l'ablation de l'utérus pour un <a href=\"cancer-endometre-casablanca\">cancer de l'endomètre</a>, une "
     "curiethérapie du fond du vagin est souvent proposée pour réduire le risque de récidive à cet endroit, le plus "
     "fréquent. Elle est faite seule ou après une radiothérapie externe du bassin, selon les caractéristiques de la "
     "tumeur.</p>",
     "<p>بعد استئصال الرحم بسبب <a href=\"cancer-endometre-casablanca\">سرطان بطانة الرحم</a>، يُقترح في الغالب علاج "
     "إشعاعي موضعي لعمق المهبل لتقليل خطر عودة المرض في هذا الموضع، وهو الأكثر شيوعًا. ويُجرى وحده أو بعد علاج بالأشعة "
     "الخارجية للحوض، حسب خصائص الورم.</p>"),
    ("<li>Un petit cylindre est placé dans le vagin, <strong>sans anesthésie</strong>, comme pour un examen "
     "gynécologique.</li>",
     "<li>تُوضع أسطوانة صغيرة في المهبل، <strong>دون تخدير</strong>، كما في الفحص النسائي.</li>"),
    ('<p>Plus rarement, la curiethérapie est aussi utilisée pour les <a href="cancer-vagin-casablanca">cancers du vagin</a> '
     "et certaines récidives.</p>",
     '<p>وبشكل أقل، يُستعمل العلاج الإشعاعي الموضعي أيضًا في <a href="cancer-vagin-casablanca">سرطانات المهبل</a> وبعض '
     "حالات عودة المرض.</p>"),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Formée à la curiethérapie "
     "gynécologique à l'Institut Gustave Roussy, elle pose l'indication, réalise la curiethérapie et calcule le plan de "
     "traitement, en lien avec votre gynécologue et votre chirurgien.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تكوّنت في "
     "العلاج الإشعاعي الموضعي النسائي بمعهد غوستاف روسي، وهي تقرّر دواعي العلاج، وتُجري العلاج الإشعاعي الموضعي، وتحسب "
     "خطة العلاج، بالتنسيق مع طبيبك النسائي وجرّاحك.</p>"),
    OU_CURIE("patientes", "المريضات"),
    PRISE_EN_CHARGE_CURIE,
    ("<li><strong>À apporter :</strong> comptes rendus de biopsie et d'opération, IRM et scanner sur CD ou clé USB, derniers "
     "bilans sanguins.</li>",
     "<li><strong>ما يجب إحضاره:</strong> تقارير الخزعة والعملية، وصور الرنين المغناطيسي والسكانير على قرص مدمج أو مفتاح "
     "USB، وآخر تحاليل الدم.</li>"),
    # questions fréquentes
    ("<summary><span class=q>La curiethérapie du col <span class=nw>est-elle</span> douloureuse ?</span></summary>",
     "<summary>هل العلاج الإشعاعي الموضعي لعنق الرحم مؤلم؟</summary>"),
    ("<summary><span class=q><span class=nw>Suis-je</span> radioactive après la séance ?</span></summary>",
     "<summary>هل أصبح مشعّة بعد الجلسة؟</summary>"),
    ("<summary><span class=q>Combien de séances <span class=nw>faut-il</span> ?</span></summary>",
     "<summary>كم عدد الجلسات اللازمة؟</summary>"),
    ("<summary><span class=q><span class=nw>Peut-on</span> remplacer la curiethérapie par une radiothérapie externe "
     "?</span></summary>", "<summary>هل يمكن تعويض العلاج الإشعاعي الموضعي بعلاج بالأشعة الخارجية؟</summary>"),
    ("<summary><span class=q><span class=nw>Pourrai-je</span> reprendre une vie intime ?</span></summary>",
     "<summary>هل سأستطيع استئناف حياتي الحميمة؟</summary>"),
    ("<summary><span class=q>La curiethérapie <span class=nw>est-elle</span> prise en charge ?</span></summary>",
     "<summary>هل يُتكفَّل بالعلاج الإشعاعي الموضعي؟</summary>"),
    # sources
    ("<li><strong>ESGO / ESTRO / ESP — Recommandations pour la prise en charge du cancer du col de l'utérus "
     "(2023).</strong> Ce qui change pour vous : confirment que la curiethérapie guidée par l'image est indispensable après "
     "la radio-chimiothérapie, et que le traitement doit être mené sans retard.</li>",
     "<li><strong>توصيات <span class=nw><bdi>ESGO / ESTRO / ESP</bdi></span> للتكفّل بسرطان عنق الرحم (2023).</strong> ما الذي تغيّره بالنسبة "
     "لك: تؤكد أن العلاج الإشعاعي الموضعي الموجَّه بالصور لا غنى عنه بعد العلاج بالأشعة مع العلاج الكيميائي، وأن العلاج "
     "يجب أن يتم دون تأخير.</li>"),
    ("<li><strong>ESGO / ESTRO / ESP — Recommandations pour la prise en charge du cancer de l'endomètre (2021).</strong> Ce "
     "qui change pour vous : précisent quand proposer une curiethérapie du fond vaginal après la chirurgie.</li>",
     "<li><strong>توصيات <span class=nw><bdi>ESGO / ESTRO / ESP</bdi></span> للتكفّل بسرطان بطانة الرحم (2021).</strong> ما الذي تغيّره "
     "بالنسبة لك: تحدّد متى يُقترح العلاج الإشعاعي الموضعي لعمق المهبل بعد الجراحة.</li>"),
    ("<li><strong>GEC-ESTRO / ESTRO-ACROP — Recommandations pour la curiethérapie gynécologique guidée par l'image.</strong> "
     "Ce qui change pour vous : imposent une planification sur IRM ou scanner, adaptée à chaque séance.</li>",
     "<li><strong>توصيات <span class=nw><bdi>GEC-ESTRO / ESTRO-ACROP</bdi></span> للعلاج الإشعاعي الموضعي النسائي الموجَّه بالصور.</strong> "
     "ما الذي تغيّره بالنسبة لك: تفرض تخطيطًا على الرنين المغناطيسي أو السكانير، يُكيَّف مع كل جلسة.</li>"),
    ("<li><strong>Étude PORTEC-2 (The Lancet, 2010).</strong> Ce qui change pour vous : a montré que la curiethérapie "
     "vaginale protège aussi bien qu'une radiothérapie du bassin contre la récidive vaginale, avec moins d'effets "
     "digestifs.</li>",
     "<li><strong>دراسة <bdi>PORTEC-2</bdi> (مجلة <em dir=ltr>The Lancet</em>، 2010).</strong> ما الذي تغيّره بالنسبة "
     "لك: أظهرت أن العلاج الإشعاعي الموضعي المهبلي يحمي من عودة المرض في المهبل بالقدر نفسه الذي يحمي به العلاج بالأشعة "
     "للحوض، مع آثار هضمية أقل.</li>"),
    ("<li><strong>SFRO — RECORAD, recommandations françaises de radiothérapie et de curiethérapie (2022).</strong> Ce qui "
     "change pour vous : décrivent les techniques et les doses de référence pour chaque situation.</li>",
     "<li><strong>الجمعية الفرنسية للعلاج بالأشعة في الأورام (SFRO): مرجع <bdi>RECORAD</bdi>، التوصيات الفرنسية للعلاج "
     "بالأشعة والعلاج الإشعاعي الموضعي (2022).</strong> ما الذي تغيّره بالنسبة لك: تصف التقنيات والجرعات المرجعية لكل "
     "حالة.</li>"),
]

D = {
    # l'essentiel
    "Une radiothérapie interne : une source radioactive est placée dans le vagin ou l'utérus, au plus près de la zone à "
    "traiter, pendant quelques minutes, puis retirée.":
        "علاج بالأشعة داخلي: يُوضع مصدر مشع في المهبل أو الرحم، في أقرب نقطة من المنطقة المراد علاجها، لبضع دقائق، ثم "
        "يُسحب.",
    "La plupart des cancers du col de l'utérus traités par radiothérapie, et de nombreux cancers de l'endomètre après la "
    "chirurgie.":
        "أغلب سرطانات عنق الرحم المعالَجة بالأشعة، وكثير من سرطانات بطانة الرحم بعد الجراحة.",
    "En général 2 à 4, sur une à trois semaines.": "عادة من 2 إلى 4، على مدى أسبوع إلى ثلاثة أسابيع.",
    "Pour le col, la mise en place se fait sous anesthésie. Pour l'endomètre, un simple cylindre est placé, sans "
    "anesthésie.":
        "بالنسبة لعنق الرحم، يتم الوضع تحت التخدير. وبالنسبة لبطانة الرحم، تُوضع أسطوانة بسيطة دون تخدير.",
    "À l'Hôpital Cheikh Khalifa ; pour les patientes suivies à l'Hôpital Général, dans une clinique partenaire.":
        "في مستشفى الشيخ خليفة؛ وبالنسبة للمريضات المتابَعات في المستشفى العام، في مصحة شريكة.",
    # sections
    "Cancer du col de l'utérus": "سرطان عنق الرحم",
    "Cancer de l'endomètre": "سرطان بطانة الرحم",
    "Effets et vie intime": "الآثار والحياة الحميمة",
    "Sources": "المراجع",
    "Pour le cancer du col de l'utérus": "في سرطان عنق الرحم",
    "Comment se passe une séance": "كيف تجري الجلسة",
    "Il faut en général 3 ou 4 séances. L'ensemble du traitement (radiothérapie externe puis curiethérapie) doit idéalement "
    "être terminé en sept à huit semaines, car un traitement qui s'allonge perd en efficacité : les dates sont donc "
    "planifiées dès le début.":
        "يلزم عادة 3 أو 4 جلسات. ويُفضَّل أن ينتهي العلاج كله (العلاج بالأشعة الخارجية ثم العلاج الإشعاعي الموضعي) في "
        "سبعة إلى ثمانية أسابيع، لأن العلاج الذي يطول يفقد من فعاليته: لذلك تُحدَّد المواعيد منذ البداية.",
    "Pour le cancer de l'endomètre": "في سرطان بطانة الرحم",
    "L'irradiation dure quelques minutes, puis le cylindre est retiré.": "يدوم التشعيع بضع دقائق، ثم تُسحب الأسطوانة.",
    "2 à 4 séances, sans hospitalisation, sur une à trois semaines.":
        "من 2 إلى 4 جلسات، دون مبيت في المستشفى، على مدى أسبوع إلى ثلاثة أسابيع.",
    "Effets secondaires et vie intime": "الآثار الجانبية والحياة الحميمة",
    "Les effets sont le plus souvent modérés et passagers : envies fréquentes d'uriner, brûlures urinaires, selles plus "
    "fréquentes, petits saignements ou pertes vaginales pendant quelques jours.":
        "تكون الآثار في أغلب الأحيان معتدلة وعابرة: رغبة متكررة في التبول، وحرقة عند التبول، وتبرّز أكثر تكرارًا، ونزيف "
        "خفيف أو إفرازات مهبلية لبضعة أيام.",
    "À distance, la paroi du vagin peut devenir plus sèche et se rétrécir. Pour l'éviter, l'usage de dilatateurs vaginaux "
    "et la reprise des rapports, avec un lubrifiant, sont conseillés quelques semaines après la fin du traitement. "
    "N'hésitez pas à en parler : ces soins préservent la vie intime et facilitent les examens de surveillance.":
        "على المدى البعيد، قد يصبح جدار المهبل أكثر جفافًا ويضيق. ولتجنّب ذلك، يُنصح باستعمال الموسِّعات المهبلية "
        "واستئناف العلاقات الزوجية، مع مُزلِّق، بعد بضعة أسابيع من نهاية العلاج. لا تتردّدي في الحديث عن ذلك: فهذه "
        "العناية تحافظ على الحياة الحميمة وتسهّل فحوصات المراقبة.",
    "La fatigue, quand elle existe, est surtout liée à la radio-chimiothérapie qui précède la curiethérapie.":
        "أما التعب، إن وُجد، فيرتبط أساسًا بالعلاج بالأشعة مع العلاج الكيميائي الذي يسبق العلاج الإشعاعي الموضعي.",
    "Une curiethérapie vous a été proposée ?": "هل اقتُرح عليك علاج إشعاعي موضعي؟",
    # questions fréquentes
    "La mise en place de l'applicateur se fait sous anesthésie : vous ne sentez rien à ce moment-là. Une gêne dans le bas "
    "du ventre est possible ensuite ; elle est soulagée par des antalgiques simples.":
        "يتم وضع المِطباق تحت التخدير: فلا تشعرين بشيء في تلك اللحظة. وقد يظهر بعد ذلك انزعاج في أسفل البطن، تخففه "
        "مسكّنات بسيطة.",
    "Non. Avec la curiethérapie à haut débit, la source est retirée à la fin de chaque séance : vous pouvez approcher vos "
    "proches, enfants et femmes enceintes compris.":
        "لا. مع العلاج الإشعاعي الموضعي عالي الجرعة، يُسحب المصدر في نهاية كل جلسة: يمكنك الاقتراب من أقاربك، بمن فيهم "
        "الأطفال والنساء الحوامل.",
    "En général 3 ou 4 pour le cancer du col de l'utérus, 2 à 4 pour le cancer de l'endomètre, à quelques jours "
    "d'intervalle.":
        "عادة 3 أو 4 لسرطان عنق الرحم، ومن 2 إلى 4 لسرطان بطانة الرحم، بفاصل بضعة أيام.",
    "Pour le cancer du col de l'utérus, non : aucune technique externe, même stéréotaxique, n'atteint la même dose sur la "
    "tumeur en protégeant autant la vessie et le rectum. Les recommandations la jugent indispensable.":
        "بالنسبة لسرطان عنق الرحم، لا: فلا توجد تقنية خارجية، ولو كانت تجسيمية، تصل إلى الجرعة نفسها على الورم مع حماية "
        "المثانة والمستقيم بالقدر نفسه. وتعتبره التوصيات لا غنى عنه.",
    "Oui. Les rapports peuvent en général reprendre quelques semaines après la fin du traitement ; avec les dilatateurs, ils "
    "aident même à éviter le rétrécissement du vagin.":
        "نعم. يمكن عادة استئناف العلاقات الزوجية بعد بضعة أسابيع من نهاية العلاج؛ وهي تساعد، مع الموسِّعات، على تجنّب "
        "تضيّق المهبل.",
    "Oui, comme la radiothérapie : une demande d'accord préalable est envoyée à votre caisse avant le début du traitement. "
    "La reconnaissance en ALD réduit fortement le reste à charge.":
        "نعم، مثل العلاج بالأشعة: يُرسل طلب موافقة مسبقة إلى صندوقك قبل بدء العلاج. والاعتراف بالمرض المزمن طويل الأمد "
        "يقلّص كثيرًا المبلغ الباقي على عاتقك.",
    # lexique
    "Curiethérapie à haut débit": "العلاج الإشعاعي الموضعي عالي الجرعة",
    "la source radioactive est introduite quelques minutes par séance, puis retirée":
        "يُدخَل المصدر المشع لبضع دقائق في كل جلسة، ثم يُسحب",
    "Applicateur": "المِطباق",
    "petit dispositif placé dans l'utérus et le vagin qui guide la source au bon endroit":
        "أداة صغيرة توضع في الرحم والمهبل وتوجّه المصدر إلى المكان الصحيح",
    "Hystérectomie": "استئصال الرحم",
    "ablation chirurgicale de l'utérus": "إزالة الرحم جراحيًا",
    "Dilatateur vaginal": "الموسِّع المهبلي",
    "tube lisse utilisé quelques minutes par jour pour garder le vagin souple après le traitement":
        "أنبوب أملس يُستعمل بضع دقائق يوميًا للحفاظ على ليونة المهبل بعد العلاج",
    # navigation
    "Cancers gynécologiques": "السرطانات النسائية",
    "Radiothérapie externe": "العلاج بالأشعة الخارجية",
    "Effets secondaires": "الآثار الجانبية",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "العلاجات", "العلاج الإشعاعي الموضعي", NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE,
         noeuds={"RadiationTherapy": therapie(f"{NOM} عالي الجرعة",
                                              ["العلاج الإشعاعي الموضعي للرحم والمهبل",
                                               "العلاج الإشعاعي الموضعي لعمق المهبل", "البراكيثيرابي النسائي"])})
