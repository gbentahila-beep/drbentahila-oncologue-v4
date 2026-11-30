"""Étape 5 — page « Toux persistante » (gain rapide).
Titre raccourci (95 -> 45 caractères), description couvrant toux la nuit / sèche / grasse,
FAQ : toux la nuit, bronchites à répétition (recherches réelles : « toux la nuit cancer », « bronchite à répétition cancer »)."""
import sys
sys.path.insert(0, "scripts/design")
from outils_pages import lire, ecrire, remplacer, description, faq  # noqa: E402

F = "toux-persistante-cancer-casablanca.html"
s = lire(F)

NOUVEAU_TITRE = "Toux persistante : est-ce un signe de cancer ?"
s = remplacer(s, "<title>Toux persistante : est-ce un signe de cancer ? Quand consulter à Casablanca | Dr Rita Bentahila</title>",
              f"<title>{NOUVEAU_TITRE}</title>")
ANCIEN_OG = "Toux persistante : est-ce un signe de cancer ? | Dr Rita Bentahila – Oncologue Radiothérapeute Casablanca"
s = remplacer(s, f'<meta content="{ANCIEN_OG}" property=og:title>', f'<meta content="{NOUVEAU_TITRE}" property=og:title>')
s = remplacer(s, f'<meta content="{ANCIEN_OG}" name=twitter:title>', f'<meta content="{NOUVEAU_TITRE}" name=twitter:title>')

s = description(s, "Toux qui dure plus de 3 semaines, la nuit, sèche ou grasse : est-ce un cancer ? "
                   "Causes fréquentes, signes d'alerte, examens. Dr Bentahila, Casablanca.")

s = faq(s, "faq", [
    ("À partir de quand une toux est-elle persistante ?",
     "On parle de toux persistante au-delà de 3 semaines, et de toux chronique au-delà de 8 semaines chez l'adulte. Avant 3 semaines, elle est presque toujours due à une infection banale."),
    ("Une toux qui dure est-elle forcément grave ?",
     "Non. La grande majorité des toux qui durent ont une cause bénigne : infection qui traîne, asthme, reflux, allergie ou médicament. Elles méritent néanmoins un avis médical pour trouver la cause et la traiter."),
    ("Toux sèche ou toux grasse : qu'est-ce que ça change ?",
     "La toux sèche évoque plutôt un asthme, un reflux ou un médicament. La toux grasse, avec des crachats, évoque plutôt une bronchite. Des crachats contenant du sang doivent toujours faire consulter rapidement."),
    ("Une toux la nuit est-elle un signe de cancer ?",
     "Rarement. Une toux qui survient surtout la nuit évoque d'abord un asthme, un reflux gastrique ou un nez qui coule dans la gorge en position couchée. "
     "Comme toute toux, elle doit faire consulter si elle dure plus de 3 semaines ou s'accompagne d'un signe d'alerte (sang dans les crachats, essoufflement, perte de poids)."),
    ("Des bronchites à répétition peuvent-elles cacher un cancer ?",
     "Le plus souvent non : chez le fumeur, il s'agit en général d'une bronchite chronique, et chez le non-fumeur d'un asthme ou d'une infection qui traîne. "
     "En revanche, des infections pulmonaires qui reviennent ou ne guérissent pas, surtout après 40 ans ou chez un fumeur, justifient au moins une radiographie du thorax."),
    ("Une radio des poumons normale suffit-elle à me rassurer ?",
     "Pas toujours. Une radio normale est rassurante, mais elle peut manquer une petite lésion. En cas de signes d'alerte ou de tabagisme, votre médecin peut demander un scanner du thorax."),
    ("Quel médecin consulter pour une toux qui dure ?",
     "Commencez par votre médecin traitant ou un pneumologue. Un oncologue intervient seulement si un cancer est suspecté ou confirmé."),
])
ecrire(F, s)
print("ok", F)
