#!/usr/bin/env python3
"""Génère les blocs WordPress/Kadence de la page d'accueil Lacabane.Yoga.

Structure : Kadence Row Layout (kadence/rowlayout) + Section (kadence/column).
Contenus : blocs natifs WordPress (titre, paragraphe, image, boutons, liste, détails).
Style : palette globale Kadence (--global-paletteN) + lacabane-kadence.css.

Usage : python3 build.py  ->  écrit blocs/*.html et accueil-complet.html
Pour modifier un texte : changer ici, relancer, recoller la section.
"""
import json
import os
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = "/wp-content/uploads/lacabane/"  # dossier où téléverser les images (voir README)
MOMOYOGA = "https://www.momoyoga.com/lacabaneyoga/page"
MAIL_RESA = "reservation.lacabane.yoga@gmail.com"
MAIL_FORFAIT = "lacabane.yoga@gmail.com"

# Pages prévues par l'arborescence du brief
P_STUDIO = "/studio-lucil/"
P_COURS = "/cours-tarifs/"
P_RETRAITES = "/retraites-ateliers/"
P_CONTACT = "/contact-acces/"


def j(attrs):
    return json.dumps(attrs, ensure_ascii=False, separators=(",", ":"))


def t(s):
    """Texte -> HTML (échappe & < >, garde les apostrophes typographiques)."""
    return escape(s, quote=False)


# ---------- blocs natifs ----------
def heading(text, level=2, cls=None):
    a = {}
    if level != 2:
        a["level"] = level
    if cls:
        a["className"] = cls
    c = "wp-block-heading" + (f" {cls}" if cls else "")
    head = f"<!-- wp:heading {j(a)} -->" if a else "<!-- wp:heading -->"
    return f'{head}\n<h{level} class="{c}">{t(text)}</h{level}>\n<!-- /wp:heading -->'


def para(html, cls=None):
    if cls:
        return f'<!-- wp:paragraph {j({"className": cls})} -->\n<p class="{cls}">{html}</p>\n<!-- /wp:paragraph -->'
    return f"<!-- wp:paragraph -->\n<p>{html}</p>\n<!-- /wp:paragraph -->"


def p(text, cls=None):
    return para(t(text), cls)


def image(file, alt, cls=None):
    a = {"sizeSlug": "large", "linkDestination": "none"}
    if cls:
        a["className"] = cls
    c = "wp-block-image size-large" + (f" {cls}" if cls else "")
    return (f"<!-- wp:image {j(a)} -->\n"
            f'<figure class="{c}"><img src="{IMG}{file}" alt="{escape(alt)}"/></figure>\n'
            "<!-- /wp:image -->")


def button(text, url, outline=False):
    if outline:
        head = f'<!-- wp:button {j({"className": "is-style-outline"})} -->'
        div = '<div class="wp-block-button is-style-outline">'
    else:
        head, div = "<!-- wp:button -->", '<div class="wp-block-button">'
    return (f'{head}\n{div}<a class="wp-block-button__link wp-element-button" href="{escape(url)}">{t(text)}</a></div>\n'
            "<!-- /wp:button -->")


def buttons(*btns):
    return '<!-- wp:buttons -->\n<div class="wp-block-buttons">' + "\n".join(btns) + "</div>\n<!-- /wp:buttons -->"


def ulist(items_html, cls=None):
    a = j({"className": cls}) + " " if cls else ""
    c = "wp-block-list" + (f" {cls}" if cls else "")
    lis = "\n".join(f"<!-- wp:list-item -->\n<li>{i}</li>\n<!-- /wp:list-item -->" for i in items_html)
    return f'<!-- wp:list {a}-->\n<ul class="{c}">{lis}</ul>\n<!-- /wp:list -->'.replace("<!-- wp:list -->", "<!-- wp:list -->")


def details(q, answer_html, open_=False):
    head = f'<!-- wp:details {j({"showContent": True})} -->' if open_ else "<!-- wp:details -->"
    o = " open" if open_ else ""
    return (f'{head}\n<details class="wp-block-details"{o}><summary>{t(q)}</summary>'
            f"{para(answer_html)}</details>\n<!-- /wp:details -->")


def group(inner, cls):
    return (f'<!-- wp:group {j({"className": cls})} -->\n<div class="wp-block-group {cls}">'
            + "\n".join(inner) + "</div>\n<!-- /wp:group -->")


def raw(html):
    return f"<!-- wp:html -->\n{html}\n<!-- /wp:html -->"


# ---------- blocs Kadence ----------
def row(uid, cols, layout, cls, *columns, extra=None):
    a = {"uniqueID": uid, "columns": cols, "colLayout": layout, "className": cls}
    if extra:
        a.update(extra)
    return f"<!-- wp:kadence/rowlayout {j(a)} -->\n" + "\n".join(columns) + "\n<!-- /wp:kadence/rowlayout -->"


def col(uid, n, inner, cls=None):
    a = {"id": n, "uniqueID": uid}
    if cls:
        a["className"] = cls
    return f"<!-- wp:kadence/column {j(a)} -->\n" + "\n".join(inner) + "\n<!-- /wp:kadence/column -->"


# ---------- sections ----------
S = {}

S["01-accueil-hero"] = row(
    "_lcb01", 1, "equal", "lcb-band lcb-hero",
    col("_lcb01a", 1, [
        p("Yoga à Uccle, Bruxelles", "lcb-kicker"),
        heading("Entre les arbres, retrouver son souffle.", 1),
        p("À Lacabane, le yoga se vit comme une exploration : du souffle, du mouvement, de la musique et un espace pour revenir à soi. Découvrez une pratique en petit groupe, au cœur de la nature à Uccle.", "lcb-lead"),
        buttons(button("Découvrir les cours", P_COURS), button("Explorer les retraites", P_RETRAITES, True)),
        p("Uccle · Tapis sur place · Parking gratuit", "lcb-facts"),
    ], "lcb-card"),
    extra={"bgImg": IMG + "studio-dessin.jpg", "bgImgSize": "cover", "bgImgPosition": "60% 55%"},
)

S["02-le-lieu"] = row(
    "_lcb02", 2, "equal", "lcb-band lcb-middle",
    col("_lcb02a", 1, [
        p("Le lieu", "lcb-kicker"),
        heading("Une cabane pour bouger, respirer et se retrouver."),
        p("Lacabane est un studio au cœur de la nature, où le yoga devient un moment suspendu, dédié à l’amour, au partage et à la communion avec l’instant présent.", "lcb-lede"),
        para("Au <strong>60 rue du Roseau</strong>, Lacabane vous invite à prendre une pause entre les arbres. Le souffle accompagne le mouvement et chaque séance laisse une place au ressenti, à la présence et à l’exploration."),
        buttons(button("Le studio &amp; Lucil".replace("&amp;", "&"), P_STUDIO, True)),
    ]),
    col("_lcb02b", 2, [image("seance-dessin.jpg", "Dessin au crayon d’une séance en petit groupe dans le studio", "lcb-photo")]),
)

PICTO_ATELIER = ('<svg class="lcb-picto" viewBox="0 0 300 120" aria-hidden="true"><g fill="none" stroke="#9A5064" stroke-width="6" stroke-linecap="round">'
                 '<path d="M60 90c30-60 60-60 90 0s60 60 90 0"/></g><circle cx="150" cy="40" r="10" fill="#3E4778"/>'
                 '<circle cx="60" cy="90" r="8" fill="#3E4778"/><circle cx="240" cy="90" r="8" fill="#3E4778"/></svg>')

S["03-trois-facons"] = "\n".join([
    row("_lcb03h", 1, "equal", "lcb-band lcb-bg-lavande lcb-tight-bottom",
        col("_lcb03ha", 1, [heading("Trois façons de découvrir Lacabane"),
                            p("Des cours chaque semaine, des ateliers ponctuels et des retraites.", "lcb-muted")])),
    row("_lcb03", 3, "equal", "lcb-band lcb-bg-lavande lcb-tight-top lcb-cards",
        col("_lcb03a", 1, [
            image("seance-dessin.jpg", "Dessin au crayon d’un cours en petit groupe au studio", "lcb-thumb"),
            heading("Les cours", 3),
            p("Popcorn Yoga le lundi, Flow créatif le mercredi : du souffle, de la musique et un mouvement libre, en petit groupe.", "lcb-muted"),
            para(f'<a href="{P_COURS}">Voir les cours de la semaine</a>', "lcb-link"),
            p("À partir de 15,50 € le cours avec un forfait.", "lcb-small"),
        ], "lcb-white"),
        col("_lcb03b", 2, [
            raw(PICTO_ATELIER),
            heading("Les ateliers", 3),
            p("Prendre un temps pour approfondir une expérience, autour du mouvement, de la danse ou de l’exploration sensorielle.", "lcb-muted"),
            para(f'<a href="{P_RETRAITES}">Découvrir l’agenda</a>', "lcb-link"),
            p("Afficher cette carte seulement si des ateliers sont programmés.", "lcb-small"),
        ], "lcb-white"),
        col("_lcb03c", 3, [
            image("retraite-longere.jpg", "Longère en pierre et son jardin, lieu de la retraite en Bretagne", "lcb-thumb"),
            heading("Les retraites", 3),
            p("Prolonger la pratique et s’offrir une parenthèse au bord de la mer, en Bretagne.", "lcb-muted"),
            para(f'<a href="{P_RETRAITES}">Découvrir les retraites</a>', "lcb-link"),
            p("Prochaine édition à annoncer.", "lcb-small"),
        ], "lcb-white")),
])


def day(uid, n, name, hour, title, sub, body, tag, extra=()):
    return col(uid, n, [
        group([p(name, "lcb-dname"), p(hour, "lcb-hour")], "lcb-when"),
        heading(title, 3),
        p(sub, "lcb-muted"),
        *body, *extra,
        p(tag, "lcb-tag"),
    ], "lcb-day")


S["04-cours-semaine"] = "\n".join([
    row("_lcb04h", 1, "equal", "lcb-band lcb-tight-bottom",
        col("_lcb04ha", 1, [heading("Les cours de la semaine"),
                            p("Deux rendez-vous en petit groupe, à réserver sur le planning en ligne.", "lcb-muted")])),
    row("_lcb04", 2, "equal", "lcb-band lcb-tight-top lcb-week",
        day("_lcb04a", 1, "Lundi", "19 h – 20 h", "Popcorn Yoga", "Vinyasa revisité, avec Lucil, chaque lundi soir", [
            p("Un flow libre et vivant, inspiré du vinyasa. Un yoga inclusif où chacun peut explorer son mouvement naturel : la musique guide le rythme, le souffle accompagne chaque geste et le corps trouve sa propre danse."),
            p("Une invitation à :"),
            ulist([t(x) for x in ["éveiller votre yogi·ni intérieur·e", "écouter et découvrir votre Soi profond",
                                  "ressentir profondément votre corps",
                                  "explorer les dimensions physiques, émotionnelles et énergétiques du yoga"]]),
        ], "Un interlude où l’amour devient espace et mouvement."),
        day("_lcb04b", 2, "Mercredi", "9 h – 10 h", "Flow créatif", "Chaque mercredi matin", [
            p("Un espace pour écrire, bouger, créer et laisser le flow faire le reste."),
        ], "Ici, il ne s’agit pas d’être parfait, mais d’être authentique.",
            extra=[image("studio-dessin-large.jpg", "Dessin au crayon du studio prêt pour la séance : tapis, briques et bolsters", "lcb-wide")]),
        ),
    row("_lcb04b2", 1, "equal", "lcb-band lcb-tight-top",
        col("_lcb04ba", 1, [buttons(button("Réserver un cours", MOMOYOGA), button("Voir les tarifs", P_COURS, True))])),
])

PRICES = [
    ("Cours à l’unité", "1 cours", "20 €", "", "En ligne, sur Momoyoga", True),
    ("Forfait découverte", "3 cours", "40 €", "soit 13,33 € le cours", "Auprès de Lucil, par e-mail", True),
    ("Forfait 5 cours", "valable 1 mois", "90 €", "soit 18 € le cours", "Auprès de Lucil, par e-mail", False),
    ("Forfait 10 cours", "valable 3 mois", "165 €", "soit 16,50 € le cours", "Auprès de Lucil, par e-mail", False),
    ("Forfait 20 cours", "valable 6 mois", "310 €", "soit 15,50 € le cours", "Auprès de Lucil, par e-mail", False),
]
S["05-tarifs"] = "\n".join([
    row("_lcb05h", 1, "equal", "lcb-band lcb-tight-bottom",
        col("_lcb05ha", 1, [heading("Tarifs"),
                            p("Commencez par un cours ou par le forfait découverte, puis choisissez le forfait qui suit votre rythme.", "lcb-muted")])),
    row("_lcb05", 5, "equal", "lcb-band lcb-tight-top lcb-prices",
        *[col(f"_lcb05{chr(97 + i)}", i + 1, [
            heading(n, 3), p(q, "lcb-qty"), p(a, "lcb-amt"), para(t(per) if per else "&nbsp;", "lcb-per"), p(h, "lcb-how"),
        ], "lcb-price" + (" lcb-start" if start else "")) for i, (n, q, a, per, h, start) in enumerate(PRICES)]),
    row("_lcb05b", 2, "left-golden", "lcb-band lcb-tight-top lcb-buy",
        col("_lcb05ba", 1, [para(f"Les forfaits sont en vente directe auprès de Lucil : écrivez à <strong>{MAIL_FORFAIT}</strong>.")]),
        col("_lcb05bb", 2, [buttons(button("Commander un forfait", f"mailto:{MAIL_FORFAIT}?subject=Forfait%20Lacabane.Yoga"))], "lcb-right")),
])

S["06-lucil"] = row(
    "_lcb06", 2, "equal", "lcb-band lcb-middle",
    col("_lcb06a", 1, [image("pratique-fenetre.jpg", "Lucil en posture d’étirement latéral devant les fenêtres ouvertes sur la forêt", "lcb-arch")]),
    col("_lcb06b", 2, [
        p("Rencontrer Lucil", "lcb-kicker"),
        heading("Le mouvement comme fil conducteur."),
        para("Chaque posture est une escale.<br>Chaque respiration, un paysage.", "lcb-quote"),
        p("« Depuis l’enfance, le mouvement m’habite, à travers la danse, l’art et la création. Diplômée en design industriel et après dix années dans le stylisme, j’ai découvert que le mouvement le plus authentique naît de l’intérieur : du Soi. Le yoga a transformé ma vie. Aujourd’hui, je transmets cette pratique comme on partage un voyage. »"),
        ulist(["<strong>Design industriel</strong><br>Diplômée", "<strong>Stylisme</strong><br>Dix années",
               "<strong>Hatha &amp; Vinyasa</strong><br>Organical Alchemy School, Paris"], "lcb-path"),
        para("<strong>Où Lucil enseigne le Popcorn Yoga</strong>"),
        ulist([t(x) for x in ["Au studio Lacabane.Yoga", "Dans des lieux insolites", "En pleine nature",
                              "En séances privées, individuelles ou en groupe"]], "lcb-chips"),
        buttons(button("Lire le parcours de Lucil", P_STUDIO)),
    ]),
)

S["07-retraite"] = row(
    "_lcb07", 2, "equal", "lcb-dark lcb-flush",
    col("_lcb07a", 1, [image("bretagne-golfe.jpg", "Le golfe du Morbihan à Locmariaquer : barques sur l’eau calme et maison au toit orange sur la rive", "lcb-fill")], "lcb-fill-col"),
    col("_lcb07b", 2, [
        p("Retraite signature", "lcb-kicker"),
        heading("The Magic is in Me, une parenthèse face à la mer."),
        p("Une invitation à ralentir et à explorer le mouvement, le souffle et la présence dans un cadre intime en Bretagne."),
        p("À AJOUTER DANS L’ÉDITEUR : un bloc « Formulaire » Kadence avec les champs Prénom, E-mail, Retraite concernée (liste : The Magic is in Me, prochaine édition / Toute retraite à venir) et Message (facultatif). Texte du bouton : « Être informé de la prochaine retraite ». Puis supprimer ce paragraphe.", "lcb-todo"),
        p("Édition passée : mai 2026, Locmariaquer, golfe du Morbihan. Six jours dans une longère face à la mer, neuf places, deux pratiques par jour.", "lcb-past"),
    ], "lcb-ret-txt"),
)

INFO = [
    ("Adresse", "60 rue du Roseau<br>1180 Uccle, Bruxelles"),
    ("Heures d’ouverture", "Le studio ouvre selon le planning des cours, disponible en ligne. Merci de le consulter avant de venir."),
    ("Équipements", "Des tapis de yoga sont disponibles sur place."),
    ("Accès et parking", "Le studio se situe sur la droite, le long du terrain de tennis, avec le parking et le club house dans le dos. Le parking est gratuit."),
    ("Vestiaires", "Un vestiaire est à votre disposition au club house."),
    ("Contact", f'<a href="tel:+32471886128">+32 471 88 61 28</a><br><a href="mailto:{MAIL_RESA}">{MAIL_RESA}</a>'),
]
S["08-preparer-sa-venue"] = "\n".join([
    row("_lcb08h", 1, "equal", "lcb-band lcb-tight-bottom",
        col("_lcb08ha", 1, [p("Préparer sa venue", "lcb-kicker"), heading("Tout est prévu, il suffit de venir.")])),
    *[row(f"_lcb08{r}", 3, "equal", "lcb-band lcb-tight-top lcb-tight-bottom lcb-info",
          *[col(f"_lcb08{r}{k}", k + 1, [heading(h, 3), para(d)]) for k, (h, d) in enumerate(INFO[r * 3:r * 3 + 3])])
      for r in range(2)],
    row("_lcb08b", 1, "equal", "lcb-band lcb-tight-top",
        col("_lcb08ba", 1, [buttons(
            button("Itinéraire", "https://www.google.com/maps/search/?api=1&query=60+rue+du+Roseau+1180+Uccle"),
            button("Voir le planning", MOMOYOGA, True),
            button("Poser une question", f"mailto:{MAIL_RESA}", True))])),
])

FAQ = [
    ("Quel cours choisir pour une première séance ?", "<em>Réponse à rédiger avec Lucil.</em>", True),
    ("Quand le studio est-il ouvert ?", "Le studio ouvre selon le planning des cours, disponible en ligne sur Momoyoga. Merci de le consulter avant de venir.", False),
    ("Dois-je apporter mon tapis ?", "Non, des tapis sont disponibles sur place. Vous pouvez aussi venir avec le vôtre.", False),
    ("Où se garer ?", "Le parking est gratuit. Avec le parking et le club house dans le dos, le studio se trouve sur la droite, le long du terrain de tennis.", False),
    ("Comment réserver et annuler ?", f"Le cours à l’unité (20 €) se réserve et se paie en ligne sur Momoyoga. Les forfaits (découverte, 5, 10 ou 20 cours) s’achètent directement auprès de Lucil, en écrivant à {MAIL_FORFAIT}. <em>Règles d’annulation à ajouter une fois validées.</em>", False),
    ("Proposez-vous des cours privés ?", f"Oui, Lucil propose des séances privées de Popcorn Yoga, individuelles ou en groupe, au studio, en pleine nature ou dans des lieux insolites. Écrivez à {MAIL_RESA} pour en parler.", False),
]
S["09-faq"] = row(
    "_lcb09", 2, "right-golden", "lcb-band lcb-bg-lavande",
    col("_lcb09a", 1, [heading("Questions fréquentes"),
                       para(f"Une autre question ? Écrivez à {MAIL_RESA} ou appelez le +32 471 88 61 28.")]),
    col("_lcb09b", 2, [details(q, a, o) for q, a, o in FAQ], "lcb-faq"),
)

S["10-appel-final"] = row(
    "_lcb10", 2, "left-golden", "lcb-band lcb-middle",
    col("_lcb10a", 1, [heading("Venez déposer le monde, venez vous retrouver."),
                       p("Chaque lundi, chaque mercredi, la porte s’ouvre sur un espace hors du temps. Un souffle, un mouvement, une exploration douce et créative à la rencontre de votre soi sacré.", "lcb-muted lcb-lead")]),
    col("_lcb10b", 2, [buttons(button("Réserver un cours", MOMOYOGA), button("Préparer sa venue", P_CONTACT, True))], "lcb-right"),
)


def main():
    out = os.path.join(HERE, "blocs")
    os.makedirs(out, exist_ok=True)
    for name, markup in S.items():
        with open(os.path.join(out, name + ".html"), "w", encoding="utf-8") as f:
            f.write(markup + "\n")
    with open(os.path.join(HERE, "accueil-complet.html"), "w", encoding="utf-8") as f:
        f.write("\n\n".join(S.values()) + "\n")
    print(f"{len(S)} sections écrites dans {out} + accueil-complet.html")


if __name__ == "__main__":
    main()
