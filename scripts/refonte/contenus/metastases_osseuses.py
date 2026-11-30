from _modele_a import page_a

ALD_META = ("<li><strong>Prise en charge :</strong> le traitement entre dans le cadre de l'affection de longue durée "
            "(ALD) de votre cancer ; il est couvert par l'AMO, la CNSS, la CNOPS et la plupart des mutuelles, après "
            "accord préalable.</li>")
FAQ_META = ("Comment fonctionne la prise en charge AMO, CNSS ou CNOPS ?",
            "Le traitement entre dans le cadre de l'affection de longue durée (ALD) de votre cancer. Après un accord "
            "préalable, une grande partie des soins est prise en charge.")

CONTENT = page_a(
    fichier="metastases-osseuses-casablanca.html",
    nom="les métastases osseuses",
    essentiel=[
        "<strong>De quoi s'agit-il ?</strong> Des localisations dans les os d'un cancer qui a commencé ailleurs (sein, "
        "prostate, poumon, rein, thyroïde…). Ce n'est pas un cancer de l'os.",
        "<strong>Les objectifs</strong> : soulager la douleur, éviter les fractures et protéger la moelle épinière.",
        "<strong>Quels traitements ?</strong> La radiothérapie soulage la douleur chez la majorité des patients ; "
        "s'y ajoutent les traitements du cancer d'origine et des médicaments qui renforcent l'os.",
        "<strong>Est-ce pris en charge ?</strong> Oui, dans le cadre de l'affection de longue durée (ALD) du cancer "
        "d'origine.",
        "<strong>Par où commencer ?</strong> Une consultation avec vos imageries et le dossier de votre cancer.",
    ],
    comprendre=(
        "<p>Les métastases osseuses se forment quand des cellules d'un cancer atteignent les os. Elles touchent le "
        "plus souvent la colonne vertébrale, le bassin, le fémur, les côtes et le crâne.</p>"
        "<h3>Les signes</h3>"
        "<p>Une douleur osseuse qui persiste, notamment la nuit, une fracture survenue après un choc minime, ou parfois "
        "des signes de compression de la moelle épinière.</p>"
        '<div style="background:#fdecec;border-left:4px solid #c0392b;padding:.9rem 1.1rem;margin:1.2rem 0;'
        'border-radius:6px;"><strong>Urgence :</strong> une faiblesse ou des fourmillements dans les jambes, des '
        "troubles pour uriner ou aller à la selle, chez une personne qui a des métastases osseuses, doivent faire "
        "consulter immédiatement aux urgences. Il peut s'agir d'une compression de la moelle épinière.</div>"
    ),
    examens=[
        ["Scintigraphie osseuse ou TEP-scanner", "Repérer toutes les zones osseuses atteintes"],
        ["Scanner ou IRM de la zone douloureuse", "Évaluer le risque de fracture ou de compression de la moelle"],
        ["Prise de sang (calcium, marqueurs)", "Rechercher un excès de calcium et suivre le cancer d'origine"],
    ],
    examens_note="Ces examens sont choisis selon le cancer d'origine et les symptômes.",
    traitements=(
        "<h3>La radiothérapie pour soulager</h3>"
        "<p>La <a href=\"radiotherapie-externe-casablanca\">radiothérapie</a> est le traitement de référence des "
        "métastases douloureuses. En une à quelques séances courtes, elle soulage la douleur chez la majorité des "
        "patients, en quelques jours à quelques semaines, pour plusieurs mois. Elle peut être refaite si besoin.</p>"
        "<h3>La radiothérapie stéréotaxique</h3>"
        "<p>Quand les métastases sont peu nombreuses, la <a href=\"radiotherapie-stereotaxique-sbrt-casablanca\">"
        "radiothérapie stéréotaxique</a>, très précise, peut viser un contrôle durable (voir "
        "<a href=\"oligometastases-casablanca\">oligométastases</a>).</p>"
        "<h3>La chirurgie</h3>"
        "<p>Elle est proposée pour stabiliser un os fragilisé ou fracturé (souvent le fémur) ou pour décomprimer la "
        "moelle épinière. Une radiothérapie complète ensuite le traitement.</p>"
        "<h3>Les traitements médicaux</h3>"
        "<p>Les traitements du cancer d'origine (<a href=\"hormonotherapie-casablanca\">hormonothérapie</a>, "
        "<a href=\"chimiotherapie-casablanca\">chimiothérapie</a>, <a href=\"immunotherapie-casablanca\">"
        "immunothérapie</a>, <a href=\"therapies-ciblees-casablanca\">thérapies ciblées</a>) agissent aussi sur les "
        "métastases. Des médicaments qui renforcent l'os réduisent le risque de fracture ; ils nécessitent un "
        "contrôle dentaire avant de commencer.</p>"
    ),
    quotidien=[
        ("La radiothérapie va-t-elle vraiment soulager ma douleur ?",
         "Chez la majorité des patients, oui. L'effet apparaît en quelques jours à quelques semaines et dure plusieurs "
         "mois. Les antalgiques sont poursuivis en attendant."),
        ("Puis-je continuer à marcher ?",
         "Oui, dans la plupart des cas. Si un os porteur (fémur, bassin, colonne) est fragilisé, des précautions ou une "
         "chirurgie de consolidation peuvent être conseillées."),
        ("Pourquoi un contrôle dentaire ?",
         "Les médicaments qui renforcent l'os peuvent, rarement, abîmer l'os de la mâchoire. Des dents en bon état "
         "réduisent ce risque."),
        ("Quand dois-je consulter en urgence ?",
         "En cas de faiblesse ou de fourmillements des jambes, de troubles urinaires ou digestifs nouveaux, ou de douleur "
         "brutale après un choc minime."),
    ],
    faq=[
        ("Qu'est-ce qu'une métastase osseuse ?",
         "Une localisation dans un os d'un cancer qui a commencé ailleurs (sein, prostate, poumon, rein…). Ce n'est pas "
         "un cancer de l'os."),
        ("La radiothérapie soulage-t-elle la douleur ?",
         "Oui, chez la majorité des patients, souvent en une à quelques séances seulement."),
        ("Combien de séances de radiothérapie ?",
         "Souvent une seule ou quelques séances pour soulager la douleur ; davantage pour certaines situations."),
        ("Peut-on vivre longtemps avec des métastases osseuses ?",
         "Oui, souvent, notamment dans les cancers du sein et de la prostate, grâce aux traitements actuels."),
        ("Quels sont les signes d'urgence ?",
         "Une faiblesse des jambes, des fourmillements, des troubles pour uriner ou aller à la selle : consultez "
         "immédiatement aux urgences."),
        FAQ_META,
    ],
    coordination="votre oncologue, votre chirurgien orthopédiste et les autres médecins qui suivent votre cancer",
    ald=ALD_META,
    apporter="imageries récentes (scintigraphie, TEP-scanner, IRM ; images sur CD ou clé USB), comptes-rendus du cancer "
             "d'origine et des traitements en cours",
    cta_titre="Des métastases osseuses vous font souffrir ?",
    description="Métastases osseuses à Casablanca : soulager la douleur par la radiothérapie, prévenir les fractures, "
                "traitements du cancer d'origine. Dr Rita Bentahila.",
)
