#!/usr/bin/env python3
"""
Guard against the "article image rendered in the header/footer" regression.

Rule on every HTML page:
  1) The first <source> inside the nav-logo <picture> MUST point to img00.webp.
  2) The first <source> inside the .ft-logo <picture> MUST point to img00.webp.

Exits 0 if all pages comply, 1 with a human-readable report otherwise.

Usage:
  python3 scripts/check_logo_sources.py                  # scans all *.html
  python3 scripts/check_logo_sources.py path/to/foo.html # checks just one
  python3 scripts/check_logo_sources.py --staged         # only files staged for commit
"""
from __future__ import annotations
import pathlib, re, sys, subprocess

# Accept both .webp (preferred) and .avif as long as it's the logo asset.
ALLOWED_FIRST_SOURCES = {"img00.webp", "img00.avif"}

# Regex anchors
NAV_LOGO_RE = re.compile(
    r'<a\b[^>]*\bclass\s*=\s*"?nav-logo[^>]*>\s*'      # <a class=nav-logo ...>
    r'<picture\b[^>]*>'                                 #   <picture>
    r'(?P<inner>(?:[^<]|<source\b[^>]*>)+)'             #     <source>… (no other tags before <img>)
    r'<img\b[^>]*>',
    flags=re.DOTALL,
)

FT_LOGO_RE = re.compile(
    r'<picture\b[^>]*>'
    r'(?P<inner>(?:[^<]|<source\b[^>]*>)+)'
    r'<img\b[^>]*\bclass\s*=\s*"?ft-logo[^>]*>',
    flags=re.DOTALL,
)

FIRST_SRCSET_RE = re.compile(r'<source\b[^>]*\bsrcset\s*=\s*"?([^\s">]+)', re.IGNORECASE)


def first_source(picture_inner: str) -> str | None:
    m = FIRST_SRCSET_RE.search(picture_inner)
    return m.group(1) if m else None


def check_file(path: pathlib.Path) -> list[tuple[str, str, str]]:
    """Return a list of (location, found_src, expected) violations."""
    src = path.read_text(encoding="utf-8", errors="replace")
    violations: list[tuple[str, str, str]] = []

    # nav-logo (the desktop header logo block — may appear multiple times if
    # there are language-shell variants; check each)
    found_nav = False
    for m in NAV_LOGO_RE.finditer(src):
        found_nav = True
        src_value = first_source(m.group("inner"))
        if src_value not in ALLOWED_FIRST_SOURCES:
            violations.append(("nav-logo", src_value or "(none)", "img00.webp"))
    # Pages that have a header at all must have at least one nav-logo block
    if not found_nav and "class=nav-logo" in src.replace('"', ''):
        violations.append(("nav-logo", "(parse failed)", "img00.webp"))

    # ft-logo (footer logo)
    for m in FT_LOGO_RE.finditer(src):
        src_value = first_source(m.group("inner"))
        if src_value not in ALLOWED_FIRST_SOURCES:
            violations.append(("ft-logo", src_value or "(none)", "img00.webp"))

    return violations


def collect_targets(argv: list[str]) -> list[pathlib.Path]:
    root = pathlib.Path(__file__).resolve().parent.parent

    if "--staged" in argv:
        try:
            out = subprocess.check_output(
                ["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR"],
                cwd=root, text=True,
            )
        except subprocess.CalledProcessError:
            return []
        return [root / line for line in out.splitlines()
                if line.endswith(".html") and (root / line).exists()]

    explicit = [pathlib.Path(a) for a in argv if not a.startswith("--")]
    if explicit:
        return [p if p.is_absolute() else (root / p) for p in explicit]

    return sorted(root.glob("*.html"))


def main(argv: list[str]) -> int:
    targets = collect_targets(argv)
    if not targets:
        print("check_logo_sources: no HTML files to scan, nothing to do.")
        return 0

    all_violations: dict[pathlib.Path, list[tuple[str, str, str]]] = {}
    for p in targets:
        if not p.is_file():
            continue
        v = check_file(p)
        if v:
            all_violations[p] = v

    if not all_violations:
        print(f"check_logo_sources: ✓ {len(targets)} HTML file(s) clean — "
              f"every nav-logo and ft-logo <picture> points to img00.webp first.")
        return 0

    print("check_logo_sources: ✗ violations detected\n")
    for path, vs in sorted(all_violations.items()):
        rel = path.name if path.parent == pathlib.Path(__file__).resolve().parent.parent \
              else path.relative_to(pathlib.Path.cwd()) if path.is_absolute() else path
        print(f"  {rel}")
        for where, got, expected in vs:
            print(f"    • first <source> in {where} → srcset={got!r} (expected {expected!r})")
        print()

    n = sum(len(v) for v in all_violations.values())
    print(f"{n} violation(s) across {len(all_violations)} file(s). "
          "Fix the broken <source> srcset or remove the stray <source> tags.")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
