"""Typographie française : empêche la ponctuation et les petits mots de se retrouver seuls en début de ligne.

Sur mobile, une espace ordinaire avant « : », « ? » ou « » » laisse le navigateur couper la ligne à cet
endroit : le signe se retrouve seul au début de la ligne suivante. Ce script remplace ces espaces par des
espaces insécables (U+00A0, déjà utilisées sur le site), uniquement dans le texte visible du <body> :
jamais dans les balises, les attributs, les scripts (dont les données structurées JSON-LD) ni les styles.

Règles :
  - espace insécable avant : ; ? ! » et après « ;
  - « Dr Bentahila » : « Dr » ne reste jamais seul en fin de ligne ;
  - nombre + unité (10 jours, 5 séances, 2 Gy, 80 %…) et numéros de téléphone (+212 7 82 42 68 08) ;
  - dans les titres (h1 à h4), les mots courts à trait d'union (rendez-vous, est-il, Peut-on…) ne sont plus
    coupés au trait d'union ; idem dans les questions des accordéons (<summary>), via un <span class=q>
    qui entoure toute la question (voir proteger_question).

Le script est idempotent : le relancer ne change rien. Il vérifie, page par page, que le texte lu par
un visiteur est identique avant et après (aux espaces près) et que les données structurées restent valides.

Usage : python3 scripts/design/typo_fr.py            (toutes les pages françaises à la racine)
        python3 scripts/design/typo_fr.py page.html   (pages choisies)
"""
import glob
import json
import re
import sys
from html.parser import HTMLParser

NBSP = " "

# Segments à ne jamais modifier : commentaires, scripts, styles, champs de saisie, code, balises.
JETON = re.compile(
    r"(<!--.*?-->|<script\b.*?</script\s*>|<style\b.*?</style\s*>|<textarea\b.*?</textarea\s*>"
    r"|<pre\b.*?</pre\s*>|<code\b.*?</code\s*>|<[^>]*>)",
    re.S | re.I,
)

UNITES = (
    r"%|€|Gy|cGy|mg|ml|cm|mm|kg|h|min|ans?|jours?|semaines?|mois|séances?|fractions?|cures?"
    r"|DH|MAD|dirhams?|patients?|minutes?|heures?"
)

REGLES = [
    (re.compile(r"[ \t\r\n]+([:;?!»])"), NBSP + r"\1"),
    (re.compile(r"«[ \t\r\n]+"), "«" + NBSP),
    (re.compile(r"\b(Dr|Pr)[ \t\r\n]+(?=[A-ZÀ-Ý])"), r"\1" + NBSP),
    (re.compile(r"(\d)[ \t\r\n]+(?=(?:" + UNITES + r")(?![\wÀ-ÿ]))"), r"\1" + NBSP),
]
TEL = re.compile(r"\+212(?:[  ]\d{1,3}){3,6}")

# Mots à trait d'union de 14 caractères au plus (rendez-vous, propose-t-elle, Peut-on, Puis-je…)
MOT_TIRET = re.compile(r"(?<![\w-])([\wÀ-ÿ'’]+(?:-[\wÀ-ÿ'’]+)+)(?![\w-])")
TITRE = re.compile(r"(<(h[1-4])\b[^>]*>)(.*?)(</\2\s*>)", re.S | re.I)
QUESTION = re.compile(r"(<summary\b[^>]*>)([^<]*)(</summary\s*>)", re.I)


def corriger_texte(t):
    for motif, remplacement in REGLES:
        t = motif.sub(remplacement, t)
    t = TEL.sub(lambda m: m.group(0).replace(" ", NBSP), t)
    return t


def proteger_tirets(interieur):
    """Dans un titre : entoure les mots courts à trait d'union d'un <span class=nw> (texte seulement)."""
    morceaux = JETON.split(interieur)
    for i in range(0, len(morceaux), 2):
        morceaux[i] = MOT_TIRET.sub(
            lambda m: f'<span class=nw>{m.group(1)}</span>' if len(m.group(1)) <= 14 else m.group(1),
            morceaux[i],
        )
    return "".join(morceaux)


def corriger_page(s):
    debut = s.find("<body")
    if debut < 0:
        return s
    tete, corps = s[:debut], s[debut:]
    morceaux = JETON.split(corps)
    for i in range(0, len(morceaux), 2):  # indices pairs = texte, impairs = balises / segments protégés
        morceaux[i] = corriger_texte(morceaux[i])
    corps = "".join(morceaux)
    if "class=nw>" not in corps:  # première passe seulement (idempotence)
        corps = TITRE.sub(lambda m: m.group(1) + proteger_tirets(m.group(3)) + m.group(4), corps)
    corps = QUESTION.sub(proteger_question, corps)
    return tete + corps


def proteger_question(m):
    """Questions d'accordéon (<summary>, conteneur flex) : un <span> posé directement dans le <summary>
    deviendrait une colonne à part. On entoure donc toute la question d'un seul <span class=q> (qui se
    comporte comme le texte nu d'avant), et les mots à trait d'union sont protégés à l'intérieur.
    Seulement pour les questions en texte simple, sans balise."""
    ouverture, interieur, fermeture = m.group(1), m.group(2), m.group(3)
    if "<" in interieur or not interieur.strip():
        return m.group(0)
    protege = proteger_tirets(interieur)
    if protege == interieur:
        return m.group(0)
    return f"{ouverture}<span class=q>{protege}</span>{fermeture}"


class Texte(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.morceaux, self.ignorer = [], 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.ignorer += 1

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.ignorer -= 1

    def handle_data(self, data):
        if not self.ignorer:
            self.morceaux.append(data)


def texte_visible(s):
    p = Texte()
    p.feed(s)
    return re.sub(r"\s+", " ", "".join(p.morceaux).replace(NBSP, " ")).strip()


def verifier(avant, apres, f):
    assert texte_visible(avant) == texte_visible(apres), f"texte modifié : {f}"
    for m in re.finditer(r"<script[^>]*ld\+json[^>]*>(.*?)</script>", apres, re.S):
        json.loads(m.group(1))
    a = re.findall(r"<script\b.*?</script>", avant, re.S)
    b = re.findall(r"<script\b.*?</script>", apres, re.S)
    assert a == b, f"script modifié : {f}"


def main():
    fichiers = sys.argv[1:] or sorted(glob.glob("*.html"))
    total = 0
    for f in fichiers:
        avant = open(f, encoding="utf-8").read()
        apres = corriger_page(avant)
        if apres != avant:
            verifier(avant, apres, f)
            open(f, "w", encoding="utf-8").write(apres)
            total += 1
    print(f"{total} page(s) modifiée(s) sur {len(fichiers)}")


if __name__ == "__main__":
    main()
