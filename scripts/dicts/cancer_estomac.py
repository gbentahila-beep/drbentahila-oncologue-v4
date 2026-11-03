"""Dict cancer estomac. Ordre composé→simple, pluriels AVANT singuliers."""

DICT = [
    # Phrases composées (anatomie + procédures + types)
    ("adénocarcinome gastrique", "سرطان غدي معدي"),
    ("Adénocarcinome gastrique", "سرطان غدي معدي"),
    ("gastrectomie partielle distale", "استئصال جزئي بعيد للمعدة"),
    ("gastrectomie totale", "استئصال كامل للمعدة"),
    ("gastrectomie partielle", "استئصال جزئي للمعدة"),
    ("curage ganglionnaire", "استئصال العقد اللمفية"),
    ("syndrome de dumping", "متلازمة الإغراق"),
    ("instabilité microsatellitaire", "عدم استقرار الأقمار الصناعية الصغيرة"),
    ("cœlioscopie exploratrice", "التنظير الاستكشافي"),
    ("Cœlioscopie exploratrice", "التنظير الاستكشافي"),
    ("écho-endoscopie", "التنظير بالموجات"),
    ("Écho-endoscopie", "التنظير بالموجات"),
    ("type intestinal", "النوع المعوي"),
    ("type diffus", "النوع المنتشر"),
    ("tumeur stromale", "الورم اللحمي"),
    ("thérapie ciblée", "علاج موجه"),
    # Simples — pluriels avant singuliers
    ("gastrectomies", "استئصالات المعدة"),
    ("gastrectomie", "استئصال المعدة"),
    ("adénocarcinomes", "سرطانات غدية"),
    ("adénocarcinome", "سرطان غدي"),
    ("gastroscopie", "التنظير المعدي"),
    ("Gastroscopie", "التنظير المعدي"),
    ("hématémèse", "قيء دموي"),
    ("malaises", "توعك"),
    ("palpitations", "خفقان"),
    ("périopératoire", "قبل وبعد الجراحة"),
    ("exploratrice", "استكشافية"),
    ("partielle", "جزئي"),
    ("totale", "كامل"),
    ("distale", "بعيد"),
    ("gastrique", "معدي"),
    # Anatomie
    ("épigastre", "الشرسوف"),
    ("péritoine", "الصفاق"),
    ("cardia", "الفؤاد"),
    ("fundus", "القاع"),
    ("pylore", "البواب"),
    ("antre", "الغار"),
    # méléna : à laisser en latin (terme médical reconnu sur CR)
    # Helicobacter pylori : nom propre bactérie, garder en latin
    # HER2 / MSI / MMR / Lauren / MALT / GIST / IMC : marqueurs/acronymes, garder
    # corps (anatomie estomac) — risqué car polysémique, traiter via composé seulement
    ("curage", "استئصال العقد"),
    ("ganglionnaire", "للعقد اللمفية"),
]
