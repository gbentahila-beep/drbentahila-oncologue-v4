"""Étape 57 — page arabe « فين تعالج بالدار البيضاء » (où se faire traiter) : recherches locales en arabe.

Search Console (90 jours au 12/12/2026), page ar/radiotherapie-ou-se-faire-traiter-casablanca :
  - « أحسن مستشفى خاص في الدار البيضاء » : 27 impressions, position 11,4, 0 clic ;
  - « مصحة العلاج الدار البيضاء » : 18 impressions, position 9,2 ;
  - « حجز موعد مستشفى الشيخ زايد بالدار البيضاء » : 11 impressions, position 8,5.
Ajouts : deux questions de FAQ (page et données structurées), sans classement ni comparaison (même principe que
p56) ; titre H1 sans espace avant « : » (typographie arabe) ; dates. La page française n'a pas ces deux questions :
écart déclaré dans scripts/arabe/audit.py (FAQ_EN_PLUS).

Usage : python3 scripts/seo/contenu/p57_ar_ou_se_faire_traiter_hopital_prive.py && python3 scripts/arabe/audit.py
"""
import html
import re
import sys

sys.path.insert(0, "scripts/design")
from outils_pages import ecrire, faq, lire, remplacer  # noqa: E402

F = "ar/radiotherapie-ou-se-faire-traiter-casablanca.html"
SLUG = "radiotherapie-ou-se-faire-traiter-casablanca"
DATE = "2026-12-13"
TEL = "<span dir=ltr>+212 7 82 42 68 08</span>"  # numéro isolé de gauche à droite (comme scripts/arabe/moteur.py)

HOPITAL_PRIVE = (
    "ما هو أحسن مستشفى خاص أو مصحة لعلاج السرطان في الدار البيضاء؟",
    "لا يوجد ترتيب رسمي للمستشفيات والمصحات. اختر المؤسسة التي يتوفر فيها طبيب أورام ذو خبرة في نوع السرطان "
    "لديك، وتقنيات حديثة للعلاج بالأشعة (<bdi>IMRT</bdi>، <bdi>VMAT</bdi>، <bdi>IGRT</bdi>)، ومسار علاجي منسّق، "
    "وتكون متعاقدة مع صندوقك وقريبة من سكنك. وتستقبل الدكتورة غيثة بنتهيلة في مؤسستين بالدار البيضاء: المستشفى "
    "الجامعي الدولي الشيخ خليفة بن زايد (الحي الحسني) والمستشفى العام بالدار البيضاء (سيدي البرنوصي).",
)
RENDEZ_VOUS = (
    "كيف أحجز موعدًا مع الدكتورة بنتهيلة في مستشفى الشيخ خليفة بالدار البيضاء؟",
    f"اتصل بالكتابة عبر الهاتف أو واتساب على الرقم {TEL}، أو اطلب موعدًا عبر "
    '<a href="/ar/contact">استمارة الاتصال</a>. وتقترح عليك الكتابة تاريخًا في المستشفى الجامعي الدولي الشيخ '
    "خليفة بن زايد (الحي الحسني). ويمكنك أيضًا الاستشارة في المستشفى العام بالدار البيضاء (سيدي البرنوصي) إذا كان "
    "أقرب إليك.",
)

s = lire(F)

# 1. FAQ : questions existantes (page), puis les deux nouvelles après les questions voisines
m = re.search(r'<h2 id="faq">.*?<div class="faq-mini"><div class="acc-list">(.*?)</div></div>', s, re.S)
assert m, "FAQ"
paires = re.findall(r'<details class="acc-it"(?: open="")?><summary>(.*?)</summary><div class="acc-body">(.*?)</div>'
                    r'</details>', m.group(1), re.S)
assert len(paires) == 5, len(paires)
questions = [html.unescape(q) for q, _ in paires]
i = questions.index("ما هو أفضل مكان لعلاج السرطان في المغرب؟")
paires.insert(i + 1, HOPITAL_PRIVE)
j = [html.unescape(q) for q, _ in paires].index("أين تستقبل الدكتورة غيثة بنتهيلة؟")
paires.insert(j + 1, RENDEZ_VOUS)
s = faq(s, "faq", paires)

# 2. Titre H1 (et nom de la page dans les données structurées) : pas d'espace avant « : » en arabe
s = remplacer(s, "فين تعالج بالدار البيضاء : كيفاش", "فين تعالج بالدار البيضاء: كيفاش")
s = remplacer(s, "فين تعالج بالدار البيضاء : كيفاش", "فين تعالج بالدار البيضاء: كيفاش")

# 3. Dates
s = remplacer(s, "آخر تحديث: نونبر 2026", "آخر تحديث: دجنبر 2026")
s, n = re.subn(r'"dateModified":"\d{4}-\d{2}-\d{2}"', f'"dateModified":"{DATE}"', s)
assert n == 1, "dateModified"
ecrire(F, s)

sm = lire("sitemap.xml")
sm, n = re.subn(r"(<loc>https://drbentahila-oncologue\.ma/ar/" + SLUG + r"</loc>\s*<lastmod>)\d{4}-\d{2}-\d{2}",
                r"\g<1>" + DATE, sm)
assert n == 1, "lastmod"
ecrire("sitemap.xml", sm)
print("ok", F)
