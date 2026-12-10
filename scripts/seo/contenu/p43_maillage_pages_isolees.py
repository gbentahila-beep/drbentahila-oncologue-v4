"""Maillage des pages peu liées (audit SEO technique, décembre 2026), FR + AR.

Constat : les blocs « Approfondir — pages liées » renvoyaient presque tous vers les mêmes pages générales
(radiothérapie externe, chimiothérapie, effets secondaires, SBRT, immunothérapie…), qui recevaient 45 à 60 liens,
alors qu'une trentaine de pages spécialisées n'en recevaient que 2 à 5.

Ce script remplace, dans le bloc « pages liées », au plus 2 cartes générales par des pages sœurs peu liées
(même famille : ORL, poumon, digestif, métastases, radiothérapie…). Le nombre de cartes ne change pas, et une carte n'est remplacée que si la page cite déjà
cette page générale dans son texte : aucune page ne perd de lien.
Le même remplacement est fait sur la version arabe de chaque page. Aucun texte n'est modifié.

Usage : python3 scripts/seo/contenu/p43_maillage_pages_isolees.py [--dry]
"""
import collections
import glob
import re
import sys

DRY = "--dry" in sys.argv

# cible : (étiquette FR, titre FR, étiquette AR, titre AR)
CIBLES = {
    "chimiotherapie-adjuvante-neoadjuvante-palliative": ("Traitement", "Chimiothérapie adjuvante, néoadjuvante ou palliative", "علاج", "العلاج الكيميائي المساعد والمُمهِّد والتلطيفي"),
    "apres-radiotherapie-casablanca": ("Article", "Après la radiothérapie", "مقال", "ما بعد العلاج بالأشعة"),
    "cancer-cavite-buccale-casablanca": ("Localisation", "Cancer de la cavité buccale", "الموضع", "سرطان تجويف الفم"),
    "cancer-poumon-sclc-casablanca": ("Sous-type", "Cancer du poumon à petites cellules", "نوع فرعي", "سرطان الرئة صغير الخلايا"),
    "cancer-poumon-nsclc-casablanca": ("Sous-type", "Cancer du poumon non à petites cellules", "نوع فرعي", "سرطان الرئة غير صغير الخلايا"),
    "cancer-testicule-casablanca": ("Localisation", "Cancer du testicule", "الموضع", "سرطان الخصية"),
    "cancers-plus-frequents-maroc": ("Article", "Les cancers les plus fréquents au Maroc", "مقال", "السرطانات الأكثر شيوعًا في المغرب"),
    "metastases-pulmonaires-casablanca": ("Localisation", "Métastases pulmonaires", "الموضع", "النقائل الرئوية"),
    "radiotherapie-palliative-casablanca": ("Traitement", "Radiothérapie palliative", "علاج", "العلاج بالأشعة التلطيفي"),
    "cancer-nasopharynx-casablanca": ("Localisation", "Cancer du cavum (nasopharynx)", "الموضع", "سرطان البلعوم الأنفي (الكافوم)"),
    "cancer-oesophage-casablanca": ("Localisation", "Cancer de l'œsophage", "الموضع", "سرطان المريء"),
    "cancer-pancreas-casablanca": ("Localisation", "Cancer du pancréas", "الموضع", "سرطان البنكرياس"),
    "cancer-thyroide-casablanca": ("Localisation", "Cancer de la thyroïde", "الموضع", "سرطان الغدة الدرقية"),
    "cancer-vagin-casablanca": ("Localisation", "Cancer du vagin", "الموضع", "سرطان المهبل"),
    "cancer-vulve-casablanca": ("Localisation", "Cancer de la vulve", "الموضع", "سرطان الفرج"),
    "chondrosarcome-casablanca": ("Sous-type", "Chondrosarcome", "نوع فرعي", "الساركوما الغضروفية"),
    "craniopharyngiome-casablanca": ("Tumeur", "Craniopharyngiome", "ورم", "الورم القحفي البلعومي"),
    "dose-radiotherapie-gray-seances": ("Article", "Dose de radiothérapie : le Gray et les séances", "مقال", "جرعة العلاج بالأشعة وعدد الجلسات"),
    "douleur-thoracique-oncologue-casablanca": ("Article", "Douleur thoracique", "مقال", "ألم الصدر"),
    "gliomes-bas-grade-casablanca": ("Tumeur", "Gliomes de bas grade", "ورم", "الأورام الدبقية منخفضة الدرجة"),
    "radiotherapie-ou-se-faire-traiter-casablanca": ("Guide", "Où se faire traiter à Casablanca", "دليل", "فين تعالج بالدار البيضاء"),
    "adenome-hypophyse-casablanca": ("Tumeur", "Adénome de l'hypophyse", "ورم", "الورم الغدي النخامي"),
    "cancer-estomac-casablanca": ("Localisation", "Cancer de l'estomac", "الموضع", "سرطان المعدة"),
    "cancer-larynx-casablanca": ("Localisation", "Cancer du larynx", "الموضع", "سرطان الحنجرة"),
    "cancer-oropharynx-casablanca": ("Localisation", "Cancer de l'oropharynx", "الموضع", "سرطان البلعوم الفموي"),
    "sarcome-uterin-casablanca": ("Sous-type", "Sarcome utérin", "نوع فرعي", "ساركوما الرحم"),
    "schwannome-casablanca": ("Tumeur", "Schwannome", "ورم", "الورم الشفاني"),
    "cancers-digestifs-traitement-maroc-afrique": ("Cancer", "Cancers digestifs — venir de l'étranger", "السرطان", "السرطانات الهضمية: القدوم من الخارج"),
    "cancers-gynecologiques-traitement-maroc-afrique": ("Cancer", "Cancers gynécologiques — venir de l'étranger", "السرطان", "السرطانات النسائية: القدوم من الخارج"),
    "traitement-cancer-sein-maroc-patientes-afrique": ("Cancer", "Cancer du sein — venir de l'étranger", "السرطان", "سرطان الثدي: القدوم من الخارج"),
}

# Familles : une page reçoit des cartes vers les pages peu liées de sa ou ses familles
FAMILLES = {
    "orl": ["cancer-cavite-buccale-casablanca", "cancer-larynx-casablanca", "cancer-nasopharynx-casablanca",
            "cancer-oropharynx-casablanca", "cancer-thyroide-casablanca"],
    "poumon": ["cancer-poumon-nsclc-casablanca", "cancer-poumon-sclc-casablanca", "symptomes-cancer-poumon-casablanca",
               "douleur-thoracique-oncologue-casablanca", "essoufflement-fatigue-cancer-casablanca",
               "metastases-pulmonaires-casablanca", "perte-poids-cancer-casablanca"],
    "uro": ["cancer-prostate-casablanca", "cancer-prostate-symptomes-casablanca", "cancer-vessie-casablanca",
            "cancer-rein-casablanca", "cancer-testicule-casablanca"],
    "gyneco": ["cancer-col-uterus-casablanca", "cancer-endometre-casablanca", "cancer-ovaire-casablanca",
               "cancer-vagin-casablanca", "cancer-vulve-casablanca", "sarcome-uterin-casablanca",
               "curietherapie-gynecologique-casablanca", "cancers-gynecologiques-traitement-maroc-afrique"],
    "digestif": ["cancer-colon-casablanca", "cancer-rectum-casablanca", "cancer-estomac-casablanca", "cancer-foie-casablanca",
                 "cancer-pancreas-casablanca", "cancer-oesophage-casablanca", "cancers-digestifs-traitement-maroc-afrique"],
    "neuro": ["glioblastome-casablanca", "gliomes-bas-grade-casablanca", "meningiome-casablanca", "schwannome-casablanca",
              "adenome-hypophyse-casablanca", "craniopharyngiome-casablanca", "metastases-cerebrales-casablanca"],
    "sarcome": ["chondrosarcome-casablanca", "osteosarcome-casablanca", "liposarcome-casablanca", "sarcome-ewing-casablanca",
                "sarcome-uterin-casablanca"],
    "metastases": ["metastases-cerebrales-casablanca", "metastases-osseuses-casablanca", "metastases-vertebrales-casablanca",
                   "metastases-pulmonaires-casablanca", "oligometastases-casablanca", "radiotherapie-palliative-casablanca"],
    "radiotherapie": ["radiotherapie-externe-casablanca", "radiotherapie-igrt-casablanca", "radiotherapie-stereotaxique-sbrt-casablanca",
                      "radiotherapie-deroulement-seance-casablanca", "dose-radiotherapie-gray-seances",
                      "effets-secondaires-radiotherapie-casablanca", "fatigue-radiotherapie-conseils-casablanca",
                      "apres-radiotherapie-casablanca", "travailler-pendant-radiotherapie-casablanca",
                      "radiotherapie-palliative-casablanca", "radiotherapie-apres-chirurgie-casablanca",
                      "radiotherapie-ou-se-faire-traiter-casablanca", "radiotherapie-prix-maroc-casablanca",
                      "curietherapie-casablanca"],
    "chimio": ["chimiotherapie-casablanca", "chimiotherapie-adjuvante-neoadjuvante-palliative",
               "effets-secondaires-chimiotherapie-casablanca", "travailler-pendant-chimiotherapie-casablanca",
               "prix-chimiotherapie-casablanca-maroc", "immunotherapie-casablanca", "therapies-ciblees-casablanca",
               "hormonotherapie-casablanca", "cancer-sein-casablanca", "cancer-colon-casablanca", "cancer-rectum-casablanca",
               "cancer-ovaire-casablanca"],
    "sein": ["cancer-sein-casablanca", "symptomes-cancer-sein-casablanca", "depistage-cancer-sein-casablanca",
             "traitement-cancer-sein-maroc-patientes-afrique"],
    "general": ["cancers-plus-frequents-maroc", "prevention-cancer-casablanca", "quand-consulter-oncologue-casablanca",
                "depistage-cancer-sein-casablanca", "second-avis-cancer-maroc", "traitement-cancer-maroc"],
}
# Cartes générales remplaçables (pages déjà très liées, et présentes dans le menu)
GENERALES = ["radiotherapie-externe-casablanca", "effets-secondaires-radiotherapie-casablanca", "chimiotherapie-casablanca",
             "radiotherapie-stereotaxique-sbrt-casablanca", "immunotherapie-casablanca", "articles-cancer-casablanca",
             "therapies-ciblees-casablanca", "faq-casablanca"]
# Pages non modifiées : les 5 pages dont le titre vient de changer (mesure Search Console en cours)
EXCLUES = {"radiotherapie-alimentation-casablanca", "radiotherapie-vs-chimiotherapie-casablanca",
           "toux-persistante-cancer-casablanca", "ganglion-gonfle-cancer-casablanca"}
# Paires écartées à la relecture : sujets trop éloignés pour le patient
#   (sarcomes des os ≠ sarcome de l'utérus ; métastases pulmonaires ≠ cancer primitif du poumon)
EVITER = {("chondrosarcome-casablanca", "sarcome-uterin-casablanca"), ("osteosarcome-casablanca", "sarcome-uterin-casablanca"),
          ("metastases-pulmonaires-casablanca", "cancer-poumon-sclc-casablanca"),
          ("metastases-pulmonaires-casablanca", "cancer-poumon-nsclc-casablanca")}
SEUIL = 9          # une cible n'est plus ajoutée quand elle reçoit au moins SEUIL liens
PAR_PAGE = 2       # cartes remplacées au plus par page

CARTE = re.compile(r'<a class="rel-card" href="([^"]+)"><span class="rel-card-label">([^<]*)</span>'
                   r'<span class="rel-card-title">([^<]*)</span></a>')


def lire(f):
    return open(f, encoding="utf-8").read()


def bloc(s):
    i = s.find('<div class="related-grid">')
    if i < 0:
        return None
    j = s.find("</div>", i)
    return i, j


def liens_main(s, ar=False):
    m = s[s.find("<main"):s.find("</main>")]
    hs = set(re.findall(r'href="?([^"\s>#]+)', m))
    return {h[4:] if h.startswith("/ar/") else h for h in hs}


pages = sorted(f[:-5] for f in glob.glob("*.html")
               if f not in ("404.html", "index.html") and not f.startswith(("google", "openai-")))
entrants = collections.Counter()
for p in pages:
    for h in liens_main(lire(p + ".html")):
        if h != p:
            entrants[h] += 1
avant = {c: entrants[c] for c in CIBLES}

familles_de = collections.defaultdict(set)
for nom, membres in FAMILLES.items():
    for m in membres:
        familles_de[m].add(nom)

plan = {}
# les pages des familles les plus petites d'abord, pour répartir les liens
for p in sorted(pages, key=lambda x: (min((len(FAMILLES[n]) for n in familles_de[x]), default=99), x)):
    if p in EXCLUES or not familles_de[p]:
        continue
    s = lire(p + ".html")
    b = bloc(s)
    if not b:
        continue
    cartes = CARTE.findall(s[b[0]:b[1]])
    deja = liens_main(s)
    voulues = sorted({m for n in familles_de[p] for m in FAMILLES[n]
                      if m in CIBLES and m != p and m not in deja and entrants[m] < SEUIL and (p, m) not in EVITER},
                     key=lambda m: (entrants[m], m))
    # carte remplaçable seulement si la page cite déjà cette page ailleurs dans son contenu (aucun lien perdu)
    main = s[s.find("<main"):s.find("</main>")]
    remplacables = sorted([c for c in cartes if c[0] in GENERALES
                           and len(re.findall(r'href="?' + re.escape(c[0]) + r'["\s>#]', main)) >= 2],
                          key=lambda c: -entrants[c[0]])
    swaps = []
    for cible, carte in zip(voulues[:PAR_PAGE], remplacables):
        swaps.append((carte[0], cible))
        entrants[cible] += 1
    if swaps:
        plan[p] = swaps


def appliquer(f, swaps, ar):
    s = lire(f)
    b = bloc(s)
    zone = s[b[0]:b[1]]
    for ancien, cible in swaps:
        lf, tf, la, ta = CIBLES[cible]
        href_a = ("/ar/" if ar else "") + ancien
        motif = re.compile(r'<a class="rel-card" href="' + re.escape(href_a) + r'"><span class="rel-card-label">[^<]*</span>'
                           r'<span class="rel-card-title">[^<]*</span></a>')
        assert len(motif.findall(zone)) == 1, (f, ancien)
        lab = la if ar else lf
        # même étiquette que les cartes sœurs déjà présentes dans la grille (Sous-type / Localisation / Tumeur)
        soeurs = ({"نوع فرعي", "الموضع", "ورم"} if ar else {"Sous-type", "Localisation", "Tumeur"})
        if lab in soeurs:
            deja = [l for _, l, _ in CARTE.findall(zone) if any(l.startswith(x) for x in soeurs)]
            if deja:
                lab = deja[0]
        neuf = (f'<a class="rel-card" href="{("/ar/" if ar else "") + cible}"><span class="rel-card-label">{lab}</span>'
                f'<span class="rel-card-title">{ta if ar else tf}</span></a>')
        zone = motif.sub(lambda m: neuf, zone)
    s = s[:b[0]] + zone + s[b[1]:]
    if not DRY:
        open(f, "w", encoding="utf-8").write(s)


for p, swaps in plan.items():
    appliquer(p + ".html", swaps, ar=False)
    appliquer("ar/" + p + ".html", swaps, ar=True)
    print(f"{p:52s} " + " ; ".join(f"{a} → {c}" for a, c in swaps))

print(f"\n{len(plan)} pages modifiées (FR + AR), {sum(len(v) for v in plan.values())} cartes remplacées par langue")
print("\nLiens reçus par les pages peu liées (avant → après) :")
for c in sorted(CIBLES, key=lambda c: avant[c]):
    print(f"  {avant[c]:3d} → {entrants[c]:3d}  {c}")
