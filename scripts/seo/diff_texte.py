"""Texte visible retiré (-) et ajouté (+) d'une page par rapport à HEAD (ou à une référence git)."""
import difflib, re, subprocess, sys
from bs4 import BeautifulSoup
f = sys.argv[1]; ref = sys.argv[2] if len(sys.argv) > 2 else "HEAD"
def morceaux(h):
    s = BeautifulSoup(h, "lxml")
    for t in s(["script", "style", "head"]): t.decompose()
    return [re.sub(r"\s+", " ", x).strip() for x in s.get_text("\n").split("\n") if x.strip()]
a = morceaux(subprocess.run(["git", "show", f"{ref}:{f}"], capture_output=True, text=True).stdout)
b = morceaux(open(f, encoding="utf-8").read())
for l in difflib.unified_diff(a, b, lineterm="", n=0):
    if l.startswith(("---", "+++", "@@")): continue
    print(l[:200])
