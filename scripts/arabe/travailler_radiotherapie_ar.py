#!/usr/bin/env python3
"""Page arabe « Travailler pendant la radiothérapie » (ar/travailler-pendant-radiotherapie-casablanca.html).

Usage : python3 scripts/arabe/travailler_radiotherapie_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE, redige  # noqa: E402
from moteur import mois, page  # noqa: E402

SLUG = "travailler-pendant-radiotherapie-casablanca"
DATE = "2026-12-05"
NOM = "العمل خلال العلاج بالأشعة"
TITRE = f"{NOM}: هل هو ممكن؟"
DESCRIPTION = (f"{NOM}: هل هو ممكن، وما المهم حسب المنطقة المعالَجة، والتعديلات الممكنة، ونصائح. د. غيثة بنتهيلة، "
               "الدار البيضاء.")
CC = "Ce que cela change"

T = [
    redige(mois(DATE)),
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="articles-cancer-casablanca">Articles</a> › Travailler '
     "pendant la radiothérapie</nav>",
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="articles-cancer-casablanca">مقالات</a> › '
     f"{NOM}</nav>"),
    ('<h1 class="pg-h1"><span class=nw>Peut-on</span> travailler pendant la radiothérapie au Maroc ?</h1>',
     '<h1 class="pg-h1">هل يمكن العمل خلال العلاج بالأشعة بالمغرب؟</h1>'),
    ('<p class="pg-lead"><strong>Oui, dans la plupart des cas, on peut continuer à travailler pendant une '
     "radiothérapie.</strong> Les séances sont courtes, indolores et ne nécessitent pas d'hospitalisation. La fatigue, qui "
     "augmente en fin de traitement, et les trajets quotidiens demandent souvent quelques aménagements. Si ce n'est pas "
     "possible, un arrêt de travail peut être prescrit.</p>",
     '<p class="pg-lead"><strong>نعم، في أغلب الحالات يمكن مواصلة العمل خلال العلاج بالأشعة.</strong> فالجلسات قصيرة '
     "وغير مؤلمة ولا تتطلب المبيت في المستشفى. أما التعب، الذي يزداد في نهاية العلاج، والتنقلات اليومية، فيستدعيان في "
     "الغالب بعض التعديلات. وإذا تعذّر ذلك، يمكن وصف رخصة مرضية.</p>"),
    ('alt="Travailler pendant la radiothérapie"', f'alt="{NOM}"'),
    ('data-label="Facteur"', 'data-label="العامل"'),
    (f'data-label="{CC}"', 'data-label="ما الذي يغيّره"'),
    ("<li>Marchez un peu chaque jour : c'est le meilleur moyen de limiter la fatigue. Voir <a "
     'href="fatigue-radiotherapie-conseils-casablanca">nos conseils contre la fatigue</a>.</li>',
     "<li>امشِ قليلًا كل يوم: إنها أفضل وسيلة للحد من التعب. اطّلع على <a "
     'href="fatigue-radiotherapie-conseils-casablanca">نصائحنا لمواجهة التعب</a>.</li>'),
    ("<p>La radiothérapie externe ne rend pas radioactif : vous pouvez côtoyer vos collègues et vos proches normalement. "
     'Voir aussi <a href="radiotherapie-deroulement-seance-casablanca">le déroulement d\'une séance</a>.</p>',
     "<p>العلاج بالأشعة الخارجية لا يجعلك مشعًّا: يمكنك مخالطة زملائك وأقاربك بشكل عادي. اطّلع أيضًا على <a "
     'href="radiotherapie-deroulement-seance-casablanca">مراحل الجلسة</a>.</p>'),
    ("<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle vous aide à évaluer ce qui "
     "est possible pour votre travail selon la zone traitée et le traitement associé, et établit les certificats "
     "nécessaires.</p>",
     "<p><strong>الدكتورة غيثة بنتهيلة</strong> طبيبة اختصاصية في الأورام والعلاج بالأشعة بالدار البيضاء. تساعدك على "
     "تقييم ما هو ممكن بالنسبة لعملك حسب المنطقة المعالَجة والعلاج المصاحب، وتحرّر الشهادات الطبية اللازمة.</p>"),
    # questions fréquentes
    ("<summary><span class=q><span class=nw>Peut-on</span> travailler pendant une radiothérapie ?</span></summary>",
     "<summary>هل يمكن العمل خلال العلاج بالأشعة؟</summary>"),
    ("<summary><span class=q>Les séances <span class=nw>prennent-elles</span> beaucoup de temps ?</span></summary>",
     "<summary>هل تستغرق الجلسات وقتًا طويلًا؟</summary>"),
    ("<summary><span class=q><span class=nw>Suis-je</span> radioactif au travail ?</span></summary>",
     "<summary>هل أكون مشعًّا في العمل؟</summary>"),
    ("<summary><span class=q><span class=nw>Faut-il</span> un arrêt de travail ?</span></summary>",
     "<summary>هل تلزم رخصة مرضية؟</summary>"),
    ("<summary><span class=q><span class=nw>Dois-je</span> informer mon employeur ?</span></summary>",
     "<summary>هل يجب أن أُخبر مشغّلي؟</summary>"),
]

D = {
    "Ce qui compte pour décider": "ما المهم لاتخاذ القرار",
    "Les aménagements possibles": "التعديلات الممكنة",
    "Conseils pour tenir sur la durée": "نصائح للاستمرار طوال مدة العلاج",
    "Questions fréquentes sur le travail pendant la radiothérapie": "أسئلة شائعة حول العمل خلال العلاج بالأشعة",
    "Facteur": "العامل",
    CC: "ما الذي يغيّره",
    "La zone traitée": "المنطقة المعالَجة",
    "Sein ou prostate : souvent compatible. Tête et cou, ventre ou cerveau : plus de fatigue ou de gêne, des aménagements "
    "sont souvent nécessaires":
        "الثدي أو البروستاتا: يتلاءم في الغالب مع العمل. الرأس والعنق أو البطن أو الدماغ: تعب أو انزعاج أكثر، وتلزم "
        "تعديلات في الغالب",
    "Une chimiothérapie associée": "علاج كيميائي مصاحب",
    "Le traitement est plus fatigant ; un arrêt est souvent utile": "العلاج أكثر إرهاقًا؛ وتكون الرخصة المرضية مفيدة في الغالب",
    "Le type de travail": "نوع العمل",
    "Un poste de bureau est souvent compatible ; un travail physique lourd l'est rarement":
        "العمل المكتبي يتلاءم في الغالب؛ أما العمل البدني الشاق فنادرًا ما يتلاءم",
    "Les trajets": "التنقلات",
    "Des séances chaque jour de la semaine : la distance compte": "جلسات من الاثنين إلى الجمعة: المسافة مهمة",
    "Votre état général": "حالتك العامة",
    "Âge, autres maladies, fatigue": "السن، والأمراض الأخرى، والتعب",
    "demander un horaire de séance compatible avec votre travail, souvent tôt le matin ou en fin de journée ;":
        "طلب موعد جلسة يتلاءم مع عملك، غالبًا في الصباح الباكر أو في آخر النهار؛",
    "horaires plus souples, temps partiel ou télétravail certains jours ;":
        "مواعيد عمل أكثر مرونة، أو عمل بدوام جزئي، أو عمل عن بُعد في بعض الأيام؛",
    "éviter le port de charges lourdes, surtout après une chirurgie du sein ;":
        "تجنّب حمل الأثقال، خاصة بعد جراحة الثدي؛",
    "des pauses, de l'eau à portée de main et un accès facile aux toilettes selon la zone traitée.":
        "فترات استراحة، وماء في متناول اليد، وسهولة الوصول إلى المراحيض حسب المنطقة المعالَجة.",
    "Vous n'êtes pas obligé de détailler votre maladie à votre employeur. Votre médecin peut établir un certificat ou un "
    "arrêt de travail si nécessaire.":
        "لست ملزمًا بتفصيل مرضك لمشغّلك. ويمكن لطبيبك تحرير شهادة طبية أو رخصة مرضية عند الحاجة.",
    "Écoutez votre fatigue : elle augmente souvent dans les dernières semaines.":
        "أنصت لتعبك: فهو يزداد غالبًا في الأسابيع الأخيرة.",
    "Mangez suffisamment et buvez régulièrement.": "كُل بما يكفي واشرب بانتظام.",
    "Acceptez de lever le pied si nécessaire : ce n'est que pour quelques semaines.":
        "تقبّل تخفيف وتيرتك عند الحاجة: فالأمر لا يتعدى بضعة أسابيع.",
    "Vous vous demandez si vous pouvez continuer à travailler ?": "هل تتساءل إن كان بإمكانك مواصلة العمل؟",
    "Oui, dans la plupart des cas, surtout dans un emploi de bureau. Des aménagements sont souvent utiles en fin de "
    "traitement.":
        "نعم، في أغلب الحالات، خاصة في العمل المكتبي. وتكون بعض التعديلات مفيدة في الغالب في نهاية العلاج.",
    "Une séance dure en général 15 à 30 minutes, chaque jour de la semaine. Le temps de trajet compte aussi.":
        "تدوم الجلسة عادة من 15 إلى 30 دقيقة، من الاثنين إلى الجمعة. ووقت التنقل مهم أيضًا.",
    "Non. Après une radiothérapie externe, vous pouvez côtoyer vos collègues et vos proches sans précaution.":
        "لا. بعد العلاج بالأشعة الخارجية، يمكنك مخالطة زملائك وأقاربك دون أي احتياط.",
    "Pas toujours. Il est surtout utile en cas de chimiothérapie associée, de travail physique ou de fatigue importante. "
    "Parlez-en à votre médecin.":
        "ليس دائمًا. فهي مفيدة خاصة في حالة علاج كيميائي مصاحب، أو عمل بدني، أو تعب شديد. تحدّث عن ذلك مع طبيبك.",
    "Vous n'êtes pas obligé de détailler votre maladie. Un certificat médical suffit pour demander un aménagement ou un "
    "arrêt.":
        "لست ملزمًا بتفصيل مرضك. وتكفي شهادة طبية لطلب تعديل أو رخصة مرضية.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "مقالات", NOM],
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
