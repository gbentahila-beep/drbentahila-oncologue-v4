#!/usr/bin/env python3
"""Page arabe « Politique de confidentialité » (ar/politique-confidentialite.html).

Usage : python3 scripts/arabe/politique_confidentialite_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE  # noqa: E402
from moteur import TEL, page  # noqa: E402

SLUG = "politique-confidentialite"
DATE = "2026-12-05"
NOM = "سياسة الخصوصية"
TITRE = f"{NOM} | د. غيثة بنتهيلة"
DESCRIPTION = ("سياسة الخصوصية طبقًا للقانون المغربي 09-08: المسؤول عن المعالجة، والمعطيات الصحية، والحقوق، ومدد "
               "الحفظ.")
SITE = "<span class=nw><bdi>drbentahila-oncologue.ma</bdi></span>"
MAIL = '<a href="mailto:secretariat.drbentahila@gmail.com">secretariat.drbentahila@gmail.com</a>'


def li(fort_fr, reste_fr, fort_ar, reste_ar):
    return (f"<li><strong>{fort_fr}</strong> {reste_fr}</li>", f"<li><strong>{fort_ar}</strong> {reste_ar}</li>")


T = [
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › Politique de confidentialité</nav>',
     f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › {NOM}</nav>'),
    ('<h1 class="pg-h1">Politique de confidentialité</h1>', f'<h1 class="pg-h1">{NOM}</h1>'),
    ('<p class="pg-lead">Politique de confidentialité conforme à la loi marocaine 09-08 : responsable du traitement, données '
     'de santé, droits, durées de conservation.</p>',
     '<p class="pg-lead">سياسة الخصوصية طبقًا للقانون المغربي 09-08: المسؤول عن المعالجة، والمعطيات الصحية، والحقوق، ومدد '
     'الحفظ.</p>'),
    ('<p class="cp-intro">La présente politique de confidentialité décrit la manière dont le Dr Rita Bentahila collecte, '
     "utilise et protège vos données personnelles lorsque vous consultez le site <strong>drbentahila-oncologue.ma</strong>, "
     "conformément à la <strong>loi marocaine 09-08</strong> relative à la protection des personnes physiques à l'égard du "
     "traitement des données à caractère personnel et à son décret d'application n° 2-09-165.</p>",
     '<p class="cp-intro">تبيّن سياسة الخصوصية هذه الطريقة التي تجمع بها الدكتورة غيثة بنتهيلة معطياتك الشخصية وتستعملها '
     f"وتحميها حين تتصفح موقع <strong>{SITE}</strong>، طبقًا <strong>للقانون المغربي رقم 09-08</strong> المتعلق بحماية "
     "الأشخاص الذاتيين تجاه معالجة المعطيات ذات الطابع الشخصي، ولمرسومه التطبيقي رقم 2-09-165.</p>"),
    ("<p>Le responsable du traitement des données personnelles est le <strong>Dr Rita Bentahila</strong>, médecin "
     "spécialiste en oncologie-radiothérapie, exerçant à Casablanca (Hôpital Universitaire International Cheikh Khalifa Ibn "
     "Zaid) et Sidi Bernoussi (Hôpital Général de Casablanca).</p>",
     "<p>المسؤولة عن معالجة المعطيات الشخصية هي <strong>الدكتورة غيثة بنتهيلة</strong>، طبيبة اختصاصية في طب الأورام "
     "والعلاج بالأشعة، تزاول بالدار البيضاء (المستشفى الجامعي الدولي الشيخ خليفة بن زايد) وبسيدي البرنوصي (المستشفى العام "
     "بالدار البيضاء).</p>"),
    (f'<p>Contact : {MAIL} · <a href="tel:+212782426808">+212 7 82 42 68 08</a></p>',
     f'<p>الاتصال: {MAIL} · <a href="tel:+212782426808">{TEL}</a></p>'),
    ("<h2>Délégué à la protection des données (DPO)</h2>", "<h2>مندوب حماية المعطيات</h2>"),
    ("<p>Aucun délégué à la protection des données n'est désigné. Pour toute demande relative à vos données personnelles, "
     f"adressez-vous directement au responsable du traitement à l'adresse {MAIL}.</p>",
     "<p>لم يُعيَّن أي مندوب لحماية المعطيات. ولأي طلب يتعلق بمعطياتك الشخصية، توجّه مباشرة إلى المسؤولة عن المعالجة عبر "
     f"العنوان {MAIL}.</p>"),
    li("Base légale :", "consentement libre et éclairé (article 4 de la loi 09-08)",
       "الأساس القانوني:", "الموافقة الحرة والمستنيرة (المادة 4 من القانون 09-08)"),
    li("Durée de conservation :", "12 mois à compter du dernier échange, puis suppression automatique",
       "مدة الحفظ:", "12 شهرًا ابتداءً من آخر تواصل، ثم الحذف التلقائي"),
    ("<li>Ce site <strong>n'utilise aucun outil de mesure d'audience</strong> et ne dépose aucun cookie publicitaire ou de "
     "suivi.</li>",
     "<li>هذا الموقع <strong>لا يستعمل أي أداة لقياس عدد الزوار</strong>، ولا يضع أي ملفات تعريف ارتباط إشهارية أو "
     "للتتبّع.</li>"),
    ('<li>Les cartes Google Maps de la page contact peuvent entraîner des cookies de Google : voir la <a '
     'href="politique-cookies">politique cookies</a>.</li>',
     '<li>قد تؤدي خرائط <span class=nw><bdi>Google Maps</bdi></span> في صفحة الاتصال إلى وضع ملفات تعريف ارتباط تابعة لشركة <bdi>Google</bdi>: راجع <a '
     'href="politique-cookies">سياسة ملفات تعريف الارتباط</a>.</li>'),
    ("<p>Les <strong>données de santé</strong> que vous nous transmettez (diagnostic, traitements, examens) sont des "
     "<strong>données sensibles</strong> au sens de la loi 09-08. À ce titre, elles font l'objet d'une protection "
     "renforcée :</p>",
     "<p><strong>المعطيات الصحية</strong> التي تُرسلها إلينا (التشخيص، والعلاجات، والفحوصات) <strong>معطيات حساسة</strong> "
     "بمفهوم القانون 09-08. ولهذا تحظى بحماية معزَّزة:</p>"),
    ("<li>Elles ne sont <strong>jamais</strong> transmises à des tiers à des fins commerciales</li>",
     "<li><strong>لا</strong> تُنقل أبدًا إلى أطراف أخرى لأغراض تجارية</li>"),
    ("<li>Elles sont couvertes par le <strong>secret médical</strong></li>",
     "<li>يشملها <strong>السر الطبي</strong></li>"),
    ("<p>Certains prestataires techniques (Netlify pour l'hébergement, Web3Forms pour le formulaire, Google pour les cartes "
     "de la page contact) peuvent traiter des données depuis l'étranger. Ces transferts sont strictement limités aux "
     "<strong>données de navigation</strong> ou de <strong>contact</strong> (jamais aux données de santé) et encadrés par "
     "des engagements contractuels de confidentialité.</p>",
     "<p>قد يعالج بعض مقدّمي الخدمات التقنية المعطيات من خارج المغرب: <bdi>Netlify</bdi> للاستضافة، و"
     "الخدمة <bdi>Web3Forms</bdi> للاستمارة، وشركة <bdi>Google</bdi> لخرائط صفحة الاتصال. ويقتصر هذا النقل حصريًا على "
     "<strong>معطيات التصفح</strong> أو <strong>معطيات الاتصال</strong> (ولا يشمل أبدًا المعطيات الصحية)، ويؤطّره التزام "
     "تعاقدي بالسرية.</p>"),
    ("<h2>Vos droits (loi <span class=nw>09-08</span>, articles 7 à 12)</h2>",
     "<h2>حقوقك (القانون 09-08، المواد من 7 إلى 12)</h2>"),
    li("Droit d'accès :", "obtenir confirmation que vos données sont traitées et en recevoir une copie",
       "حق الولوج:", "الحصول على تأكيد بأن معطياتك تُعالَج، وتسلّم نسخة منها"),
    li("Droit de rectification :", "corriger des données inexactes ou incomplètes",
       "حق التصحيح:", "تصحيح المعطيات غير الدقيقة أو الناقصة"),
    li("Droit d'opposition :", "vous opposer au traitement pour motif légitime",
       "حق الاعتراض:", "الاعتراض على المعالجة لسبب مشروع"),
    li("Droit de suppression :", "demander l'effacement de vos données (sauf obligation légale de conservation, notamment "
       "pour le dossier médical)",
       "حق الحذف:", "طلب محو معطياتك (إلا في حالة وجود التزام قانوني بالحفظ، لا سيما بالنسبة للملف الطبي)"),
    ("<li><strong>Droit de retirer votre consentement</strong> à tout moment</li>",
     "<li><strong>حق سحب موافقتك</strong> في أي وقت</li>"),
    (f"<p>Pour exercer ces droits, écrivez à {MAIL} en joignant une copie d'une pièce d'identité. Une réponse vous sera "
     "apportée dans un délai maximum de <strong>30 jours</strong>.</p>",
     f"<p>لممارسة هذه الحقوق، اكتب إلى {MAIL} مرفقًا نسخة من وثيقة هوية. وسيصلك الرد في أجل أقصاه <strong>30 "
     "يومًا</strong>.</p>"),
    ("<h2>Réclamation auprès de la CNDP</h2>", "<h2>تقديم شكاية إلى اللجنة الوطنية لمراقبة حماية المعطيات</h2>"),
    ("<p>Si vous estimez que vos droits ne sont pas respectés, vous pouvez introduire une réclamation auprès de la "
     "<strong>Commission Nationale de contrôle de la protection des Données à caractère Personnel (CNDP)</strong> — autorité "
     'marocaine de référence : <a href="https://www.cndp.ma" rel="noopener" target="_blank">www.cndp.ma</a>.</p>',
     "<p>إذا رأيت أن حقوقك غير محترمة، يمكنك تقديم شكاية إلى <strong>اللجنة الوطنية لمراقبة حماية المعطيات ذات الطابع "
     "الشخصي (<bdi>CNDP</bdi>)</strong>، وهي السلطة المغربية المختصة: <a href=\"https://www.cndp.ma\" rel=\"noopener\" "
     "target=\"_blank\"><bdi>www.cndp.ma</bdi></a>.</p>"),
    ("<p>Le site est servi via le protocole <strong>HTTPS</strong> chiffré (TLS 1.3). Les données du formulaire transitent "
     "par un serveur conforme aux exigences européennes de protection des données. Les dossiers médicaux sont stockés hors "
     "du site sur support sécurisé.</p>",
     "<p>يُقدَّم الموقع عبر البروتوكول المشفَّر <strong><bdi>HTTPS</bdi></strong> (<bdi>TLS 1.3</bdi>). وتمر معطيات "
     "الاستمارة عبر خادم مطابق للمتطلبات الأوروبية لحماية المعطيات. أما الملفات الطبية فتُحفظ خارج الموقع على دعامة "
     "آمنة.</p>"),
    ("<p>Dernière mise à jour : 5 décembre 2026.</p>", "<p>آخر تحديث: 5 دجنبر 2026.</p>"),
]

D = {
    "Protection des données": "حماية المعطيات",
    "Responsable du traitement": "المسؤول عن المعالجة",
    "Données collectées et finalités": "المعطيات المجمَّعة وأغراضها",
    "1. Données du formulaire de contact": "1. معطيات استمارة الاتصال",
    "Données collectées :": "المعطيات المجمَّعة:",
    "Finalité :": "الغرض:",
    "Base légale :": "الأساس القانوني:",
    "Durée de conservation :": "مدة الحفظ:",
    "Sécurité :": "الأمان:",
    "nom, prénom, téléphone, email, ville, motif de consultation, message libre":
        "الاسم العائلي، والاسم الشخصي، والهاتف، والبريد الإلكتروني، والمدينة، وسبب الاستشارة، ورسالة حرة",
    "répondre à votre demande de rendez-vous et organiser la consultation": "الرد على طلب موعدك وتنظيم الاستشارة",
    "2. Données médicales remises pour la consultation": "2. المعطيات الطبية المقدَّمة من أجل الاستشارة",
    "comptes rendus médicaux, examens d'imagerie, biopsies, traitements en cours":
        "التقارير الطبية، وفحوصات التصوير، والخزعات، والعلاجات الجارية",
    "préparer la consultation et assurer votre prise en charge": "التحضير للاستشارة وضمان التكفّل بك",
    "exécution d'une prestation de soins — consentement explicite du patient":
        "تنفيذ خدمة علاجية، مع الموافقة الصريحة للمريض",
    "20 ans à compter du dernier acte médical (durée légale du dossier médical au Maroc)":
        "20 سنة ابتداءً من آخر عمل طبي (المدة القانونية لحفظ الملف الطبي في المغرب)",
    "dossiers conservés sur support sécurisé, accès strictement réservé au médecin traitant":
        "ملفات محفوظة على دعامة آمنة، والولوج إليها مقتصر حصريًا على الطبيب المعالج",
    "3. Données de navigation": "3. معطيات التصفح",
    "Données de santé : un statut particulier": "المعطيات الصحية: وضع خاص",
    "Elles peuvent être partagées uniquement avec d'autres professionnels de santé intervenant dans votre prise en charge, "
    "avec votre accord":
        "لا يمكن مشاركتها إلا مع مهنيي الصحة الآخرين المتدخلين في التكفّل بك، وبموافقتك",
    "Elles sont conservées séparément des données administratives": "تُحفظ بمعزل عن المعطيات الإدارية",
    "Destinataires des données": "المرسَل إليهم المعطيات",
    "Vos données sont destinées exclusivement à :": "معطياتك موجَّهة حصريًا إلى:",
    "Le Dr Rita Bentahila et son secrétariat médical": "الدكتورة غيثة بنتهيلة وكتابتها الطبية",
    "Les professionnels de santé intervenant dans votre parcours de soins (avec votre accord)":
        "مهنيي الصحة المتدخلين في مسارك العلاجي (بموافقتك)",
    "Les prestataires techniques du site (hébergeur, formulaire) dans le cadre strict de leur mission":
        "مقدّمي الخدمات التقنية للموقع (المستضيف، والاستمارة) في الحدود الصارمة لمهمتهم",
    "Aucune donnée n'est cédée, louée ou commercialisée à des tiers.": "لا تُفوَّت أي معطيات ولا تُكرى ولا تُباع لأطراف أخرى.",
    "Transferts hors du Maroc": "نقل المعطيات خارج المغرب",
    "Vous disposez à tout moment des droits suivants sur vos données personnelles :":
        "تتمتع في أي وقت بالحقوق التالية على معطياتك الشخصية:",
    "Sécurité": "الأمان",
    "Modifications": "التعديلات",
    "La présente politique peut être modifiée à tout moment, notamment pour se conformer à toute évolution législative ou "
    "réglementaire. La date de dernière mise à jour est indiquée en bas de page.":
        "يمكن تعديل هذه السياسة في أي وقت، لا سيما لمواكبة أي تطور تشريعي أو تنظيمي. ويُشار إلى تاريخ آخر تحديث أسفل "
        "الصفحة.",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", NOM],
         permis=("secretariat.drbentahila@gmail.com", "Google Maps"),
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
