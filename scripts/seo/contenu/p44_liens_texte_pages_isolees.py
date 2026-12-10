"""Liens dans le texte vers les pages peu liées (audit SEO technique, décembre 2026), FR + AR.

Complète p43 (cartes « pages liées ») : un terme déjà présent dans une phrase devient un lien vers la page
qui le traite. Aucun mot n'est ajouté, retiré ou déplacé. Seuls les paragraphes, listes et tableaux des sections
de contenu sont concernés (jamais la FAQ, les titres, le menu ni un lien existant). Chaque emplacement a été
choisi pour son sens : par exemple « thyroïde » n'est pas lié quand le texte parle du fonctionnement de la glande.

Usage : python3 scripts/seo/contenu/p44_liens_texte_pages_isolees.py
Relançable sans risque (un lien déjà posé n'est pas reposé). Après une régénération d'une page arabe source
(scripts/arabe/*_ar.py puis langue.py), relancer ce script : il repose le lien arabe au même endroit. Les scripts
arabes retirent d'abord ces liens de la page française lue (delier), pour que leurs traductions s'appliquent.
"""
import re
from html.parser import HTMLParser

AR_DEBUT = r"(?:(?<=^)|(?<=[\s(«\"'،:؛.\-–—/و]))"
AR_FIN = r"(?![ء-يـ])"

# (page source, page cible, terme FR, terme AR) : le premier emplacement admissible du terme devient un lien
LIENS = [
    ("cancers-gynecologiques-casablanca", "apres-radiotherapie-casablanca", r"Après une radiothérapie", r"بعد العلاج بالأشعة"),
    ("curietherapie-casablanca", "apres-radiotherapie-casablanca", r"après la radiothérapie", r"بعد العلاج بالأشعة"),
    ("curietherapie-casablanca", "cancer-cavite-buccale-casablanca", r"cancers de la bouche", r"سرطانات الفم"),
    ("curietherapie-casablanca", "cancer-vagin-casablanca", r"vagin", r"المهبل"),
    ("chimiotherapie-adjuvante-neoadjuvante-palliative", "cancer-nasopharynx-casablanca", r"cancer du cavum", r"سرطان البلعوم الأنفي"),
    ("radiotherapie-cancer-casablanca", "cancer-nasopharynx-casablanca", r"cavum", r"البلعوم الأنفي"),
    ("radiotherapie-cancer-casablanca", "cancer-larynx-casablanca", r"larynx", r"الحنجرة"),
    ("radiotherapie-externe-casablanca", "cancer-larynx-casablanca", r"larynx", r"الحنجرة"),
    ("chimiotherapie-adjuvante-neoadjuvante-palliative", "cancer-oesophage-casablanca", r"œsophage", r"المريء"),
    ("radiotherapie-externe-casablanca", "cancer-oesophage-casablanca", r"œsophage", r"المريء"),
    ("perte-poids-cancer-casablanca", "cancer-oesophage-casablanca", r"œsophage", r"المريء"),
    ("douleur-thoracique-oncologue-casablanca", "cancer-oesophage-casablanca", r"œsophage", r"المريء"),
    ("chimiotherapie-adjuvante-neoadjuvante-palliative", "cancer-pancreas-casablanca", r"pancréas", r"البنكرياس"),
    ("perte-poids-cancer-casablanca", "cancer-pancreas-casablanca", r"pancréas", r"البنكرياس"),
    ("chimiotherapie-adjuvante-neoadjuvante-palliative", "cancer-estomac-casablanca", r"estomac", r"المعدة"),
    ("perte-poids-cancer-casablanca", "cancer-estomac-casablanca", r"Estomac", r"المعدة"),
    ("metastases-osseuses-casablanca", "cancer-thyroide-casablanca", r"thyroïde", r"الغدة الدرقية"),
    ("hormonotherapie-casablanca", "sarcome-uterin-casablanca", r"sarcomes de l['’]utérus", r"ساركوما الرحم"),
]
EXCLUS_AR = r"الأنف والأذن والحنجرة"   # « ORL » : ne pas lier « الحنجرة » (larynx) dans cette expression

PARENTS_OK = {"p", "li", "td", "strong", "em", "b"}
BLOQUANTS = {"a", "h1", "h2", "h3", "h4", "h5", "h6", "button", "summary", "nav", "aside", "header", "footer",
             "script", "style", "figure", "figcaption", "label", "dt", "title", "head", "details"}
VIDES = {"br", "img", "meta", "link", "input", "hr", "source", "wbr", "area", "base", "col", "embed", "param", "track"}


class Textes(HTMLParser):
    """Nœuds texte admissibles : dans <main>, section.blk hors FAQ, dans p/li/td, hors lien et titres."""
    def __init__(self, brut):
        super().__init__(convert_charrefs=False)
        self.debuts = [0] + [m.end() for m in re.finditer("\n", brut)]
        self.pile, self.textes = [], []
        self.main = self.blk = self.faq = self.h2 = False

    def handle_starttag(self, tag, attrs):
        if tag in VIDES:
            return
        a = dict(attrs)
        self.pile.append(tag)
        if tag == "main":
            self.main = True
        elif tag == "section":
            self.blk, self.faq = "blk" in (a.get("class") or "").split(), False
        elif tag == "h2":
            self.h2 = True
            self.faq = self.faq or a.get("id") == "faq"

    def handle_endtag(self, tag):
        if tag in VIDES:
            return
        while self.pile and self.pile.pop() != tag:
            pass
        if tag == "main":
            self.main = False
        elif tag == "section":
            self.blk = False
        elif tag == "h2":
            self.h2 = False

    def handle_data(self, d):
        if self.h2 and re.search(r"Questions fréquentes|أسئلة شائعة|Vos questions", d):
            self.faq = True
        if not (self.main and self.blk and not self.faq) or not self.pile:
            return
        if any(t in BLOQUANTS for t in self.pile) or self.pile[-1] not in PARENTS_OK:
            return
        if not any(t in ("p", "li", "td") for t in self.pile):
            return
        ligne, col = self.getpos()
        self.textes.append((self.debuts[ligne - 1] + col, d))


def inserer(f, cible, terme, ar):
    brut = open(f, encoding="utf-8").read()
    href = ("/ar/" if ar else "") + cible
    zone = brut[brut.find("<main"):brut.find("</main>")]
    if re.search(r'href="?' + re.escape(href) + r'["\s>#]', zone):
        return "déjà lié"
    rx = re.compile(AR_DEBUT + "(?:" + terme + ")" + AR_FIN if ar else r"(?<![\w-])(?:" + terme + r")(?![\w-])")
    p = Textes(brut)
    p.feed(brut)
    for debut, d in p.textes:
        for m in rx.finditer(d):
            if ar and re.search(EXCLUS_AR, d[max(0, m.start() - 15):m.end()]):
                continue
            a, b = debut + m.start(), debut + m.end()
            assert brut[a:b] == m.group(0)
            neuf = brut[:a] + f'<a href={href}>' + brut[a:b] + "</a>" + brut[b:]
            open(f, "w", encoding="utf-8").write(neuf)
            return "« " + m.group(0) + " »"
    raise SystemExit(f"terme introuvable : {f} {terme}")


def delier(source):
    """Paires (avec lien → sans lien) à placer en tête de la liste T du script arabe de la page source."""
    return [(f"<a href={cible}>{m.group(1)}</a>", m.group(1))
            for s, cible, _, _ in LIENS if s == source
            for m in [re.search(r"<a href=" + re.escape(cible) + r">([^<]+)</a>",
                                open(source + ".html", encoding="utf-8").read())] if m]


if __name__ == "__main__":
    for source, cible, fr, ar in LIENS:
        print(f"{source:50s} → {cible:40s} FR {inserer(source + '.html', cible, fr, False)}"
              + f"   AR {inserer('ar/' + source + '.html', cible, ar, True)}")
