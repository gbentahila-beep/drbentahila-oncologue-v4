"""Outils pour modifier le contenu d'une page déjà mise en forme (blocs, FAQ, description)."""
import html
import json
import re


def lire(f):
    return open(f, encoding="utf-8").read()


def ecrire(f, s):
    for m in re.finditer(r'<script[^>]*ld\+json[^>]*>(.*?)</script>', s, re.S):
        json.loads(m.group(1))
    open(f, "w", encoding="utf-8").write(s)


def remplacer(s, ancien, nouveau, n=1):
    assert s.count(ancien) == n, (s.count(ancien), ancien[:90])
    return s.replace(ancien, nouveau)


def fin_element(s, debut, balise):
    """Position juste après la balise fermante de l'élément <balise> qui commence à `debut` (sections ou div imbriquées comprises)."""
    profondeur = 0
    for m in re.finditer(r"<(/?)" + balise + r"\b[^>]*>", s[debut:]):
        profondeur += -1 if m.group(1) else 1
        if profondeur == 0:
            return debut + m.end()
    raise AssertionError("balise non fermée : " + balise)


def bloc(s, ident, contenu, titre=None):
    """Remplace le contenu d'un bloc <section class="blk"> repéré par l'ancre de son h2
    (tout ce qui suit le h2, y compris d'éventuelles sous-sections : à n'utiliser que pour réécrire tout le bloc)."""
    m = re.search(r'(<section class="blk[^"]*"><h2 id="' + re.escape(ident) + r'">)(.*?)(</h2>)', s, re.S)
    assert m, ident
    fin = fin_element(s, m.start(), "section")
    t = titre if titre is not None else m.group(2)
    return s[:m.start()] + m.group(1) + t + m.group(3) + contenu + "</section>" + s[fin:]


def chapo(s, contenu):
    m = re.search(r'<p class="pg-lead">.*?</p>', s, re.S)
    assert m
    return s[:m.start()] + '<p class="pg-lead">' + contenu + "</p>" + s[m.end():]


def texte(h):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", h))).strip()


def faq(s, ident, paires, titre=None):
    """Réécrit le bloc FAQ (h2 id=ident) et la FAQ des données structurées (FAQPage) à l'identique."""
    det = "".join(
        '<details class="acc-it"' + (' open=""' if k == 0 else "") + f'><summary>{q}</summary>'
        f'<div class="acc-body">{r}</div></details>' for k, (q, r) in enumerate(paires))
    # Ne remplace que la liste de questions (div.faq-mini) : le reste du bloc (lexique, liens…) est conservé.
    m = re.search(r'<section class="blk[^"]*"><h2 id="' + re.escape(ident) + r'">(.*?)</h2>', s, re.S)
    assert m, ident
    fin_sec = fin_element(s, m.start(), "section")
    i = s.find('<div class="faq-mini">', m.end(), fin_sec)
    assert i != -1, "liste FAQ introuvable dans le bloc " + ident
    j = fin_element(s, i, "div")
    s = s[:i] + f'<div class="faq-mini"><div class="acc-list">{det}</div></div>' + s[j:]
    if titre is not None:
        s = s[:m.start(1)] + titre + s[m.end(1):]

    def maj(m):
        d = json.loads(m.group(2))
        trouve = [False]

        def walk(x):
            if isinstance(x, dict):
                if x.get("@type") == "FAQPage":
                    x["mainEntity"] = [{"@type": "Question", "name": texte(q),
                                        "acceptedAnswer": {"@type": "Answer", "text": texte(r)}} for q, r in paires]
                    trouve[0] = True
                for v in x.values():
                    walk(v)
            elif isinstance(x, list):
                for v in x:
                    walk(v)
        walk(d)
        if not trouve[0]:
            return m.group(0)
        return m.group(1) + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "</script>"
    n = re.sub(r'(<script[^>]*type="?application/ld\+json"?[^>]*>)(.*?)</script>', maj, s, flags=re.S)
    assert json.dumps(texte(paires[-1][1]), ensure_ascii=False)[1:-1] in n, "FAQ des données structurées non mise à jour"
    return n


def faq_reponse(s, question, reponse_html, nouvelle_question=None):
    """Change une seule réponse de FAQ (visible et données structurées)."""
    q2 = nouvelle_question or question
    motif = (r'(<details class="?acc-it"?(?: open(?:="")?)?><summary>)' + re.escape(question)
             + r'(</summary><div class="?acc-body"?>).*?(</div></details>)')
    assert re.search(motif, s, re.S), question
    s = re.sub(motif, lambda m: m.group(1) + q2 + m.group(2) + reponse_html + m.group(3), s, count=1, flags=re.S)

    def maj(m):
        d = json.loads(m.group(2))
        trouve = [False]

        def walk(x):
            if isinstance(x, dict):
                if x.get("@type") == "Question" and texte(x.get("name", "")) == texte(question):
                    x["name"] = texte(q2)
                    x["acceptedAnswer"]["text"] = texte(reponse_html)
                    trouve[0] = True
                for v in x.values():
                    walk(v)
            elif isinstance(x, list):
                for v in x:
                    walk(v)
        walk(d)
        if not trouve[0]:
            return m.group(0)
        return m.group(1) + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "</script>"
    n = re.sub(r'(<script[^>]*type="?application/ld\+json"?[^>]*>)(.*?)</script>', maj, s, flags=re.S)
    assert json.dumps(texte(reponse_html), ensure_ascii=False)[1:-1] in n, "FAQ des données structurées non mise à jour"
    return n


def description(s, nouvelle):
    assert len(nouvelle) <= 160, len(nouvelle)
    m = re.search(r'<meta content="([^"]*)" name=description>', s)
    ancienne = m.group(1)
    s = s.replace(f'content="{ancienne}"', f'content="{nouvelle}"')
    s = s.replace(json.dumps(ancienne, ensure_ascii=False)[1:-1], json.dumps(nouvelle, ensure_ascii=False)[1:-1])
    return s
