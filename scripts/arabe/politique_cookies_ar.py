#!/usr/bin/env python3
"""Page arabe « Politique cookies » (ar/politique-cookies.html).

Usage : python3 scripts/arabe/politique_cookies_ar.py && python3 scripts/arabe/langue.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from communs_pages import ETIQUETTES, FRAGMENTS_GUIDE, GABARIT, GUIDE  # noqa: E402
from moteur import page  # noqa: E402

SLUG = "politique-cookies"
DATE = "2026-12-05"
NOM = "سياسة ملفات تعريف الارتباط"
TITRE = f"{NOM} | د. غيثة بنتهيلة"
DESCRIPTION = ("سياسة ملفات تعريف الارتباط في الموقع: لا ملفات لقياس عدد الزوار ولا للإشهار. وحدها خرائط Google Maps في "
               "صفحة الاتصال قد تضع ملفات تعريف ارتباط.")
SITE = "<span class=nw><bdi>drbentahila-oncologue.ma</bdi></span>"
MAIL = '<a href="mailto:secretariat.drbentahila@gmail.com">secretariat.drbentahila@gmail.com</a>'

T = [
    ('<nav class="breadcrumb"><a href="/">Accueil</a> › Politique cookies</nav>',
     f'<nav class="breadcrumb"><a href="/">الرئيسية</a> › {NOM}</nav>'),
    ('<h1 class="pg-h1">Politique cookies</h1>', f'<h1 class="pg-h1">{NOM}</h1>'),
    ('<span class="eyebrow">Cookies &amp; traceurs</span>', '<span class="eyebrow">ملفات تعريف الارتباط وأدوات التتبّع</span>'),
    ("<p class=\"pg-lead\">Politique cookies du site : aucun cookie de mesure d'audience ni de publicité. Seules les cartes "
     "Google Maps de la page contact peuvent déposer des cookies.</p>",
     "<p class=\"pg-lead\">سياسة ملفات تعريف الارتباط في الموقع: لا ملفات لقياس عدد الزوار ولا للإشهار. وحدها خرائط <span class=nw><bdi>Google Maps</bdi></span> "
     "في صفحة الاتصال قد تضع ملفات تعريف ارتباط.</p>"),
    ("<p class=\"cp-intro\">Cette page explique l'usage des cookies sur <strong>drbentahila-oncologue.ma</strong>, "
     "conformément à la <strong>loi marocaine 09-08</strong> et aux bonnes pratiques européennes (RGPD). <strong>Ce site ne "
     "dépose aucun cookie de mesure d'audience, publicitaire ou de profilage</strong>, et n'utilise aucun outil de "
     "statistiques.</p>",
     f"<p class=\"cp-intro\">تشرح هذه الصفحة استعمال ملفات تعريف الارتباط في موقع <strong>{SITE}</strong>، طبقًا "
     "<strong>للقانون المغربي رقم 09-08</strong> وللممارسات الأوروبية الجيدة (اللائحة العامة لحماية البيانات، "
     "<bdi>RGPD</bdi>). <strong>هذا الموقع لا يضع أي ملفات تعريف ارتباط لقياس عدد الزوار أو للإشهار أو لتحديد "
     "الملامح</strong>، ولا يستعمل أي أداة للإحصاء.</p>"),
    ("<h2><span class=nw>Qu'est-ce</span> qu'un cookie ?</h2>", "<h2>ما ملف تعريف الارتباط؟</h2>"),
    ("<p>Le site <strong>drbentahila-oncologue.ma</strong> ne dépose <strong>aucun cookie</strong> lors de votre navigation : "
     "pas de mesure d'audience, pas de publicité, pas de suivi. C'est pourquoi aucune bannière de consentement ne vous est "
     "présentée.</p>",
     f"<p>لا يضع موقع <strong>{SITE}</strong> <strong>أي ملف تعريف ارتباط</strong> خلال تصفحك: لا قياس لعدد الزوار، ولا "
     "إشهار، ولا تتبّع. ولهذا لا تظهر لك أي نافذة لطلب الموافقة.</p>"),
    ("<p>La page <a href=\"contact\">Contact</a> affiche deux cartes Google Maps pour vous aider à trouver les hôpitaux. "
     "Lorsque ces cartes s'affichent, <strong>Google</strong> peut déposer ses propres cookies, selon sa politique de "
     "confidentialité. Vous pouvez éviter ces cookies en utilisant les adresses écrites ou les liens « Itinéraire ».</p>",
     "<p>تعرض صفحة <a href=\"contact\">الاتصال</a> خريطتين من <span class=nw><bdi>Google Maps</bdi></span> لمساعدتك على الوصول إلى المستشفيات. وحين تظهر "
     "هاتان الخريطتان، قد تضع شركة <strong><bdi>Google</bdi></strong> ملفات تعريف الارتباط الخاصة بها، وفق سياسة الخصوصية "
     "الخاصة بها. ويمكنك تجنّب هذه الملفات باستعمال العناوين المكتوبة أو روابط «الاتجاهات».</p>"),
    ("<h3>Cartes Google Maps de la page contact</h3>", "<h3>خرائط <span class=nw><bdi>Google Maps</bdi></span> في صفحة الاتصال</h3>"),
    ("<li><strong>Chrome :</strong> Paramètres → Confidentialité et sécurité → Cookies</li>",
     "<li><strong><bdi>Chrome</bdi>:</strong> الإعدادات ← الخصوصية والأمان ← ملفات تعريف الارتباط</li>"),
    ("<li><strong>Firefox :</strong> Paramètres → Vie privée et sécurité → Cookies</li>",
     "<li><strong><bdi>Firefox</bdi>:</strong> الإعدادات ← الخصوصية والأمان ← ملفات تعريف الارتباط</li>"),
    ("<li><strong>Safari :</strong> Préférences → Confidentialité → Cookies</li>",
     "<li><strong><bdi>Safari</bdi>:</strong> التفضيلات ← الخصوصية ← ملفات تعريف الارتباط</li>"),
    ("<li><strong>Edge :</strong> Paramètres → Cookies et autorisations de site</li>",
     "<li><strong><bdi>Edge</bdi>:</strong> الإعدادات ← ملفات تعريف الارتباط وأذونات المواقع</li>"),
    ("<p>Vous pouvez configurer votre navigateur pour bloquer tous les cookies, y compris ceux de services tiers comme "
     "Google Maps :</p>",
     "<p>يمكنك ضبط متصفحك لحظر جميع ملفات تعريف الارتباط، بما فيها تلك التابعة لخدمات خارجية مثل <span class=nw><bdi>Google Maps</bdi></span>:</p>"),
    ("<p>Aucun cookie publicitaire, aucun cookie de réseau social et aucun cookie de profilage n'est déposé par ce site. "
     "Seules les cartes Google Maps de la page contact peuvent entraîner des cookies de Google.</p>",
     "<p>لا يضع هذا الموقع أي ملفات تعريف ارتباط إشهارية، ولا ملفات تابعة لشبكات التواصل الاجتماعي، ولا ملفات لتحديد "
     "الملامح. وحدها خرائط <span class=nw><bdi>Google Maps</bdi></span> في صفحة الاتصال قد تؤدي إلى وضع ملفات تعريف ارتباط تابعة لشركة "
     "<bdi>Google</bdi>.</p>"),
    ("<p>Cette politique peut être modifiée à tout moment. La date de dernière mise à jour est indiquée ci-dessous. Pour "
     f"toute question, écrivez à {MAIL}.</p>",
     f"<p>يمكن تعديل هذه السياسة في أي وقت. ويُشار إلى تاريخ آخر تحديث أدناه. ولأي سؤال، اكتب إلى {MAIL}.</p>"),
    ("<p>Dernière mise à jour : 29 novembre 2026.</p>", "<p>آخر تحديث: 29 نونبر 2026.</p>"),
]

D = {
    "Un cookie est un petit fichier texte déposé sur votre appareil (ordinateur, tablette, smartphone) par le site que vous "
    "visitez. Il permet au site de mémoriser certaines informations pendant ou entre vos visites.":
        "ملف تعريف الارتباط ملف نصي صغير يضعه الموقع الذي تزوره على جهازك (حاسوب، أو لوحة إلكترونية، أو هاتف ذكي). ويتيح "
        "للموقع حفظ بعض المعلومات خلال زياراتك أو بينها.",
    "Cookies utilisés sur ce site": "ملفات تعريف الارتباط المستعملة في هذا الموقع",
    "Désactivation depuis votre navigateur": "التعطيل من متصفحك",
    "Cookies tiers": "ملفات تعريف الارتباط الخارجية",
    "Mise à jour": "التحديث",
}


if __name__ == "__main__":
    page(SLUG, T, D, TITRE, DESCRIPTION, DATE, ["الرئيسية", NOM],
         permis=("secretariat.drbentahila@gmail.com", "Google Maps"),
         optionnels={**GABARIT, **ETIQUETTES, **GUIDE}, fragments_opt=FRAGMENTS_GUIDE)
