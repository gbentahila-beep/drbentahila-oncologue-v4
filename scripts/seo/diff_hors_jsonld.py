"""Affiche les différences d'une page hors JSON-LD (balise par balise) par rapport à HEAD."""
import difflib, re, subprocess, sys
f = sys.argv[1]
def morceaux(h):
    h = re.sub(r'<script[^>]*ld\+json[^>]*>.*?</script>', '[JSON-LD]', h, flags=re.S)
    return re.findall(r'<[^>]+>|[^<]+', h)
a = morceaux(subprocess.run(["git", "show", f"HEAD:{f}"], capture_output=True, text=True).stdout)
b = morceaux(open(f, encoding="utf-8").read())
for l in difflib.unified_diff(a, b, lineterm="", n=0):
    if not l.startswith(("---", "+++", "@@")):
        print(l[:220])
