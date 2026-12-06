"""Sujet médical (schema.org « about ») des pages médicales sans entité dédiée.

Une seule source pour le français et l'arabe : ajouter_sujets() l'écrit dans les pages FR
(et dans les 5 anciennes pages arabes conservées telles quelles), traduire_sujet() sert au
moteur pour les pages arabes générées.
"""
C = lambda fr, ar, code=None: ("MedicalCondition", fr, ar, code)
S = lambda fr, ar: ("MedicalSignOrSymptom", fr, ar, None)
T = lambda fr, ar: ("MedicalTherapy", fr, ar, None)
R = lambda fr, ar: ("RadiationTherapy", fr, ar, None)
RADIO = R("Radiothérapie", "العلاج بالأشعة")
CHIMIO = T("Chimiothérapie", "العلاج الكيميائي")
SUJETS = {
    "cancer-prostate-symptomes-casablanca": [C("Cancer de la prostate", "سرطان البروستاتا", "C61")],
    "depistage-cancer-sein-casablanca": [C("Cancer du sein", "سرطان الثدي", "C50")],
    "symptomes-cancer-sein-casablanca": [C("Cancer du sein", "سرطان الثدي", "C50")],
    "symptomes-cancer-poumon-casablanca": [C("Cancer du poumon", "سرطان الرئة", "C34")],
    "prevention-cancer-casablanca": [C("Cancer", "السرطان")],
    "traitements-cancer-casablanca": [C("Cancer", "السرطان")],
    "douleur-thoracique-oncologue-casablanca": [S("Douleur thoracique", "ألم الصدر")],
    "toux-persistante-cancer-casablanca": [S("Toux persistante", "السعال المستمر")],
    "perte-poids-cancer-casablanca": [S("Perte de poids inexpliquée", "فقدان الوزن غير المبرَّر")],
    "essoufflement-fatigue-cancer-casablanca": [S("Essoufflement", "ضيق التنفس"), S("Fatigue", "التعب")],
    "ganglion-gonfle-cancer-casablanca": [S("Ganglion lymphatique gonflé (adénopathie)", "تضخّم الغدد الليمفاوية")],
    "effets-secondaires-chimiotherapie-casablanca": [CHIMIO],
    "prix-chimiotherapie-casablanca-maroc": [CHIMIO],
    "travailler-pendant-chimiotherapie-casablanca": [CHIMIO],
    "effets-secondaires-radiotherapie-casablanca": [RADIO],
    "radiotherapie-cancer-casablanca": [RADIO],
    "radiotherapie-alimentation-casablanca": [RADIO],
    "radiotherapie-prix-maroc-casablanca": [RADIO],
    "travailler-pendant-radiotherapie-casablanca": [RADIO],
    "fatigue-radiotherapie-conseils-casablanca": [RADIO, S("Fatigue", "التعب")],
    "radiotherapie-apres-chirurgie-casablanca": [R("Radiothérapie après chirurgie", "العلاج بالأشعة بعد الجراحة")],
    "radiotherapie-deroulement-seance-casablanca": [R("Radiothérapie externe", "العلاج بالأشعة الخارجي")],
    "radiotherapie-vs-chimiotherapie-casablanca": [RADIO, CHIMIO],
    "traitements-medicaux-cancer-casablanca": [CHIMIO, T("Immunothérapie", "العلاج المناعي"),
                                              T("Hormonothérapie", "العلاج الهرموني"),
                                              T("Thérapies ciblées", "العلاجات الموجّهة")],
}
AR = {fr: ar for v in SUJETS.values() for _, fr, ar, _ in v}


def noeud(t, nom, code):
    n = {"@type": t, "name": nom}
    if code:
        n["code"] = {"@type": "MedicalCode", "codingSystem": "ICD-10", "codeValue": code}
    return n


def sujet(slug, ar=False):
    v = [noeud(t, a if ar else f, c) for t, f, a, c in SUJETS[slug]]
    return v[0] if len(v) == 1 else v


def traduire_sujet(about):
    """Pages arabes générées : traduit le sujet copié de la page française."""
    if isinstance(about, list):
        return [traduire_sujet(a) for a in about]
    if isinstance(about, dict) and "@id" not in about and about.get("name") in AR:
        return dict(about, name=AR[about["name"]])
    return about


def ajouter_sujets(fichiers):
    import json, re
    rx = re.compile(r'(<script type="?application/ld\+json"?>)(.*?)(</script>)', re.S)
    for f in fichiers:
        ar = f.startswith("ar/")
        slug = f.removeprefix("ar/")[:-5]
        if slug not in SUJETS:
            continue
        s = open(f, encoding="utf-8").read()
        def fix(m):
            j = json.loads(m.group(2))
            for n in j.get("@graph", []):
                if str(n.get("@id", "")).endswith("#webpage") and "about" not in n:
                    items = list(n.items())
                    k = [a for a, _ in items].index("breadcrumb") if "breadcrumb" in n else len(items)
                    items.insert(k, ("about", sujet(slug, ar)))
                    n.clear(); n.update(items)
            return m.group(1) + json.dumps(j, ensure_ascii=False, separators=(",", ":")) + m.group(3)
        s2 = rx.sub(fix, s, count=1)
        if s2 != s:
            open(f, "w", encoding="utf-8").write(s2)


if __name__ == "__main__":
    import glob
    ajouter_sujets(sorted(glob.glob("*.html")) + [f"ar/{s}.html" for s in (
        "prix-chimiotherapie-casablanca-maroc", "radiotherapie-alimentation-casablanca",
        "radiotherapie-prix-maroc-casablanca", "ganglion-gonfle-cancer-casablanca")])
    print(f"{len(SUJETS)} sujets médicaux vérifiés")
