"""Hubs « Cancers pris en charge » et « Guides patients » : la fin de page suivait un ancien modèle (encadré rendez-vous,
puis questions en paragraphes, tout dans le même bloc). Mise au modèle des autres pages :
- l'encadré devient une section à part (même titre, même ancre, mêmes boutons) ;
- les questions deviennent une section « Questions fréquentes » en accordéon (mêmes questions, mêmes réponses),
  déclarée en FAQPage dans les données structurées ;
- le bandeau téléphone / e-mail est conservé, après la FAQ.
Une page par appel : python3 p26_hubs_faq_accordeon.py page.html"""
import json
import re
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer, faq, fin_element  # noqa: E402

F = sys.argv[1]
URL = "https://drbentahila-oncologue.ma/" + F[:-5]
s = lire(F)
i = s.find('<div class="cp-highlight-box">')
assert i > 0 and s.count('<div class="cp-highlight-box">') == 1
fin_box = fin_element(s, i, "div")
box = s[i:fin_box]
k = s.find('<div class="faq-mini"><h3>Questions fréquentes</h3>', fin_box)
assert k == fin_box, "la FAQ ne suit pas l'encadré"
fin_faq = fin_element(s, k, "div")
paires = re.findall(r"<p><strong>(.*?)</strong><br/>(.*?)</p>", s[k:fin_faq], re.S)
assert len(paires) >= 3, paires
c = s.find('<div class="pg-cta">', fin_faq)
assert c == fin_faq, "le bandeau ne suit pas la FAQ"
fin_cta = fin_element(s, c, "div")
cta = s[c:fin_cta]
assert s[fin_cta:fin_cta + 10] == "</section>"

m = re.match(r'<div class="cp-highlight-box">(<h2 id="[^"]+">.*?</h2>)(.*)</div>$', box, re.S)
assert m
nouveau = ('</section><section class="blk">' + m.group(1) + m.group(2) + "</section>"
           '<section class="blk"><h2 id="faq">Questions fréquentes</h2><div class="faq-mini"><div class="acc-list"></div></div>'
           "</section>" + cta)
s = s[:i] + nouveau + s[fin_cta + len("</section>"):]

# Sommaire
s = remplacer(s, "</a></nav></details>", '</a><a href="#faq">Questions fréquentes</a></nav></details>')


# Nœud FAQPage vide, rempli par faq() à l'identique du visible
def ajout(mt):
    d = json.loads(mt.group(2))
    assert not any(n.get("@type") == "FAQPage" for n in d["@graph"])
    j = next(x for x, n in enumerate(d["@graph"]) if n.get("@type") == "BreadcrumbList")
    d["@graph"].insert(j + 1, {"@type": "FAQPage", "@id": URL + "#faq", "inLanguage": "fr-MA", "mainEntity": []})
    return mt.group(1) + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "</script>"


s, n = re.subn(r'(<script[^>]*type="?application/ld\+json"?[^>]*>)(.*?)</script>', ajout, s, flags=re.S)
assert n == 1
s = faq(s, "faq", [(q.strip(), r.strip()) for q, r in paires])
ecrire(F, s)
print("ok", F, len(paires), "questions")
