"""Cohérence médicale entre pages (audit du 10/12/2026), FR + 2 anciennes pages arabes.

FR (les versions arabes suivent par leurs scripts scripts/arabe/*_ar.py) :
1. Après la radiothérapie : fièvre « à 38 °C ou plus », comme les 11 autres mentions du site.
2. FAQ : délai entre la consultation et la première séance « une à trois semaines », comme la page Radiothérapie.
3. Radiothérapie : préparation du plan « quelques jours », comme Déroulement d'une séance et Radiothérapie externe.
4. Immunothérapie : perfusions « toutes les 2 à 6 semaines » (plusieurs immunothérapies se font toutes les 2 semaines).

Arabe, anciennes pages (prix de la radiothérapie, où se faire traiter) et leurs sources scripts/refonte/contenus :
« حصة / حصص » devient « جلسة / جلسات » pour les séances de radiothérapie, comme sur le reste du site.
Les titres et H1 de ces pages ne changent pas. Idempotent.
"""
import sys

sys.path.insert(0, "scripts/design")
from outils_pages import ecrire, lire  # noqa: E402

NB = "\xa0"
FR = {
    "apres-radiotherapie-casablanca.html": [
        ("une fièvre au-dessus de 38,5 °C, surtout si", "une fièvre à 38 °C ou plus, surtout si", 1)],
    "faq-casablanca.html": [
        ("En général quelques jours à une ou deux semaines, le temps du scanner",
         "En général une à trois semaines, le temps du scanner", 2)],
    "radiotherapie-cancer-casablanca.html": [
        ("calcule la dose. Cela demande en général une à deux semaines.",
         "calcule la dose. Cela demande en général quelques jours.", 1)],
    "immunotherapie-casablanca.html": [
        ("toutes les 3 à 6" + NB + "semaines", "toutes les 2 à 6" + NB + "semaines", 2)],
    # Référence Basu : le DOI apparaissait deux fois (lien d'origine + ligne ajoutée par p50)
    "depistage-cancer-sein-casablanca.html": [
        ('Santé). <a href="https://doi.org/10.1002/ijc.31749" rel="noopener" target="_blank">doi:10.1002/ijc.31749</a>'
         ' <span class="src-ref"', 'Santé). <span class="src-ref"', 1)],
    # Source OligoCare : renvoyait au même article que la source 1 ; remplacée par Kroeze 2023 (p50, RENOMMER)
    "oligometastases-casablanca.html": [
        ("harmonise les définitions et les critères de sélection des patients.",
         "précise comment associer la stéréotaxie aux traitements médicaux en cours, et quand les suspendre.", 1),
        ('{"@type":"CreativeWork","name":"EORTC / OligoCare — Cadre de référence européen pour l\'évaluation des '
         'stratégies oligométastatiques","url":"https://doi.org/10.1016/S1470-2045(19)30718-1","datePublished":"2020"}',
         '{"@type":"CreativeWork","name":"EORTC / ESTRO (consortium OligoCare) — Recommandations de consensus sur la '
         'radiothérapie stéréotaxique des métastases associée à une thérapie ciblée ou une immunothérapie (2023)",'
         '"url":"https://doi.org/10.1016/S1470-2045(22)00752-5","datePublished":"2023"}', 1)],
}
AR_ANCIENNES = {
    "radiotherapie-prix-maroc-casablanca": ("ar_radiotherapie_prix", [
        ("سير حصة العلاج بالأشعة", "سير جلسة العلاج بالأشعة"),
        ("عدد الحصص", "عدد الجلسات"),
        ("حساب الجرعات، الحصص،", "حساب الجرعات، الجلسات،"),
        ("ثم حساب الجرعات، ثم الحصص.", "ثم حساب الجرعات، ثم الجلسات."),
        ('["الحصص", "من الإثنين', '["الجلسات", "من الإثنين'),
    ]),
    "radiotherapie-ou-se-faire-traiter-casablanca": ("ar_radiotherapie_ou_se_faire_traiter", [
        ("عدة أسابيع بحصص يومية", "عدة أسابيع بجلسات يومية"),
        ("قبل كل حصة، لدقة أكبر", "قبل كل جلسة، لدقة أكبر"),
        ("وفي حصص قليلة", "وفي جلسات قليلة"),
        # carte « À propos du Dr Rita Bentahila » : « على » (sur) → « عن » (à propos de), comme ailleurs
        ('<span class="rel-card-title">على د. غيثة بنتهيلة</span>',
         '<span class="rel-card-title">عن الدكتورة غيثة بنتهيلة</span>'),
    ]),
}


def appliquer(f, paires, ecr, strict=True):
    s = lire(f)
    for a, b, *n in paires:
        attendu = n[0] if n else None
        if s.count(a) == 0 and (b in s or not strict):
            continue                      # déjà fait, ou absent de ce fichier (page publiée / source)
        assert s.count(a) >= 1 and (attendu is None or s.count(a) == attendu), (f, a, s.count(a))
        s = s.replace(a, b)
    ecr(f, s)


for f, paires in FR.items():
    appliquer(f, paires, ecrire)
for page, (source, paires) in AR_ANCIENNES.items():
    appliquer("ar/" + page + ".html", paires, ecrire, strict=False)
    src = "scripts/refonte/contenus/" + source + ".py"
    appliquer(src, paires, lambda f, s: open(f, "w", encoding="utf-8").write(s), strict=False)
    for f in ("ar/" + page + ".html", src):
        assert "حصة" not in lire(f) and "حصص" not in lire(f), f
print("ok")
