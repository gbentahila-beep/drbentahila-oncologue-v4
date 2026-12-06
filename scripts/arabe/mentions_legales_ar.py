#!/usr/bin/env python3
"""Page arabe « Mentions légales » (ar/mentions-legales.html).

Usage : python3 scripts/arabe/mentions_legales_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE  # noqa: E402
from moteur import TEL, page  # noqa: E402

SLUG = "mentions-legales"
DATE = "2026-12-05"
NOM = "الإشعارات القانونية"
TITRE = f"{NOM} | د. غيثة بنتهيلة، طبيبة الأورام بالدار البيضاء"
DESCRIPTION = ("الإشعارات القانونية لموقع drbentahila-oncologue.ma: الناشر، والمستضيف، والمسؤولية، والقانون المغربي 09-08، "
               "واختصاص محاكم الدار البيضاء.")
SITE = "<span class=nw><bdi>drbentahila-oncologue.ma</bdi></span>"
MAIL = '<a href="mailto:secretariat.drbentahila@gmail.com">secretariat.drbentahila@gmail.com</a>'

T = [
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › Mentions légales</nav>',
     f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › {NOM}</nav>'),
    ('<h1 class="pg-h1">Mentions légales</h1>', f'<h1 class="pg-h1">{NOM}</h1>'),
    ('<p class="pg-lead">Mentions légales du site drbentahila-oncologue.ma : éditeur, hébergeur, responsabilité, loi '
     'marocaine 09-08, juridiction de Casablanca.</p>',
     f'<p class="pg-lead">الإشعارات القانونية لموقع {SITE}: الناشر، والمستضيف، والمسؤولية، والقانون المغربي 09-08، '
     'واختصاص محاكم الدار البيضاء.</p>'),
    ('<p class="cp-intro">Conformément aux dispositions de la <strong>loi marocaine 09-08</strong> relative à la protection '
     "des personnes physiques à l'égard du traitement des données à caractère personnel, le présent site est édité dans les "
     "conditions ci-dessous.</p>",
     '<p class="cp-intro">طبقًا لمقتضيات <strong>القانون المغربي رقم 09-08</strong> المتعلق بحماية الأشخاص الذاتيين تجاه '
     "معالجة المعطيات ذات الطابع الشخصي، يُنشر هذا الموقع وفق الشروط المبيّنة أدناه.</p>"),
    ("<li><strong>Responsable de publication :</strong> Dr Rita Bentahila, médecin spécialiste en "
     "oncologie-radiothérapie</li>",
     "<li><strong>مديرة النشر:</strong> الدكتورة غيثة بنتهيلة، طبيبة اختصاصية في طب الأورام والعلاج بالأشعة</li>"),
    ("<li><strong>Adresse professionnelle :</strong> Hôpital Universitaire International Cheikh Khalifa Ibn Zaid, Casa Oum "
     "Rabii, Avenue Mohamed Taieb Naciri, Hay Hassani, Casablanca</li>",
     "<li><strong>العنوان المهني:</strong> المستشفى الجامعي الدولي الشيخ خليفة بن زايد، كازا أم الربيع، شارع محمد الطيب "
     "الناصري، الحي الحسني، الدار البيضاء</li>"),
    ("<li><strong>Établissement secondaire :</strong> Hôpital Général de Casablanca, Sidi Bernoussi, Casablanca</li>",
     "<li><strong>المؤسسة الثانوية:</strong> المستشفى العام بالدار البيضاء، سيدي البرنوصي، الدار البيضاء</li>"),
    ('<li><strong>Téléphone :</strong> <a href="tel:+212782426808">+212 7 82 42 68 08</a></li>',
     f'<li><strong>الهاتف:</strong> <a href="tel:+212782426808">{TEL}</a></li>'),
    (f"<li><strong>Email :</strong> {MAIL}</li>", f"<li><strong>البريد الإلكتروني:</strong> {MAIL}</li>"),
    ("<li><strong>Inscription à l'Ordre National des Médecins du Maroc</strong> — section de Casablanca</li>",
     "<li><strong>مسجّلة في الهيئة الوطنية للطبيبات والأطباء بالمغرب</strong>، فرع الدار البيضاء</li>"),
    ("<p>Le Dr Rita Bentahila exerce la médecine au Maroc en qualité de <strong>médecin spécialiste en "
     "oncologie-radiothérapie</strong>. L'exercice de la profession est régi par :</p>",
     "<p>تزاول الدكتورة غيثة بنتهيلة الطب في المغرب بصفتها <strong>طبيبة اختصاصية في طب الأورام والعلاج "
     "بالأشعة</strong>. وتخضع مزاولة المهنة لما يلي:</p>"),
    ("<li>La <strong>loi n° 131-13</strong> relative à l'exercice de la médecine au Maroc</li>",
     "<li><strong>القانون رقم 131-13</strong> المتعلق بمزاولة مهنة الطب في المغرب</li>"),
    ("<li>Le <strong>Code de déontologie médicale</strong> de l'Ordre National des Médecins</li>",
     "<li><strong>مدونة أخلاقيات مهنة الطب</strong> الصادرة عن الهيئة الوطنية للطبيبات والأطباء</li>"),
    ("<li>Le <strong>secret médical</strong> (article 6 du Code de déontologie)</li>",
     "<li><strong>السر الطبي</strong> (المادة 6 من مدونة الأخلاقيات)</li>"),
    ("<li><strong>Hébergeur :</strong> Netlify, Inc.</li>",
     "<li><strong>المستضيف:</strong> <span class=nw><bdi>Netlify, Inc.</bdi></span></li>"),
    ("<li><strong>Adresse :</strong> 44 Montgomery Street, Suite 300, San Francisco, CA 94104, États-Unis</li>",
     "<li><strong>العنوان:</strong> <bdi>44 Montgomery Street, Suite 300, San Francisco, CA 94104</bdi>، الولايات المتحدة "
     "الأمريكية</li>"),
    ('<li><strong>Site web :</strong> <a href="https://www.netlify.com" rel="noopener" target="_blank">www.netlify.com</a></li>',
     '<li><strong>الموقع الإلكتروني:</strong> <a href="https://www.netlify.com" rel="noopener" target="_blank">'
     "<bdi>www.netlify.com</bdi></a></li>"),
    ("<p>L'ensemble des contenus présents sur le site <strong>drbentahila-oncologue.ma</strong> (textes, illustrations, "
     "photographies, logos, mise en page, code source) est protégé par le droit d'auteur et reste la propriété exclusive du "
     "Dr Rita Bentahila ou de ses ayants-droit. Toute reproduction, représentation, modification ou exploitation sans "
     "autorisation écrite préalable est interdite.</p>",
     f"<p>جميع المحتويات المنشورة على موقع <strong>{SITE}</strong> (النصوص، والرسوم، والصور، والشعارات، والتصميم، "
     "والشيفرة المصدرية) محمية بموجب حقوق المؤلف، وتبقى ملكًا حصريًا للدكتورة غيثة بنتهيلة أو لذوي حقوقها. ويُمنع أي "
     "استنساخ أو عرض أو تعديل أو استغلال دون إذن كتابي مسبق.</p>"),
    ("<p>Les informations publiées sur ce site sont fournies à <strong>titre purement informatif</strong> et ne se "
     "substituent en aucun cas à une consultation médicale. Seul un médecin peut établir un diagnostic ou prescrire un "
     "traitement adapté à votre situation personnelle. En cas d'urgence, contactez les <strong>urgences "
     "hospitalières</strong> ou le <strong>150</strong> (Protection civile).</p>",
     "<p>المعلومات المنشورة على هذا الموقع مقدَّمة <strong>لغرض إعلامي محض</strong>، ولا تعوّض بأي حال من الأحوال الاستشارة "
     "الطبية. فالطبيب وحده يستطيع وضع التشخيص أو وصف العلاج المناسب لحالتك الشخصية. وفي الحالات المستعجلة، اتصل "
     "<strong>بمستعجلات المستشفيات</strong> أو بالرقم <strong>150</strong> (الوقاية المدنية).</p>"),
    ("<p>Le présent site est régi par le <strong>droit marocain</strong>. Tout litige relatif à son utilisation ou à son "
     "contenu relève de la compétence exclusive des <strong>tribunaux de Casablanca</strong>.</p>",
     "<p>يخضع هذا الموقع <strong>للقانون المغربي</strong>. ويعود الاختصاص الحصري في أي نزاع يتعلق باستعماله أو بمحتواه إلى "
     "<strong>محاكم الدار البيضاء</strong>.</p>"),
    ("<li><strong>Conception et développement :</strong> Dr Rita Bentahila</li>",
     "<li><strong>التصميم والتطوير:</strong> الدكتورة غيثة بنتهيلة</li>"),
    ("<li><strong>Photographies :</strong> Freepik, Unsplash et licences propriétaires</li>",
     "<li><strong>الصور:</strong> <bdi>Freepik</bdi>، <bdi>Unsplash</bdi>، إضافة إلى تراخيص خاصة</li>"),
    (f"<p>Pour toute question relative aux mentions légales ou à l'utilisation du site, vous pouvez écrire à {MAIL}.</p>",
     f"<p>لأي سؤال يتعلق بالإشعارات القانونية أو باستعمال الموقع، يمكنك الكتابة إلى {MAIL}.</p>"),
    ("<p>Dernière mise à jour : 5 décembre 2026.</p>", "<p>آخر تحديث: 5 دجنبر 2026.</p>"),
]

D = {
    "Informations légales": "معلومات قانونية",
    "Éditeur du site": "ناشر الموقع",
    "Profession médicale réglementée": "مهنة طبية منظَّمة",
    "Hébergement du site": "استضافة الموقع",
    "Propriété intellectuelle": "الملكية الفكرية",
    "Limitation de responsabilité": "حدود المسؤولية",
    "Droit applicable et juridiction": "القانون المطبَّق والاختصاص القضائي",
    "Crédits": "الاعتمادات",
    "Contact": "الاتصال",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", NOM],
         permis=("secretariat.drbentahila@gmail.com",),
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
