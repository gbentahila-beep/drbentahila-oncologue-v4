"""Étape 62 — page « Toux persistante » : toux la nuit, toux sèche ou grasse persistante.

Search Console (90 jours au 12/12/2026), page toux-persistante-cancer-casablanca (532 impressions, position 11,3) :
  - « toux la nuit cancer » : 39 impressions, position 12,6 ;
  - « toux qui persiste cancer » : 32 impressions, position 25,5 ;
  - « toux grasse persistante cancer » : 13 impressions, position 19,2 ;
  - « toux sèche persistante cancer » : 6 impressions, position 15,8.
Ces sujets n'étaient traités que dans la FAQ. Ajouts : H1 « Toux persistante ou la nuit » (comme le titre) ; deux
sections (#nuit, #seche-grasse) entre les causes et les signes d'alerte ; une question de FAQ (toux qui persiste
malgré les traitements) ; sommaire ; dates. La page arabe suit par scripts/arabe/toux_persistante_ar.py.

Usage : python3 scripts/seo/contenu/p62_fr_toux_nuit_seche_grasse.py, puis régénérer la page arabe.
"""
import re
import sys

sys.path.insert(0, "scripts/design")
from outils_pages import ecrire, faq, lire, remplacer  # noqa: E402

F = "toux-persistante-cancer-casablanca.html"
SLUG = "toux-persistante-cancer-casablanca"
DATE = "2026-12-13"
NB = "\xa0"


def nb(h):
    """Espace insécable avant : ? ; ! dans le texte (hors balises)."""
    return re.sub(r"(?:^|>)[^<]*", lambda m: re.sub(r" ([:?;!])", NB + r"\1", m.group(0)), h)


H2_NUIT = "Toux la nuit : faut-il penser à un cancer ?"
H2_TYPE = "Toux sèche ou toux grasse persistante : ce que cela change"
NUIT = nb(
    f'<section class="blk"><h2 id="nuit">{H2_NUIT}</h2>'
    "<p>Une toux qui réveille la nuit inquiète, mais elle est <strong>rarement due à un cancer</strong>. En position "
    "couchée, plusieurs causes bénignes s'aggravent :</p><ul>"
    "<li><strong>L'asthme</strong> : toux sèche en deuxième partie de nuit ou au petit matin, parfois avec des "
    "sifflements ou une gêne pour respirer.</li>"
    "<li><strong>Le reflux gastrique</strong> : toux au coucher ou après un repas copieux ou tardif, parfois avec des "
    "brûlures ou un goût acide dans la bouche.</li>"
    "<li><strong>Le nez qui coule dans la gorge</strong> : en cas de rhinite ou de sinusite, les sécrétions descendent "
    "dans la gorge quand on est allongé.</li>"
    "<li><strong>Une maladie du cœur</strong> : toux ou essoufflement en position allongée, besoin de dormir avec "
    "plusieurs oreillers, jambes qui gonflent. Ces signes demandent un avis médical rapide.</li></ul>"
    "<p>Une toux nocturne n'est pas un signe typique de cancer du poumon. Ce qui doit faire consulter, la nuit comme le "
    "jour, c'est une toux qui <strong>dure plus de 3 semaines</strong>, qui <strong>change</strong> chez un fumeur, ou "
    "qui s'accompagne d'un <a href=\"#alerte\">signe d'alerte</a>. Noter à quel moment la toux survient (au coucher, en "
    "fin de nuit, après les repas) aide votre médecin à en trouver la cause.</p></section>")
TYPE = nb(
    f'<section class="blk"><h2 id="seche-grasse">{H2_TYPE}</h2><ul>'
    "<li><strong>Toux sèche persistante</strong> (sans crachats) : elle évoque d'abord un asthme, un reflux, une toux "
    "qui traîne après une infection, ou un médicament contre la tension artérielle (de la famille des IEC).</li>"
    "<li><strong>Toux grasse persistante</strong> (avec des crachats) : elle évoque plutôt une bronchite chronique, "
    "surtout chez le fumeur, une sinusite, une dilatation des bronches ou une tuberculose.</li></ul>"
    "<p>Le type de toux ne suffit pas à écarter un cancer : un cancer du poumon peut donner une toux sèche comme une "
    "toux grasse. Ce sont la durée, le tabac et les signes associés qui comptent. Des crachats avec du sang, même en "
    "petite quantité, doivent toujours faire consulter rapidement.</p></section>")
FAQ_PERSISTE = (
    "<span class=q>Ma toux persiste malgré les traitements : <span class=nw>est-ce</span> un cancer ?</span>",
    "Le plus souvent non. Après une infection, une toux peut durer jusqu'à 8 semaines, et un sirop ou un antibiotique ne "
    "la raccourcit pas toujours. Si elle dépasse 3 semaines sans s'améliorer, consultez pour en chercher la cause "
    "(asthme, reflux, tuberculose…) : une radiographie des poumons est souvent le premier examen.")

s = lire(F)
# H1 « … ou la nuit … », comme le titre de l'onglet
s = remplacer(s, f'<h1 class="pg-h1">Toux persistante{NB}: <span class=nw>est-ce</span> un signe de cancer{NB}?</h1>',
              f'<h1 class="pg-h1">Toux persistante ou la nuit{NB}: <span class=nw>est-ce</span> un signe de '
              f"cancer{NB}?</h1>")
# nom de la page dans les données structurées = H1 (il reprenait le titre de l'onglet)
s = remplacer(s, '"name":"Toux persistante ou la nuit : quand penser à un cancer ?"',
              '"name":"Toux persistante ou la nuit : est-ce un signe de cancer ?"')
# sections, entre les causes et les signes d'alerte
s = remplacer(s, '<section class="blk"><h2 id="alerte">', NUIT + TYPE + '<section class="blk"><h2 id="alerte">')
ALERTE = f'<a href="#alerte">Quand faut-il s\'inquiéter{NB}?</a>'
s = remplacer(s, ALERTE, nb(f'<a href="#nuit">{H2_NUIT}</a><a href="#seche-grasse">{H2_TYPE}</a>') + ALERTE)
# FAQ : la nouvelle question après « Une toux qui dure est-elle forcément grave ? »
m = re.search(r'<h2 id="faq">.*?<div class="faq-mini"><div class="acc-list">(.*?)</div></div>', s, re.S)
paires = re.findall(r'<details class="acc-it"(?: open="")?><summary>(.*?)</summary><div class="acc-body">(.*?)</div>'
                    r'</details>', m.group(1), re.S)
assert len(paires) == 7, len(paires)
assert "forcément grave" in paires[1][0], paires[1][0]
paires.insert(2, tuple(nb(x) for x in FAQ_PERSISTE))
s = faq(s, "faq", paires)
# dates
s = remplacer(s, "Mis à jour en novembre 2026", "Mis à jour en décembre 2026")
s, n = re.subn(r'"dateModified":"\d{4}-\d{2}-\d{2}"', f'"dateModified":"{DATE}"', s)
assert n == 1, "dateModified"
ecrire(F, s)

sm = lire("sitemap.xml")
for slug in (SLUG, "ar/" + SLUG):
    sm, n = re.subn(r"(<loc>https://drbentahila-oncologue\.ma/" + re.escape(slug) + r"</loc>\s*<lastmod>)"
                    r"\d{4}-\d{2}-\d{2}", r"\g<1>" + DATE, sm)
    assert n == 1, slug
ecrire("sitemap.xml", sm)
print("ok", F)
