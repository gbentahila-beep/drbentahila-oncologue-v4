"""Rend les sources vérifiables : sous chaque source de la liste « Sources » (FR et AR), la référence
publiée (auteur, revue, année) et son lien DOI, ou le site officiel de l'organisme.

- Données : _sources_verifiables.py (P, RENOMMER, EXCLUES).
- Sources mal intitulées (RENOMMER) : le nom affiché est remplacé par le document vérifié, en français,
  en arabe et dans le script arabe de la page (scripts/arabe/*_ar.py), pour que la régénération le garde.
- Données structurées : chaque CreativeWork de « citation » reçoit url (et datePublished si l'année est connue).
- Les listes FR et AR sont alignées par position (même nombre de sources, même ordre).
- Idempotent (la ligne de référence est réécrite à chaque passage). À relancer après la régénération des pages arabes (moteur.page retire ces ajouts
  avant traduction), comme p44 et p47.

Usage : python3 scripts/seo/contenu/p50_sources_verifiables.py   (depuis la racine du dépôt)
"""
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _sources_verifiables import EXCLUES, P, RENOMMER  # noqa: E402

STYLE = "display:block;font-size:.85em;opacity:.8;margin-top:.15rem"
SECTION = re.compile(r'<section class="blk blk-sources">.*?</section>', re.S)
LI = re.compile(r"<li>(.*?)</li>", re.S)
STRONG = re.compile(r"(<strong>)(.*?)(</strong>)", re.S)
SPAN = re.compile(r' <span class="src-ref"[^>]*>.*?</span>$', re.S)
LDJSON = re.compile(r'(<script type="application/ld\+json">)(.*?)(</script>)', re.S)


ALERTES = []


def norm(s):
    return s.replace("&nbsp;", " ").replace("\xa0", " ").strip()


P_N = {norm(k): v for k, v in P.items()}
REN_N = {norm(k): v for k, v in RENOMMER.items()}
for _nfr, _nar, _ref in RENOMMER.values():  # pages déjà renommées (régénération)
    P_N.setdefault(norm(_nfr), _ref)


def lien(ref):
    return "https://doi.org/" + ref["doi"] if "doi" in ref else ref["url"]


def span(ref, ar):
    a = f'<a href="{lien(ref)}" rel="noopener" target="_blank">'
    an = ref.get("an", "")
    if "doi" in ref:
        if ar:
            corps = f'<bdi>{ref["cit"]}</bdi> · {a}<bdi>doi:{ref["doi"]}</bdi></a>'
        else:
            corps = f'{ref["cit"]} · {a}doi:{ref["doi"]}</a>'
    else:
        annee = f" ({an})" if an else ""
        if ar:
            corps = f'الموقع الرسمي: {a}<bdi>{ref["lib"]}</bdi></a>{annee}'
        else:
            corps = f'Site officiel\xa0: {a}{ref["lib"]}</a>{annee}'
    data = f' data-an="{an}"' if an else ""
    if ar and "doi" in ref:  # référence en caractères latins : de gauche à droite, alignée à droite
        return f' <span class="src-ref"{data} dir="ltr" style="{STYLE};text-align:right">{corps}</span>'
    return f' <span class="src-ref"{data} style="{STYLE}">{corps}</span>'


def items(section):
    return LI.findall(section)


def traiter_liste(section, refs, noms, ar):
    """refs[i] : référence ou None ; noms[i] : nouveau nom affiché ou None."""
    k = iter(range(10 ** 6))

    def li(m):
        i = next(k)
        t = m.group(1)
        if noms[i] is not None:
            t = STRONG.sub(lambda s: s.group(1) + noms[i] + s.group(3), t, count=1)
        if refs[i]:
            t = SPAN.sub("", t) + span(refs[i], ar)
        return f"<li>{t}</li>"
    return LI.sub(li, section)


def traiter_jsonld(s, refs, noms):
    m = LDJSON.search(s)
    if not m:
        return s
    d = json.loads(m.group(2))
    for n in d.get("@graph", []):
        cit = n.get("citation")
        if isinstance(cit, list) and len(cit) == len(refs):
            # Garde-fou : une citation qui a déjà un autre lien que celui de la source affichée au même rang
            # signale un ordre différent de la liste visible ; on n'y touche pas.
            # Une citation porte le lien d'une AUTRE source de la liste : ordre JSON-LD ≠ ordre visible
            liens = [lien(r) if r else None for r in refs]
            # (une source renommée change de référence par construction : elle n'est pas comptée)
            decale = [i for i, (c, l) in enumerate(zip(cit, liens))
                      if noms[i] is None and c.get("url") not in (None, l) and c.get("url") in liens]
            if decale:
                ALERTES.append(f"citations JSON-LD dans un autre ordre que la liste visible (rangs {decale}) : non modifiées")
                continue
            for c, ref, nom in zip(cit, refs, noms):
                if nom is not None:
                    c["name"] = re.sub(r"<[^>]+>", "", nom).rstrip(".").strip()
                if ref:
                    c["url"] = lien(ref)
                    if ref.get("an"):
                        c["datePublished"] = ref["an"]
    return s[:m.start(2)] + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + s[m.end(2):]


def script_arabe(slug):
    for f in glob.glob("scripts/arabe/*_ar.py"):
        t = open(f, encoding="utf-8").read()
        if re.search(rf'^SLUG = "{re.escape(slug)}"', t, re.M) or re.search(rf'page\(\s*"{re.escape(slug)}"', t):
            return f
    return None


def main():
    ecrits, renommes, alertes = 0, [], []
    for fr in sorted(glob.glob("*.html")):
        slug = fr[:-5]
        if slug in EXCLUES:
            continue
        s = open(fr, encoding="utf-8").read()
        sec = SECTION.search(s)
        if not sec:
            continue
        lis = items(sec.group(0))
        refs, noms_fr, noms_ar, anciens = [], [], [], []
        for t in lis:
            m = STRONG.search(t)
            nom = norm(m.group(2)) if m else ""
            if nom in REN_N:
                nfr, nar, ref = REN_N[nom]
                noms_fr.append(nfr)
                noms_ar.append(nar)
                anciens.append(m.group(2))
            else:
                ref = P_N.get(f"{slug}|{nom}") or P_N.get(nom)
                noms_fr.append(None)
                noms_ar.append(None)
                anciens.append(None)
            refs.append(ref)

        nv = s[:sec.start()] + traiter_liste(sec.group(0), refs, noms_fr, False) + s[sec.end():]
        nv = traiter_jsonld(nv, refs, noms_fr)
        if nv != s:
            open(fr, "w", encoding="utf-8").write(nv)
            ecrits += 1

        par = f"ar/{fr}"
        if not os.path.exists(par):
            continue
        a = open(par, encoding="utf-8").read()
        sa = SECTION.search(a)
        if not sa:
            alertes.append(f"{par} : pas de liste de sources")
            continue
        lis_ar = items(sa.group(0))
        if len(lis_ar) != len(lis):
            alertes.append(f"{par} : {len(lis_ar)} sources en arabe pour {len(lis)} en français, page ignorée")
            continue
        # Nom arabe actuel des sources renommées, pour le script de régénération
        anciens_ar = [STRONG.search(lis_ar[i]).group(2) if anciens[i] is not None else None for i in range(len(lis))]
        na = a[:sa.start()] + traiter_liste(sa.group(0), refs, noms_ar, True) + a[sa.end():]
        na = traiter_jsonld(na, refs, noms_ar)
        if na != a:
            open(par, "w", encoding="utf-8").write(na)
            ecrits += 1

        # Script arabe : mêmes renommages, côté français et côté arabe des paires
        if any(x is not None for x in anciens):
            f = script_arabe(slug)
            if not f:
                alertes.append(f"{slug} : script arabe introuvable")
                continue
            t = open(f, encoding="utf-8").read()
            for i, ancien in enumerate(anciens):
                if ancien is None:
                    continue
                for avant, apres in ((f"<strong>{norm(ancien)}</strong>", f"<strong>{noms_fr[i]}</strong>"),
                                     (f"<strong>{anciens_ar[i]}</strong>", f"<strong>{noms_ar[i]}</strong>")):
                    n = t.count(avant)
                    if n == 1:
                        t = t.replace(avant, apres)
                    elif apres not in t:
                        alertes.append(f"{f} : {n} occurrence(s) de {avant[:70]}…")
                renommes.append(f"{slug} : {norm(ancien)} -> {noms_fr[i]}")
            open(f, "w", encoding="utf-8").write(t)

    for r in renommes:
        print("renommé", r)
    for x in alertes + ALERTES:
        print("ALERTE", x)
    print(f"{ecrits} fichiers modifiés" if ecrits else "à jour")


if __name__ == "__main__":
    main()
