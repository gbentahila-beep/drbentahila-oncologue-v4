#!/usr/bin/env python3
"""Relecture (06/12/2026) : harmonise les 5 pages arabes antérieures aux sessions (prix radiothérapie, prix chimiothérapie,
ganglion gonflé, alimentation, où se faire traiter) avec le reste du site arabe. Les titres et H1 validés ne changent pas.
S'applique aux pages publiées (ar/…) et à leurs sources (scripts/refonte/contenus/ar_….py). Idempotent."""
import glob

PAGES = ["radiotherapie-prix-maroc-casablanca", "prix-chimiotherapie-casablanca-maroc", "ganglion-gonfle-cancer-casablanca",
         "radiotherapie-alimentation-casablanca", "radiotherapie-ou-se-faire-traiter-casablanca"]
R = [
    # fonction du médecin, comme sur les 101 autres pages
    ("طبيبة اختصاصية في أمراض السرطان والعلاج بالأشعة)", "طبيبة الأورام والعلاج بالأشعة)"),
    ("طبيبة اختصاصية في أمراض السرطان والعلاج بالأشعة", "طبيبة اختصاصية في الأورام والعلاج بالأشعة"),
    ("طبيبة مختصة في علاج الأورام والعلاج بالأشعة", "طبيبة اختصاصية في الأورام والعلاج بالأشعة"),
    # nom français laissé dans le texte arabe
    ("(Hôpital Général de Casablanca، سيدي البرنوصي)", "(سيدي البرنوصي)"),
    # graphie du tanwin
    ("رأياً", "رأيًا"),
    # libellés de cartes et de boutons : titres réels des pages ciblées (« العلاج بالأشعة »)
    ("التعب خلال العلاج بالإشعاع<", "التعب خلال العلاج بالأشعة<"),
    ("سير حصة العلاج بالإشعاع<", "سير حصة العلاج بالأشعة<"),
    ("العلاج بالإشعاع — الدليل<", "العلاج بالأشعة: الدليل<"),
    ("الآثار الجانبية للعلاج بالإشعاع<", "الآثار الجانبية للعلاج بالأشعة<"),
    ("العلاج بالإشعاع مقابل الكيميائي<", "العلاج بالأشعة أم العلاج الكيميائي<"),
    ("العلاج بالإشعاع بعد الجراحة<", "العلاج بالأشعة بعد الجراحة<"),
    ("الخدمة خلال العلاج بالإشعاع<", "العمل خلال العلاج بالأشعة<"),
    ("الرأي الثاني للسرطان بالمغرب<", "الرأي الطبي الثاني في السرطان<"),
    ('rel-card-label">تقنية</span><span class="rel-card-title">العلاج الكيميائي — الدليل<',
     'rel-card-label">علاج</span><span class="rel-card-title">العلاج الكيميائي: الدليل<'),
    ("إمتى تستشير طبيب الأورام؟<", "متى تستشير طبيب الأورام؟<"),
    ('"name":"الماكلة في العلاج الإشعاعي"', '"name":"التغذية خلال العلاج بالأشعة"'),
    ("› الماكلة في العلاج الإشعاعي</nav>", "› التغذية خلال العلاج بالأشعة</nav>"),
    ("كـ<strong>مرض مزمن", "ك<strong>مرض مزمن"),
    ("بالسرطان كـمرض مزمن", "بالسرطان كمرض مزمن"),
    ("بمرضك كـمرض مزمن", "بمرضك كمرض مزمن"),
    ("والاعتراف بـ<strong>المرض", "والاعتراف ب<strong>المرض"),
    ("نقص الوزن غير المفسر<", "فقدان الوزن غير المبرَّر<"),
    ("سرطانات ORL و الغدة الدرقية<", "سرطانات الأنف والأذن والحنجرة والغدة الدرقية<"),
    ("طلب رأي طبي ثاني<", "طلب رأي طبي ثانٍ<"),
    ("الثدي، الأنف والحنجرة، ", "الثدي، الأنف والأذن والحنجرة، "),
    ('alt="غدة ليمفاوية منتفخة: علامات الإنذار و التقييم بالدار البيضاء عند د.',
     'alt="العقدة اللمفاوية المنتفخة: علامات الإنذار والفحوصات بالدار البيضاء لدى د.'),
    # titre du bloc « pages liées », comme sur les autres pages
    (">مزيد من المعلومات — صفحات ذات صلة<", ">لمزيد من المعلومات<"),
    # mot et grammaire
    ("لائحة غير حصرية", "قائمة غير حصرية"),
    ("انظر <a href=/ar/patients-internationaux>المرضى الدوليون</a>",
     "انظر صفحة <a href=/ar/patients-internationaux>المرضى الدوليين</a>"),
    ("انظر <a href=patients-internationaux>المرضى الدوليون</a>",
     "انظر صفحة <a href=patients-internationaux>المرضى الدوليين</a>"),
]
# Par page : texte de l'image principale (resté « التعب خلال العلاج الإشعاعي » sur 4 pages) et texte de l'image
# de partage (og:image:alt), en arabe standard
VIEUX_ALT = 'alt="التعب خلال العلاج الإشعاعي: نصائح عملية للمرضى"'
PAR_PAGE = {
    "radiotherapie-prix-maroc-casablanca": "تكلفة العلاج بالأشعة بالمغرب",
    "prix-chimiotherapie-casablanca-maroc": "تكلفة العلاج الكيميائي بالمغرب",
    "radiotherapie-alimentation-casablanca": "التغذية خلال العلاج بالأشعة",
    "radiotherapie-ou-se-faire-traiter-casablanca": "أين تتلقى العلاج بالدار البيضاء",
    "ganglion-gonfle-cancer-casablanca": "العقدة اللمفاوية المنتفخة: علامات الإنذار والفحوصات بالدار البيضاء",
}
import re  # noqa: E402
for slug, alt in PAR_PAGE.items():
    f = f"ar/{slug}.html"
    s = open(f, encoding="utf-8").read()
    n = s.replace(VIEUX_ALT, f'alt="{alt}"')
    n = re.sub(r'<meta content=(?:"[^"]*"|[^\s>]+) property=og:image:alt>',
               lambda m: f'<meta content="{alt}" property=og:image:alt>', n)
    if n != s:
        open(f, "w", encoding="utf-8").write(n)
        print("modifié", f)

fichiers = [f"ar/{p}.html" for p in PAGES] + glob.glob("scripts/refonte/contenus/ar_*.py")
for f in fichiers:
    s = open(f, encoding="utf-8").read()
    n = s
    for a, b in R:
        n = n.replace(a, b)
        if a.endswith("<"):  # dans les sources Python, le libellé peut être suivi d'un guillemet
            n = n.replace(a[:-1] + '"', b[:-1] + '"').replace(a[:-1] + "'", b[:-1] + "'")
    if n != s:
        open(f, "w", encoding="utf-8").write(n)
        print("modifié", f)
