#!/usr/bin/env python3
"""
Pour une page AR donnée, extrait toutes les phrases du body contenant du latin.
Sortie : chaque phrase avec ses mots latins surlignés + son contexte.

Usage: python3 extract_latin_sentences.py <page-name>
   ex: python3 extract_latin_sentences.py a-propos-casablanca.html
"""

import re
import sys
from pathlib import Path
from html.parser import HTMLParser

AR_DIR = Path(__file__).resolve().parent.parent / "ar"

LATIN_WORD_RE = re.compile(r"[A-Za-zÀ-ÖØ-öø-ÿ]{2,}")
TAGS_DROP = {"script", "style", "noscript"}

WHITELIST = {
    "bentahila", "rita", "dr", "casablanca", "maroc",
    "ritabentahila", "gmail", "com", "ma", "fr", "ar", "en",
}


class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip_depth = 0
        self.parts = []
        self.current_tag_stack = []

    def handle_starttag(self, tag, attrs):
        if tag in TAGS_DROP:
            self.skip_depth += 1
        self.current_tag_stack.append(tag)

    def handle_endtag(self, tag):
        if tag in TAGS_DROP and self.skip_depth > 0:
            self.skip_depth -= 1
        if self.current_tag_stack and self.current_tag_stack[-1] == tag:
            self.current_tag_stack.pop()

    def handle_data(self, data):
        if self.skip_depth > 0:
            return
        text = data.strip()
        if text:
            # Add a separator between segments for clean sentence splitting
            self.parts.append(text)


def main():
    if len(sys.argv) < 2:
        print("Usage: extract_latin_sentences.py <page>", file=sys.stderr)
        sys.exit(1)
    page = sys.argv[1]
    path = AR_DIR / page
    if not path.exists():
        print(f"Not found: {path}", file=sys.stderr)
        sys.exit(1)

    html = path.read_text(encoding="utf-8")
    p = TextExtractor()
    p.feed(html)
    full = " ".join(p.parts)
    # Split into sentences-ish
    sentences = re.split(r"(?<=[.!؟?])\s+|\n+", full)
    sentences = [s.strip() for s in sentences if s.strip()]

    matches = []
    for s in sentences:
        latins = [w for w in LATIN_WORD_RE.findall(s) if w.lower() not in WHITELIST]
        if latins and len(s) > 15:
            matches.append((s, latins))

    print(f"=== Phrases avec latin dans {page} ({len(matches)} phrases) ===\n")
    for i, (s, latins) in enumerate(matches, 1):
        print(f"--- #{i} ---")
        print(f"PHRASE : {s}")
        uniq = sorted(set(w.lower() for w in latins))
        print(f"LATIN  : {', '.join(uniq)}")
        print()


if __name__ == "__main__":
    main()
