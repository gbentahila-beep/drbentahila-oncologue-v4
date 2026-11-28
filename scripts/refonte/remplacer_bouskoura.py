#!/usr/bin/env python3
"""Remplace le lieu de consultation de Bouskoura (Hôpital Universitaire International
Mohammed VI) par l'Hôpital Général de Casablanca (clinique, Sidi Bernoussi)."""
import glob, json, re, sys

HGC = "Hôpital Général de Casablanca"
MAPS = "https://maps.app.goo.gl/Lnyy2DgucrrvQGXc9"
EMBED = "https://www.google.com/maps?q=H%C3%B4pital%20G%C3%A9n%C3%A9ral%20de%20Casablanca%20Sidi%20Bernoussi&output=embed"
ADDR = {"@type": "PostalAddress", "streetAddress": "Sidi Bernoussi", "addressLocality": "Casablanca",
        "addressRegion": "Casablanca-Settat", "addressCountry": "MA"}

TXT = [
    (r"https://www\.google\.com/maps/embed\?pb=[^\"' >]*Mohammed%20VI[^\"' >]*", EMBED),
    (r"Hôpital Universitaire International Mohammed VI\s*\((?:Bouskoura)\)", f"{HGC} (Sidi Bernoussi)"),
    (r"Hôpital Universitaire International Mohammed VI,? (?:-|—)? ?Bouskoura", f"{HGC}, Sidi Bernoussi"),
    (r"Hôpital Universitaire International Mohammed VI", HGC),
    (r"Hôpital Mohammed VI,? Bouskoura", f"{HGC}, Sidi Bernoussi"),
    (r"Hôpital Mohammed VI", HGC),
    (r"et Mohammed VI \(Bouskoura\)", f"et l'{HGC} (Sidi Bernoussi)"),
    (r"Bouskoura \(" + HGC + r"\)", f"Sidi Bernoussi ({HGC})"),
    (r"Bouskoura · Route P 3011", "Sidi Bernoussi · Casablanca"),
    (r"Route P 3011,? ?Bouskoura", "Sidi Bernoussi, Casablanca"),
    (r"Oncologue Casablanca & Bouskoura", "Oncologue à Casablanca"),
    (r"(?:à |)Casablanca et Bouskoura", lambda m: m.group(0).replace(" et Bouskoura", "")),
    (r"Casablanca ou Bouskoura", "Casablanca (Cheikh Khalifa ou Sidi Bernoussi)"),
    (r"Casablanca & Bouskoura", "Casablanca"),
    (r"Cheikh Khalifa & Bouskoura", "Cheikh Khalifa & Sidi Bernoussi"),
    (r"\((Bouskoura)\)", "(Sidi Bernoussi)"),
    (r"Bouskoura", "Sidi Bernoussi"),
    (r"Sidi Bernoussi, Sidi Bernoussi", "Sidi Bernoussi"),
    (r"\(Sidi Bernoussi\) \(Sidi Bernoussi\)", "(Sidi Bernoussi)"),
    (r"<div class=ft-ct>Hôpitaux</div>", "<div class=ft-ct>Lieux de consultation</div>"),
    (r"Hôpital Cheikh Khalifa, Casablanca", "Hôpital Universitaire International Cheikh Khalifa, Casablanca"),
]


def fix_text(t):
    for a, b in TXT:
        t = re.sub(a, b, t)
    return t


def walk(o):
    if isinstance(o, dict):
        name = str(o.get("name", ""))
        if "Mohammed VI" in name or name.startswith(HGC):
            n = {"@type": "MedicalClinic", "name": HGC, "address": dict(ADDR), "hasMap": MAPS}
            if "telephone" in o:
                n["telephone"] = o["telephone"]
            return n
        if o.get("@type") == "PostalAddress" and o.get("addressLocality") == "Bouskoura":
            return dict(ADDR)
        if o.get("@type") == "GeoCoordinates" and abs(float(o.get("latitude", 0)) - 33.4689) < 0.01:
            return None
        if o.get("@type") == "City" and o.get("name") == "Bouskoura":
            return None
        r = {}
        for k, v in o.items():
            w = walk(v)
            if w is not None:
                r[k] = w
        return r
    if isinstance(o, list):
        return [w for w in (walk(x) for x in o) if w is not None]
    if isinstance(o, str):
        return fix_text(o)
    return o


def process(s):
    parts = re.split(r"(<script[^>]*ld\+json[^>]*>.*?</script>)", s, flags=re.S)
    for i, p in enumerate(parts):
        m = re.match(r"(<script[^>]*ld\+json[^>]*>)(.*?)(</script>)", p, re.S)
        if m:
            d = walk(json.loads(m.group(2)))
            parts[i] = m.group(1) + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + m.group(3)
        else:
            parts[i] = fix_text(p)
    return "".join(parts)


if __name__ == "__main__":
    files = sys.argv[1:] or glob.glob("*.html") + glob.glob("scripts/refonte/contenus/*.py")
    for f in files:
        s = open(f, encoding="utf-8").read()
        n = process(s) if f.endswith(".html") else fix_text(s)
        if n != s:
            open(f, "w", encoding="utf-8").write(n)
