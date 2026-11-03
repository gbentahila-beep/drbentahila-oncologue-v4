#!/usr/bin/env python3
"""
Add an Arabic gloss (in parentheses) AFTER the first occurrence of each Latin
term in an AR page — without changing subsequent occurrences.

Used for medical markers / hormones / acronyms that should stay in Latin
(international convention), but with an Arabic explanation on first appearance.

Usage:
  python3 add_first_occurrence_gloss.py <page.html> <gloss_dict.py>

Dict format (in gloss_dict.py):
  DICT = [
      ("ACTH", "هرمون قشر الكظر"),
      ("prolactine", "هرمون البرولاكتين"),
      ...
  ]
"""

import importlib.util
import sys
from pathlib import Path

AR_DIR = Path(__file__).resolve().parent.parent / "ar"


def load_dict(dict_path):
    spec = importlib.util.spec_from_file_location("gloss_dict", dict_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.DICT


def find_protected_ranges(content):
    """Return sorted, merged [(start, end)] ranges to NOT modify."""
    import re as _re
    ranges = []
    for m in _re.finditer(r'<script[^>]*>.*?</script>', content, _re.DOTALL | _re.IGNORECASE):
        ranges.append((m.start(), m.end()))
    for m in _re.finditer(r'<style[^>]*>.*?</style>', content, _re.DOTALL | _re.IGNORECASE):
        ranges.append((m.start(), m.end()))
    for m in _re.finditer(r'=\s*"[^"]*"', content):
        ranges.append((m.start(), m.end()))
    for m in _re.finditer(r"=\s*'[^']*'", content):
        ranges.append((m.start(), m.end()))
    ranges.sort()
    merged = []
    for s, e in ranges:
        if merged and merged[-1][1] >= s:
            merged[-1] = (merged[-1][0], max(merged[-1][1], e))
        else:
            merged.append((s, e))
    return merged


def is_protected(pos, ranges):
    for s, e in ranges:
        if pos < s:
            return False
        if s <= pos < e:
            return True
    return False


def is_inside_parens(content, pos, length):
    depth = 0
    found_open = False
    for i in range(pos - 1, max(-1, pos - 500), -1):
        c = content[i]
        if c == '>':
            break
        if c == ')':
            depth += 1
        elif c == '(':
            if depth == 0:
                found_open = True
                break
            depth -= 1
    if not found_open:
        return False
    end_pos = pos + length
    depth = 0
    for j in range(end_pos, min(len(content), end_pos + 500)):
        c = content[j]
        if c == '<':
            return False
        if c == '(':
            depth += 1
        elif c == ')':
            if depth == 0:
                return True
            depth -= 1
    return False


def add_gloss_first_occurrence(content, term, gloss):
    """Add ' (gloss)' AFTER the first VISIBLE non-parenthesized occurrence.
    Returns (new_content, applied: bool)."""
    ranges = find_protected_ranges(content)
    start = 0
    while True:
        pos = content.find(term, start)
        if pos == -1:
            return content, False
        if not is_protected(pos, ranges) and not is_inside_parens(content, pos, len(term)):
            insert_at = pos + len(term)
            next_chunk = content[insert_at:insert_at + len(gloss) + 4]
            if f"({gloss}" in next_chunk:
                return content, False
            new_content = content[:insert_at] + f" ({gloss})" + content[insert_at:]
            return new_content, True
        start = pos + 1


def main():
    if len(sys.argv) < 3:
        print("Usage: add_first_occurrence_gloss.py <page.html> <dict.py>", file=sys.stderr)
        sys.exit(1)
    page = sys.argv[1]
    dict_path = sys.argv[2]
    path = AR_DIR / page
    if not path.exists():
        print(f"Page not found: {path}", file=sys.stderr)
        sys.exit(1)

    DICT = load_dict(dict_path)
    content = path.read_text(encoding="utf-8")
    applied = []

    for term, gloss in DICT:
        content, ok = add_gloss_first_occurrence(content, term, gloss)
        if ok:
            applied.append(term)

    path.write_text(content, encoding="utf-8")

    print(f"\n=== {page} — gloss première occurrence ===")
    for term in applied:
        print(f"  + {term}")
    print(f"  Total glose ajoutées : {len(applied)}")


if __name__ == "__main__":
    main()
