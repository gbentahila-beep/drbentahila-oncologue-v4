"""Étape 5 — page « Deuxième avis » (gain rapide ; conversion très forte).
Casablanca et « second avis » dans le titre ; preuve d'expertise (formation Gustave Roussy, Curie, Bergonié — sans
affiliation actuelle) ; réponse aux recherches de la diaspora (« gustave roussy 2eme avis »)."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer, description, faq  # noqa: E402

F = "second-avis-cancer-maroc.html"
s = lire(F)

ANCIEN_TITRE = "Deuxième avis en cancérologie au Maroc | Dr Rita Bentahila"
NOUVEAU_TITRE = "Deuxième avis cancer à Casablanca | Dr Rita Bentahila"
s = remplacer(s, f"<title>{ANCIEN_TITRE}</title>", f"<title>{NOUVEAU_TITRE}</title>")
s = remplacer(s, f'<meta content="{ANCIEN_TITRE}" property=og:title>', f'<meta content="{NOUVEAU_TITRE}" property=og:title>')
s = remplacer(s, f'<meta content="{ANCIEN_TITRE}" name=twitter:title>', f'<meta content="{NOUVEAU_TITRE}" name=twitter:title>')

ANCIEN_H1 = "Deuxième avis cancer au Maroc\u00a0: pourquoi, quand et comment le demander\u00a0?"
NOUVEAU_H1 = "Deuxième avis (second avis) en cancérologie à Casablanca\u00a0: pourquoi, quand, comment\u00a0?"
s = remplacer(s, f'<h1 class="pg-h1">{ANCIEN_H1}</h1>', f'<h1 class="pg-h1">{NOUVEAU_H1}</h1>')
s = remplacer(s, '"name":"%s"' % ANCIEN_H1.replace("\u00a0", " "), '"name":"%s"' % NOUVEAU_H1.replace("\u00a0", " "))

s = description(s, "Deuxième avis (second avis) sur un cancer à Casablanca : relecture du dossier par une oncologue radiothérapeute "
                   "formée à Gustave Roussy et à Curie.")

s = remplacer(s,
    "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle donne des deuxièmes avis sur les traitements "
    "médicaux comme sur la radiothérapie, après relecture complète du dossier et consultation, et rédige un compte rendu pour votre médecin.</p>",
    "<p>Le <strong>Dr Rita Bentahila</strong> est oncologue-radiothérapeute à Casablanca. Elle donne des deuxièmes avis sur les traitements "
    "médicaux comme sur la radiothérapie, après relecture complète du dossier et consultation, et rédige un compte rendu pour votre médecin.</p>"
    "<p>Elle s'appuie sur une formation dans de grands centres européens de cancérologie : internat à l'Institut Gustave Roussy, "
    "à l'Institut Curie et dans les hôpitaux de Sorbonne Université, puis exercice à l'Institut Bergonié (Bordeaux). "
    "Elle connaît donc de l'intérieur les recommandations suivies en France et en Europe. "
    '<a href="a-propos-casablanca">Voir son parcours</a>.</p>')

s = remplacer(s,
    "Les patients venant d'autres pays d'Afrique sont reçus en consultation à Casablanca. Voir <a href=\"patients-africains-cancer-maroc\">patients africains</a>.",
    "Les patients venant d'autres pays d'Afrique ou d'Europe sont reçus en consultation à Casablanca. "
    "Voir <a href=\"patients-africains-cancer-maroc\">patients africains</a> et <a href=\"patients-internationaux\">patients internationaux</a>.")

s = faq(s, "faq", [
    ("Ai-je le droit de demander un deuxième avis ?",
     "Oui. C'est un droit du patient, et vous n'avez pas besoin de l'accord de votre médecin."),
    ("Mon médecin va-t-il mal le prendre ?",
     "C'est une démarche courante en cancérologie. Le compte rendu du deuxième avis peut d'ailleurs lui être transmis."),
    ("Le deuxième avis retarde-t-il le traitement ?",
     "Non, s'il est organisé rapidement : il est en général obtenu en quelques jours."),
    ("Faut-il aller en France pour avoir un deuxième avis ?",
     "Pas forcément. Le Dr Bentahila, formée à l'Institut Gustave Roussy et à l'Institut Curie, donne des deuxièmes avis en consultation à Casablanca, "
     "à partir des mêmes recommandations internationales. Elle n'exerce pas dans ces instituts : l'avis est donné à Casablanca, avec votre dossier complet."),
    ("Peut-on donner un avis sans consultation ?",
     "Un avis fiable demande une consultation avec relecture du dossier et examen."),
    ("Quels documents faut-il ?",
     "Le compte rendu de biopsie ou d'opération, les imageries avec les images, les prises de sang et le traitement proposé."),
])
ecrire(F, s)
print("ok", F)
