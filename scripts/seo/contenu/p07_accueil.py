"""Étape 5 — accueil (cible « oncologue Casablanca »).
Titre commençant par « Oncologue Casablanca » (comme les sites qui sortent en tête), description, phrase de spécialité
avec liens vers curiethérapie / col / endomètre / prostate (absents du texte de l'accueil), adresse officielle de
Cheikh Khalifa, question « Que soigne un oncologue ? » (question affichée par Google pour « oncologue Casablanca »)."""
import json
import re
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer, description, texte  # noqa: E402

F = "index.html"
s = lire(F)

NOUVEAU_TITRE = "Oncologue Casablanca : Dr Rita Bentahila, radiothérapeute"
s = remplacer(s, "<title>Oncologue Radiothérapeute Casablanca | Dr Rita Bentahila</title>", f"<title>{NOUVEAU_TITRE}</title>")
s = remplacer(s, '<meta content="Oncologue Radiothérapeute Casablanca | Dr Rita Bentahila" property=og:title>',
              f'<meta content="{NOUVEAU_TITRE}" property=og:title>')
s = remplacer(s, '<meta content="Dr Rita Bentahila, Oncologue Radiothérapeute, Casablanca" name=twitter:title>',
              f'<meta content="{NOUVEAU_TITRE}" name=twitter:title>')

s = description(s, "Oncologue à Casablanca : le Dr Rita Bentahila, oncologue radiothérapeute, traite les cancers par radiothérapie, "
                   "curiethérapie et traitements médicaux.")

s = remplacer(s,
    "<p class=trt-intro>Deux grandes familles de traitements, souvent associées. Le choix est fait <strong>avec vous</strong>, selon votre cas.</p>",
    "<p class=trt-intro>Deux grandes familles de traitements, souvent associées. Le choix est fait <strong>avec vous</strong>, selon votre cas.</p>"
    "<p class=trt-intro>Le Dr Bentahila réalise notamment la <a href=curietherapie-casablanca>curiethérapie</a> à haut débit des cancers du "
    "<a href=cancer-col-uterus-casablanca>col de l'utérus</a>, de l'<a href=cancer-endometre-casablanca>endomètre</a> et de la "
    "<a href=cancer-prostate-casablanca>prostate</a> : à l'Hôpital Cheikh Khalifa, et dans une clinique partenaire pour les patients "
    "suivis à l'Hôpital Général. Voir aussi les <a href=cancers-gynecologiques-casablanca>cancers gynécologiques</a>.</p>")

s = remplacer(s, "</svg>Bd Mohamed Taïeb Naciri, Hay Hassani, Casablanca</p>",
              "</svg>Casa Oum Rabii, Avenue Mohamed Taieb Naciri, Hay Hassani, Casablanca</p>")

# FAQ : nouvelle question en 2e position (visible + données structurées).
Q = "Que soigne un oncologue ?"
R = ("Un oncologue, ou cancérologue, est le médecin spécialiste du cancer : il établit le plan de traitement et en assure le suivi. "
     "L'oncologue radiothérapeute, comme le Dr Bentahila, traite les cancers par radiothérapie et curiethérapie, et prescrit aussi "
     "les traitements médicaux (chimiothérapie, immunothérapie, thérapies ciblées, hormonothérapie), en lien avec le chirurgien.")
m = re.search(r"<section class=\"sec sec-blanc\" id=faq>.*?<div class=acc-list>(<details class=acc-it open>.*?</details>)", s, re.S)
assert m and "Qui est le Dr Rita Bentahila ?" in m.group(1)
s = s[:m.end(1)] + f"<details class=acc-it><summary>{Q}</summary><div class=acc-body><p>{R}</p></div></details>" + s[m.end(1):]

j = re.search(r'(<script type="application/ld\+json">)(.*?)(</script>)', s, re.S)
d = json.loads(j.group(2))
faqs = [n for n in d["@graph"] if n.get("@type") == "FAQPage"]
assert len(faqs) == 1 and faqs[0]["mainEntity"][0]["name"] == "Qui est le Dr Rita Bentahila ?"
faqs[0]["mainEntity"].insert(1, {"@type": "Question", "name": Q, "acceptedAnswer": {"@type": "Answer", "text": texte(R)}})
# Adresse de l'hôpital dans les données structurées : déjà à la forme officielle (vérification).
assert "Casa Oum Rabii, Avenue Mohamed Taieb Naciri, Hay Hassani" in j.group(2)
s = s[:j.start(2)] + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + s[j.end(2):]

ecrire(F, s)
print("ok", F)
