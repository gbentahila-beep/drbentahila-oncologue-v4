"""Pied de page identique sur tout le site : on reprend les colonnes de l'accueil.

L'accueil a 4 colonnes (Navigation, Accès rapide, Contact + Lieux de consultation, avec le lien WhatsApp) ;
les autres pages n'en avaient que 3 (ni « Accès rapide » ni WhatsApp), ce qui laissait un vide sur ordinateur.
Le script copie les colonnes de l'accueil (de « Navigation » jusqu'au bas de page) dans chaque page française
à la racine. Le bloc logo et réseaux sociaux et la ligne du bas restent ceux de chaque page.

Idempotent : relancé, il ne change plus rien.
Usage : python3 scripts/design/pied_de_page.py
"""
import glob

DEBUT = "<div><div class=ft-ct>Navigation</div>"
FIN = "</div><div class=ft-bottom>"


def colonnes(s):
    i = s.find("<footer")
    a = s.find(DEBUT, i)
    b = s.find(FIN, a)
    assert i >= 0 and a > i and b > a, "pied de page introuvable"
    assert s.count(DEBUT) == 1, "plusieurs blocs Navigation"
    return a, b


def main():
    accueil = open("index.html", encoding="utf-8").read()
    a, b = colonnes(accueil)
    modele = accueil[a:b]
    modifiees, ignorees = 0, []
    for f in sorted(glob.glob("*.html")):
        if f == "index.html":
            continue
        s = open(f, encoding="utf-8").read()
        if "<footer" not in s or DEBUT not in s:
            ignorees.append(f)
            continue
        a, b = colonnes(s)
        t = s[:a] + modele + s[b:]
        if t != s:
            open(f, "w", encoding="utf-8").write(t)
            modifiees += 1
    print(f"{modifiees} page(s) modifiée(s)", "| sans pied de page standard :", ", ".join(ignorees) or "aucune")


if __name__ == "__main__":
    main()
