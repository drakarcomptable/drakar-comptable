# Production quotidienne, mode d'emploi

Ce fichier dit **comment** produire la page du jour sur ce dépôt.
Le **quoi** est dans `seo/BRIEF-production.md`, le brief de Brice, qui
prime sur tout ce qui suit en matière de rédaction.

Ce fichier-ci ne traite que de la mécanique du dépôt, que le brief ne
pouvait pas connaître.

---

## La règle qui surprend tout le monde

**Les pages du site ne s'écrivent pas en HTML.** Elles s'écrivent dans
le registre `pages_nazar.py`, et `gen_pages.py` produit le HTML, le
`sitemap.xml` et le `llms.txt`.

Écrire directement un fichier dans `nazar-site/` est une erreur qui ne
se voit pas tout de suite : la page fonctionne, puis la prochaine
exécution du générateur l'efface. C'est arrivé le 8 décembre 2026 sur
trois pages, et il a fallu les reporter à la main.

    pages_nazar.py   le contenu, une entrée par page
    gen_pages.py     fabrique nazar-site/, sitemap.xml, llms.txt
    gen_og.py        fabrique l'image de partage
    seo/plan-pages.json   les 365 pages briefées
    seo/prochaine.py      quelle page écrire aujourd'hui

---

## La séquence

    python3 seo/prochaine.py          # la page du jour et son brief
    # ... écrire l'entrée dans pages_nazar.py ...
    python3 -c "import pages_nazar"   # le registre compile
    python3 gen_pages.py              # produire le site
    python3 gen_og.py                 # produire l'image de partage
    # ... contrôler le rendu dans un navigateur ...
    git add -A && git commit && git push

`seo/prochaine.py` ne tient aucun fichier d'état : il regarde si le
fichier HTML existe. Un état sur disque ne peut pas se désynchroniser
d'un état sur disque.

---

## La forme d'une entrée

Clés de la page : `slug`, `parent` (`'blog'` pour un article), `date`,
`fil`, `titre`, `desc`, `kick`, `h1`, `resume` (articles), `chapo`,
`bouton`, `prio`, `llms`, `service`, `maj`, `blocs`, `faq`, `voisins`,
`cend`.

Clés d'un bloc : `note`, `h2`, `tete`, `corps` (liste de paragraphes),
`pts`, `etapes`, `tableau`, `ol`, `photo`, `logos`, `fin`, `sombre`.

    {'note': 'Mécanisme', 'sombre': True,
     'h2': 'Comment ça fonctionne ?',
     'tete': 'La réponse en deux ou trois phrases.',
     'etapes': [{'t': 'Titre', 'd': 'Détail', 'part': '100%',
                 'cle': True, 'ici': 'Mention mise en avant'}],
     'tableau': {'entetes': ['', 'A', 'B'], 'lignes': [['Ligne', 'a', 'b']]},
     'fin': ['Un paragraphe après les composants.']}

`voisins('audit-geo', 'referencement-ia', ...)` puise dans un catalogue
en haut du fichier. Une nouvelle page qui doit être citée ailleurs doit
y être ajoutée.

---

## Les pièges déjà rencontrés

**Pas de `ol` dans un bloc `sombre`.** `nazar.css` fixe une couleur
sombre sur `.bloc ol` et ne prévoit aucune règle `.sombre ol` : la
liste devient illisible. Les composants qui tiennent sur fond nuit sont
`pts`, `etapes`, `tableau`. Constaté le 21 décembre 2026 sur
`/blog/ai-mode`.

**Pas de CSS, pas de JavaScript, pas de bibliothèque.** Le brief
l'interdit et tout existe déjà. Si un composant manque vraiment, le
signaler plutôt que de l'ajouter.

**Deux blocs sombres par page au maximum**, sinon le rythme se perd.

**Ne jamais lier une page qui n'existe pas encore.** Le plan propose
parfois des liens vers des pages à venir. Vérifier avant.

**Contrôler le rendu dans un navigateur avant de commiter.** Le défaut
de contraste ci-dessus ne se voyait pas dans le HTML.

---

## Vérifier les faits

Le brief l'impose et c'est la règle la plus facile à oublier. Dès
qu'une page parle d'une fonctionnalité, d'une date ou d'un chiffre de
marché, chercher sur le web avant d'écrire, et dire dans le
compte-rendu ce qui a été vérifié et ce qui reste incertain.

Aucun chiffre inventé. Les trous se marquent `[ ]` et se listent.

---

## Où pousser, et comment la page arrive en ligne

Branche de développement : `claude/youthful-dirac-hq8gun`.
**Jamais sur `main`.** Brice a tranché le 21 décembre 2026 : chaque
page passe par une pull request qu'il valide lui-même.

Le cycle d'une journée :

    git fetch origin
    git checkout claude/youthful-dirac-hq8gun
    git merge --ff-only origin/main     # repartir du main a jour
    # ... ecrire, generer, controler ...
    git push origin claude/youthful-dirac-hq8gun
    # ... ouvrir la pull request ...

L'avance rapide fonctionne parce que la pull request de la veille a été
fusionnée. Si elle échoue, c'est qu'elle ne l'a pas été : on continue
sur la branche telle quelle, et la pull request ouverte reçoit un
commit de plus. **Ne jamais forcer un push, ne jamais réécrire
l'historique** : la tentative a été refusée à juste titre le 21
décembre, et l'avance rapide obtient le même résultat sans rien
détruire.

**Une page commitée n'est pas une page en ligne.** Tant que la pull
request n'est pas fusionnée, rien n'est publié et il n'y a rien à
soumettre à l'indexation.

## Après la fusion

Soumettre l'URL dans la Search Console, « Inspection de l'URL » puis
« Demander une indexation ». Cette étape reste manuelle : l'API
d'indexation de Google ne couvre officiellement que les offres
d'emploi et les retransmissions en direct, pas les pages ordinaires.
Vérifié le 21 décembre 2026.
