#!/usr/bin/env python3
"""Page d'erreur arabe (ar/404.html), servie par Netlify pour toute adresse /ar/… introuvable (règle dans _redirects).

Page autonome, sans menu ni données structurées, comme 404.html : construite par remplacements stricts sur la page
française. Usage : python3 scripts/arabe/page_404_ar.py
"""
import re

R = [
    ('<html lang="fr">', '<html dir="rtl" lang="ar">'),
    ("<title>Page introuvable | Dr Rita Bentahila</title>", "<title>الصفحة غير موجودة | د. غيثة بنتهيلة</title>"),
    ("content=\"La page demandée est introuvable. Retournez à l'accueil du site du Dr Rita Bentahila, oncologue "
     "radiothérapeute à Casablanca.\"",
     'content="الصفحة المطلوبة غير موجودة. عُد إلى الصفحة الرئيسية لموقع الدكتورة غيثة بنتهيلة، طبيبة الأورام والعلاج '
     'بالأشعة بالدار البيضاء."'),
    ("<link rel=preload href=/fonts/PlusJakartaSans-latin-800.woff2 as=font type=font/woff2 crossorigin>",
     "<link rel=preload href=/fonts/Cairo-arabic-695c59aa.woff2 as=font type=font/woff2 crossorigin>"),
    ("<a class=nav-logo href=/>", "<a class=nav-logo href=/ar/>"),
    ("<div class=nav-logo-t1>Dr Rita Bentahila</div><div class=nav-logo-t2>Oncologue-Radiothérapeute</div>",
     "<div class=nav-logo-t1>د. غيثة بنتهيلة</div><div class=nav-logo-t2>طبيبة اختصاصية في الأورام والعلاج بالأشعة</div>"),
    ("<h1 id=t404>Page introuvable</h1>", "<h1 id=t404>الصفحة غير موجودة</h1>"),
    ("<p>La page que vous recherchez n'existe pas ou a été déplacée. Pour toute information médicale, nous vous invitons à "
     "revenir à l'accueil ou à nous contacter directement.</p>",
     "<p>الصفحة التي تبحث عنها غير موجودة أو نُقلت إلى عنوان آخر. ولأي معلومة طبية، ندعوك إلى العودة إلى الصفحة الرئيسية "
     "أو التواصل معنا مباشرة.</p>"),
    ("<a class=\"btn btn-p\" href=/>Retour à l'accueil</a>", '<a class="btn btn-p" href=/ar/>العودة إلى الصفحة الرئيسية</a>'),
    ("<a class=\"btn btn-o\" href=/contact>Nous contacter</a>", '<a class="btn btn-o" href=/ar/contact>تواصل معنا</a>'),
    ('aria-label="Pages utiles"', 'aria-label="صفحات مفيدة"'),
    ("<a class=rel-card href=/cancers-casablanca><span class=rel-card-label>Cancers</span><span class=rel-card-title>"
     "Cancers pris en charge</span></a>",
     "<a class=rel-card href=/ar/cancers-casablanca><span class=rel-card-label>السرطانات</span><span class=rel-card-title>"
     "السرطانات التي نتكفّل بها</span></a>"),
    ("<a class=rel-card href=/traitements-cancer-casablanca><span class=rel-card-label>Traitements</span>"
     "<span class=rel-card-title>Les traitements du cancer</span></a>",
     "<a class=rel-card href=/ar/traitements-cancer-casablanca><span class=rel-card-label>العلاجات</span>"
     "<span class=rel-card-title>علاجات السرطان</span></a>"),
    ("<a class=rel-card href=/articles-cancer-casablanca><span class=rel-card-label>Guides</span><span "
     "class=rel-card-title>Guides patients</span></a>",
     "<a class=rel-card href=/ar/articles-cancer-casablanca><span class=rel-card-label>أدلة</span><span "
     "class=rel-card-title>أدلة المرضى</span></a>"),
    ("<a class=rel-card href=/faq-casablanca><span class=rel-card-label>FAQ</span><span class=rel-card-title>Questions "
     "fréquentes</span></a>",
     "<a class=rel-card href=/ar/faq-casablanca><span class=rel-card-label>أسئلة</span><span class=rel-card-title>"
     "الأسئلة الشائعة</span></a>"),
    ("<footer class=p404-pied>© Dr Rita Bentahila · <a href=/>drbentahila-oncologue.ma</a></footer>",
     "<footer class=p404-pied>© د. غيثة بنتهيلة · <a href=/ar/><bdi>drbentahila-oncologue.ma</bdi></a></footer>"),
]

s = open("404.html", encoding="utf-8").read().replace("\xa0", " ")
for a, b in R:
    assert s.count(a) == 1, ("introuvable", a[:80])
    s = s.replace(a, b)
texte = re.sub(r"<(style|script)[^>]*>.*?</\1>|<[^>]+>|<bdi>.*?</bdi>", " ", s.split("<body>")[1], flags=re.S)
reste = [m for m in re.findall(r"[A-Za-zÀ-ÿ]{3,}", texte) if m not in ("drbentahila", "oncologue")]
assert not reste, reste
open("ar/404.html", "w", encoding="utf-8").write(s)
print("ar/404.html écrit")
