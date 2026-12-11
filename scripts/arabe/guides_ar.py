#!/usr/bin/env python3
"""Page arabe « Guides patients » (ar/articles-cancer-casablanca.html).

Usage : python3 scripts/arabe/guides_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ATTRIBUTS, ETIQUETTES, GABARIT  # noqa: E402
from moteur import page  # noqa: E402

SLUG = "articles-cancer-casablanca"
DATE = "2026-12-10"
TITRE = "أدلة المرضى في طب الأورام | د. غيثة بنتهيلة، الدار البيضاء"
DESCRIPTION = ("أدلة المرضى في طب الأورام: الأعراض، والعلاجات، والآثار الجانبية، والتكفّل. شروح واضحة من الدكتورة "
               "غيثة بنتهيلة، الدار البيضاء.")

T = ATTRIBUTS + [
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › Guides patients</nav>',
     '<nav class="breadcrumb"><a href="/">الرئيسية</a> › أدلة المرضى</nav>'),
    ('<h1 class="pg-h1">Guides patients en cancérologie à Casablanca</h1>',
     '<h1 class="pg-h1">أدلة المرضى في طب الأورام بالدار البيضاء</h1>'),
    ('<p class="pg-lead">Recevoir un diagnostic de cancer soulève souvent de nombreuses questions. Ces guides ont été créés '
     "pour vous aider à <strong>mieux comprendre les symptômes, les traitements et le parcours de soins</strong> en "
     "oncologie. Ils sont rédigés par le <strong>Dr Rita Bentahila</strong>, oncologue-radiothérapeute à Casablanca, dans "
     "un langage simple et clair.</p>",
     '<p class="pg-lead">غالبًا ما يثير تشخيص السرطان أسئلة كثيرة. وقد أُعدّت هذه الأدلة لمساعدتك على <strong>فهم '
     "الأعراض والعلاجات والمسار العلاجي بشكل أفضل</strong> في طب الأورام. وقد كتبتها <strong>الدكتورة غيثة "
     "بنتهيلة</strong>، طبيبة الأورام والعلاج بالأشعة بالدار البيضاء، بلغة بسيطة وواضحة.</p>"),
    ("<summary><span class=q><span class=nw>Peut-on</span> demander un second avis ?</span></summary>",
     "<summary>هل يمكن طلب رأي طبي ثانٍ؟</summary>"),
    ("<summary><span class=q>La radiothérapie <span class=nw>fait-elle</span> mal ?</span></summary>",
     "<summary>هل العلاج بالأشعة مؤلم؟</summary>"),
    ("<summary><span class=q>La radiothérapie et la chimiothérapie <span class=nw>sont-elles</span> prises en "
     "charge ?</span></summary>",
     "<summary>هل تتكفّل التأمينات بالعلاج بالأشعة والعلاج الكيميائي؟</summary>"),
]

D = {
    # sections
    "Symptômes &amp; Diagnostic": "الأعراض والتشخيص",
    "Traitements &amp; vie du patient": "العلاجات وحياة المريض",
    "Prise en charge au Maroc": "التكفّل بالمغرب",
    "Besoin d'un accompagnement personnalisé ?": "هل تحتاج إلى مرافقة شخصية؟",
    # symptômes et diagnostic
    "Symptômes du cancer du sein": "أعراض سرطان الثدي",
    "Comprendre les signes qui doivent amener à consulter rapidement.": "فهم العلامات التي تستدعي استشارة الطبيب بسرعة.",
    "Symptômes du cancer du poumon": "أعراض سرطان الرئة",
    "Toux, essoufflement, douleur : quand s'inquiéter ?": "السعال، وضيق التنفس، والألم: متى يجب القلق؟",
    "Symptômes du cancer de la prostate": "أعراض سرطان البروستاتا",
    "PSA, troubles urinaires : quand consulter à Casablanca ?":
        "ارتفاع مستضد البروستاتا واضطرابات التبول: متى تستشير الطبيب بالدار البيضاء؟",
    "Quand consulter un oncologue ?": "متى تستشير طبيب الأورام؟",
    "Les situations où un avis spécialisé peut être utile.": "الحالات التي قد يكون فيها رأي الطبيب المختص مفيدًا.",
    "Ganglion gonflé : faut-il s'inquiéter ?": "تضخم العقدة اللمفاوية: هل يجب القلق؟",
    "Quand un ganglion nécessite une évaluation médicale.": "متى تحتاج العقدة اللمفاوية إلى تقييم طبي.",
    "Perte de poids inexpliquée et cancer": "فقدان الوزن غير المبرَّر والسرطان",
    "Les signes d'alerte à connaître.": "علامات الإنذار التي يجب معرفتها.",
    "Toux persistante : signe de cancer ?": "السعال المستمر: هل هو علامة على السرطان؟",
    "Quand consulter pour une toux qui dure.": "متى تستشير الطبيب بسبب سعال يدوم.",
    "Douleur thoracique &amp; oncologue": "ألم الصدر وطبيب الأورام",
    "Quelle origine, quel spécialiste consulter ?": "ما مصدره، وأي طبيب مختص يجب استشارته؟",
    "Essoufflement &amp; fatigue : alerte cancer ?": "ضيق التنفس والتعب: هل هما إنذار بالسرطان؟",
    "Quand ces symptômes nécessitent un bilan.": "متى تستدعي هذه الأعراض إجراء فحوصات.",
    "Dépistage du cancer du sein": "الكشف المبكر عن سرطان الثدي",
    "Mammographie : à quel âge, à quel rythme, et comment lire les résultats.":
        "التصوير الشعاعي للثدي: في أي سن، وبأي وتيرة، وكيف تُقرأ النتائج.",
    # traitements et vie du patient
    "Déroulement d'une séance de radiothérapie": "كيف تجري جلسة العلاج بالأشعة",
    "Étape par étape : ce qui vous attend.": "خطوة بخطوة: ما الذي ينتظرك.",
    "Effets secondaires de la radiothérapie": "الآثار الجانبية للعلاج بالأشعة",
    "Ce qu'il faut savoir pour mieux vivre le traitement.": "ما يجب معرفته لتعيش فترة العلاج بشكل أفضل.",
    "Effets secondaires de la chimiothérapie": "الآثار الجانبية للعلاج الكيميائي",
    "Nausées, fatigue, cheveux : ce qui aide et quand appeler.": "الغثيان، والتعب، وتساقط الشعر: ما الذي يساعد ومتى يجب الاتصال.",
    "Peut-on travailler pendant une radiothérapie ?": "هل يمكن العمل خلال العلاج بالأشعة؟",
    "Ce qui compte selon la zone traitée, et les aménagements possibles.": "ما يهم حسب المنطقة المعالَجة، والتعديلات الممكنة.",
    "Peut-on travailler pendant une chimiothérapie ?": "هل يمكن العمل خلال العلاج الكيميائي؟",
    "Organiser son travail autour des cures.": "تنظيم العمل حول حصص العلاج.",
    "Fatigue pendant la radiothérapie": "التعب خلال العلاج بالأشعة",
    "Conseils pour mieux gérer la fatigue.": "نصائح للتعامل مع التعب بشكل أفضل.",
    "Alimentation pendant la radiothérapie": "التغذية خلال العلاج بالأشعة",
    "Que manger, quoi éviter — conseils nutritionnels.": "ماذا تأكل وما الذي تتجنبه: نصائح غذائية.",
    "Radiothérapie après chirurgie": "العلاج بالأشعة بعد الجراحة",
    "Quand et pourquoi compléter par la radiothérapie.": "متى ولماذا يُستكمل العلاج بالأشعة.",
    "Radiothérapie ou chimiothérapie ?": "العلاج بالأشعة أم العلاج الكيميائي؟",
    "Comprendre la différence entre ces deux traitements.": "فهم الفرق بين هذين العلاجين.",
    "Chimiothérapie adjuvante, néoadjuvante, palliative": "العلاج الكيميائي المساعد، والمُمهِّد، والتلطيفي",
    "Le moment et le but de votre chimiothérapie, expliqués simplement.": "توقيت علاجك الكيميائي والهدف منه، بشرح بسيط.",
    "Dose de radiothérapie et nombre de séances": "جرعة العلاج بالأشعة وعدد الجلسات",
    "Le Gray, pourquoi des séances chaque jour, le boost.": "وحدة الغراي، ولماذا تكون الجلسات يومية، والجرعة الإضافية.",
    "Radiothérapie palliative": "العلاج بالأشعة التلطيفي",
    "Soulager une douleur osseuse, un saignement ou une compression, en quelques séances.":
        "تخفيف ألم العظام أو النزيف أو الانضغاط، في بضع جلسات.",
    "Après une radiothérapie": "بعد العلاج بالأشعة",
    "Récupération, reprise des activités, suivi et signes d'alerte.": "التعافي، واستئناف الأنشطة، والمتابعة، وعلامات الإنذار.",
    "Ramadan et traitement du cancer": "رمضان وعلاج السرطان",
    "Jeûner ou non selon le traitement, horaires des médicaments, signes d'alerte.":
        "الصيام أو عدمه حسب العلاج، ومواعيد الأدوية، وعلامات الإنذار.",
    "Lymphœdème du bras": "الوذمة اللمفية في الذراع",
    "Après un cancer du sein : premiers signes, traitement et gestes du quotidien.":
        "بعد سرطان الثدي: العلامات الأولى، والعلاج، والعادات اليومية.",
    # prise en charge
    "Coût de la chimiothérapie au Maroc": "تكلفة العلاج الكيميائي بالمغرب",
    "Comment se passe la prise en charge : ALD, CNSS, CNOPS, mutuelles.":
        "كيف يتم التكفّل: المرض المزمن طويل الأمد، والصناديق (CNSS أو CNOPS)، والتعاضديات.",
    "Coût de la radiothérapie au Maroc": "تكلفة العلاج بالأشعة بالمغرب",
    "ALD, CNSS, CNOPS, mutuelles : les démarches expliquées.":
        "المرض المزمن طويل الأمد، والصناديق (CNSS أو CNOPS)، والتعاضديات: شرح الإجراءات.",
    "Second avis cancer au Maroc": "الرأي الطبي الثاني في السرطان بالمغرب",
    "Quand et comment demander un deuxième avis médical.": "متى وكيف تطلب رأيًا طبيًا ثانيًا.",
    "Où se faire traiter à Casablanca ?": "أين تتلقى العلاج بالدار البيضاء؟",
    "Les deux établissements où consulte et traite le Dr Bentahila.":
        "المؤسستان اللتان تستقبل فيهما الدكتورة بنتهيلة مرضاها وتعالجهم.",
    "Les cancers les plus fréquents au Maroc": "السرطانات الأكثر شيوعًا في المغرب",
    "Les chiffres 2024 du CIRC : cancers les plus fréquents et les plus mortels.":
        "أرقام 2024 للوكالة الدولية لأبحاث السرطان: السرطانات الأكثر شيوعًا والأكثر فتكًا.",
    "Prévention et dépistage du cancer": "الوقاية من السرطان والكشف المبكر عنه",
    "Adopter les bons réflexes au quotidien.": "اعتماد العادات الصحيحة في الحياة اليومية.",
    # accompagnement
    "Chaque situation est différente. Une consultation permet de mieux comprendre votre diagnostic et les options de "
    "traitement possibles.":
        "كل حالة مختلفة. وتتيح الاستشارة فهمًا أفضل لتشخيصك وخيارات العلاج الممكنة.",
    # questions fréquentes
    "Dès qu'un cancer est diagnostiqué ou suspecté, en cas de symptômes persistants (perte de poids, ganglion qui ne "
    "disparaît pas, saignements), ou pour un second avis.":
        "بمجرد تشخيص السرطان أو الاشتباه فيه، أو في حالة أعراض مستمرة (فقدان الوزن، عقدة لمفاوية لا تختفي، نزيف)، أو "
        "لطلب رأي طبي ثانٍ.",
    "Oui, c'est un droit. Le Dr Bentahila propose une consultation dédiée à la relecture de dossier.":
        "نعم، هذا حق من حقوقك. وتقترح الدكتورة بنتهيلة استشارة مخصّصة لمراجعة الملف.",
    "Demander un second avis": "اطلب رأيًا طبيًا ثانيًا",
    "Tout savoir sur la consultation d'oncologie": "كل ما يجب معرفته عن استشارة طب الأورام",
    "Non, les séances sont totalement indolores. Des effets secondaires progressifs (fatigue, peau) peuvent survenir.":
        "لا، الجلسات غير مؤلمة تمامًا. وقد تظهر آثار جانبية تدريجية (التعب، تأثر الجلد).",
    "Les effets secondaires de la radiothérapie": "الآثار الجانبية للعلاج بالأشعة",
    "Oui, selon votre couverture (CNSS, CNOPS, FAR, mutuelle ou assurance privée), après accord préalable de votre "
    "caisse ; la demande d'ALD réduit le reste à charge.":
        "نعم، حسب تغطيتك (CNSS أو CNOPS أو FAR أو التعاضدية أو التأمين الخاص)، بعد الموافقة المسبقة من صندوقك؛ "
        "ويقلّص طلب الاعتراف بالمرض المزمن طويل الأمد المبلغ الباقي على عاتقك.",
    "Le coût de la radiothérapie au Maroc": "تكلفة العلاج بالأشعة في المغرب",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", "أدلة المرضى"], optionnels=dict(GABARIT, **ETIQUETTES))
