"""Durées de radiothérapie alignées sur la page « Dose de radiothérapie » (validé par le Dr Bentahila) :
prostate 20 à 28 séances, 4 à 6 semaines ; sein 3 semaines, parfois 1. FR + AR, données structurées comprises.
Les scripts arabes (cancer_prostate_ar, cancer_sein_ar, sein_etranger_ar) portent déjà ces textes.
Idempotent : python3 scripts/seo/contenu/p48_durees_prostate_sein.py"""
import sys

PROSTATE_FR = ("4 à 8 semaines", "4 à 6 semaines (20 à 28 séances)")
PROSTATE_AR = ("4 إلى 8 أسابيع", "4 إلى 6 أسابيع (من 20 إلى 28 جلسة)")
SEIN_FR = ("pendant 3 à 5 semaines selon le protocole", "pendant 3 semaines le plus souvent, parfois une seule")
SEIN_AR = ("لمدة 3 إلى 5 أسابيع حسب البروتوكول", "لمدة 3 أسابيع في الغالب، وأحيانًا أسبوع واحد فقط")
SEIN_ETR_FR = ("Le plus souvent trois à cinq semaines, parfois une seule", "Le plus souvent trois semaines, parfois une seule")
SEIN_ETR_AR = ("في الغالب من ثلاثة إلى خمسة أسابيع، وأحيانًا أسبوع واحد", "في الغالب ثلاثة أسابيع، وأحيانًا أسبوع واحد")

NB = "\u00a0"  # espace insécable, utilisée dans le texte visible des pages françaises
PROSTATE_FR_NB = (f"4 à 8{NB}semaines", f"4 à 6{NB}semaines (20 à 28{NB}séances)")
SEIN_FR_NB = (f"pendant 3 à 5{NB}semaines selon le protocole", f"pendant 3{NB}semaines le plus souvent, parfois une seule")

PAGES = [
    ("cancer-prostate-casablanca.html", PROSTATE_FR_NB), ("cancer-sein-casablanca.html", SEIN_FR_NB),
    ("cancer-prostate-casablanca.html", PROSTATE_FR), ("ar/cancer-prostate-casablanca.html", PROSTATE_AR),
    ("cancer-sein-casablanca.html", SEIN_FR), ("ar/cancer-sein-casablanca.html", SEIN_AR),
    ("traitement-cancer-sein-maroc-patientes-afrique.html", SEIN_ETR_FR),
    ("ar/traitement-cancer-sein-maroc-patientes-afrique.html", SEIN_ETR_AR),
]

DATE = "2026-12-10"
FICHIERS = sorted({c for c, _ in PAGES})


def dater():
    """Ligne « Mis à jour en … » des pages FR, puis sitemap et données structurées."""
    import subprocess
    for chemin in ("cancer-prostate-casablanca.html", "cancer-sein-casablanca.html"):
        s = open(chemin, encoding="utf-8").read()
        if "Mis à jour en novembre 2026" in s:
            open(chemin, "w", encoding="utf-8").write(s.replace("Mis à jour en novembre 2026", "Mis à jour en décembre 2026"))
    subprocess.run([sys.executable, "scripts/seo/sitemap_dates.py", "dater", DATE, *FICHIERS], check=True)


if __name__ == "__main__":
    for chemin, (avant, apres) in PAGES:
        s = open(chemin, encoding="utf-8").read()
        n = s.count(avant)
        if n == 0:
            print(chemin, ": déjà fait" if apres in s else sys.exit(f"{chemin} : texte introuvable"))
            continue
        open(chemin, "w", encoding="utf-8").write(s.replace(avant, apres))
        print(chemin, f": {n} remplacement(s)")
    dater()
