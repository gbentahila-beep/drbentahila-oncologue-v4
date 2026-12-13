"""Étape 55 — page française « Ganglion gonflé » : répondre aux recherches réelles (Search Console, 90 jours au 12/12/2026).

La page est loin (position moyenne 28) sur les requêtes générales (« ganglion gonflé », « gros ganglion »),
mais déjà en 1re page ou presque sur des requêtes précises qu'elle ne traite pas vraiment :
  - « ganglions mésentériques chez l'adulte » (2), « ganglion au foie » (2-6), « ganglion au poumon » (6),
    « ganglion hypermétabolique définition », « ganglions aortiques » : ganglions vus à l'imagerie ;
  - « creux sus-claviculaire gonflé » (10), « ganglion sus-claviculaire gauche », « ganglions gonflés cou »,
    « ganglions sous mentonniers gonflés », « ganglion aine cancer symptôme » : selon l'endroit ;
  - « comment reconnaître un ganglion cancéreux », « taille ganglion cancéreux » ;
  - « en combien de temps un ganglion disparaît » (14), « pourquoi les ganglions gonflent ».
Ajouts : sections « Ganglion gonflé selon l'endroit », « Ganglion vu sur un scanner, une échographie ou un
PET-scan », « Ganglion gonflé chez l'enfant » ; compléments des sections existantes ; titre, description,
question de FAQ reformulée ; sommaire ; dateModified et lastmod du sitemap.

Usage : python3 scripts/seo/contenu/p55_fr_ganglion_lieux_compte_rendu.py
"""
import re
import sys

sys.path.insert(0, "scripts/design")
from outils_pages import description, ecrire, faq_reponse, lire, remplacer  # noqa: E402

F = "ganglion-gonfle-cancer-casablanca.html"
SLUG = "ganglion-gonfle-cancer-casablanca"
DATE = "2026-12-13"
NB = " "


def nb(h):
    """Typographie française : espace insécable avant : ? ; ! (texte seulement, pas dans les balises)."""
    return re.sub(r"(?:^|>)[^<]*", lambda m: re.sub(r" ([:?;!])", NB + r"\1", m.group(0)), h)


s = lire(F)

# 1. Pourquoi un ganglion gonfle
s = remplacer(s, "Quand ils gonflent, c'est qu'ils réagissent à quelque chose.</p>",
              "Quand ils gonflent, c'est qu'ils réagissent à quelque chose.</p>" + nb(
                  "<p><strong>Pourquoi un ganglion gonfle-t-il ?</strong> Face à un microbe, les globules blancs du "
                  "ganglion se multiplient pour le combattre : le ganglion grossit, devient parfois sensible, puis "
                  "reprend sa taille une fois l'infection guérie. En médecine, un ganglion gonflé s'appelle une "
                  "<strong>adénopathie</strong>.</p>"))

# 2. Bénin ou cancéreux : titre plus proche des recherches + nuance
ANCIEN_H2 = f"Rassurant ou inquiétant{NB}: comment faire la différence{NB}?"
NOUVEAU_H2 = f"Ganglion bénin ou cancéreux{NB}: comment faire la différence{NB}?"
s = remplacer(s, f'<h2 id="rassurant">{ANCIEN_H2}</h2>', f'<h2 id="rassurant">{NOUVEAU_H2}</h2>')
s = remplacer(s, f'<a href="#rassurant">{ANCIEN_H2}</a>', f'<a href="#rassurant">{NOUVEAU_H2}</a>')
i = s.index('<div class="callout callout-alerte"><strong>Consultez aussi rapidement</strong>')
j = s.index("</div>", i) + len("</div>")
s = s[:j] + nb(
    "<p>Aucun de ces signes, pris seul, ne permet de dire qu'un ganglion est cancéreux ou non : un ganglion de "
    "tuberculose peut être dur et indolore, et un cancer ne donne pas toujours un gros ganglion. C'est "
    "l'ensemble des signes qui oriente, et seule la biopsie apporte une certitude.</p>") + s[j:]

# 3. Causes : parasite (toxoplasmose) ; la griffure de chat (bactérie) va avec les infections proches
s = remplacer(s, "(angine, otite, dent, plaie)" + NB + ":", "(angine, otite, dent, plaie, griffure de chat)" + NB + ":")
s = remplacer(s, "<li><strong>Un virus</strong> : rhume, grippe, mononucléose…</li>".replace(" :", NB + ":"),
              nb("<li><strong>Un virus ou un parasite</strong> : rhume, grippe, mononucléose, toxoplasmose"
                 "…</li>"))

# 4. Nouvelles sections, avant « Que faire et quels examens ? »
LIEUX = nb(
    '<section class="blk"><h2 id="emplacement">Ganglion gonflé selon l\'endroit</h2>'
    "<ul>"
    "<li><strong>Dans le cou ou sous la mâchoire</strong> (ganglions sous-mandibulaires, sous le menton) : "
    "c'est l'endroit le plus fréquent. La cause est le plus souvent une angine, une infection dentaire, une "
    "otite ou un rhume. Un ganglion du cou qui persiste chez un adulte, surtout fumeur, ou qui s'accompagne "
    "d'une voix enrouée, d'une gêne pour avaler ou d'un mal de gorge qui dure, doit être examiné (voir les "
    '<a href="cancers-orl-casablanca">cancers ORL</a>).</li>'
    "<li><strong>Au-dessus de la clavicule</strong> (creux sus-claviculaire) : un ganglion à cet endroit doit "
    "toujours être vérifié, même petit. À gauche, il peut révéler une maladie du ventre (on parle de ganglion "
    "de Troisier) ; à droite, une maladie du thorax (poumon, œsophage).</li>"
    "<li><strong>Sous l'aisselle</strong> : souvent à cause d'une plaie ou d'une infection de la main ou du "
    "bras, d'une griffure de chat ou d'un vaccin récent dans le bras. Chez la femme, un ganglion de l'aisselle "
    "qui persiste fait examiner les seins (voir les "
    '<a href="symptomes-cancer-sein-casablanca">symptômes du cancer du sein</a>).</li>'
    "<li><strong>Au pli de l'aine</strong> : de petits ganglions souples y sont souvent palpables chez "
    "l'adulte, sans gravité. Ils gonflent après une plaie ou une infection de la jambe ou du pied, ou une "
    "infection génitale. Un ganglion de l'aine qui grossit ou persiste sans cause doit être montré au "
    "médecin.</li>"
    "</ul></section>"
)

COMPTE_RENDU = nb(
    '<section class="blk"><h2 id="compte-rendu">Ganglion vu sur un scanner, une échographie ou un PET-scan</h2>'
    "<p>Certains ganglions sont trop profonds pour être sentis sous les doigts : ils sont découverts sur un "
    "examen d'imagerie, parfois fait pour une tout autre raison. Voici ce que veulent dire les termes les plus courants du compte rendu :</p>"
    "<ul>"
    "<li><strong>Adénopathie</strong> : ganglion plus gros que la normale. Le mot ne veut pas dire cancer.</li>"
    "<li><strong>Infracentimétrique</strong> (ou petit axe de moins de 1 cm) : ganglion de taille normale, le "
    "plus souvent sans signification.</li>"
    "<li><strong>Réactionnel</strong> ou <strong>inflammatoire</strong> : ganglion qui réagit à une infection "
    "ou à une inflammation, en général bénin.</li>"
    "<li><strong>Hile graisseux conservé</strong> (à l'échographie) : aspect normal du ganglion, plutôt "
    "rassurant.</li>"
    "<li><strong>Hypermétabolique</strong> ou <strong>fixant</strong> (au PET-scan) : le ganglion consomme "
    "beaucoup de sucre. Cela peut se voir avec un cancer, mais aussi avec une infection ou une inflammation "
    "(tuberculose, sarcoïdose). Ce n'est donc pas une preuve de cancer.</li>"
    "</ul>"
    "<p><strong>Où sont ces ganglions profonds ?</strong> Dans le thorax, entre les deux poumons "
    "(ganglions <strong>médiastinaux</strong>) ou à l'entrée des poumons (<strong>hilaires</strong>) ; dans "
    "le ventre, autour de l'intestin (<strong>mésentériques</strong>), le long de l'aorte (ganglions "
    "<strong>lombo-aortiques</strong>) ou près du foie (<strong>hile hépatique</strong>). Chez l'adulte, de "
    "petits ganglions mésentériques sont fréquents et le plus souvent sans gravité.</p>"
    "<p>Ce qui compte, c'est la taille, le nombre, l'évolution entre deux examens et le contexte (maladie "
    "connue, symptômes). Selon les cas, le médecin propose une simple surveillance, un autre examen ou une "
    'biopsie. Vous pouvez aussi demander un <a href="second-avis-cancer-maroc">second avis</a> sur un '
    "compte rendu qui vous inquiète.</p></section>"
)

ENFANTS = nb(
    '<section class="blk"><h2 id="enfants">Ganglion gonflé chez l\'enfant</h2>'
    "<p>Chez l'enfant, les ganglions gonflés sont très fréquents, surtout dans le cou, car il fait de "
    "nombreuses infections (gorge, oreilles, rhumes). Dans la grande majorité des cas, ils sont bénins et "
    "diminuent seuls en quelques semaines.</p>"
    "<p>Consultez le pédiatre si le ganglion <strong>mesure plus de 2 cm</strong> ou grossit, s'il est "
    "<strong>dur et fixe</strong>, s'il <strong>persiste plus de 4 à 6 semaines</strong>, s'il se trouve "
    "<strong>au-dessus de la clavicule</strong>, ou s'il s'accompagne d'une fièvre qui dure, de sueurs la "
    "nuit, d'une perte de poids ou d'une fatigue inhabituelle. Consultez aussi rapidement si le ganglion "
    "devient rouge, chaud et très douloureux : il peut s'être infecté et nécessiter un traitement.</p>"
    "</section>"
)

s = remplacer(s, '<section class="blk"><h2 id="bilan">',
              LIEUX + COMPTE_RENDU + ENFANTS + '<section class="blk"><h2 id="bilan">')

# 5. Sommaire
s = remplacer(s, '<a href="#causes">Les causes possibles</a>',
              '<a href="#causes">Les causes possibles</a>'
              "<a href=\"#emplacement\">Ganglion gonflé selon l'endroit</a>"
              '<a href="#compte-rendu">Ganglion vu sur un scanner, une échographie ou un PET-scan</a>'
              "<a href=\"#enfants\">Ganglion gonflé chez l'enfant</a>")

# 6. FAQ : question formulée comme la recherche « en combien de temps un ganglion disparaît »
s = faq_reponse(
    s, f"<span class=q>Combien de temps un ganglion <span class=nw>peut-il</span> rester gonflé{NB}?</span>",
    nb("Après une infection banale, un ganglion diminue en général en 2 à 6 semaines. Il peut ensuite rester "
       "un petit ganglion souple, sans gravité. S'il ne diminue pas après 3 à 4 semaines, ou s'il grossit, "
       "consultez votre médecin."),
    nouvelle_question=f"<span class=q>En combien de temps un ganglion gonflé <span class=nw>disparaît-il</span>{NB}?</span>")

# 7. Titre et description (requêtes « comment reconnaître un ganglion cancéreux », « ganglions gonflés cou »)
TITRE = "Ganglion gonflé : bénin ou cancéreux ? | Dr Bentahila"  # titres du site : espaces simples
s = remplacer(s, "<title>Ganglion gonflé : est-ce grave ? Quand consulter | Dr Bentahila</title>",
              f"<title>{TITRE}</title>")
s = description(s, "Ganglion gonflé au cou, sous l'aisselle ou à l'aine : causes, signes d'un ganglion suspect, "
                   "délai normal et examens. Par le Dr Rita Bentahila, oncologue.")

# 8. Dates
s = remplacer(s, "Mis à jour en novembre 2026", "Mis à jour en décembre 2026")
s, n = re.subn(r'"dateModified":"\d{4}-\d{2}-\d{2}"', f'"dateModified":"{DATE}"', s)
assert n == 1, "dateModified"
ecrire(F, s)

sm = lire("sitemap.xml")
sm, n = re.subn(r"(<loc>https://drbentahila-oncologue\.ma/" + SLUG + r"</loc>\s*<lastmod>)\d{4}-\d{2}-\d{2}",
                r"\g<1>" + DATE, sm)
assert n == 1, "lastmod"
ecrire("sitemap.xml", sm)
print("ok", F)
