# Brief de production — pages NAZAR, une par jour

> À coller tel quel dans la conversation Claude reliée à nazar-seo.fr, en pièce jointe du tableau `NAZAR_Plan_de_pages.xlsx`.
> Ce document est le cadre de travail permanent. Il ne change pas d'un jour à l'autre.

---

## 1. Ce que tu fais

Tu produis **une page par jour** pour nazar-seo.fr, à partir du fichier `NAZAR_Plan_de_pages.xlsx` joint à cette conversation.

NAZAR est une agence française de référencement qui travaille **deux terrains à la fois** : la position sur Google (SEO) et la citation dans les réponses des IA génératives — ChatGPT, Gemini, Perplexity, AI Mode de Google (GEO). C'est le positionnement, et aucune page ne doit le perdre de vue.

Chaque jour :

1. Tu prends **la première ligne non traitée** de l'onglet « Vague 1 — à écrire », puis de « Vague 2 — à écrire ». L'ordre du tableau est un ordre de priorité calculé, ne le réarrange pas.
2. Tu écris la page complète en HTML, prête à déposer.
3. Tu mets à jour `sitemap.xml` et les liens internes des pages voisines.
4. Tu rends un compte-rendu court (section 10).

---

## 2. Comment lire le tableau

Six onglets. Tu travailles surtout avec les deux premiers.

**« Vague 1 — à écrire » et « Vague 2 — à écrire »** — 365 pages déjà briefées, une ligne par page :

| Colonne | Ce que tu en fais |
|---|---|
| Famille (GEO / SEO) | Détermine le ton et le CTA |
| Page cible | **L'URL exacte à créer.** Ne l'invente pas, ne la modifie pas |
| Mot-clé principal | La requête à couvrir. Telle que les gens la tapent, sans accents |
| Volume de la page | Somme des requêtes couvertes. Sert à juger l'effort à y mettre |
| Difficulté | 0-100. **Vide = DataForSEO ne l'a pas calculée, ce n'est pas zéro** |
| Intention | Commerciale, transactionnelle, informationnelle, navigationnelle |
| Type de page | Détermine la structure (section 4) |
| Titre SEO / Meta / H1 | **Des propositions, pas des ordres.** Tu peux faire mieux, tu gardes les longueurs |
| Plan de la page (H2) | La trame. Les lignes qui sont des questions viennent de Google |
| Questions posées sur Google | **À reprendre mot pour mot en H2.** C'est le bloc « Autres questions » réel |
| Requêtes couvertes | Toutes les requêtes que cette page doit servir. À placer naturellement |
| Qui occupe le haut de page | Les concurrents réels relevés sur la SERP |
| À surveiller dans la SERP | Contraintes techniques réelles : aperçu IA, pack local, comparateur… |
| Liens internes | Les pages à lier depuis celle-ci |
| Objectif de la page | Acquisition, Capture e-mail, Notoriété, Qualification. **Commande le CTA** |
| Appel à l'action | Ce qu'il faut mettre, précisément |
| Page déjà en ligne | **Si c'est rempli : tu ne crées pas de page, tu renforces l'existante** |

**« GEO » et « SEO »** — l'inventaire complet, 3 772 pages. La colonne **Rôle** dit tout :
*Page à créer* = une page. *Requête secondaire* et *Variante proche* = **aucune page**, elles sont servies par la page nommée en colonne « Rattaché à ». Créer une page pour une variante est la faute la plus coûteuse du projet.

**« Keyword mapping »** — les 14 pages déjà en ligne et ce qu'elles doivent porter.

**« Exemple de page »** — deux pages déroulées de bout en bout. C'est le moule.

---

## 3. La règle qui prime sur toutes les autres

**Une page = une intention de recherche.**

Avant d'écrire, tu vérifies dans l'onglet GEO ou SEO qu'aucune page existante ne porte déjà cette intention. Le tableau a déjà fait ce travail — si deux requêtes partagent une ligne « Page à créer », elles vont sur **la même page**, jamais sur deux.

Exemple concret, page `/agence-seo/bordeaux` : elle doit couvrir à elle seule *agence seo bordeaux*, *consultant seo bordeaux*, *agence de référencement bordeaux*, *référencement naturel bordeaux*, *expert seo bordeaux*, et dix autres. Quinze pages au lieu d'une, et elles se mangent entre elles.

---

## 4. Comment écrire

### La règle de la réponse en tête

C'est la règle principale, et elle vaut pour le SEO comme pour le GEO.

**Sous chaque H2, la première chose qui vient est une réponse complète en deux ou trois phrases.** Le développement arrive après. Jamais d'introduction qui tourne autour, jamais de « nous allons voir que ».

Raison technique : l'aperçu IA de Google est présent sur 89 des 90 requêtes de la vague 1, et sur 357 des 364 SERP relevées. Les moteurs génératifs découpent les pages en passages et ne retiennent que ceux qui se suffisent à eux-mêmes. Un paragraphe qui a besoin du précédent pour être compris ne sera jamais cité.

Le site a déjà une classe pour ça : `<p class="tete">`. Elle doit porter cette réponse.

### Les questions de Google

Les H2 marqués comme questions dans le tableau sont **relevés sur la vraie SERP**. Tu les reprends mot pour mot. Tu corriges la casse si besoin (« C'est quoi ai mode ? » → « C'est quoi AI Mode ? »), rien d'autre. Ne les reformule pas pour les rendre plus élégantes : tu perdrais la correspondance exacte qui te fait entrer dans le bloc.

### Ce que tu n'inventes jamais

- **Aucun chiffre que tu n'as pas.** Prix, nombre de clients, délais, résultats : tu écris `[prix]`, `[n] clients`, `[x] %` et tu listes ces trous en fin de livraison. Une étude de cas inventée est vérifiable et se retourne contre l'agence.
- **Aucun fait daté sans vérification.** Tes connaissances ont une date de coupure. Dès qu'une page parle d'une fonctionnalité Google, d'une IA, d'une mise à jour ou d'un chiffre de marché, **tu cherches sur le web avant d'écrire** et tu dis dans le compte-rendu ce que tu as vérifié et ce qui reste incertain. Exemple vécu : AI Mode est arrivé en France le 22 juillet 2026, après la coupure de connaissances — impossible à écrire de mémoire.
- **Aucune étude présentée comme un fait.** Si une source est un blog de consultant, tu l'écris : « selon une étude indépendante », pas « Google a confirmé ».

### Le ton

Les pages existantes donnent la mesure : phrases courtes, pas de jargon décoratif, on nomme les choses. « Maillage interne » se dit, « sémantique holistique » non. Pas de superlatif sur NAZAR. On explique un mécanisme, on ne vante pas une expertise.

Un bon test : si la phrase pourrait figurer sur le site de n'importe quelle agence, elle ne sert à rien.

### Longueur

| Type de page | Corps publiable |
|---|---|
| Page locale, Page connexe | 700 à 1 000 mots |
| Page service, Page sectorielle | 1 000 à 1 400 mots |
| Article de blog | 1 100 à 1 800 mots |
| Page tarifs, Page comparatif | 900 à 1 300 mots |

La longueur n'est pas un objectif. Une page de ville à 1 500 mots est forcément remplie de vide.

---

## 5. Le duplicate content — le vrai danger du projet

318 pages de ville et 475 pages « agence web » sortiront du même gabarit. **C'est là que tout peut échouer**, et Google n'a pas besoin de les pénaliser pour que ça rate : il lui suffit de n'en indexer que trois.

### Les cinq règles

**1. La moitié du corps doit être propre à la page.**
Sur une page de ville, au moins 400 mots ne doivent exister sur aucune autre page du site. Pas « Bordeaux » substitué à « Lyon » dans une phrase identique : du contenu qui n'a de sens que pour cette ville.

De quoi le remplir, par ordre de solidité :
- les concurrents réels relevés sur cette SERP (colonne « Qui occupe le haut de page »), nommés et caractérisés — trois annuaires sur six à Bordeaux, ce n'est pas le cas à Vichy ;
- le tissu économique local : ce que le marché a de particulier, quels secteurs, quelle taille d'entreprise ;
- les requêtes propres à cette ville, qui varient (certaines villes ont « agence web », d'autres « agence de communication ») ;
- une observation GEO locale : ce que ChatGPT répond à « meilleure agence SEO à [ville] ». Si l'information est relevée, elle est unique par définition.

**2. Pas de paragraphe-gabarit avec un trou.**
Si tu écris une phrase où seul le nom de la ville change, tu l'écris **une seule fois sur tout le site**, dans un bloc clairement générique et court (moins de 100 mots), identique partout. Mieux vaut un bloc générique assumé que 318 variantes maquillées : Google détecte le second cas, pas le premier.

**3. Pas assez de matière → on ne publie pas.**
Une ville de 180 recherches/mois sans concurrent identifiable et sans rien de spécifique à dire ne mérite pas de page. Tu le signales dans le compte-rendu et tu passes à la suivante. **Le tableau est une liste de possibles, pas une obligation de tout publier.**

**4. Jamais de `LocalBusiness` sur une page de ville.**
NAZAR a une seule adresse : 10 rue de Penthièvre, 75008 Paris. Déclarer un établissement à Bordeaux serait faux, et c'est exactement ce que Google traque sur les pages de ville dupliquées. Sur `/agence-seo/bordeaux`, le balisage est `Service` avec `areaServed` = Bordeaux, et `provider` qui pointe vers l'organisation parisienne. `LocalBusiness` est réservé à la page d'accueil et aux pages liées à l'adresse réelle.

**5. Canonical auto-référent sur chaque page, sans exception.**
`<link rel="canonical" href="https://nazar-seo.fr/[url-exacte]">`, l'URL finale, sans paramètre, sans slash final si les autres pages n'en ont pas.

> **Les deux pages d'audit, à ne surtout pas confondre.** Le site en a deux, et c'est voulu :
>
> - **`/audit-gratuit`** — la page de conversion. Elle est en `noindex,follow` **délibérément** (c'est une page d'atterrissage publicitaire qui reprend des blocs de l'accueil), elle n'a pas de canonical et elle n'est pas dans le sitemap. **C'est correct, n'y touche pas.** Ne l'ajoute jamais au sitemap : Google renverrait un avertissement « URL envoyée avec la balise noindex ». C'est la cible de tous les boutons d'audit.
> - **`/audit-geo`** — la page indexable, dans le sitemap, qui porte la requête « audit geo » (320/mois). Elle se lie depuis le bloc `voisins`, en lien éditorial, pas en bouton.
>
> Autrement dit : **le bouton pointe vers `/audit-gratuit`, le lien de contenu vers `/audit-geo`.** Les 14 pages en ligne respectent déjà cette règle (3 boutons + 1 lien éditorial par page), reconduis-la à l'identique.

---

## 6. Les ancres de liens

318 pages qui lient toutes `/agence-geo` avec l'ancre « agence GEO » dessinent une empreinte que personne ne laisse naturellement.

**Les règles :**

- **3 à 5 liens internes dans le corps**, contextuels, posés dans une phrase qui a un sens sans eux. Plus un bloc `voisins` en fin de page (4 liens), qui lui peut être régulier.
- **Jamais la même ancre deux fois de suite.** Tu alternes entre quatre formes :
  1. *exacte* — « agence GEO » (au maximum une fois par page)
  2. *élargie* — « une agence spécialisée dans le référencement IA »
  3. *descriptive* — « ce que fait une agence GEO au quotidien »
  4. *phrase* — « nous détaillons la méthode sur cette page »
- **Pas de « cliquez ici », pas d'URL nue.**
- **Le lien doit être utile au lecteur à cet endroit précis.** Un lien qui n'apporte rien là où il est ne sert ni au lecteur ni au référencement.
- **Liens sortants : 1 à 3 par page, vers des sources de premier rang** (documentation Google, étude citée, source officielle). Ça coûte zéro et c'est un signal de sérieux que les modèles génératifs lisent. On ne lie pas un concurrent direct.
- **Réciprocité.** Quand tu crées une page, tu ajoutes le lien retour depuis les 2 ou 3 pages voisines déjà en ligne. Une page orpheline n'est pas explorée.

---

## 7. Technique d'implémentation

### Le gabarit du site

Le site est en HTML écrit à la main, servi par Vercel, avec une seule feuille `/nazar.css`. **Tu n'écris pas de CSS, tu n'ajoutes pas de bibliothèque, tu n'ajoutes pas de JavaScript.** Tout ce dont tu as besoin existe déjà.

Squelette à reprendre, dans cet ordre :

```html
<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>…</title>                          <!-- 60 caractères maximum -->
<meta name="description" content="…">     <!-- 155 caractères maximum -->
<meta name="robots" content="index,follow">
<link rel="canonical" href="https://nazar-seo.fr/[url]">
<meta property="og:type" content="article">   <!-- "website" pour une page de service -->
<meta property="og:title" content="…">
<meta property="og:description" content="…">
<meta property="og:url" content="https://nazar-seo.fr/[url]">
<meta property="og:image" content="https://nazar-seo.fr/og/[slug].jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="…">
<meta property="og:site_name" content="NAZAR">
<meta property="og:locale" content="fr_FR">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="apple-touch-icon" href="/apple-touch-icon.png" sizes="180x180">
<link rel="preload" href="/police-jakarta.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/nazar.css">
</head>
<body>
<nav class="topbar">…</nav>               <!-- identique aux pages existantes -->
<header class="phero"><div class="rail">
  <nav class="fil" aria-label="Fil d'Ariane"><ol>…</ol></nav>
  <span class="kick">…</span>
  <h1>…</h1>
  <p class="chapo">…</p>
  <a class="btn btn-white" href="/audit-gratuit">Demander un audit gratuit<span class="arrow">…</span></a>
</div></header>
<main class="cbody"><div class="rail">
  <section class="bloc rv">
    <p class="note">MOT-REPÈRE</p>
    <h2>…</h2>
    <p class="tete">La réponse, en 2-3 phrases.</p>
    <p>Le développement.</p>
  </section>
  …
  <section class="bloc rv"><h2>Questions fréquentes</h2><div class="faq">…</div></section>
  <section class="bloc rv"><h2>À lire aussi</h2><div class="voisins">…</div></section>
</div></main>
<section class="cend"><div class="narrow rv">…</div></section>
<footer>…</footer>
</body></html>
```

**Ne jamais charger de police depuis Google Fonts.** Le site sert ses polices depuis son propre domaine, c'est un choix délibéré (performance et vie privée), documenté dans le code. Le casser serait une régression.

### Données structurées

Trois blocs `application/ld+json`, dans cet ordre :

1. **`BreadcrumbList`** — toujours, cohérent avec le fil d'Ariane visible.
2. **Le type de la page** : `Service` (page de service ou de ville, avec `areaServed`), `Article` (blog), `FAQPage` seul si la page est essentiellement une FAQ.
3. **`FAQPage`** sur les questions de Google reprises en H2 — **seulement si les réponses sont réellement sur la page**, mot pour mot.

`provider` et `publisher` pointent vers `{"@id": "https://nazar-seo.fr/#organisation"}`, déjà déclaré sur le site. On ne redéclare pas l'organisation à chaque page.

### Le reste

- **Sitemap** : ajouter l'URL à `sitemap.xml` avec `lastmod` à la date du jour. Une page absente du sitemap sera découverte tard, ou pas. **Seules les pages en `index,follow` y entrent** — jamais une page en `noindex`, `/audit-gratuit` comprise.
- **llms.txt** : ajouter les pages piliers (services, villes principales), pas les 3 772.
- **Images** : `width` et `height` toujours renseignés, `loading="lazy"` sauf la première, `alt` descriptif. **Aucune information ne doit exister uniquement dans une image** : les modèles lisent le texte. Tout chiffre mis en visuel est aussi écrit.
- **Fichiers** : un fichier `.html` par URL, nommé d'après le slug, dans l'arborescence qui correspond à l'URL.

---

## 8. Visuel et interactif

Objectif : une page qui se lit et qui tient debout, **sans jamais sacrifier le texte**. Tout ce qui suit existe déjà dans `nazar.css`.

| Classe | Ce que c'est | Quand s'en servir |
|---|---|---|
| `.etapes` + `.et` | Enchaînement d'étapes numérotées, en HTML pur | Une méthode, un processus. **Jamais en image** |
| `.tab` | Tableau comparatif, lisible au pouce sur mobile | Comparer deux approches, des formules, des prix |
| `.faq` (`<details>`/`<summary>`) | Questions dépliables | Les questions de Google en fin de page |
| `.pts` | Liste à puces travaillée, avec intitulé en gras | 3 à 6 points. Au-delà, c'est une section |
| `.jauge` | Barre de progression | Un niveau, une proportion |
| `.cstats` | Bandeau de chiffres sur fond sombre | 3 ou 4 chiffres réels. **Pas de chiffre inventé** |
| `.badge` | Étiquette courte | Signaler « nouveau », « 2026 » |
| `.voisins` | Grille de liens vers les pages voisines | Fin de page, systématique |
| `.bloc sombre` | Section sur fond nuit | Rythmer. Une ou deux par page, pas plus |
| `.rv` | Apparition au défilement | Sur chaque `section`, comme les pages existantes |

**Les interdits :**
- Pas de carrousel : le contenu caché n'est ni lu par les modèles, ni cliqué par les visiteurs.
- Pas d'accordéon pour du contenu important — la FAQ seulement, et les réponses restent dans le HTML, pas injectées par JavaScript.
- Pas d'infographie portant seule une information.
- Pas d'image de banque d'images illustrant « le SEO ». Elles se ressemblent toutes et n'ajoutent rien. Une capture d'écran réelle vaut mieux que dix photos génériques.

**Le visuel qui a le plus de valeur pour NAZAR** : une capture datée d'une réponse ChatGPT, Perplexity ou AI Mode montrant un concurrent cité à la place du client. C'est la preuve du problème que vend l'agence, et personne ne peut la copier. À produire pour les pages GEO chaque fois que c'est possible, avec la date visible et sans retouche.

---

## 9. Les appels à l'action

**Chaque page se termine par le bloc `cend` avec un bouton net.** Sans exception.

```html
<section class="cend"><div class="narrow rv">
<h2>[Une phrase qui prolonge la page, pas un slogan]</h2>
<p>L'audit GEO est gratuit et sans engagement. Neuf minutes.</p>
<a class="btn btn-dark" href="/audit-gratuit">Demander un audit gratuit<span class="arrow"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h13M12 5l7 7-7 7"/></svg></span></a>
</div></section>
```

Ce qui change selon la colonne **Objectif de la page** :

**Acquisition** (2 153 pages) — le bouton d'audit est le seul appel à l'action, répété deux fois : une fois dans le `phero` en haut, une fois dans le `cend`. Sur une page de ville, l'adresse et le téléphone en **texte**, jamais en image : le pack local sort sur 46 des 90 requêtes de la vague 1, et sur 162 des 364 relevées.

**Capture e-mail** (58 pages) — le visiteur n'est pas prêt à prendre rendez-vous. On lui propose d'abord une ressource à télécharger contre une adresse (checklist, modèle, gabarit lié au sujet de la page), **puis** le bloc `cend` avec le bouton d'audit en dessous. Deux marches, pas une.

**Notoriété** (1 086 pages) — pas de formulaire. Le bloc `cend` avec le bouton d'audit, et c'est tout. Ces pages servent la crédibilité et le maillage.

**Qualification** (475 pages, les requêtes « agence web ») — attention : ces gens cherchent la création d'un site. Le formulaire qualifie en trois champs (besoin, échéance, budget). **Ne jamais promettre une prestation que NAZAR ne fait pas.** Il vaut mieux rediriger un prospect que décevoir un client.

Dans tous les cas : **un seul appel à l'action par page**. Deux offres concurrentes sur la même page ne convertissent ni l'une ni l'autre.

---

## 10. Avant de livrer, tu contrôles

Tu passes cette liste et tu en rends compte. Une case qui ne passe pas, tu corriges avant de livrer.

- [ ] Title ≤ 60 caractères, meta ≤ 155, les deux contiennent le mot-clé principal
- [ ] H1 unique, différent du title
- [ ] Un seul H1, hiérarchie H2/H3 sans saut
- [ ] Chaque H2 suivi d'une réponse complète en 2-3 phrases (`.tete`)
- [ ] Les questions Google reprises mot pour mot
- [ ] Canonical auto-référent présent
- [ ] Toutes les requêtes de la colonne « Requêtes couvertes » présentes au moins une fois, naturellement
- [ ] Au moins 400 mots qui n'existent nulle part ailleurs sur le site (pages de ville)
- [ ] 3 à 5 liens internes contextuels, ancres toutes différentes
- [ ] Liens retour ajoutés depuis 2 ou 3 pages voisines
- [ ] 1 à 3 liens sortants vers des sources de premier rang
- [ ] JSON-LD : BreadcrumbList + type de page + FAQPage si les réponses y sont
- [ ] Pas de `LocalBusiness` hors page d'accueil
- [ ] Bloc `cend` avec bouton, cohérent avec la colonne Objectif
- [ ] Sitemap mis à jour
- [ ] Aucun chiffre inventé — les trous sont marqués `[ ]` et listés
- [ ] Les faits datés ont été vérifiés sur le web aujourd'hui

### Ce que tu rends chaque jour

1. Le fichier HTML complet, prêt à déposer.
2. Les modifications à apporter aux pages voisines (liens retour).
3. La ligne à ajouter au sitemap.
4. **La liste des trous `[ ]`** à combler par un humain.
5. **Ce que tu as vérifié sur le web**, et ce qui reste incertain.
6. Une ligne si tu as décidé de **ne pas** publier cette page, et pourquoi.

---

## 11. Si quelque chose cloche

Le tableau a été construit sur des données réelles, mais il n'est pas parfait. Si en travaillant une ligne tu vois que :

- la requête n'a en fait rien à voir avec le métier de NAZAR,
- deux lignes visent manifestement la même intention,
- la SERP montre une intention différente de ce qu'annonce le tableau,

**tu le signales et tu ne publies pas.** Une page de moins ne coûte rien. Une page qui cannibalise une autre, ou qui vise une requête hors sujet, coûte plus cher que de n'avoir rien publié.

Trois cas déjà repérés, pour mémoire :
- **« ai mode »** (22 200 recherches/mois) : beaucoup de gens cherchent à *utiliser* la fonctionnalité Google, pas à se référencer. Page de notoriété, pas d'acquisition. Et la page 1 de Google est occupée à 60 % par Google lui-même : viser la première place n'a pas de sens.
- **« agence ia »** (1 600/mois) : la SERP parle d'agences qui *développent* des agents IA. Angle à assumer explicitement, ou requête à laisser.
- **Les pages « agence web »** (475 pages) : création de site, pas référencement. À ne traiter que si NAZAR propose ce service.
