"""Étape 59 — page arabe « فين تعالج » : horaires dans la réponse sur le rendez-vous à Cheikh Khalifa.

La réponse française (p58) donne « du lundi au vendredi, de 9 h à 17 h » ; la réponse arabe (p57) ne les donnait pas.
Même texte dans la page et dans la FAQ des données structurées (n=2). Dates déjà au 2026-12-13 (p57).

Usage : python3 scripts/seo/contenu/p59_ar_rendez_vous_horaires.py && python3 scripts/arabe/audit.py
"""
import sys

sys.path.insert(0, "scripts/design")
from outils_pages import ecrire, lire, remplacer  # noqa: E402

F = "ar/radiotherapie-ou-se-faire-traiter-casablanca.html"
s = lire(F)
s = remplacer(s, "وتقترح عليك الكتابة تاريخًا في المستشفى الجامعي الدولي الشيخ خليفة بن زايد (الحي الحسني).",
              "وتقترح عليك الكتابة تاريخًا في المستشفى الجامعي الدولي الشيخ خليفة بن زايد (الحي الحسني)، من الاثنين "
              "إلى الجمعة، من 9 صباحًا إلى 5 مساءً.", n=2)
ecrire(F, s)
print("ok", F)
