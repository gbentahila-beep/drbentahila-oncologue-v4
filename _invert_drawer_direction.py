#!/usr/bin/env python3
"""
Phase 2 — normalize and invert the .mob-drawer / .mob-overlay direction.

Across the ~17 CSS bundles, replace ALL .mob-drawer positioning/animation
rules with a single canonical version that:

  * FR (LTR, default) — anchored to LEFT, hidden as translate3d(-100%,0,0),
    opens by sliding from the LEFT, shadow on the right.
  * AR (RTL, via [dir="rtl"] OR the legacy inline style="…rtl…" attribute)
    — anchored to RIGHT, hidden as translate3d(100%,0,0), opens by sliding
    from the RIGHT, shadow on the left.

Uses transform (GPU compositor) for 60fps animation on low-end Android.

The legacy `right:-100%` + `transition:right .3s` variant is stripped.
The .mob-drawer.open and any [dir=rtl] / [style*="rtl"] variants are
rewritten consistently.
"""
from __future__ import annotations
import pathlib, re, sys

CSS_DIR = pathlib.Path(__file__).resolve().parent / 'css'

# Canonical FR rules (LTR default — anchored LEFT)
FR_DRAWER_RULE = (
    '.mob-drawer{position:fixed;top:0;left:0;width:min(340px,85vw);height:100vh;'
    'background:#fff;z-index:9999;display:flex;flex-direction:column;'
    'overflow-y:auto;-webkit-overflow-scrolling:touch;overscroll-behavior:contain;'
    'transform:translate3d(-100%,0,0);'
    'transition:transform .3s cubic-bezier(.4,0,.2,1),visibility 0s linear .3s;'
    'will-change:transform;'
    'box-shadow:4px 0 24px rgba(0,43,92,.15)}'
)
FR_DRAWER_OPEN = '.mob-drawer.open{transform:translate3d(0,0,0)}'

# AR override (matches [dir="rtl"] or legacy [style*="rtl"])
RTL_OVERRIDE = (
    '[dir="rtl"] .mob-drawer,.mob-drawer[dir="rtl"],.mob-drawer[style*="rtl"]'
    '{left:auto;right:0;'
    'transform:translate3d(100%,0,0);'
    'box-shadow:-4px 0 24px rgba(0,43,92,.15)}'
)

# Overlay — keep simple (display none/block), no transform animation
OVERLAY_RULE  = '.mob-overlay{display:none;position:fixed;inset:0;background:rgba(0,0,0,.5);z-index:9998}'
OVERLAY_OPEN  = '.mob-overlay.open{display:block}'
MENU_OPEN     = 'body.menu-open{overflow:hidden}'

# Marker for idempotency
MARKER = '/*drawer-dir-v2*/'

# Regexes to identify and STRIP existing .mob-drawer position/animation rules
# (we keep .mob-drawer-h, .mob-drawer-close, .mob-drawer .md-*, etc. untouched).
STRIP_PATTERNS = [
    # .mob-drawer{ ... } — base positioning (without dash)
    re.compile(r'\.mob-drawer\b(?!-)[^,{}]*\{[^}]*(?:position|transform|right:|left:|transition)[^}]*\}'),
    # .mob-drawer.open{ ... }
    re.compile(r'\.mob-drawer\.open\b[^,{}]*\{[^}]+\}'),
    # [dir=rtl] / [dir="rtl"] .mob-drawer variants
    re.compile(r'\[dir\s*=\s*"?rtl"?\][^,{]*\.mob-drawer\b[^,{]*\{[^}]+\}'),
    # .mob-drawer[dir=rtl] / .mob-drawer[style*="rtl"]
    re.compile(r'\.mob-drawer\[(?:dir|style)[^]]*\][^,{]*\{[^}]+\}'),
    # .mob-overlay{ ... } base
    re.compile(r'\.mob-overlay\b[^,{}]*\{[^}]+\}'),
    re.compile(r'\.mob-overlay\.open\b[^,{}]*\{[^}]+\}'),
    # @media .mob-drawer[style*=rtl] overrides (legacy)
    re.compile(r'@media[^{]+\{\s*\.mob-drawer\[style[^}]+\}[^}]*\}'),
    # body.menu-open
    re.compile(r'body\.menu-open\b[^,{}]*\{[^}]+\}'),
]

# Tail block we append to every patched bundle
TAIL = (
    MARKER +
    FR_DRAWER_RULE +
    FR_DRAWER_OPEN +
    RTL_OVERRIDE +
    OVERLAY_RULE +
    OVERLAY_OPEN +
    MENU_OPEN
)

def main():
    files = sorted(CSS_DIR.glob('site-*.css'))
    patched = skipped = 0
    for p in files:
        s = p.read_text(encoding='utf-8')
        if MARKER in s:
            skipped += 1; continue
        # Only touch files that mention .mob-drawer positioning at all
        if '.mob-drawer' not in s and '.mob-overlay' not in s:
            continue
        original = s
        # Strip legacy positioning rules
        for pat in STRIP_PATTERNS:
            s = pat.sub('', s)
        # Clean up double semicolons / empty rules
        s = re.sub(r';;+', ';', s)
        s = re.sub(r'\}\s*\}', '}}', s)
        # Append canonical
        s = s.rstrip() + '\n' + TAIL + '\n'
        if s != original:
            p.write_text(s, encoding='utf-8')
            patched += 1
            print(f"  patched: {p.name}")
    print(f"\npatched={patched} skipped={skipped}")

if __name__ == '__main__':
    main()
