#!/usr/bin/env python3
"""
Translate medical French terms in a specific AR page using a per-page dictionary.

Rules:
  - 1st occurrence of <FR> in VISIBLE TEXT → "<AR> (<FR>)"
  - Following occurrences → "<AR>"
  - SKIPS: <script>...</script>, <style>...</style>, all HTML attributes (="...")
  - Order matters: longer phrases first (sub-strings handled by ordering)
  - Replaces both lowercase and Capitalized variants

Usage:
  python3 translate_page_terms.py <page.html> <dict.py>
"""

import importlib.util
import re
import sys
from pathlib import Path

AR_DIR = Path(__file__).resolve().parent.parent / "ar"


def load_dict(dict_path):
    spec = importlib.util.spec_from_file_location("page_dict", dict_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.DICT


def find_protected_ranges(content):
    """Return sorted, merged [(start, end)] ranges to NOT modify."""
    ranges = []
    for m in re.finditer(r'<script[^>]*>.*?</script>', content, re.DOTALL | re.IGNORECASE):
        ranges.append((m.start(), m.end()))
    for m in re.finditer(r'<style[^>]*>.*?</style>', content, re.DOTALL | re.IGNORECASE):
        ranges.append((m.start(), m.end()))
    # All HTML attribute values: ="..." and ='...'
    for m in re.finditer(r'=\s*"[^"]*"', content):
        ranges.append((m.start(), m.end()))
    for m in re.finditer(r"=\s*'[^']*'", content):
        ranges.append((m.start(), m.end()))
    ranges.sort()
    merged = []
    for start, end in ranges:
        if merged and merged[-1][1] >= start:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))
    return merged


def is_protected(pos, ranges):
    """Binary search would be O(log n) — linear is fine for ~50-200 ranges."""
    for start, end in ranges:
        if pos < start:
            return False
        if start <= pos < end:
            return True
    return False


def is_inside_parens(content, pos, length):
    """True if the substring at [pos, pos+length) is inside a (...) pair.
    Walks backward looking for an unmatched '(' before pos, and forward for
    matching ')' after pos+length. Stops at HTML tags (treat '<' as boundary)
    or block-level punctuation so we don't traverse paragraphs.
    """
    # Backward: find an unmatched '('
    depth = 0
    found_open = False
    for i in range(pos - 1, max(-1, pos - 500), -1):
        c = content[i]
        if c == '>':
            break  # Out of inline context, stop searching
        if c == ')':
            depth += 1
        elif c == '(':
            if depth == 0:
                found_open = True
                break
            depth -= 1
    if not found_open:
        return False
    # Forward: find matching ')'
    end_pos = pos + length
    depth = 0
    for j in range(end_pos, min(len(content), end_pos + 500)):
        c = content[j]
        if c == '<':
            return False  # Out of inline context
        if c == '(':
            depth += 1
        elif c == ')':
            if depth == 0:
                return True
            depth -= 1
    return False


def replace_with_protection(content, term, gloss):
    """Replace 1st visible non-parenthesized occurrence of `term` with
    `gloss (term)` and every subsequent visible non-parenthesized occurrence
    with `gloss` only. Occurrences ALREADY between parentheses are left intact
    (assumed to be glosses themselves).
    Returns (new_content, n_replaced)."""
    ranges = find_protected_ranges(content)
    positions = []
    start = 0
    while True:
        pos = content.find(term, start)
        if pos == -1:
            break
        if not is_protected(pos, ranges) and not is_inside_parens(content, pos, len(term)):
            positions.append(pos)
        start = pos + 1
    if not positions:
        return content, 0
    new_content = content
    first_pos = positions[0]
    for pos in reversed(positions):
        replacement = f"{gloss} ({term})" if pos == first_pos else gloss
        new_content = new_content[:pos] + replacement + new_content[pos + len(term):]
    return new_content, len(positions)


def main():
    if len(sys.argv) < 3:
        print("Usage: translate_page_terms.py <page.html> <dict.py>", file=sys.stderr)
        sys.exit(1)
    page = sys.argv[1]
    dict_path = sys.argv[2]
    path = AR_DIR / page
    if not path.exists():
        print(f"Page not found: {path}", file=sys.stderr)
        sys.exit(1)

    DICT = load_dict(dict_path)
    content = path.read_text(encoding="utf-8")
    stats = []

    for fr, ar in DICT:
        variants = [fr]
        if fr and fr[0].islower():
            variants.append(fr[0].upper() + fr[1:])
        total = 0
        first_handled = False
        for v in variants:
            if first_handled:
                # Already added the 1st (term) parenthesis — replace remaining
                # visible occurrences with plain `ar`
                content, n = replace_visible_plain(content, v, ar)
            else:
                content, n = replace_with_protection(content, v, ar)
                if n > 0:
                    first_handled = True
            total += n
        if total > 0:
            stats.append((fr, total))

    path.write_text(content, encoding="utf-8")

    print(f"\n=== {page} ===")
    for term, n in stats:
        print(f"  {n:>3}× {term}")
    print(f"  ---")
    print(f"  Total : {sum(n for _, n in stats)} remplacements")


def replace_visible_plain(content, term, gloss):
    """Replace occurrences in visible non-parenthesized text only."""
    ranges = find_protected_ranges(content)
    positions = []
    start = 0
    while True:
        pos = content.find(term, start)
        if pos == -1:
            break
        if not is_protected(pos, ranges) and not is_inside_parens(content, pos, len(term)):
            positions.append(pos)
        start = pos + 1
    if not positions:
        return content, 0
    new_content = content
    for pos in reversed(positions):
        new_content = new_content[:pos] + gloss + new_content[pos + len(term):]
    return new_content, len(positions)


if __name__ == "__main__":
    main()
