"""Hub Guides patients : cartes des deux nouveaux guides (Ramadan et traitement, lymphœdème du bras),
dans « Traitements & vie du patient », après « Après une radiothérapie ». Idempotent."""

F = "articles-cancer-casablanca.html"


def carte(href, titre, desc):
    return (f'<a class="subtype-card" href="{href}"> <span class="subtype-card-t">{titre}</span> '
            f'<span class="subtype-card-d">{desc}</span> <span class="subtype-card-cta">Lire l\'article</span> </a>')


ANCRE = carte("apres-radiotherapie-casablanca", "Après une radiothérapie",
              "Récupération, reprise des activités, suivi et signes d'alerte.")
NOUVELLES = (carte("ramadan-traitement-cancer-casablanca", "Ramadan et traitement du cancer",
                   "Jeûner ou non selon le traitement, horaires des médicaments, signes d'alerte.")
             + carte("lymphoedeme-bras-cancer-sein-casablanca", "Lymphœdème du bras",
                     "Après un cancer du sein : premiers signes, traitement et gestes du quotidien."))

s = open(F, encoding="utf-8").read()
if "ramadan-traitement-cancer-casablanca" not in s:
    assert s.count(ANCRE) == 1
    s = s.replace(ANCRE, ANCRE + NOUVELLES)
    open(F, "w", encoding="utf-8").write(s)
    print("hub Guides patients : 2 cartes ajoutées")
else:
    print("hub Guides patients : déjà à jour")
