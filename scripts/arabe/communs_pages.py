"""Libellés répétés d'une page à l'autre (gabarit des pages de contenu)."""
import re

# Textes entiers (entre deux balises), valables sur les pages au gabarit standard
GABARIT = {
    "Accueil": "الرئيسية",
    "Vue d'ensemble": "نظرة عامة",
    "Sur cette page": "في هذه الصفحة",
    "Un avis sur votre dossier ?": "هل تريد رأيًا في ملفك؟",
    "Consultations à Casablanca : Hôpital Cheikh Khalifa et Hôpital Général de Casablanca.":
        "الاستشارات بالدار البيضاء: مستشفى الشيخ خليفة والمستشفى العام بالدار البيضاء.",
    "Questions fréquentes": "أسئلة شائعة",
    "En savoir plus": "اقرأ المزيد",
    "Précédent": "السابق",
    "Suivant": "التالي",
    "Approfondir — pages liées": "لمزيد من المعلومات",
}

# Étiquettes des cartes « pages liées »
ETIQUETTES = {
    "Hub": "محور",
    "Patient": "للمرضى",
    "Traitement": "علاج",
    "À propos": "من نحن",
    "FAQ": "أسئلة",
    "Tumeur": "ورم",
}

# Fragments d'attributs
ATTRIBUTS = [
    ('<nav aria-label="Sur cette page">', '<nav aria-label="في هذه الصفحة">'),
    ('<section aria-label="Articles liés"', '<section aria-label="مقالات ذات صلة"'),
]

# Encadré « Vous ne savez pas par où commencer ? », rôle du médecin, lieux (textes entiers)
GABARIT.update({
    "Vous ne savez pas par où commencer ?": "لا تعرف من أين تبدأ؟",
    "Hôpital Universitaire International Cheikh Khalifa &amp; Hôpital Général de Casablanca":
        "المستشفى الجامعي الدولي الشيخ خليفة والمستشفى العام بالدار البيضاء",
    "Ou faire une demande en ligne": "أو اطلب موعدًا عبر الإنترنت",
    "Le rôle du Dr Bentahila": "دور الدكتورة بنتهيلة",
    "Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa (Casablanca) et à l'Hôpital "
    "Général de Casablanca (Sidi Bernoussi).":
        "الاستشارات والعلاجات في المستشفى الجامعي الدولي الشيخ خليفة (الدار البيضاء) وفي المستشفى العام بالدار البيضاء "
        "(سيدي البرنوصي).",
    "Lire l'article": "اقرأ المقال",
})

# Titres de pages (cartes « pages liées », précédent / suivant)
GABARIT.update({
    "Traitements du cancer": "علاج السرطان",
    "Tous les traitements du cancer": "جميع علاجات السرطان",
    "Radiothérapie du cancer": "العلاج بالأشعة للسرطان",
    "Traitements médicaux": "العلاجات الدوائية",
    "Second avis oncologique": "الرأي الطبي الثاني في الأورام",
    "Guides patients": "أدلة المرضى",
    "Chimiothérapie": "العلاج الكيميائي",
    "Immunothérapie": "العلاج المناعي",
    "Radiothérapie externe": "العلاج بالأشعة الخارجية",
    "Dr Rita Bentahila": "د. غيثة بنتهيلة",
})

ETIQUETTES.update({"Pratique": "عملي", "Comparatif": "مقارنة"})


def redige(date_ar, br="<br/>", date_fr="novembre 2026"):
    """Ligne « Rédigé par … Mis à jour en novembre 2026 » (date_ar : mois et année en arabe ; date_fr : celle de la page FR)."""
    return (f"<span>Rédigé par le <strong>Dr Rita Bentahila</strong> (Oncologue Radiothérapeute){br}Mis à jour en "
            f"{date_fr}</span>",
            f"<span>بقلم <strong>الدكتورة غيثة بنتهيلة</strong> (طبيبة الأورام والعلاج بالأشعة){br}آخر تحديث: "
            f"{date_ar}</span>")

# Pages « guide traitement » (chimiothérapie, immunothérapie, thérapies ciblées, hormonothérapie…)
FRAGMENTS_GUIDE = ATTRIBUTS + [
    ('<section aria-label="Articles connexes"', '<section aria-label="مقالات ذات صلة"'),
    ('<aside aria-label="Profil du médecin" class="oncologue-card">',
     '<aside aria-label="بطاقة الطبيبة" class="oncologue-card">'),
    ('alt="Dr Rita Bentahila, oncologue radiothérapeute à Casablanca"',
     'alt="الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج بالأشعة بالدار البيضاء"'),
    ('<a class="oc-link" href="a-propos-casablanca">Voir le parcours ', '<a class="oc-link" href="a-propos-casablanca">المسار '),
    ('<section aria-label="Lexique" id="lexique">', '<section aria-label="المصطلحات" id="lexique">'),
    ("<li><strong>Lieux de consultation et de traitement :</strong> Hôpital Universitaire International Cheikh Khalifa "
     "(Casablanca) et Hôpital Général de Casablanca (Sidi Bernoussi).</li>",
     "<li><strong>أماكن الاستشارة والعلاج:</strong> المستشفى الجامعي الدولي الشيخ خليفة (الدار البيضاء) والمستشفى العام "
     "بالدار البيضاء (سيدي البرنوصي).</li>"),
    ("<li><strong>À apporter :</strong> comptes-rendus médicaux (biopsie, imageries sur CD ou clé USB, opérations), "
     "derniers bilans sanguins, liste de vos médicaments.</li>",
     "<li><strong>ما يجب إحضاره:</strong> التقارير الطبية (الخزعة، وفحوصات التصوير على قرص مدمج أو مفتاح USB، "
     "والعمليات الجراحية)، وآخر تحاليل الدم، وقائمة أدويتك.</li>"),
    ("<strong>Qu'est-ce que c'est ?</strong>", "<strong>ما هو؟</strong>"),
    ("<strong>Comment ça se passe ?</strong>", "<strong>كيف يجري؟</strong>"),
    ("<strong>Les effets secondaires ?</strong>", "<strong>الآثار الجانبية؟</strong>"),
    ("<strong>Est-ce pris en charge ?</strong>", "<strong>هل يُتكفَّل به؟</strong>"),
    ("<strong>Pour quels cancers ?</strong>", "<strong>لأي سرطانات؟</strong>"),
    ('data-label="Ce qui aide"', 'data-label="ما الذي يساعد"'),
    ('data-label="Effet possible"', 'data-label="الأثر المحتمل"'),
    ('data-label="Cancer"', 'data-label="السرطان"'),
]

GUIDE = {
    "Traitements": "العلاجات",
    "L'essentiel en 30 secondes": "الأهم في 30 ثانية",
    "Comment ça marche": "كيف يعمل",
    "Pour quels cancers": "لأي سرطانات",
    "Pour quels cancers ?": "لأي سرطانات؟",
    "Déroulement": "مراحل العلاج",
    "Le déroulement": "مراحل العلاج",
    "Effets secondaires": "الآثار الجانبية",
    "Prise en charge": "التكفّل",
    "FAQ": "أسئلة شائعة",
    "Sources scientifiques et ce qui change pour vous": "المراجع العلمية وما الذي تغيّره بالنسبة لك",
    "Voir les références scientifiques": "عرض المراجع العلمية",
    "Lexique : les mots techniques expliqués": "المصطلحات: شرح الكلمات التقنية",
    "Votre prise en charge avec le Dr Bentahila": "تكفّلك مع الدكتورة بنتهيلة",
    "Les effets secondaires et comment les gérer": "الآثار الجانبية وكيفية التعامل معها",
    "Combien de temps dure le traitement ?": "كم تدوم مدة العلاج؟",
    "Effet possible": "الأثر المحتمل",
    "Ce qui aide": "ما الذي يساعد",
    "Cancer": "السرطان",
    "Fatigue": "التعب",
    "Diarrhée": "الإسهال",
    "Catégorie": "فئة",
    "Oncologue-Radiothérapeute": "طبيبة اختصاصية في الأورام والعلاج بالأشعة",
    "Hôpital Universitaire International Cheikh Khalifa Ibn Zaid": "المستشفى الجامعي الدولي الشيخ خليفة بن زايد",
    "Hôpital Général de Casablanca, Sidi Bernoussi": "المستشفى العام بالدار البيضاء، سيدي البرنوصي",
    "Thérapies ciblées": "العلاجات الموجّهة",
    "Thérapies ciblées (PARP)": "العلاجات الموجّهة (مثبطات PARP)",
    "Prévention &amp; dépistage": "الوقاية والكشف المبكر",
    "Hormonothérapie": "العلاج الهرموني",
    "Effets secondaires de la radiothérapie": "الآثار الجانبية للعلاج بالأشعة",
    "ANAM": "الوكالة الوطنية للتأمين الصحي (ANAM)",
}

# Phrase commune des sources : « Ce qui change pour vous : »
CHANGE = (" Ce qui change pour vous : ", " ما الذي تغيّره بالنسبة لك: ")


def therapie(nom, autres):
    """Nœud MedicalTherapy en arabe (nom et autres noms)."""
    def f(n):
        n["name"] = nom
        n["alternateName"] = autres
        return n
    return f

# Pages radiothérapie (externe, stéréotaxie, IGRT, curiethérapie) : titres de pages liées et libellés
ETIQUETTES.update({"Stratégie": "استراتيجية", "Localisation": "الموضع"})
GABARIT.update({
    "Une radiothérapie vous a été proposée ?": "هل اقتُرح عليك علاج بالأشعة؟",
    "Radiothérapie externe (IMRT/VMAT)": "العلاج بالأشعة الخارجية (IMRT/VMAT)",
    "SBRT stéréotaxique": "العلاج بالأشعة التجسيمي (SBRT)",
    "Radiothérapie stéréotaxique": "العلاج بالأشعة التجسيمي",
    "Radiothérapie guidée par l'image": "العلاج بالأشعة الموجَّه بالصور",
    "Curiethérapie": "العلاج الإشعاعي الموضعي",
    "Curiethérapie gynécologique": "العلاج الإشعاعي الموضعي النسائي",
    "Curiethérapie de la prostate": "العلاج الإشعاعي الموضعي للبروستاتا",
    "Déroulement d'une séance": "مراحل الجلسة",
    "Oligométastases": "النقائل القليلة",
    "Métastases vertébrales": "النقائل الفقرية",
    "Métastases cérébrales": "النقائل الدماغية",
    "Métastases osseuses": "النقائل العظمية",
    "Cancer du col de l'utérus": "سرطان عنق الرحم",
    "Cancer de l'endomètre": "سرطان بطانة الرحم",
    "Cancer de la prostate": "سرطان البروستاتا",
})
FRAGMENTS_GUIDE += [
    ("<strong>Est-ce douloureux ?</strong>", "<strong>هل هو مؤلم؟</strong>"),
    ("<strong>Pour qui ?</strong>", "<strong>لمن؟</strong>"),
    ("<strong>À quoi ça sert ?</strong>", "<strong>ما فائدته؟</strong>"),
    ('data-label="Objectif"', 'data-label="الهدف"'),
    ('data-label="Exemples"', 'data-label="أمثلة"'),
]
GUIDE.update({"Objectif": "الهدف", "Exemples": "أمثلة"})

# Pages curiethérapie gynécologique / prostate
def OU_CURIE(patients_fr, patients_ar):
    """Puce « Où : » (curiethérapie à Cheikh Khalifa ou en clinique partenaire)."""
    suivis = "المتابَعات" if patients_ar == "المريضات" else "المتابَعين"
    return (f"<li><strong>Où :</strong> à l'Hôpital Universitaire International Cheikh Khalifa ; pour les {patients_fr} "
            "suivi" + ("e" if patients_fr == "patientes" else "") + "s à l'Hôpital Général de Casablanca, dans une clinique "
            "partenaire.</li>",
            "<li><strong>أين:</strong> في المستشفى الجامعي الدولي الشيخ خليفة؛ وبالنسبة لل" + patients_ar[2:] + f" {suivis} "
            "في المستشفى العام بالدار البيضاء، في مصحة شريكة.</li>")


PRISE_EN_CHARGE_CURIE = (
    "<li><strong>Prise en charge :</strong> comme pour la radiothérapie, une demande d'accord préalable est envoyée à votre "
    "caisse (CNSS qui gère l'AMO, CNOPS, FAR, mutuelle ou assurance privée) avant de commencer. La reconnaissance en "
    "affection de longue durée (ALD), à demander, réduit fortement la part restant à votre charge.</li>",
    "<li><strong>التكفّل:</strong> كما في العلاج بالأشعة، يُرسل طلب موافقة مسبقة إلى صندوقك (CNSS التي تدبّر التأمين "
    "الإجباري عن المرض، أو CNOPS، أو FAR، أو التعاضدية، أو التأمين الخاص) قبل البدء. والاعتراف بالمرض المزمن طويل الأمد، "
    "الذي يجب طلبه، يقلّص كثيرًا المبلغ الباقي على عاتقك.</li>")
GABARIT.update({
    "Cancers gynécologiques": "السرطانات النسائية",
    "Symptômes du cancer de la prostate": "أعراض سرطان البروستاتا",
    "Deuxième avis": "الرأي الطبي الثاني",
})
ETIQUETTES.update({"Article": "مقال", "Avis": "رأي"})

# Pages « article » (guide patient) : fil d'Ariane, sources génériques, pages liées
ETIQUETTES.update({"Technique": "تقنية"})
GABARIT.update({
    "Articles": "مقالات",
    "Guide patient": "دليل المرضى",
    "Sources": "المراجع",
    "Voir les sources scientifiques": "عرض المراجع العلمية",
    "Vous allez commencer une radiothérapie ?": "هل ستبدأ علاجًا بالأشعة؟",
    "Gérer la fatigue": "التعامل مع التعب",
    "Travailler pendant la radiothérapie": "العمل خلال العلاج بالأشعة",
    "Alimentation": "التغذية",
    "Radiothérapie — guide général": "العلاج بالأشعة: الدليل العام",
    "Tous les articles santé": "جميع المقالات الصحية",
    "Dépistage du cancer du sein": "الكشف المبكر عن سرطان الثدي",
})
SOURCES_RADIO = [
    ("<li><strong>Institut National du Cancer (INCa)</strong> — Comprendre la radiothérapie.</li>",
     "<li><strong>المعهد الوطني للسرطان بفرنسا (INCa)</strong>: فهم العلاج بالأشعة.</li>"),
    ("<li><strong>SFRO</strong> — Société Française de Radiothérapie Oncologique, informations pour les patients.</li>",
     "<li><strong>الجمعية الفرنسية للعلاج بالأشعة في الأورام (SFRO)</strong>: معلومات للمرضى.</li>"),
    ("<li><strong>ESTRO</strong> — European Society for Radiotherapy and Oncology.</li>",
     "<li><strong>الجمعية الأوروبية للعلاج بالأشعة والأورام (ESTRO)</strong>.</li>"),
]

# Session 11 : pages « vivre la radiothérapie »
GABARIT.update({
    "Radiothérapie": "العلاج بالأشعة",
    "Alimentation pendant la radiothérapie": "التغذية خلال العلاج بالأشعة",
    "Travailler pendant une radiothérapie": "العمل خلال العلاج بالأشعة",
    "Dose et nombre de séances": "الجرعة وعدد الجلسات",
    "Coût de la radiothérapie": "تكلفة العلاج بالأشعة",
    "Fatigue pendant la radiothérapie": "التعب خلال العلاج بالأشعة",
    "Après une radiothérapie": "ما بعد العلاج بالأشعة",
})
# sources courtes des pages patients (remplacées si présentes)
FRAGMENTS_GUIDE += SOURCES_RADIO + [
    ("<li><strong>Institut National du Cancer (INCa)</strong> — Fatigue et cancer.</li>",
     "<li><strong>المعهد الوطني للسرطان بفرنسا (INCa)</strong>: التعب والسرطان.</li>"),
    ("<li><strong>NCCN</strong> — Guidelines for patients : Cancer-related fatigue.</li>",
     "<li><strong>الشبكة الوطنية الشاملة للسرطان (NCCN)</strong>: إرشادات للمرضى حول التعب المرتبط بالسرطان.</li>"),
    ("<li><strong>ESMO</strong> — Clinical practice guidelines : cancer-related fatigue.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO)</strong>: إرشادات الممارسة السريرية حول التعب المرتبط بالسرطان.</li>"),
    ("<li><strong>Institut National du Cancer (INCa)</strong> — Cancer et travail.</li>",
     "<li><strong>المعهد الوطني للسرطان بفرنسا (INCa)</strong>: السرطان والعمل.</li>"),
]

# Session 12 : radiothérapie après chirurgie, palliative, radio ou chimio, types de chimiothérapie
GABARIT.update({
    "Radiothérapie après chirurgie": "العلاج بالأشعة بعد الجراحة",
    "Radiothérapie vs chimiothérapie": "العلاج بالأشعة أم العلاج الكيميائي",
    "Radiothérapie ou chimiothérapie": "العلاج بالأشعة أم العلاج الكيميائي",
    "Radiothérapie palliative": "العلاج بالأشعة التلطيفي",
    "Les types de chimiothérapie": "أنواع العلاج الكيميائي",
    "Prix de la chimiothérapie au Maroc": "تكلفة العلاج الكيميائي بالمغرب",
    "Effets secondaires de la chimiothérapie": "الآثار الجانبية للعلاج الكيميائي",
    "Chimiothérapie — guide général": "العلاج الكيميائي: الدليل العام",
    "Travailler pendant une chimiothérapie": "العمل خلال العلاج الكيميائي",
    "Coût de la chimiothérapie": "تكلفة العلاج الكيميائي",
    "Métastases": "النقائل",
    "Un traitement vous a été proposé ?": "هل اقتُرح عليك علاج؟",
    "Une chimiothérapie vous a été proposée ?": "هل اقتُرح عليك علاج كيميائي؟",
})
ETIQUETTES.update({"Situation": "الحالة"})
FRAGMENTS_GUIDE += [
    ("<li><strong>ESMO</strong> — Clinical practice guidelines (traitements adjuvants).</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO)</strong>: إرشادات الممارسة السريرية (العلاجات المساعدة).</li>"),
    ("<li><strong>SFRO</strong> — Société Française de Radiothérapie Oncologique.</li>",
     "<li><strong>الجمعية الفرنسية للعلاج بالأشعة في الأورام (SFRO)</strong>.</li>"),
    ("<li><strong>Institut National du Cancer (INCa)</strong> — Comprendre la radiothérapie ; Comprendre la "
     "chimiothérapie.</li>",
     "<li><strong>المعهد الوطني للسرطان بفرنسا (INCa)</strong>: فهم العلاج بالأشعة؛ فهم العلاج الكيميائي.</li>"),
    ("<li><strong>ESMO</strong> — Guides pour les patients.</li>",
     "<li><strong>الجمعية الأوروبية لطب الأورام (ESMO)</strong>: أدلة للمرضى.</li>"),
    ("<li><strong>American Cancer Society</strong> — Radiation therapy and chemotherapy: what to expect.</li>",
     "<li><strong>الجمعية الأمريكية للسرطان (<bdi>American Cancer Society</bdi>)</strong>: العلاج بالأشعة والعلاج "
     "الكيميائي، ماذا تتوقع.</li>"),
    ('data-label="Situation"', 'data-label="الحالة"'),
    ('data-label="En général"', 'data-label="عمومًا"'),
    ('data-label="Traitement"', 'data-label="العلاج"'),
    ('data-label="Durée habituelle sur place"', 'data-label="المدة المعتادة للإقامة"'),
]
GUIDE.update({"Situation": "الحالة", "En général": "عمومًا", "Sources": "المراجع"})
GABARIT.update({"Voir les adresses des hôpitaux": "عناوين المستشفيات"})


# Pages cancers : nœud MedicalCondition (nom, autres noms, listes de noms dans l'ordre du français)
def maladie(nom, autres, anatomie=None, epidemiologie=None, **listes):
    """listes : possibleTreatment=[…], typicalTest=[…], riskFactor=[…], signOrSymptom=[…] (noms arabes).

    anatomie : nom arabe de associatedAnatomy, quand le nœud français en a une.
    epidemiologie : texte arabe de epidemiology, quand le nœud français en a un.
    """
    def f(n):
        if anatomie:
            n["associatedAnatomy"]["name"] = anatomie
        if epidemiologie:
            n["epidemiology"] = epidemiologie
        alt = n.get("alternateName", [])
        alt = [alt] if isinstance(alt, str) else alt
        # noms arabes d'abord, puis nom français et synonymes non arabes (liens entre langues pour Google)
        etrangers = [n["name"]] + [x for x in alt if not re.search("[\u0600-\u06ff]", x)]
        n["name"] = nom
        n["alternateName"] = autres + [x for x in etrangers if x not in autres]
        for cle, noms in listes.items():
            if len(n.get(cle, [])) != len(noms):
                raise SystemExit(f"MedicalCondition {cle} : {len(n.get(cle, []))} éléments en français, {len(noms)} en arabe")
            for x, ar in zip(n[cle], noms):
                x["name"] = ar
        return n
    return f
CANCERS_TRAITES = "السرطانات التي نتكفّل بها"
GABARIT.update({
    "Cancers traités": CANCERS_TRAITES,
    "Cancer du sein": "سرطان الثدي",
    "Cancer du poumon": "سرطان الرئة",
    "Cancer du col de l'utérus": "سرطان عنق الرحم",
    "Symptômes du cancer du sein": "أعراض سرطان الثدي",
    "Prévention du cancer": "الوقاية من السرطان",
    "Vous venez d'apprendre votre diagnostic ?": "هل علمت للتو بتشخيصك؟",
    "Vos questions de tous les jours": "أسئلتك اليومية",
})


def fil_cancer(nom_fr, nom_ar):
    """Fil d'Ariane visible des pages cancers (Accueil › Cancers traités › …)."""
    return (f'<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="cancers-casablanca">Cancers traités</a> › '
            f"{nom_fr}</nav>",
            f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="cancers-casablanca">{CANCERS_TRAITES}</a> › '
            f"{nom_ar}</nav>")


# Pages cancers : FAQ « Comment fonctionne la prise en charge ? » et puce « Est-ce pris en charge ? »
def faq_pec(feminin):
    """Réponse commune sur la prise en charge (verbes au féminin pour les pages de cancers féminins)."""
    fr, ar = ('<div class="acc-body">Pour la radiothérapie et la chimiothérapie, une demande d\'accord préalable est envoyée avant le '
     "début du traitement à votre caisse, mutuelle ou assurance : CNSS, AMO, CNOPS, mutuelles (FAR, MGPAP, OMFAM, CMIM, "
     "MUPRAS…) ou assurances privées (Wafa Assurance, AXA, RMA, Sanlam…). Une fois l'accord obtenu, vous n'avancez pas les "
     "frais et vous réglez seulement la part restant à votre charge. La reconnaissance en affection de longue durée (ALD), "
     "à demander à votre caisse, réduit fortement cette part ; le pourcentage restant à votre charge dépend de votre caisse, "
     "mutuelle ou assurance. Certaines techniques ou certains médicaments peuvent rester en partie à votre charge : le "
     "secrétariat vous renseigne avant de commencer. Voir <a href=radiotherapie-prix-maroc-casablanca>le coût de la "
     "radiothérapie</a> et <a href=prix-chimiotherapie-casablanca-maroc>le coût de la chimiothérapie</a>.</div>",
     '<div class="acc-body">بالنسبة للعلاج بالأشعة والعلاج الكيميائي، يُرسل طلب موافقة مسبقة قبل بدء العلاج إلى صندوقك '
     "أو تعاضديتك أو شركة تأمينك: الصندوق الوطني للضمان الاجتماعي، أو التأمين الإجباري عن المرض، أو الصندوق الوطني "
     "لمنظمات الاحتياط الاجتماعي، أو التعاضديات (<bdi>FAR, MGPAP, OMFAM, CMIM, MUPRAS</bdi>…)، أو التأمينات الخاصة "
     "(<bdi>Wafa Assurance, AXA, RMA, Sanlam</bdi>…). وبعد الحصول على الموافقة، لا تدفعين المصاريف مسبقًا وتؤدّين فقط المبلغ "
     "الباقي على عاتقك. والاعتراف بالمرض المزمن طويل الأمد، الذي يُطلب من صندوقك، يقلّص كثيرًا هذا المبلغ؛ وتتوقف النسبة "
     "الباقية على عاتقك على صندوقك أو تعاضديتك أو شركة تأمينك. وقد تبقى بعض التقنيات أو بعض الأدوية جزئيًا على عاتقك: "
     "تخبرك الكتابة الطبية بذلك قبل البدء. اطّلعي على <a href=radiotherapie-prix-maroc-casablanca>تكلفة العلاج "
     "بالأشعة</a> و<a href=prix-chimiotherapie-casablanca-maroc>تكلفة العلاج الكيميائي</a>.</div>")
    if not feminin:
        for a, b in (("تدفعين", "تدفع"), ("تؤدّين", "تؤدّي"), ("اطّلعي", "اطّلع")):
            ar = ar.replace(a, b)
    return fr, ar


ESSENTIEL_PEC = ("<li><strong>Est-ce pris en charge ?</strong> En grande partie, selon votre couverture (CNSS, CNOPS, FAR, mutuelle ou "
     "assurance privée), après accord préalable de votre caisse. La reconnaissance en affection de longue durée (ALD), à "
     "demander, réduit fortement la part restant à votre charge.</li>",
     "<li><strong>هل يُتكفَّل به؟</strong> في جزء كبير منه، حسب تغطيتك (CNSS، أو CNOPS، أو FAR، أو التعاضدية، أو التأمين "
     "الخاص)، بعد الموافقة المسبقة لصندوقك. والاعتراف بالمرض المزمن طويل الأمد، الذي يجب طلبه، يقلّص كثيرًا المبلغ "
     "الباقي على عاتقك.</li>")
GUIDE.update({"Comment fonctionne la prise en charge (CNSS, AMO, CNOPS, mutuelles, assurances) ?":
              "كيف يتم التكفّل (الضمان الاجتماعي، والتأمين الإجباري، والتعاضديات، والتأمينات)؟"})

# Pages rubriques de cancers (Accueil › Cancers › …) : fil d'Ariane, cartes de localisation, pages liées
CANCERS = "السرطانات"
GABARIT.update({
    "Cancers": CANCERS,
    "Pour aller plus loin": "لمزيد من المعلومات",
    "Tous les cancers": "جميع السرطانات",
    "Second avis cancer": "الرأي الطبي الثاني",
    "Prendre rendez-vous": "حجز موعد",
    "Oligométastases": "النقائل القليلة",
    "Cancers ORL": "سرطانات الأنف والأذن والحنجرة",
    "Cancers urologiques": "سرطانات المسالك البولية",
    "Cancers digestifs": "السرطانات الهضمية",
    "Cancer de la vessie": "سرطان المثانة",
    "Cancer du rein": "سرطان الكلية",
    "Cancer du testicule": "سرطان الخصية",
    "Cancer de l'endomètre": "سرطان بطانة الرحم",
    "Cancer de l'ovaire": "سرطان المبيض",
    "Cancer du côlon": "سرطان القولون",
    "Cancer du rectum": "سرطان المستقيم",
    "Curiethérapie gynécologique": "العلاج الإشعاعي الموضعي النسائي",
    "Vous venez de l'étranger ?": "هل تأتي من الخارج؟",
})
ETIQUETTES.update({"Service": "خدمة", "Contact": "اتصال", "Catégorie": "فئة"})


def fil_hub(nom_fr, nom_ar):
    """Fil d'Ariane visible des pages rubriques (Accueil › Cancers › …), lien d'accueil « / »."""
    return (f'<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="cancers-casablanca">Cancers</a> › '
            f"{nom_fr}</nav>",
            f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="cancers-casablanca">{CANCERS}</a> › '
            f"{nom_ar}</nav>")
GABARIT.update({
    "Choisissez votre localisation": "اختر الموضع الذي يخصّك",
    "Les signes qui doivent faire consulter": "العلامات التي تستوجب الاستشارة",
    "Tumeurs cérébrales": "أورام الدماغ",
    "Curiethérapie de la prostate": "العلاج الإشعاعي الموضعي للبروستاتا",
})
# lien « En savoir plus sur son parcours → » (pages rubriques)
FRAGMENTS_GUIDE += [('<a href="a-propos-casablanca">En savoir plus sur son parcours →</a>',
                     '<a href="a-propos-casablanca">اقرأ المزيد عن مسارها ←</a>')]

# Pages cancers (gabarit « guide patient ») : sommaire, tableau des examens, lexique, titres récurrents
FRAGMENTS_GUIDE += [
    ('<a href="#comprendre">Comprendre</a>', '<a href="#comprendre">فهم المرض</a>'),
    ('<a href="#examens">Examens</a>', '<a href="#examens">الفحوصات</a>'),
    ('<a href="#traitements">Traitements</a>', '<a href="#traitements">العلاجات</a>'),
    ('<a href="#quotidien">Au quotidien</a>', '<a href="#quotidien">في الحياة اليومية</a>'),
    ('<a href="#sources">Sources scientifiques et ce qu\'elles changent pour vous</a>',
     '<a href="#sources">المراجع العلمية وما الذي تغيّره بالنسبة لك</a>'),
    ('data-label="À quoi il sert"', 'data-label="فائدته"'),
    ('data-label="Examen"', 'data-label="الفحص"'),
    ('<section aria-label="Lexique : les mots techniques expliqués" id="lexique">',
     '<section aria-label="المصطلحات: شرح الكلمات التقنية" id="lexique">'),
]
GABARIT.update({
    "Les examens et à quoi ils servent": "الفحوصات وفائدتها",
    "Examen": "الفحص",
    "À quoi il sert": "فائدته",
    "Les traitements selon la situation": "العلاجات حسب الحالة",
    "Le stade": "المرحلة",
    "Le profil de la tumeur": "نمط الورم",
    "Quand le cancer est localisé": "حين يكون السرطان موضعيًا",
    "Quand le cancer s'est étendu": "حين يكون السرطان قد انتشر",
    "Sources scientifiques et ce qu'elles changent pour vous": "المراجع العلمية وما الذي تغيّره بالنسبة لك",
    "Tous ces examens ne sont pas nécessaires pour chaque patient : ils sont demandés selon votre situation.":
        "ليست كل هذه الفحوصات ضرورية لكل مريض: فهي تُطلب حسب حالتك.",
    "Tous ces examens ne sont pas nécessaires pour chaque patiente : ils sont demandés selon votre situation.":
        "ليست كل هذه الفحوصات ضرورية لكل مريضة: فهي تُطلب حسب حالتك.",
    "Cancers gynécologiques": "السرطانات النسائية",
})
GABARIT.update({
    "Cancer de l'estomac": "سرطان المعدة",
    "Cancer de l'œsophage": "سرطان المريء",
    "Cancer du foie": "سرطان الكبد",
    "Cancer du pancréas": "سرطان البنكرياس",
    "Cancer du vagin": "سرطان المهبل",
    "Cancer de la vulve": "سرطان الفرج",
    "Sarcome de l'utérus": "ساركوما الرحم",
    "Sarcome utérin": "ساركوما الرحم",
    "Cancer du larynx": "سرطان الحنجرة",
    "Cancer de la thyroïde": "سرطان الغدة الدرقية",
})
GYNECO = "السرطانات النسائية"
GABARIT.update({"Tous les cancers gynécologiques": "جميع السرطانات النسائية"})
ETIQUETTES.update({"Sous-type": "نوع فرعي", "Maladie": "مرض"})


def fil_gyneco(nom_fr, nom_ar):
    """Fil d'Ariane visible des pages de cancers gynécologiques."""
    return (f'<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="cancers-gynecologiques-casablanca">Cancers '
            f"gynécologiques</a> › {nom_fr}</nav>",
            f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="cancers-gynecologiques-casablanca">{GYNECO}</a> › '
            f"{nom_ar}</nav>")


DIGESTIFS = "السرطانات الهضمية"


def fil_digestif(nom_fr, nom_ar):
    """Fil d'Ariane visible des pages de cancers digestifs."""
    return (f'<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="cancers-digestifs-casablanca">Cancers '
            f"digestifs</a> › {nom_fr}</nav>",
            f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="cancers-digestifs-casablanca">{DIGESTIFS}</a> › '
            f"{nom_ar}</nav>")


ORL = "سرطانات الأنف والأذن والحنجرة"
GABARIT.update({
    "Cancer de l'oropharynx": "سرطان البلعوم الفموي",
    "Cancer du nasopharynx": "سرطان البلعوم الأنفي",
    "Cancer de la cavité buccale": "سرطان تجويف الفم",
    "Cancer de l'oropharynx — HPV": "سرطان البلعوم الفموي وفيروس HPV",
    "Cancer du nasopharynx (cavum)": "سرطان البلعوم الأنفي",
    "Tous les cancers ORL": "جميع سرطانات الأنف والأذن والحنجرة",
    "Chimiothérapie concomitante": "العلاج الكيميائي المتزامن",
})
ETIQUETTES.update({"Sous-type ORL": "نوع فرعي"})


def fil_orl(nom_fr, nom_ar):
    """Fil d'Ariane visible des pages de cancers ORL."""
    return (f'<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="cancers-orl-casablanca">Cancers ORL</a> › '
            f"{nom_fr}</nav>",
            f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="cancers-orl-casablanca">{ORL}</a> › '
            f"{nom_ar}</nav>")

# Tumeurs cérébrales : fil d'Ariane des pages de la rubrique et libellés communs
CERVEAU = "أورام الدماغ"
GABARIT.update({
    "Glioblastome": "الورم الأرومي الدبقي",
    "Gliomes de bas grade": "الأورام الدبقية منخفضة الدرجة",
    "Méningiome": "الورم السحائي",
    "Schwannome": "الورم الشفاني",
    "Adénome de l'hypophyse": "الورم الغدي النخامي",
    "Craniopharyngiome": "الورم القحفي البلعومي",
    "Choisissez votre type de tumeur": "اختر نوع الورم الذي يخصّك",
    "Radio-chirurgie stéréotaxique (SRS)": "الجراحة الإشعاعية التجسيمية",
})


def fil_cerveau(nom_fr, nom_ar):
    """Fil d'Ariane visible des pages tumeurs cérébrales (Accueil › Tumeurs cérébrales › …)."""
    return (f'<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="tumeurs-cerebrales-casablanca">Tumeurs '
            f"cérébrales</a> › {nom_fr}</nav>",
            f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="tumeurs-cerebrales-casablanca">{CERVEAU}</a> › '
            f"{nom_ar}</nav>")

# Métastases : fil d'Ariane des pages de la rubrique
METASTASES = "النقائل"


def fil_metastases(nom_fr, nom_ar):
    """Fil d'Ariane visible des pages métastases (Accueil › Métastases › …)."""
    return (f'<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="metastases-casablanca">Métastases</a> › '
            f"{nom_fr}</nav>",
            f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="metastases-casablanca">{METASTASES}</a> › '
            f"{nom_ar}</nav>")

# Sarcomes : fil d'Ariane des pages de la rubrique et libellés communs
SARCOMES = "الساركومات"
GABARIT.update({
    "Sarcomes": SARCOMES,
    "Liposarcome": "الساركوما الشحمية",
    "Ostéosarcome": "الساركوما العظمية",
    "Chondrosarcome": "الساركوما الغضروفية",
    "Sarcome d'Ewing": "ساركوما يوينغ",
    "Sarcome de l'utérus": "ساركوما الرحم",
    "Sarcome utérin": "ساركوما الرحم",
    "Choisissez votre type de sarcome": "اختر نوع الساركوما الذي يخصّك",
})


def fil_sarcome(nom_fr, nom_ar):
    """Fil d'Ariane visible des pages sarcomes (Accueil › Sarcomes › …)."""
    return (f'<nav class="breadcrumb"><a href="/">Accueil</a> › <a href="sarcome-casablanca">Sarcomes</a> › '
            f"{nom_fr}</nav>",
            f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › <a href="sarcome-casablanca">{SARCOMES}</a> › '
            f"{nom_ar}</nav>")
GABARIT.update({"Sarcome — Vue d'ensemble": "الساركومات: نظرة عامة"})
# Lexique commun des pages sarcomes
LEX_SARCOME = {
    "sarcome": "الساركوما",
    "cancer rare qui se développe dans les tissus de soutien (os, muscles, graisse, vaisseaux, tissus conjonctifs)":
        "سرطان نادر يتطور في الأنسجة الداعمة (العظام، والعضلات، والشحم، والأوعية، والأنسجة الضامة)",
    "prothèse": "البديل الاصطناعي",
    "pièce artificielle qui remplace une partie d'os ou d'articulation retirée":
        "قطعة اصطناعية تعوّض جزءًا مستأصلًا من العظم أو المفصل",
    "reconstruction": "إعادة البناء",
    "restauration de la forme et de la fonction après chirurgie d'ablation": "استعادة الشكل والوظيفة بعد جراحة الاستئصال",
    "IRM": "الرنين المغناطيسي",
    "imagerie par résonance magnétique, examen sans rayons X qui détaille les tissus mous":
        "التصوير بالرنين المغناطيسي، فحص دون أشعة سينية يُظهر تفاصيل الأنسجة الرخوة",
}
GABARIT.update(LEX_SARCOME)
ETIQUETTES.update({"À distinguer": "للتمييز"})
GABARIT.update({
    "Symptômes du cancer du poumon": "أعراض سرطان الرئة",
    "Symptômes du cancer du sein": "أعراض سرطان الثدي",
    "Quand consulter un oncologue ?": "متى تستشير طبيب الأورام؟",
    "Cancer de la prostate — guide complet": "سرطان البروستاتا: الدليل الكامل",
    "Curiethérapie HDR / LDR": "العلاج الإشعاعي الموضعي بمعدل جرعة عالٍ أو منخفض",
})
# Articles « symptômes »
GABARIT.update({
    "Toux persistante": "السعال المستمر",
    "Toux persistante : quand consulter ?": "السعال المستمر: متى تستشير الطبيب؟",
    "Toux persistante : signes à connaître": "السعال المستمر: علامات ينبغي معرفتها",
    "Essoufflement et fatigue": "ضيق التنفس والتعب",
    "Douleur thoracique": "ألم الصدر",
    "Perte de poids inexpliquée": "فقدان الوزن غير المبرَّر",
    "Ganglion gonflé : faut-il consulter ?": "العقدة اللمفاوية المنتفخة: هل يجب استشارة الطبيب؟",
    "Ganglion gonflé : signes à connaître": "العقدة اللمفاوية المنتفخة: علامات ينبغي معرفتها",
    "Cancer du poumon — guide complet": "سرطان الرئة: الدليل الكامل",
    "Cancer du poumon — guide": "سرطان الرئة: الدليل",
    "Cancer du sein — guide complet": "سرطان الثدي: الدليل الكامل",
    "Dépistage et mammographie": "الكشف والتصوير الشعاعي للثدي",
    "Demander un second avis": "طلب رأي طبي ثانٍ",
    "Quel médecin consulter ?": "أيّ طبيب أستشير؟",
    "Les facteurs de risque": "عوامل الخطر",
    "Scanner du thorax": "سكانير الصدر",
})
FRAGMENTS_GUIDE += [
    ("<strong>Consultez si vous avez :</strong>", "<strong>استشر الطبيب إذا كانت لديك:</strong>"),
    ("<li><strong>Institut National du Cancer (INCa)</strong> — Les cancers du poumon.</li>",
     "<li><strong>المعهد الوطني للسرطان بفرنسا (INCa)</strong>: سرطانات الرئة.</li>"),
]
GABARIT.update({"Ganglion gonflé": "العقدة اللمفاوية المنتفخة", "Quand penser à un cancer ?": "متى يجب التفكير في السرطان؟",
                "Quel bilan ?": "ما الفحوصات التقييمية؟", "Un examen a montré une anomalie ?": "أظهر فحص شذوذًا؟",
                "Les causes possibles": "الأسباب المحتملة"})
GABARIT.update({"Déroulement d'une séance de radiothérapie": "كيف تجري جلسة العلاج بالأشعة",
                "Prévention des cancers": "الوقاية من السرطانات"})
GABARIT.update({"À propos du Dr Rita Bentahila": "عن الدكتورة غيثة بنتهيلة",
                "Deuxième avis cancer au Maroc": "الرأي الطبي الثاني في السرطان بالمغرب"})
ETIQUETTES.update({"Médecin": "الطبيبة"})
GABARIT.update({"Cancers pris en charge": "السرطانات التي يُتكفَّل بها"})
GABARIT.update({"Chimiothérapie — guide complet": "العلاج الكيميائي: الدليل الكامل",
                "Effets secondaires de la chimiothérapie": "الآثار الجانبية للعلاج الكيميائي"})
GABARIT.update({"Effets secondaires de la chimio": "الآثار الجانبية للعلاج الكيميائي",
                "Travailler pendant la chimiothérapie": "العمل خلال العلاج الكيميائي"})
# Pages « patients internationaux »
PATIENTS_INTERNATIONAUX = "المرضى الدوليون"
GABARIT.update({
    "Patients internationaux": PATIENTS_INTERNATIONAUX,
    "Patients d'Afrique francophone": "المرضى القادمون من إفريقيا الفرنكوفونية",
    "Marocains du monde (MRE)": "مغاربة العالم",
    "Guide pratique du voyage": "الدليل العملي للسفر",
    "Lire le guide": "اقرأ الدليل",
    "Préparer votre venue": "التحضير لقدومك",
    "Cancer du sein — venir de l'étranger": "سرطان الثدي: القدوم من الخارج",
    "Cancer de la prostate — venir de l'étranger": "سرطان البروستاتا: القدوم من الخارج",
    "Cancers gynécologiques — venir de l'étranger": "السرطانات النسائية: القدوم من الخارج",
    "Cancers digestifs — venir de l'étranger": "السرطانات الهضمية: القدوم من الخارج",
    "Cancers gynécologiques — guide patient": "السرطانات النسائية: دليل المريضة",
    "Cancers digestifs — guide patient": "السرطانات الهضمية: دليل المريض",
    "Cancer de la prostate — guide patient": "سرطان البروستاتا: دليل المريض",
    "Cancer du sein — guide patient": "سرطان الثدي: دليل المريضة",
    "Cancer du foie (CHC)": "سرطان الكبد (سرطانة الخلايا الكبدية)",
    "Cancers digestifs — patients d'Afrique": "السرطانات الهضمية: المرضى القادمون من إفريقيا",
    "Cancer du sein — patientes d'Afrique": "سرطان الثدي: المريضات القادمات من إفريقيا",
    "Venir se soigner au Maroc — pratique": "القدوم للعلاج في المغرب: معلومات عملية",
    "Guide pratique : venir se soigner au Maroc": "دليل عملي: القدوم للعلاج في المغرب",
    "Dr Rita Bentahila — Parcours": "الدكتورة غيثة بنتهيلة: المسار",
    "Durée habituelle sur place": "المدة المعتادة للإقامة",
    "Consultation et avis, avec examens complémentaires": "الاستشارة والرأي، مع الفحوصات التكميلية",
    "Avis et examens complémentaires": "الرأي والفحوصات التكميلية",
    "Quelques jours": "بضعة أيام",
    "Radiothérapie seule": "العلاج بالأشعة وحده",
    "D'une à six semaines selon le cancer": "من أسبوع إلى ستة أسابيع حسب نوع السرطان",
    "D'une à six semaines": "من أسبوع إلى ستة أسابيع",
    "Radiothérapie associée à une chimiothérapie": "العلاج بالأشعة مع العلاج الكيميائي",
    "Souvent six à huit semaines": "غالبًا من ستة إلى ثمانية أسابيع",
    "Une à deux semaines": "من أسبوع إلى أسبوعين",
    "Cancers gynécologiques": "السرطانات النسائية",
    "Cancers digestifs": "السرطانات الهضمية",
})
ETIQUETTES.update({"Guide": "دليل", "Profil": "الملف التعريفي"})
GABARIT.update({"Se soigner au Maroc": "العلاج في المغرب"})

# Pages « venir de l'étranger » selon le cancer (sein, prostate, gynécologiques, digestifs) : blocs communs
ETAPES_ETRANGER_T = [
    ("<li><strong>Prenez rendez-vous</strong> auprès du secrétariat (téléphone, WhatsApp ou formulaire) : il vous indique "
     "les documents à apporter.</li>",
     "<li><strong>احجز موعدًا</strong> لدى الكتابة (بالهاتف أو واتساب أو عبر الاستمارة): ستخبرك بالوثائق الواجب "
     "إحضارها.</li>"),
    ("<li><strong>Rassemblez votre dossier</strong> : comptes rendus de biopsie, d'opération et d'imagerie (avec les "
     "images), prises de sang récentes.</li>",
     "<li><strong>اجمع ملفك</strong>: تقارير الخزعة والعملية الجراحية والتصوير (مع الصور)، وتحاليل دم حديثة.</li>"),
    ("<li><strong>À Casablanca, la consultation</strong> : le Dr Bentahila vous examine, étudie votre dossier et vous "
     "propose le traitement, avec sa durée. Des examens complémentaires peuvent être demandés.</li>",
     "<li><strong>الاستشارة بالدار البيضاء</strong>: تفحصك الدكتورة بنتهيلة، وتدرس ملفك، وتقترح عليك العلاج ومدته. "
     "وقد تُطلب فحوصات تكميلية.</li>"),
    ("<li><strong>Au retour</strong>, un compte rendu détaillé est remis pour votre médecin.</li>",
     "<li><strong>عند العودة</strong>، يُسلَّم تقرير مفصّل لطبيبك.</li>"),
]
ETRANGER_D = {
    "Les documents à apporter à la consultation": "الوثائق الواجب إحضارها إلى الاستشارة",
    "Les étapes, de votre pays au retour": "المراحل، من بلدك إلى العودة",
    "Aucun avis n'est donné par téléphone ou WhatsApp : le traitement est décidé en consultation, à Casablanca, après vous "
    "avoir examiné.":
        "لا يُقدَّم أي رأي طبي عبر الهاتف أو واتساب: يُقرَّر العلاج خلال الاستشارة، بالدار البيضاء، بعد فحصك.",
    "Aucun avis n'est donné par téléphone ou WhatsApp : le traitement est décidé en consultation, à Casablanca, après vous "
    "avoir examinée.":
        "لا يُقدَّم أي رأي طبي عبر الهاتف أو واتساب: يُقرَّر العلاج خلال الاستشارة، بالدار البيضاء، بعد فحصكِ.",
    "Combien de temps rester à Casablanca ?": "كم من الوقت تبقى بالدار البيضاء؟",
    "Traitement": "العلاج",
    "Le suivi au retour dans votre pays": "المتابعة بعد العودة إلى بلدك",
    "Comprendre la maladie et ses traitements": "فهم المرض وعلاجاته",
    "Le rôle du Dr Bentahila": "دور الدكتورة بنتهيلة",
    "Consultations et traitements à l'Hôpital Universitaire International Cheikh Khalifa (Casablanca, Hay Hassani) et à "
    "l'Hôpital Général de Casablanca (Sidi Bernoussi). Les échanges se font en français.":
        "الاستشارات والعلاجات في المستشفى الجامعي الدولي الشيخ خليفة (الدار البيضاء، الحي الحسني) وفي المستشفى العام بالدار "
        "البيضاء (سيدي البرنوصي). وتجري الاستشارات بالفرنسية، كما يُتحدَّث بالعربية والإنجليزية.",
    "Quels documents apporter ?": "ما الوثائق التي يجب إحضارها؟",
    "Oui, le plus souvent, avec un compte rendu pour votre médecin.": "نعم، في أغلب الأحيان، مع تقرير لطبيبك.",
    "Avis et examens complémentaires": "الرأي والفحوصات التكميلية",
}

# Version au féminin (pages destinées aux patientes : sein, cancers gynécologiques)
_FEM = (("احجز موعدًا", "احجزي موعدًا"), ("اجمع ملفك", "اجمعي ملفك"), ("كم من الوقت تبقى", "كم من الوقت تبقين"))


def _feminin(t):
    for a, b in _FEM:
        t = t.replace(a, b)
    return t


ETAPES_ETRANGER_T_F = [(fr, _feminin(ar)) for fr, ar in ETAPES_ETRANGER_T]
ETRANGER_D_F = {fr: _feminin(ar) for fr, ar in ETRANGER_D.items()}

# Cartes « pages liées » ajoutées par scripts/seo/contenu/p43 (audit SEO, décembre 2026)
GABARIT.update({
    # cartes ajoutées par p52 (guides de décembre 2026)
    'Ramadan et traitement du cancer': 'رمضان وعلاج السرطان',
    'Lymphœdème du bras': 'الوذمة اللمفية في الذراع',
    'Chimiothérapie adjuvante, néoadjuvante ou palliative': 'العلاج الكيميائي المساعد والمُمهِّد والتلطيفي',
    'Après la radiothérapie': 'ما بعد العلاج بالأشعة',
    'Cancer du poumon à petites cellules': 'سرطان الرئة صغير الخلايا',
    'Cancer du poumon non à petites cellules': 'سرطان الرئة غير صغير الخلايا',
    'Les cancers les plus fréquents au Maroc': 'السرطانات الأكثر شيوعًا في المغرب',
    'Métastases pulmonaires': 'النقائل الرئوية',
    'Cancer du cavum (nasopharynx)': 'سرطان البلعوم الأنفي (الكافوم)',
    'Dose de radiothérapie : le Gray et les séances': 'جرعة العلاج بالأشعة وعدد الجلسات',
    'Où se faire traiter à Casablanca': 'فين تعالج بالدار البيضاء',
})
ETIQUETTES.update({'Cancer': 'السرطان'})
