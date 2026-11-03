#!/usr/bin/env python3
"""
Audit des mots français/latins dans les pages AR.

Sort 3 fichiers dans scripts/audit_out/ :
  - per_page.csv     : par page, comptes globaux (titre, h1, body)
  - global_terms.csv : fréquence globale de chaque mot latin trouvé (top 500)
  - samples.txt      : 3 phrases-exemples par page contenant du latin (pour calibrer le dictionnaire)

Règles de scan :
  - On ne regarde QUE le texte visible (rendu navigateur)
  - Tags ignorés intégralement : <script>, <style>, <noscript>
  - JSON-LD ignoré (déjà dans <script>)
  - Attributs ignorés : href, src, srcset, class, id, alt, title (attribut), data-*, content
  - Texte conservé : entre balises uniquement
  - Mot "latin" = ≥3 lettres latines consécutives (a-z + accents FR), insensible casse
  - Whitelist : marques propres (Bentahila, Casablanca, Dr, dr-rita-bentahila, etc.)
"""

import re
import csv
from pathlib import Path
from collections import Counter, defaultdict
from html.parser import HTMLParser

AR_DIR = Path(__file__).resolve().parent.parent / "ar"
OUT_DIR = Path(__file__).resolve().parent / "audit_out"
OUT_DIR.mkdir(exist_ok=True)

# Mots à ignorer (marques, noms propres, codes neutres)
WHITELIST = {
    "bentahila", "rita", "dr", "casablanca", "maroc", "morocco",
    "google", "facebook", "youtube", "instagram", "linkedin", "whatsapp",
    "html", "css", "js", "png", "jpg", "jpeg", "webp", "avif", "svg",
    "http", "https", "www", "com", "ma", "org",
    "utf", "viewport", "schema",
    # acronymes médicaux courants qu'on garde tels quels en latin
    # (à valider ensuite — pour l'audit on les liste quand même)
}

LATIN_WORD_RE = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿ]{3,}")
TAGS_TO_DROP = {"script", "style", "noscript"}


class VisibleTextExtractor(HTMLParser):
    """Extrait le texte visible. Distingue title, h1, h2, body normal."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.skip_depth = 0
        self.buf_body = []
        self.buf_title = []
        self.buf_h1 = []
        self.buf_h2 = []
        self._current_target = None

    def handle_starttag(self, tag, attrs):
        if tag in TAGS_TO_DROP:
            self.skip_depth += 1
        self.stack.append(tag)
        if tag == "title":
            self._current_target = "title"
        elif tag == "h1":
            self._current_target = "h1"
        elif tag == "h2":
            self._current_target = "h2"

    def handle_endtag(self, tag):
        if tag in TAGS_TO_DROP and self.skip_depth > 0:
            self.skip_depth -= 1
        if self.stack and self.stack[-1] == tag:
            self.stack.pop()
        if tag in ("title", "h1", "h2"):
            self._current_target = None

    def handle_data(self, data):
        if self.skip_depth > 0:
            return
        text = data.strip()
        if not text:
            return
        if self._current_target == "title":
            self.buf_title.append(text)
        elif self._current_target == "h1":
            self.buf_h1.append(text)
        elif self._current_target == "h2":
            self.buf_h2.append(text)
        else:
            self.buf_body.append(text)


def extract_latin_words(text):
    words = LATIN_WORD_RE.findall(text)
    return [w for w in words if w.lower() not in WHITELIST]


def extract_sample_sentences(body_text, max_samples=3):
    """Phrases contenant du latin (split sur ponctuation arabe + . ! ?)."""
    sentences = re.split(r"[.!؟?\n]+", body_text)
    samples = []
    for s in sentences:
        s = s.strip()
        if len(s) < 20 or len(s) > 300:
            continue
        if extract_latin_words(s):
            samples.append(s)
            if len(samples) >= max_samples:
                break
    return samples


def audit_file(path):
    html = path.read_text(encoding="utf-8", errors="replace")
    p = VisibleTextExtractor()
    p.feed(html)

    title_text = " ".join(p.buf_title)
    h1_text = " ".join(p.buf_h1)
    h2_text = " ".join(p.buf_h2)
    body_text = " ".join(p.buf_body)

    latin_title = extract_latin_words(title_text)
    latin_h1 = extract_latin_words(h1_text)
    latin_h2 = extract_latin_words(h2_text)
    latin_body = extract_latin_words(body_text)

    samples = extract_sample_sentences(body_text)

    return {
        "page": path.name,
        "title_text": title_text[:200],
        "title_latin": latin_title,
        "h1_text": h1_text[:200],
        "h1_latin": latin_h1,
        "h2_latin_count": len(latin_h2),
        "h2_latin_terms": Counter(w.lower() for w in latin_h2),
        "body_latin_count": len(latin_body),
        "body_unique_terms": len(set(w.lower() for w in latin_body)),
        "samples": samples,
        "all_latin": latin_title + latin_h1 + latin_h2 + latin_body,
    }


def main():
    files = sorted(AR_DIR.glob("*.html"))
    print(f"Scanning {len(files)} pages AR…")

    per_page = []
    global_counter = Counter()
    samples_lines = []

    for f in files:
        r = audit_file(f)
        per_page.append(r)
        global_counter.update(w.lower() for w in r["all_latin"])
        if r["samples"]:
            samples_lines.append(f"\n### {r['page']}")
            for s in r["samples"]:
                samples_lines.append(f"  • {s}")

    # per_page.csv
    with open(OUT_DIR / "per_page.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow([
            "page",
            "title_has_latin",
            "title_latin_terms",
            "h1_has_latin",
            "h1_latin_terms",
            "h2_latin_count",
            "body_latin_count",
            "body_unique_terms",
            "title_preview",
            "h1_preview",
        ])
        for r in per_page:
            w.writerow([
                r["page"],
                "YES" if r["title_latin"] else "",
                ", ".join(r["title_latin"][:10]),
                "YES" if r["h1_latin"] else "",
                ", ".join(r["h1_latin"][:10]),
                r["h2_latin_count"],
                r["body_latin_count"],
                r["body_unique_terms"],
                r["title_text"],
                r["h1_text"],
            ])

    # global_terms.csv
    with open(OUT_DIR / "global_terms.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["term", "occurrences", "pages_present"])
        page_presence = defaultdict(set)
        for r in per_page:
            for w_ in r["all_latin"]:
                page_presence[w_.lower()].add(r["page"])
        for term, count in global_counter.most_common(500):
            w.writerow([term, count, len(page_presence[term])])

    # samples.txt
    (OUT_DIR / "samples.txt").write_text(
        "Phrases contenant du latin (calibration dictionnaire)\n"
        + "=" * 60 + "\n"
        + "\n".join(samples_lines),
        encoding="utf-8",
    )

    # Résumé console
    total_latin = sum(r["body_latin_count"] + r["h1_latin_count"] if False else r["body_latin_count"] for r in per_page)
    pages_with_latin_h1 = sum(1 for r in per_page if r["h1_latin"])
    pages_with_latin_title = sum(1 for r in per_page if r["title_latin"])
    pages_with_latin_body = sum(1 for r in per_page if r["body_latin_count"] > 0)

    print(f"\n=== RÉSUMÉ ===")
    print(f"Pages totales            : {len(per_page)}")
    print(f"Pages avec latin dans <title>: {pages_with_latin_title}")
    print(f"Pages avec latin dans <h1>   : {pages_with_latin_h1}")
    print(f"Pages avec latin dans <body> : {pages_with_latin_body}")
    print(f"Mots latins uniques (corpus) : {len(global_counter)}")
    print(f"Occurrences totales          : {sum(global_counter.values())}")
    print(f"\nTop 30 termes français/latins les plus fréquents :")
    for term, count in global_counter.most_common(30):
        print(f"  {count:>5}  {term}")
    print(f"\nFichiers générés dans : {OUT_DIR}")
    print(f"  - per_page.csv     (par page)")
    print(f"  - global_terms.csv (top 500 termes)")
    print(f"  - samples.txt      (phrases-exemples)")


if __name__ == "__main__":
    main()
