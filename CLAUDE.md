# Mémoire de travail — Nazar SEO

Ce fichier est lu automatiquement par Claude Code au démarrage de chaque session
ouverte sur ce dépôt. Il contient ce qu'il faut savoir pour reprendre le travail
sans avoir à tout réexpliquer. **À tenir à jour** : si une règle change ou si un
chantier avance, modifier ce fichier et committer.

---

## 1. Contexte

- **Nazar SEO** — agence SEO / GEO française. Site et outils dans ce dépôt.
- **Brice Volet** — dirigeant, l'interlocuteur principal.
- **Maël Gallais** — associé. N'utilise jamais HubSpot et ne voit pas ses tâches
  (c'est volontaire et c'est utilisé comme mécanisme, voir §3).
- **Commerciaux** : Adam Hawa-Nide, Charles Letellier.
- **Tyliann Tyrakowski a quitté la société.** Il reste propriétaire de nombreux
  contacts et transactions — à réattribuer avant toute séquence.
- **Drakar Expert Comptable** est une autre entité du même dirigeant (d'où
  l'adresse `contact@drakarexpertcomptable.fr`). Les cabinets d'expertise
  comptable croisés en prospection sont donc des concurrents potentiels sur
  cette activité-là : à signaler, pas à trancher seul.
- **MRR Pilot** — outil externe de suivi du chiffre récurrent. C'est la source
  de vérité des clients actifs, **pas** HubSpot (voir §6).

---

## 2. Règles permanentes données par Brice

1. **Concurrent** = toute société dont le nom *ou* les mots-clés contiennent
   `agence`, `marketing`, `communication`, `publicité`, `SEO`, `référencement`,
   `growth`, `webdesign`, `community management`, `content marketing`.
   À écarter systématiquement de la prospection.
   **Faux positifs déjà tranchés — ce ne sont PAS des concurrents :**
   agences immobilières · `agencement` (menuiserie) · agences d'emploi et
   d'intérim · agences de voyage · `géoréférencement` (topographie) ·
   `référencement fournisseurs` (centrale d'achat).
2. **Hors cible** : organismes, fédérations, syndicats, CCI, associations,
   clubs, ordres professionnels.
   ⚠️ **Les ESN ne sont PLUS hors cible** — tranché par Brice le 04/12 :
   « si c'est des ESN, on peut les laisser… au pire on les a déjà, autant
   essayer ». Sur les 64 fiches que la relecture du 04/12 proposait d'écarter,
   il n'a retenu que les **14 agences marketing / web**. Les 17 ESN, les
   organismes et le reste sont **conservés**. Ne plus les soumettre à
   l'arbitrage : seul le §2.1 (concurrent) écarte désormais.
   S'y ajoutent, tranchés le 26/11 : le **réseautage** (clubs d'affaires,
   cercles d'entrepreneurs, rencontres business) et le **secteur public**
   (marchés publics, commande publique, collectivités).
   ⚠️ Chercher ces termes **uniquement dans les mots-clés du contact et le nom
   de la société**, jamais dans la `description` de l'entreprise : testé, trois
   faux positifs sur cinq — Teamr et Claris Conseil sont des cabinets
   comptables qui *servent* des associations, SIG-Image un éditeur de logiciels
   pour les travaux publics. Le terme y décrit la clientèle, pas l'entreprise.
   C'est le même piège qu'au §8 ci-dessous.
   **Le recrutement, lui, est quali** et va en P1 : cabinets de recrutement,
   chasse de têtes, staffing, intérim spécialisé, management de transition.
   ⚠️ **Les écoles privées et les organismes de formation sont CIBLES**, décidé
   par Brice le 01/12. C'est une exception explicite à la règle « organismes ».
   La ligne de partage :
   - **cible** — école privée, centre de formation, organisme certifiant, qui
     **vend des places** dans un cursus et doit recruter une promotion chaque
     année (Oteria, Metisports, voir §10) ;
   - **hors cible** — junior-entreprise, association étudiante, BDE, club de
     filière, réseau d'alumni, et l'**enseignement public** (lycée, EPLEFPA,
     GRETA, université, CFA public).
   ⚠️ **Piège mesuré sur le nom** : « telecom », « centrale », « dauphine »,
   « campus », « vinci », « mines » sont des noms d'école *et* des mots
   courants. Écarter sur ce seul mot sort des faux positifs — `hegotech.fr`
   (audit informatique), `avipur.com` (dératisation), `ypareo.com` (logiciel
   pour centres de formation). Ces mots-là exigent **en plus** un marqueur
   étudiant (junior, étude, projet, club, asso, BDE, union, alumni, ventures).
   Les noms sans ambiguïté — EDHEC, ESSEC, ESCP, NEOMA, SKEMA, Audencia,
   emlyon, IÉSEG, Sciences Po, EPITA, EFREI, ISEP, ESTP — suffisent seuls.
3. **Jamais de clé API dans le chat.** Elles passent par les variables
   d'environnement ou les secrets réseau de l'environnement.
4. **Ne jamais utiliser l'import « Liste de désinscription » de HubSpot** :
   l'opération est irréversible, même pour le propriétaire du compte.
5. **Enrichissement** : chez **FullEnrich**, n'enrichir que `contact.phones`.
   Chez **Zeliq**, prendre **e-mail + téléphone** (`enrichment_type: ADVANCED`)
   — tranché par Brice le 01/12. La règle « téléphone seul » datait de
   FullEnrich, où l'e-mail coûtait 0,051 € ; chez Zeliq il est à 0,037 € et
   ouvre le cold email en plus de l'appel.
6. Cible de prospection : dirigeants / C-level, sociétés d'environ 3 à 60
   salariés.
7. **Finance — à écarter** : banque d'affaires, conseil en fusion-acquisition
   (M&A), capital-investissement / private equity / LBO, capital-risque,
   family office « pur ». Ces métiers ne recrutent pas par le référencement.
   **À garder** : la gestion de patrimoine (CGP, gestion privée, courtage,
   placements, défiscalisation, expertise comptable) **et toute boîte tech du
   secteur** — éditeur de logiciel, plateforme ou SaaS financier, service
   financier digitalisé. Celles-là ont un vrai besoin de leads SEO / GEO.
   Le marqueur qui tranche : *éditeur d'un outil pour le secteur* → garder ;
   *cabinet qui conseille sur des opérations* → écarter.
   Exemples arbitrés : Eurostep Digital, PE Cube et Edda (logiciels pour fonds)
   sont **gardés** ; Canovia, Sycomore Corporate Finance, LT Capital et MGT
   Partners sont **écartés**.
   ⚠️ **Chercher aussi les termes anglais** : « venture capital », « club deal »,
   « private equity ». Techmind est passé à travers le filtre parce que la règle
   ne couvrait que « capital-risque » en français.
   **Arbitrages voisins tranchés par Brice le 26/11** : cabinet d'avocats →
   **écarter** · banque → **écarter** · family office → **écarter** ·
   gestion de patrimoine → **garder**. Le reste des services B2B est bon.
8. **Indépendants et structures solo : hors cible.** Remonté par les
   commerciaux sur la liste OKP Formation, où beaucoup de coachs en bien-être
   et de praticiens isolés leur ont fait perdre du temps. Signaux à vérifier
   avant de livrer une liste d'appel :
   - effectif renseigné **inférieur à 3** ;
   - intitulé de poste contenant *freelance*, *indépendant*, *auto-entrepreneur*,
     *praticien*, *thérapeute*, *naturopathe*, *sophrologue*, *coach de vie*,
     *coach sportif*, *formateur indépendant* ;
   - mots-clés du contact relevant du coaching ou du bien-être personnel
     (sophrologie, naturopathie, hypnose, yoga, pilates, massage,
     développement personnel) ;
   - **nom de la société identique au nom de la personne** — le marqueur le
     plus fiable des trois.
   ⚠️ Ne **jamais** chercher ces termes dans la `description` de l'entreprise :
   testé, ça sort des faux positifs en série (Ecomac Construction pour
   « bien-être » dans son accroche, ABCD International pour « indépendant »,
   ForTeam IT pour « freelance »). Se limiter à l'intitulé de poste, aux
   mots-clés du contact et à l'effectif.
9. **Au-delà de 60 salariés : pas bloquant.** Brice a tranché — c'est un signal
   de priorité basse, pas un motif d'exclusion. Signaler, ne pas écarter.

---

## 2bis. Les trois degrés de priorité — mesurés, pas supposés

Mesure du 1er septembre au 25 novembre 2026 sur les 2 420 contacts des sept
listes travaillées (301, 302, 303, 304, 291, 281, 312), avec pour résultat
« une transaction créée depuis le 1er septembre ». **33 transactions au total.**

| Degré | Définition | Vivier | Transactions | Taux |
|---|---|---|---|---|
| **P1** | fiche créée depuis octobre 2026 **et** famille porteuse | 386 | **20** | **5,2 %** |
| **P2** | fiche récente, autre secteur | 590 | 7 | 1,2 % |
| **P3** | fiche antérieure à octobre 2026 | 1 444 | 6 | 0,4 % |
| | moyenne du vivier | 2 420 | 33 | 1,4 % |

**P1 convertit 12 fois mieux que P3** et porte 61 % des transactions avec 16 %
du volume. C'est le modèle à appliquer pour prioriser une liste d'appel.

### Le facteur le plus fort, c'est la fraîcheur de la fiche

Fiche créée depuis octobre : 976 contacts, 27 transactions, **2,8 %**.
Fiche antérieure : 1 444 contacts, 6 transactions, **0,4 %**. Soit **×6,6**.
Aucune variable de secteur n'a un effet de cette ampleur.

### Familles de mots-clés, par rendement

| Famille | Vivier | Transactions | Taux |
|---|---|---|---|
| **Formation, compétences, pédagogie** | 224 | 9 | **4,0 %** |
| Patrimoine, fiscal, comptabilité, courtage | 212 | 4 | 1,9 % |
| IT, infogérance, cyber, cloud, télécom, logiciel | 826 | 13 | 1,6 % |
| Énergie, solaire, isolation | 140 | 2 | 1,4 % |

⚠️ **Piège de comptage corrigé ici.** Le `CONTAINS 'formation'` de HubSpot est
une recherche de sous-chaîne : il capture aussi **trans**formation et
in**formation**s, ce qui gonflait le vivier formation de 348 au lieu de 224.
Toujours compter avec une borne de mot — en Python, `(?<![a-z])formation`.
Même piège sur « placement », qui relève du recrutement aussi souvent que du
patrimoine : exiger *placements financiers* ou *placement immobilier*.

⚠️ **La formation est la meilleure famille, pas l'IT** — 4,0 % contre 1,6 %,
soit trois fois la moyenne du vivier. Contre-intuitif vu le volume de l'IT dans
la data, et contraire à ce qui avait été avancé plus tôt.

⚠️ **Deux réserves à garder** : 33 transactions, c'est peu — les familles à 2 ou
4 transactions ne veulent pas dire grand-chose. Et « transaction créée » = RDV
pris, pas affaire signée. Surtout, la fraîcheur est **confondue avec l'effort** :
les commerciaux ont travaillé les listes récentes en priorité, donc on mesure
peut-être autant l'allocation du temps que la qualité intrinsèque de la donnée.

---

## 2ter. Relancer les prospects jamais convertis — chantier ouvert

Idée de Brice, 09/12, déclenchée par **Robin Caillaud** (`robin@thefrankieshop.com`,
CMO de The Frankie Shop) : il a pris un rendez-vous avec Maël le 14/12 alors
qu'il était en séquence de phoning. Ce que dit sa fiche :

| | |
|---|---|
| Fiche créée le | **24/04/2024** — deux ans et demi |
| Inscrit en séquence | `Charles Data Tech B2B + autres`, le **26/10/2026** |
| E-mails de séquence reçus | **5** |
| Délai inscription → RDV | **6 semaines** |
| Mots-clés | « Vêtements designer pour femmes, Manteaux et blazers » |

⚠️ **Deux choses vont contre nos propres règles**, et c'est pour ça que le cas
est intéressant :
- la fiche est **antérieure à octobre 2026**, donc P3 au sens du §2bis — le
  degré qui convertit à 0,4 % ;
- The Frankie Shop est une marque de **mode**, hors des quatre familles du §10.

**Vivier mesuré le 09/12** — contacts avec un téléphone, déjà passés en
séquence, aujourd'hui hors séquence, et sans aucune transaction :

| Période d'inscription | Contacts |
|---|---|
| 2026 | **9 030** |
| **Total toutes années** | **19 041** |

**C'est plus que les ~16 000 à 17 000 contacts achetables du TAM Zeliq (§9), et
ça ne coûte rien.** D'où l'intérêt du chantier.

**Ce qu'il faut mesurer avant de lancer**, et qui n'est pas fait : sur les
contacts déjà passés en séquence sans résultat, combien ont fini par créer une
transaction lors d'un second passage ? Un seul cas ne renverse pas la mesure
du §2bis sur 2 420 contacts. Tant que ce taux n'est pas mesuré, on ne sait pas
si la relance vaut mieux que de la data neuve.

⚠️ Croiser impérativement avec le §8 (clients non protégés) et le §3 : beaucoup
de ces 19 041 sont hors séquence **parce qu'ils ont été désinscrits**, pas
parce qu'ils n'ont jamais répondu.

---

## 3. Le mécanisme de blocage de la prospection

Brice bloque clients, anciens clients et concurrents en les **inscrivant dans
une séquence d'appels attribuée à Maël**, qui ne consulte jamais HubSpot. Comme
**un contact ne peut être inscrit que dans une seule séquence à la fois**, ils
deviennent définitivement non-inscriptibles ailleurs.

C'est volontaire et c'est le bon choix : un filtre ou une liste d'exclusion peut
être oublié au moment de construire une liste, et le commercial ne voit la
bannière « Client » qu'une fois au téléphone — trop tard. **Ne pas lui proposer
de remplacer ça par une liste d'exclusion.**

Corollaire : la séquence ne doit contenir **aucune étape d'envoi d'e-mail**.

---

## 4. HubSpot — repères vérifiés

### Étiquetage client / concurrent
Propriété **sur l'ENTREPRISE**, pas sur le contact :

| Propriété | `statut_prospection` — « Statut prospection » |
|---|---|
| Valeurs | `Prospect OK` · `Client` · `Concurrent` · `Ne jamais recontacter` |

⚠️ **La casse doit être exacte.** Une valeur mal orthographiée est acceptée par
l'import sans erreur mais n'écrit rien : le champ reste vide.

`Nazar-Seo` et `Nazar SEO` (les fiches de la boîte elle-même) sont en
`Ne jamais recontacter` — ne jamais les écraser.

### Pipelines
| Pipeline | ID |
|---|---|
| CA Nazar 2023-2024 | `default` |
| CA Nazar 2024-2025 | `559234754` |
| CA Nazar 2025-2026 | `2288607439` |
| CA Nazar 2026-2027 | `4163714248` |
| Rétention Client | `598723544` |

### Étapes qui comptent
| Étape | ID | Sens |
|---|---|---|
| Deal WON | `qualifiedtobuy`, `839540217`, `889956842`, `3128920294`, `6093231346` | client gagné |
| **Client stopper** | `3128920295` | **ancien client** |
| Oui sans contrat / Oui en pause | `839540216` / `878600677` | **pas** des clients |
| **Concu relance / Concu 2026** | `839540410` / `3128920296` | **prospect parti chez un concurrent — PAS un concurrent.** Ne pas bloquer : ce sont des cibles de relance. |
| Mbrice | `6295228627` | étape de travail de Brice |

### Propriétaires
Brice Volet `1139387944` · Maël Gallais `897604073` ·
Charles Letellier `811240668` · Tyliann Tyrakowski `1793453769`

### Propriétés contact utiles
- `hs_content_membership_notes` = « Notes sur l'inscription » = **les mots-clés**
  du prospect. C'est le meilleur signal pour classer une société.
- `hs_sequences_is_enrolled` — calculée, **non modifiable par API**.
- `hs_latest_sequence_enrolled` (+ `_formatted` pour le nom, uniquement en
  réponse « record »).
- `notes_last_contacted`, `num_contacted_notes` (compte les e-mails de séquence,
  pas les appels).
- Dispositions d'appel : Mauvais numéro `17b47fee-58de-441e-a44c-c6300d46f273` ·
  Plus dans l'entreprise `593a7f34-282a-40d1-987f-3b86f92e70d7` ·
  Société fermée `6ba92ea8-845c-49ca-b8ce-aeb4fea6fc75`

### Pièges mesurés sur le connecteur MCP
- `LIKE` fonctionne, `CONTAINS` **non**. Les `OR` multiples passent.
- `LIMIT` max **500**. `GROUP BY` max **2 dimensions**.
- `OFFSET` fonctionne sur une requête mono-objet, **silencieusement ignoré** sur
  une requête croisée (ex. CONTACT × TASK) : deux pages renvoient la même chose.
- `COUNT()` est restitué en **« (Somme) »** dans la sortie TSV : la valeur est la
  somme des `hs_object_id`, pas un décompte. Ne jamais la lire comme un total.
  Pour un vrai total, lire la ligne « Showing N of N total results ».
- ⚠️ **Un `COUNT` sur une propriété d'objet associé supprime silencieusement les
  enregistrements sans association** (mesuré le 23/12/2026 sur la veille CRM).
  `SELECT COUNT(*) FROM CONTACT WHERE lifecyclestage = 'customer' AND
  COMPANY.statut_prospection IS NULL` répond **10**, alors que la même requête
  en liste renvoie **13 lignes**. L'écart est exactement le nombre de contacts
  clients sans entreprise rattachée, vérifié à **3** par
  `associations.COMPANY IS NULL`. Le `COUNT` n'a aucune erreur à signaler : il
  joint, ne trouve rien, et n'en parle pas.
  **Sur tout filtre croisé, lire la ligne « Showing N of N total results » de la
  liste, jamais le `COUNT`.** C'est le même piège que ci-dessus par un autre
  chemin, et il fait passer une stagnation pour une amélioration.
- Le connecteur **n'a pas le droit de créer ou modifier les listes**
  (`manage_segment` → *requires additional permissions*). Tout passe par un
  import CSV fait à la main.
- Les requêtes larges dépassent la limite de tokens et sont sauvegardées dans un
  fichier : les parser en Python plutôt que de les lire. **C'est exploitable
  volontairement** : ajouter une colonne volumineuse (`description`) force la
  sauvegarde en fichier et garde le contexte propre sur une extraction longue.
- **`OFFSET` plafonne à 10 000** : le back-end impose `count + offset <= 10000`,
  donc avec `LIMIT 500` la dernière page accessible est `OFFSET 9500`. Au-delà,
  erreur *« Result window is too large »*. Pour sortir une table entière,
  paginer par clé : `WHERE hs_object_id > <dernier id> ... ORDER BY hs_object_id
  ASC`, puis repartir à `OFFSET 0`. Vérifié sur les 31 156 sociétés.
- ⚠️ **`hs_crm_search.ilsListIds` refonctionne** (vérifié le 21/12). Il avait
  renvoyé *« Could not resolve a CRM object type from 'hs_crm_search' »* début
  décembre ; aujourd'hui `SELECT COUNT(hs_object_id) FROM CONTACT WHERE
  hs_crm_search.ilsListIds = '95'` répond correctement. ⚠️ Le compte n'est pas
  dans `results` mais dans la ligne **`instructions`** de la réponse
  (« The total count is 2483. ») — `results` revient vide, ce qui peut faire
  croire à tort que la liste est vide.
  Pour les membres eux-mêmes, passer par `query_segments` —
  `GetSegmentMembersQuery`. `SearchSegmentsQuery` trouve une liste par son nom,
  `GetSegmentQuery` rend sa définition et, avec `includeUsage`, ce qui s'en sert.
  ⚠️ Une liste interne de HubSpot (exclusions d'un segment, inscription d'un
  workflow, enregistrements d'un import) est refusée par `GetSegmentQuery` :
  elle n'est lisible que par ce qui l'utilise.

### Les listes de cold call — inventaire du 21/12

| ID | Nom | Type |
|---|---|---|
| **95** | **Liste Nazar SEO - COLD CALL** | dynamique, **2 483 contacts** |
| 113 | Liste Nazar SEO - COLD CALL - Mots Clés | dynamique, **0 contact** |
| 38 | [Call] All Contacts Cold Call | dynamique |
| 76 | [Call] All Contacts Cold Call - non attribué | dynamique |
| 40 / 41 | [Call] Liste Brice / Charles Cold Call | dynamiques |
| 80 / 81 / 82 | [Call] Brice / Charles / Tyliann Cold Call - SEPTEMBRE | dynamiques |
| 192 | All contact without - All Cold Call | dynamique |
| 211 | Data Call - Brice ancien cold call | dynamique |
| 155 | Liste COLD Call - Outils Louis | dynamique |
| 28 / 29 | Cold Call Charles / #2 | statiques |
| 151 | Liste Cold Call Relance 1.csv | statique |
| 146 | Test 2 - Cold Call Relance | statique |

**Filtre de la 95** — c'est la liste « pot commun » :
`num_associated_deals` vide ou nul · `jobtitle` contient un intitulé de
dirigeant (21 variantes : cofondateur, gérant, CEO, COO, PDG, associé, owner,
président, dirigeant, partner…) · **`hubspot_owner_id IS NULL`** · l'entreprise
associée n'a aucune transaction ouverte. Elle sert aussi de filtre à une liste
interne (162).

⚠️ **La 113 est la même chose plus `mots_cles_site_web IS NOT NULL` sur
l'entreprise, et elle est vide.** Ce n'est pas que la propriété soit vide —
**1 055 entreprises la renseignent** — c'est que l'intersection avec les autres
critères ne sort rien. Et attention, `mots_cles_site_web` est une propriété
**d'entreprise**, distincte de `hs_content_membership_notes` qui porte les
mots-clés **du contact** et que nous alimentons (§4).

### Une séquence « Interrompue » ne libère pas le contact
HubSpot marque l'inscription interrompue **sans écrire**
`hs_latest_sequence_enrolled_date` de fin. Résultat :
`hs_sequences_is_enrolled` reste `true` indéfiniment et le contact est invisible
pour les listes dynamiques. Vérifié : sur 314 contacts, les 53 ayant une date de
fin étaient bien `false`, et 260 des 261 `true` n'en avaient aucune.

### Rejets d'inscription en séquence
Un contact refusé avec le motif *« les précédents e-mails envoyés à ce contact à
partir d'autres comptes HubSpot ont été rejetés »* est sur la **liste noire
globale HubSpot**, pas sur une liste du portail — aucune propriété locale ne
l'indique. **C'est un marqueur fiable de fiche morte** : sur 6 cas testés, 4 ont
été confirmés partis ou retraités.

---

## 5. Défauts connus de la donnée

- ⚠️ **5 781 contacts ont un e-mail `@fake-linkedin.com` ou `.fr`** — soit
  **13,4 % de toute la base**. Mesuré le 02/12 sur les 43 108 contacts avec
  e-mail. **Le chiffre de « ~70 » qui figurait ici était faux d'un facteur 80.**
  Ce sont des adresses fabriquées lors d'un import LinkedIn, et désormais aussi
  celles que nous posons nous-mêmes sur les contacts sans e-mail trouvé
  (format `prénom + initiale@fake-linkedin.com`, voir §10).
  **Conséquence : tout décompte de « contacts avec un e-mail » est gonflé de
  plus de cinq mille tant qu'on ne les soustrait pas.** Aucune campagne
  d'e-mailing ne doit les inclure.
- **Le champ `phone` contient parfois le nom de la société** (Opscidia, Wisetax,
  Cognitive Design Systems…).
- **`statut_du_lead` est pollué par des numéros de téléphone** — inutilisable.
- **Mojibake** (`Ã©` au lieu de `é`) : réparer avec
  `s.encode('latin-1').decode('utf-8')`.
- Fiches avec nom tronqué (`Arnaud T.`), prénom dupliqué
  (`Isabelle Isabelle Villey`), ou société dans le champ prénom (`Tsb Énergie`).
- Doublons d'entreprises (`410-Gone` / `410-Gone.fr`) et de contacts
  (Adrien Lafond : `@foobot.io` et `@energywise.fr`).

---

## 6. Vérifier qu'un contact est encore en poste

Le registre SIREN (`recherche-entreprises.api.gouv.fr`, libre et sans clé) dit
seulement si **la société** est radiée, et **ne couvre pas l'étranger**. Il ne
dit rien sur le fait que l'interlocuteur y soit encore.

Pour ça, utiliser **`mcp__FullEnrich__search_people`** : la *recherche* ne
consomme aucun crédit et renvoie le poste actuel. Sur les 168 contacts de la
liste A1, cette passe a sorti **40 fiches mortes (24 %)**.

⚠️ Le solde de crédits FullEnrich est à **0** — l'enrichissement payant est
indisponible, seule la recherche fonctionne.

---

## 7. Où sont les données

| Dossier | Contenu |
|---|---|
| `crm/suppression/` | Clients, anciens clients, concurrents à bloquer + les 2 fichiers d'import |
| `crm/listes-appel/` | Listes A1 / A2 / B / C et la passe de vérification « encore en poste » |
| `crm/mbrice/` | Les 31 contacts de l'étape Mbrice |
| `crm/taches-000/` | Chantier des tâches « 000 » et les désinscriptions |
| `crm/ads/` | Annonceurs Google Ads (BigQuery) croisés avec le CRM |
| `crm/equipe/` | Reliquats Tyliann et Maël |

`crm/JOURNAL.md` retrace chaque chantier, ce qui est livré et ce qui reste.

---

## 8. Clients NON protégés par la séquence — ne jamais prospecter

Le blocage décrit au §3 repose sur l'inscription en séquence. **Onze contacts,
chez neuf entreprises, n'ont pas pu y être inscrits** : soit leur adresse est
sur la liste noire globale de HubSpot, soit ils étaient déjà dans une autre
séquence. Ils sont donc **invisibles au mécanisme de blocage**.

**Ces entreprises sont des clients ou d'anciens clients. Elles ne doivent
jamais ressortir en prospection, quelle que soit la liste construite.**

| Entreprise | Contact | Statut |
|---|---|---|
| Frames Dealer | Nicolas Meliand | client |
| Energy Way | Florent Brecy | client |
| Eventtia | Mauricio Palacio | client |
| **Ideta** | Yanis Kerdjana | **ancien client** |
| Kairntech | Bruno Freudensprung | client |
| Publidata | Julian Nacci | client |
| Skyted | Stéphane Hersen (2 fiches, dont une sans e-mail) | client |
| Spinalcom | Jérémie Bellec | client |
| **Ubigreen** | Caroline Vong Legrand (**ancienne cliente**) et Julien Meriaudeau (client) | les deux |
| **Oteria** (`oteria.fr`) | — | **ancien client**, signalé par Brice le 02/12 |

Détail et motif de rejet pour chacun : `crm/suppression/CLIENTS-NON-PROTEGES.csv`.

Avant d'envoyer une liste d'appel, **croiser avec ce tableau**. C'est le seul
garde-fou pour ces neuf-là.

---

## 9. Racheter de la data : le cahier des charges mesuré

### Ce que coûte FullEnrich (vérifié le 1er décembre 2026)

| Opération | Crédits |
|---|---|
| `search_people` / `search_companies` | **0** — et la réponse contient `metadata.total`, donc **on dimensionne un vivier gratuitement** |
| `export_contacts` / `export_companies` | **0,25 par contact** (max 10 000, `offset` disponible) |
| E-mail professionnel | 1 |
| E-mail personnel | 3 |
| **Numéro de mobile** | **10** |

**Débité uniquement en cas de succès** : une recherche infructueuse ne coûte
rien. Paliers mensuels : 29 $ / 500 crédits · 55 $ / 1 000 · **499 $ / 10 000** ·
3 500 $ / 100 000. Les crédits se reportent jusqu'à 3 mois.

⚠️ L'`export_contacts` renvoie une **URL de téléchargement** que le connecteur
interdit d'aller chercher soi-même. Le circuit est donc : export → Brice
télécharge → il remet le CSV dans la session. Il n'y a pas de raccourci.

⚠️ **Le filtre `current_company_headquarters` laisse passer l'étranger** (un
dirigeant canadien est remonté en tête d'une recherche « France »). Toujours
ajouter `person_locations`. L'écart est réel : 1 684 → 1 599 sur l'énergie.

### Le profil qui convertit — mesuré sur `LISTE-A-TECH-SAAS-B2B` (301)

533 contacts importés le 3 novembre 2026 → **20 transactions en novembre, soit
3,75 %**, et **29 % des 70 transactions du mois**. C'est le modèle à reproduire.

⚠️ La 301 est une **liste statique issue d'un import CSV, sans filtre
enregistré** : HubSpot ne garde aucun critère et ne dit pas quel outil l'a
produite. Le profil ci-dessous est reconstitué à partir des fiches elles-mêmes
(400 des 533).

| Critère | Mesure |
|---|---|
| Dirigeant, C-level ou associé | **97 %** |
| Mots-clés renseignés | **96 %** |
| Mobile (`+336` / `+337`) | **100 %** |
| E-mail professionnel | ~95 % |

Familles de mots-clés : logiciel/SaaS/dev/data/IA **45 %** · formation **25 %** ·
IT/infogérance/cyber/cloud/télécom **24 %** · conseil/transfo digitale **21 %** ·
RH/recrutement/paie 9,5 % · énergie/RSE 9 % · compta/finance 5 %.

Villes : Paris 29 %, Lyon 6,5 %, puis Montpellier, Grenoble, Strasbourg,
Toulouse, Bordeaux, Lille, Marseille.

⚠️ **L'effectif n'était pas le moteur.** Seules 117 des 533 fiches ont un
effectif renseigné ; parmi elles 81 % entre 3 et 50, 2 en solo, 20 au-dessus de
50. Ce qui a fait la performance, c'est **dirigeant + mots-clés propres +
mobile direct**, pas la taille.

### Vivier disponible chez FullEnrich

France · 3 à 60 salariés · dirigeant, C-level, fondateur, associé ou directeur ·
un contact par société :

| Famille | Vivier |
|---|---|
| **A — Tech / SaaS / B2B** | **9 752** |
| **B — Fintech / Finance** (filtré §2.7) | 4 457 |
| **C — Énergie / environnement** | 3 124 |
| **D — Alarme / Sécurité** | 1 160 |
| *(Formation — hors des 4 familles)* | *3 273* |

Codes industrie utilisés, famille par famille, dans `crm/JOURNAL.md`.

⚠️ **Le filtre industrie ne suffit pas.** Sur 10 fiches tirées de la famille
finance, **2 étaient à écarter** : une société de cession-acquisition
d'entreprises (M&A, §2.7) et un cluster assurantiel (association, §2.2). Les
règles §2.1, §2.2, §2.7 et §2.8 doivent être repassées sur l'intitulé de poste,
le nom de société et la headline **après** l'export.

### Dédoublonnage

`crm/dedup/CRM-DOMAINES.csv` — **31 120 domaines distincts** sur 31 156 sociétés
du CRM (36 doublons écrasés). À croiser avec tout fichier acheté avant de payer
l'enrichissement.

⚠️ Le rapprochement par domaine seul rate le motif du §5 (`410-Gone` /
`410-Gone.fr`) : deux fiches, deux domaines différents, une seule société. 36
doublons sur 31 156, c'est peu pour une base de cet âge — prévoir une seconde
passe par nom de société sur le fichier acheté.

### Zeliq MCP — lu le 1er décembre 2026

Adresse du serveur : **`https://mcp.zeliq.com/mcp`**, authentification OAuth.
S'ajoute dans *Customize > Connectors > + Add > Add custom connector* sur
claude.ai. **Brice doit le faire lui-même**, c'est dans son compte.

**Le MCP n'est pas facturé, quel que soit le plan, FREE compris.** Ce qui coûte :

| Opération Zeliq | Coût |
|---|---|
| `Find new contacts` / `Find new companies` (recherche externe, prospects pas encore dans Zeliq) | **gratuit** |
| Lecture, mise à jour, notes, tâches, séquences | **gratuit** |
| **Numéro de téléphone trouvé** | **10 crédits** |
| E-mail trouvé | 1 crédit sur FREE / STARTER / ESSENTIAL · **0 sur ADVANCED et ENTERPRISE** |

Débité uniquement en cas de succès, comme FullEnrich. Plafond FREE : 100
prospects enregistrés par mois. La recherche se met en pause au-delà de
40 requêtes par minute.

**Le sourcing est gratuit chez Zeliq**, alors qu'il coûte 0,25 crédit par
contact chez FullEnrich. Les prospects trouvés ne contiennent ni e-mail ni
téléphone : il faut les enregistrer dans Zeliq puis lancer un enrichissement.

⚠️ **Trois outils à verrouiller avant tout usage** (*Customize > Connectors >
Zeliq > Tool permissions*) :
- **`Send email`** envoie un vrai e-mail depuis la boîte connectée → **Blocked**.
- **`Manage sequence contacts`** inscrit en séquence Zeliq et peut déclencher
  des envois → **Blocked**. Nos séquences sont dans HubSpot, et le mécanisme du
  §3 repose sur des séquences **sans étape e-mail**.
- **`Ask Zelia`** peut lancer un enrichissement de lui-même, donc dépenser des
  crédits → **Blocked**.
- `Enrich contacts` → **Needs approval**, jamais « Always allow ».

⚠️ **« Instructions, not locks »** — la doc le dit noir sur blanc : l'annonce du
coût avant un enrichissement est une consigne donnée au client MCP, **pas un
blocage technique**. Le seul garde-fou réel, ce sont les permissions par outil.

⚠️ **Aucun outil ne supprime de données**, et chaque écriture est journalisée
côté Zeliq.

⚠️ **Pour HubSpot, Zeliq dit d'utiliser leur intégration native, pas le MCP.**
À ne pas activer sans vérifier ce qu'elle pousse : une synchro qui remonte des
contacts dans HubSpot contournerait le dédoublonnage et polluerait le CRM.

⚠️ **Le compte Zeliq est celui de Maël** (`mael@nazar-seo.fr`), organisation
`Nazar-seo`, id `41b58478-8a46-41d1-a54e-d2f0e3ecb58a`. Plan **STARTER**, qui
inclut 750 crédits par mois (75 numéros + 750 e-mails).

### Abonnement crédits Zeliq — résilié le 02/12

La facturation passe par **Stripe / GetHeroes**. Deux lignes distinctes :

| Ligne | Montant | Quoi |
|---|---|---|
| **Credit subscription (×10000)** | **442,80 €/mois** | les crédits d'enrichissement — **résiliée le 02/12**, active jusqu'au 1er janvier 2027 |
| Starter | 70,80 €/mois | l'accès à l'outil — **à garder**, prochaine facture le 26 décembre |

⚠️ **Ne pas confondre résiliation et downgrade.** Le downgrade proposé par
l'interface descend à 500 crédits/mois pour 25 €, soit **0,050 € le crédit**
contre 0,037 € au palier 10K. Payer 300 €/an pour un filet de crédits plus
chers n'a aucun intérêt puisque **les crédits n'expirent jamais**.

**La bonne manœuvre, documentée par Zeliq lui-même** : resouscrire le palier
10K le mois où l'on scrape, puis résilier dans la foulée. On ne paie que les
mois de production.

Solde conservé après résiliation : **2 721 crédits**, soit ~272 contacts. Le
plan Starter apporte en plus **750 crédits par mois** inclus (75 numéros),
versés le 26 de chaque mois.

⚠️ **Après la résiliation, Zeliq envoie un e-mail « Votre abonnement a été
annulé (paiement échoué) ».** C'est un message de rétention au libellé
trompeur : aucune carte n'a été refusée, aucune échéance n'était due. Vérifié
le 02/12 — les deux lignes Stripe étaient intactes et le compte toujours en
Starter avec ses crédits. **Ne pas cliquer sur « Mettre à jour mes
informations de paiement »** : le lien peut réactiver la ligne crédits à
442,80 €/mois.

### Prix du crédit : Zeliq gagne, et c'est tranché

| | Zeliq | FullEnrich |
|---|---|---|
| Prix du crédit | **0,037 €** (palier 10 000) | 0,051 € |
| **Numéro de mobile** (10 crédits) | **0,37 €** | 0,51 € |
| E-mail (1 crédit sur STARTER) | 0,037 € | 0,051 € |
| 1 000 numéros | **369 €** | ~470 à 510 € |
| Expiration des crédits | **aucune** | report 3 mois |
| Sourcing | **gratuit** | 0,25 crédit par contact |

**Zeliq est ~27 % moins cher par numéro, et ses crédits n'expirent jamais.**
Zeliq indique lui-même la manœuvre pour un besoin ponctuel : souscrire le
palier puis résilier aussitôt, les crédits restent acquis sans expiration.

**Décision : sourcer ET enrichir chez Zeliq.** FullEnrich n'a plus d'avantage
de prix. Son seul atout structurel restant : il enrichit sans rien créer
nulle part, alors que `enrich_contacts` de Zeliq exige d'avoir d'abord
enregistré les contacts dans l'espace Zeliq via `save_contacts`.

⚠️ **Conséquence à surveiller** : la synchronisation CRM apparaît comme une
option de palier supérieur chez Zeliq. Avant tout `save_contacts` en volume,
vérifier qu'aucune synchro Zeliq → HubSpot n'est active, sinon les prospects
remonteraient dans le CRM sans passer par le dédoublonnage ni par les règles
du §2.

### Zeliq — pièges et TAM mesuré le 1er décembre 2026

⚠️ **La liste d'industries documentée dans `search_new_contacts` est
incomplète, pas restrictive.** Le back-end accepte des valeurs absentes de
l'énumération : `security and investigations`, `security systems services`,
`civil engineering`, `building construction`, `specialty trade contractors`,
`renewable energy power generation`, `services for renewable energy`,
`solar electric power generation`. Ne jamais conclure qu'un secteur est
inaccessible parce qu'il manque dans la doc — **tester la valeur**.

⚠️ **La route `search_text` n'est pas une méthode de ciblage.** Testée sur la
sécurité physique : `sécurité incendie` renvoie 347 résultats mais matche le
token *securite* seul — page 2 quasi entièrement du gardiennage, plus
`incendie films` (production audiovisuelle) et `heli securite` (compagnie
d'hélicoptères). Les cinq autres textes donnent 26 résultats cumulés. Passer
par l'industrie, toujours.

⚠️ **Le filtre pays porte sur la société, pas sur la personne** — même piège
qu'avec `current_company_headquarters` chez FullEnrich. 16 lignes sur 175 en
famille D avaient une personne hors de France (Tunisie, Côte d'Ivoire,
Sénégal…). Vérifier la colonne `pays` après coup.

⚠️ **Domaines mutualisés** : `wixsite.com`, `google.com`, `linkedin.com`
apparaissent comme domaine de société sur certaines fiches. Le dédoublonnage
par domaine y est aveugle — les écarter.

### TAM Zeliq — France, décideurs, par tranche d'effectif

| Famille | 11-50 | 51-200 | Total |
|---|---|---|---|
| **A — Tech / SaaS / IT / cyber / data / IA** | 12 635 | 9 828 | **22 463** |
| **B — Finance / compta / assurance** | 4 758 | 4 582 | **9 340** |
| **C — Énergie, environnement, construction, BTP** | 9 140 | 6 325 | **15 465** |
| **D — Sécurité physique** | 428 | n.m. | **428** |
| | | | **~47 700** |

**Entonnoir mesuré sur 1 346 lignes brutes** : 34 % déjà dans le CRM, 11 % sans
domaine exploitable, 5 % écartés par les règles → **45 % de nets**. Puis le
taux de réussite à l'enrichissement (70 à 80 %) → **~35 % du brut finit
appelable**.

**Soit ~16 000 à 17 000 contacts appelables encore disponibles.**

⚠️ **La famille D est le maillon faible** : 428 contacts seulement sur
11-50. À elle seule elle ne tient pas un rythme mensuel.

---

## 10. Les quatre familles de prospection — nomenclature arrêtée le 01/12

| Liste | Périmètre | Vivier Zeliq 11-50 | 51-200 | Total |
|---|---|---|---|---|
| **A** | Tech, SaaS, IT, cyber, data, IA | 12 635 | 9 828 | **22 463** |
| **B** | **Formation** | 3 762 | 3 691 | **7 453** |
| **C** | Finance, compta, assurance | 4 758 | 4 582 | **9 340** |
| **D** | Énergie, environnement, construction, BTP | 9 140 | 6 325 | **15 465** |
| | | | | **~54 700** |

La sécurité physique est abandonnée comme famille : 428 contacts au total,
insuffisant pour nourrir un rythme mensuel.

Répartition voulue par Brice : la part la plus grosse sur A, puis B, et
compléter avec C et D.

### Les deux clients de référence en formation

Brice les donne comme l'étalon de ce qu'on veut signer.

**Metisports** (`metisports.com`, Bron) — recrutement, paie et **formation
professionnelle** dans le sport. Catalogue du **CQP au bac+3**, en alternance
ou non, **VAE BPJEPS**, centre de formation physique. Vend aussi du
recrutement et de la paie aux clubs.

**Oteria** (`oteria.fr`, Paris) — **école de cybersécurité**. Bachelor bac+3,
Expert bac+5, **titre RNCP 39999 niveau 7**, alternance, campus, journées
portes ouvertes, « Candidater », « Télécharger la brochure ».
⚠️ **Oteria est un ANCIEN client** (Brice, 02/12). Il reste l'étalon du profil
recherché, mais **ne doit jamais ressortir en prospection** — voir §8.

**Ce qu'ils ont en commun, et qui est le vrai signal d'achat** : tous deux
**vendent des places dans un cursus diplômant et doivent recruter une
promotion entière chaque année**. Leur besoin SEO est un besoin d'admissions —
saisonnier, récurrent, à forte intention (« école cybersécurité Paris »,
« BPJEPS », « alternance »), avec un tunnel mesurable JPO → candidature →
inscription. C'est pour ça qu'ils achètent.

### Les marqueurs qui séparent la bonne formation du coaching

| | Cible | À écarter |
|---|---|---|
| Diplôme ou certification | RNCP, CQP, BPJEPS, Qualiopi, bachelor, mastère, titre professionnel, bac+3/+5 | aucun |
| Alternance, apprentissage, VAE | oui | non |
| Lieu physique | campus, centre de formation | aucun |
| Qui paie | OPCO, CPF, entreprise, étudiant | — *(voir correction ci-dessous)* |
| Vocabulaire rédhibitoire | — | coach de vie, coach personnel, coach mental, développement personnel, PNL, sophrologie, naturopathie, hypnose, bien-être |

⚠️ **« Vendre au particulier » n'est PAS un motif d'exclusion** — corrigé par
Brice le 04/12 : *« si ça vend aux particuliers mais que c'est une entreprise
qui a au moins 7-8 salariés, c'est OK. C'est si c'est une personne seule dans
sa boîte »*. Le vrai critère est le **§2.8 (structure solo)**, pas le client
final. Artesane, Axonia, Play-Well, Prepfection vendent à des particuliers et
sont des cibles normales.

⚠️ **Et le risque solo est structurellement nul sur un lot Zeliq** : le
sourcing ne tire que les tranches **11-50 et 51-200 salariés**. Vérifié sur les
43 fiches mises en arbitrage le 04/12 — **0 portait un marqueur du §2.8**
(société au nom de la personne, intitulé freelance ou coach). Ne plus mettre
une fiche en arbitrage pour ce motif.

⚠️ **« Ça ne se voit pas de thune » : nouveau motif d'exclusion**, donné par
Brice le 04/12 sur `artesane` (cours d'artisanat en ligne). Deux signaux
cumulés sur le site du prospect :
- **panier moyen affiché et petit** — cours à l'unité, abonnement à quelques
  euros, pas de devis ni de tarif « sur demande » ;
- **pas de réseau LinkedIn** — page absente, vide ou sans activité.

Une société peut être une vraie entreprise, vendre à des particuliers et
rester hors cible pour cette seule raison : elle n'a pas le budget d'une
prestation SEO. À distinguer du §2.8, qui vise la structure solo.

⚠️ **Le bruit de la famille B est son problème principal.** Sur le périmètre
large (6 codes industrie, 3 762 contacts), **7 des 10 premiers résultats sont
des associations étudiantes** — LinkedIn classe les BDE et clubs de filière en
*Higher Education* et *Professional Training and Coaching*. Sur un périmètre
resserré (`technical and vocational training`, `e-learning providers`,
`education management`), le vivier tombe à 790 mais le bruit à ~30 %.
**Garder le périmètre large et filtrer dur** : 3 762 × 30 % ≈ 1 130 nets,
contre 790 × 70 % ≈ 550. Le large gagne.

### Enrichissement Zeliq — mesures du 1er décembre 2026

**850 contacts enrichis en mode ADVANCED, 8 236 crédits.**

| | Résultat |
|---|---|
| **Numéros français obtenus** | **702** — 82,6 % |
| **E-mails vérifiés obtenus** | **712** — 83,8 % |
| Coût réel par contact | **9,69 crédits, soit 0,36 €** |
| Coût par numéro obtenu | **0,43 €** |

⚠️ **Le coût réel n'est pas le coût affiché.** Zeliq **bloque 10 crédits par
contact** à l'appel — le plafond du mode ADVANCED — puis **rembourse
partiellement au règlement**. Les lots sont passés de 1 000 crédits bloqués à
969-988 réellement débités. Taux réalisé **9,82** au lieu des 8,68 attendus.
Conséquence : prévoir **10 crédits par contact** pour le budget, pas le taux
observé, sinon le plancher de crédits se déclenche trop tôt. C'est ce qui a
fait tenir 750 contacts au lieu de 809 dans l'enveloppe.

⚠️ **`save_contacts` : le rapprochement par position est un piège.** La réponse
**n'échoie pas `external_id`**, `contacts[]` ne contient **que les succès**, et
les échecs sont rapportés à part par `index` d'entrée. Un rapprochement
positionnel naïf décale donc **toutes les lignes après le premier échec**. La
règle correcte : **retirer les index en échec de l'entrée, puis rapprocher par
position**. Vérifié sur un lot où les échecs étaient aux index 0 et 1 :
`contacts[0]` correspondait à `input[2]`.

Motif d'échec rencontré : *« Not created: it already exists in the organization
or its company could not be resolved »* — contact déjà présent.

⚠️ **Zeliq réattribue mal les domaines à l'enregistrement** : « twist sas » →
`twistlab.ch`, « quicksort » → `netlify.com`, « lingo » → `lingo.com`.
Le domaine du CSV source reste la clé de dédoublonnage, jamais celui de Zeliq.

⚠️ **Le piège de la description du §2.2 frappe encore, sur le nom cette fois.**
Sur 7 fiches suspectes en famille B, **2 sont des faux positifs** :
- `iformap — institut de formation aux marchés publics` : c'est un **organisme
  de formation privé** dont le *sujet* est la commande publique. Le terme
  décrit la clientèle, pas l'entreprise. **À garder.**
- `master lingua` : « master » est ici une marque d'école de langues, pas un
  diplôme universitaire. **À garder.**
Les 4 vraies exclusions : `double master droit - finance`, `pépite provence`
(univ-amu.fr), `master droit de l'action administrative` (univ-fcomte.fr),
`bnem — bureau national des étudiants`. `nuevo cfa` reste à arbitrer : la règle
écarte les CFA **publics**, celui-ci semble privé.

### L'outil FindKeywords de Brice — API utilisable directement

`https://findkeywords.onrender.com` est une application React servie en SPA :
toutes les routes renvoient `index.html`, il n'y a ni `/docs` ni
`/openapi.json`. **Mais le back-end existe sur le même domaine** (`Hy=""` dans
le bundle) :

| Endpoint | Usage |
|---|---|
| `POST /api/generate-keywords-batch` | génération, flux **SSE** |
| `POST /api/generate-keywords-retry` | reprise des prospects revenus vides |

Corps attendu : `{"prospects":[{name, website, linkedin, personalLinkedin,
jobFunction, domain, location}]}`. Lots de **100**, 3 appels en parallèle dans
l'interface. Aucune authentification observée. La réponse est un flux
`data: {...}` avec `{"result":{index,keywords,source}}`, puis
`{"chunk":true,...}` et enfin `{"done":true,"stats":{...}}`.

Test concluant : OGI77 donne « Gestion parc informatique, Sécurité réseau et
données ». `source` vaut `Site web`, l'outil scrape donc bien le site.

**Colonnes attendues en entrée** (l'interface propose un mappage, mais ces
noms-là passent directement) : `Prénom` · `Nom` · `Fonction` · `Société` ·
`domaine (entreprise)` · `site web (entreprise)` · `URL LinkedIn` ·
`Localisation` · `mots-clés`.

⚠️ **Ça tourne sur le Render de Brice et consomme ses crédits d'IA**, pas les
nôtres. Demander avant de lancer un gros volume.

Le script `motscles_findkeywords.py` à la racine fait l'appel par lots avec
reprise sur fichier existant.

### Export Zeliq des contacts enrichis — 02/12

| | Famille A | Famille B |
|---|---|---|
| Contacts | 579 | 325 |
| **Avec numéro** | **517 — 89,3 %** | **233 — 71,7 %** |
| Avec e-mail | 501 — 86,5 % | 216 — 66,5 % |
| Les deux | 462 | 197 |
| Second numéro | 75 | 32 |
| Numéro non français | 27 | 13 |

**750 contacts appelables**, dont 710 avec un numéro français.

⚠️ `search_contacts` ne renvoie **aucun champ `city`** : la ville est vide sur
toutes les lignes. La reprendre des fichiers de sourcing, qui l'ont.

### Arbitrage du 02/12 : écoles qui enseignent le marketing

Question posée : une école qui **enseigne** le marketing ou la communication
est-elle un concurrent au sens du §2.1 ? Ses mots-clés contiennent les termes
interdits, mais elle ne vend aucune prestation SEO.

**Réponse de Brice : non, sauf exception.** Sur les cinq soumises, **une seule
est gardée** :

| Société | Verdict |
|---|---|
| **ESCM — École Supérieure de Commerce et de Management** | **gardée** |
| Ades Bootcamp | écartée |
| Le Quatre by ISCOM | écartée |
| Stratégie Escape | écartée |
| Educademy | écartée |

**Règle à retenir** : une école dont l'enseignement porte *spécifiquement* sur
le marketing, la communication, le e-commerce ou l'acquisition est **écartée**
— elle est trop proche de notre métier. Une école de commerce généraliste
comme l'ESCM reste une cible.

### À rappeler au prochain scrape — demandé par Brice le 02/12

**173 contacts à rajouter** :
- les **52 contacts formation** non enrichis, arrêtés au plancher de crédits le
  01/12 (`ZELIQ-RESTE-A-ENRICHIR-52.csv`, ~520 crédits) ;
- **ESCM**, la seule école réintégrée à l'arbitrage ci-dessus ;
- les **120 fiches « personne hors de France »** mises en réserve au sourcing
  (voir plus bas), ~1 200 crédits.

Brice ne veut pas régénérer les listes pour un seul contact : ESCM part dans le
lot suivant.

### Dirigeant français vivant à l'étranger : c'est le NUMÉRO qui tranche

Tranché par Brice le 02/12 : *« si c'est dans notre cible et que juste ils
vivent aux États-Unis, mais ils ont des numéros français, on les garde »*.

**Le pays de résidence n'est donc plus un motif d'exclusion** — seul le
préfixe du numéro l'est. Conséquence pratique : on ne peut pas trancher au
sourcing, puisque le numéro n'apparaît qu'après enrichissement, **à 10 crédits
la fiche, dépensés même si le numéro revient étranger**.

**Méthode à appliquer** : enrichir d'abord un échantillon d'une vingtaine de
fiches (~200 crédits) pour mesurer le taux de numéros `+33`, puis décider du
reste sur ce taux. Repère disponible : sur les 750 livrés — des gens dont le
filtre pays disait « France » — 37 numéros sont revenus étrangers, soit 5 %.
Sur des gens réellement domiciliés à l'étranger la proportion s'inverse, mais
on n'a pas la mesure.

### Les fiches « en alerte » : ce que c'est, et pourquoi elles ne sont pas livrées

⚠️ **Formulation corrigée.** Elles avaient été présentées comme « à arbitrer
avant livraison » : c'est faux. La sélection pour l'enregistrement dans Zeliq
exigeait `_alerte` vide, donc **aucune n'a été enregistrée, enrichie ni
livrée**. Vérifié : 0 sur les 727 contacts livrés. Ce sont des fiches **mises
de côté au sourcing**, une réserve inexploitée, pas un défaut des listes.

**155 fiches uniques** (le chiffre de « 297 » qui figurait ici était une somme
de lignes sur quatre passes successives du même pipeline — les fichiers
`NET-A-287 / 491 / 537 / 854` se recouvrent. Compter sur `external_id`
distinct) :

| Motif | Nombre | Quoi en faire |
|---|---|---|
| **Personne hors de France** | **120** | la société est française, le dirigeant vit aux États-Unis (30), au Canada (8), en Allemagne, en Inde… 49 en zone anglophone, 22 en zone francophone, 49 ailleurs. À trancher : prospectables ou non ? |
| Nom évoquant une agence web ou un studio | 30 | `shodo studio`, `campfire digital`, mais aussi `isart digital` et `école française digitale` qui sont des **écoles**. Indécidable sur le nom. |
| Signalées comme agences par le sourcing | 6 | `i-media`, `target web`, `oka media`… même problème |
| Groupe hors calibre PME | 8 | Oppo, Alcatel, Thomson, groupe Apave. §2.9 : priorité basse, pas exclusion |

⚠️ **Elles n'ont ni numéro ni e-mail.** Vérifié : 0 des 155 figure dans
`ZELIQ-ENRICHI-A/B` ni dans les deux listes livrées. Ce sont des lignes de
sourcing brut — nom, poste, société, domaine, ville, pays, LinkedIn. Les
enrichir coûterait **10 crédits par fiche**, soit ~1 200 crédits pour les 120
hors France.

**La bonne méthode pour les 36 « agence ? »** : les passer dans FindKeywords au
prochain lot et laisser les règles trancher sur les mots-clés. C'est ce qui a
sorti 10 vrais concurrents sur 750 là où le nom n'en trahissait aucun.

### ⚠️ Le domaine enregistré par Zeliq ment, et ça casse DEUX choses

Découvert le 02/12 : la fiche `zola` portait les mots-clés « Site web mariage,
registre cadeaux mariage ». Zeliq avait enregistré `zola.com` — le site de
mariage américain — alors que le contact est `raphael@zola.fr`, un logiciel RH
français.

**Règle : le domaine de l'e-mail prime toujours sur celui de Zeliq.**

1. **Les mots-clés sont générés sur le mauvais site.** Sur 727 contacts,
   **173 avaient un domaine d'e-mail différent** de celui de Zeliq, et 16 un
   domaine étranger (`utopia.sa`, `promatec.it`, `orizon.com.br`…). Re-scrape
   des 84 fiches suspectes : **68 corrigées**. `PAIRE` passait de « vêtements »
   à « détection de lésions TEP-Scanner », `signos` de « capteurs glucose » à
   « formation management », `nocturne` de « mode féminine » à « jeux vidéo ».
2. **Le dédoublonnage est aveugle.** 40 contacts livrés avaient un domaine
   d'e-mail déjà dans le CRM alors que le domaine Zeliq n'y était pas.

### Dédoublonner sur DEUX fichiers, pas un

| Fichier | Contenu |
|---|---|
| `crm/dedup/CRM-DOMAINES.csv` | **31 120** domaines, depuis les 31 156 sociétés |
| `crm/dedup/CRM-EMAILS.csv` | **43 108** e-mails de contacts, avec id, nom et date |
| `crm/dedup/CRM-DOMAINES-EMAIL.csv` | **28 841** domaines tirés des e-mails |

Le CRM compte 31 156 sociétés mais 43 108 contacts : des milliers de contacts
n'ont pas de société rattachée, ou une société sans domaine, et sont donc
**invisibles** à un dédoublonnage par société seule. Cas type :
`laurent@podcastics.com`, contact depuis janvier 2025, alors que
`podcastics.com` n'est nulle part dans `CRM-DOMAINES.csv`.

**Les deux ensembles se recouvrent largement mais aucun ne contient l'autre.**
Croiser avec les deux, plus une passe par nom de société pour le motif
`410-Gone` / `410-Gone.fr` du §5.

### ⚠️ Le vrai défaut : on dédoublonne AVANT d'avoir la bonne clé

Cas Julien Philibin (02/12), plus instructif que Zola : `modulotech.fr` était
dans **les deux** fichiers de dédoublonnage, et il est passé quand même. Zeliq
l'avait sourcé sous la société « fast & fourrière », domaine
`fast-fourriere.com`, absent du CRM. Son e-mail `julien@modulotech.fr`
**n'existait pas encore** au moment du croisement : il n'apparaît qu'après
l'enrichissement, donc après la dépense.

**La clé gratuite au sourcing (le domaine Zeliq) est la clé peu fiable ; la
clé fiable (l'e-mail) n'arrive qu'après avoir payé.**

**Procédure corrigée, à appliquer à chaque lot :**
1. dédoublonnage sur le domaine au sourcing, comme aujourd'hui ;
2. **deuxième passe sur le domaine de l'e-mail après l'enrichissement, avant
   livraison.** Gratuite. Elle ne récupère pas les crédits mais empêche la
   fiche d'arriver dans la liste d'appel.

Mesure sur les 723 livrés le 02/12 (`DOUBLONS-DEJA-EN-BASE.csv`) :

| | Nombre |
|---|---|
| Même contact déjà en base | **30** (4,1 %) |
| dont **déjà appelés** | **26** |
| dont déjà en séquence | 3 |
| Même société, autre personne | 25 |

Les plus récents : Lionel Auroux (`ecole2600.com`) appelé la veille, Iliès
Zaoui le 25/11, Julien Philibin le 30/01 — 6 min 56 avec Charles, « Pas
convaincu ». Le coût n'est pas l'argent (30 × 0,43 € ≈ 13 €) mais le
commercial qui rappelle quelqu'un ayant déjà dit non.

⚠️ **Piège de mesure** : un comptage fait après l'import du lot trouve 88 % de
doublons — ce sont nos propres contacts fraîchement importés. Toujours filtrer
sur la date de création de la fiche CRM antérieure au jour de l'import.

⚠️ **Seules 39 adresses sur 43 108 sont chez un fournisseur grand public**
(0,09 %). La base est quasi intégralement professionnelle, donc le
dédoublonnage par domaine d'e-mail est **presque sans perte**.

⚠️ **Ce n'est pas bloquant pour la prospection**, précisé par Brice le 02/12 :
ses filtres de segment excluent déjà quiconque est ou a été en séquence. Un
doublon jamais appelé ne gêne personne. **L'enjeu est l'argent** — ne pas
repayer 0,43 € le numéro pour un contact déjà en base.

### Nettoyer le nom de société : garder ce qui précède le tiret

Demandé par Brice le 04/12 sur `iformap - institut de formation aux marchés
publics`. Les annuaires et les balises `<title>` collent le slogan derrière le
nom ; en liste d'appel, le commercial ne lit que le début et la colonne est
illisible.

**Règle : couper au premier séparateur et ne garder que ce qui précède** —
tiret (`-`, `–`, `—`), barre verticale, deux-points, point médian, ou une
parenthèse ouvrante. `aci technology : la maintenance informatique en
Île-de-France` → `aci technology`. `Data&Data - The intelligence of luxury`
→ `Data&Data`.

⚠️ **Ne pas couper sur un tiret sans espaces** : `Nazar-Seo`, `be-infotech`,
`thank-you` sont des noms entiers. Le séparateur, c'est un tiret **entouré
d'espaces**.

Mesure sur les 723 du 02/12 : **57 noms à raccourcir**. Fichier
`NOMS-SOCIETES-A-NETTOYER.csv`. À appliquer au sourcing dès le prochain lot.

### Vérifier une sortie FindKeywords avant de la garder

- **`vos services`** — sortie par défaut quand le scrape ne donne rien.
  6 cas sur 723 après correction, souvent des sites en JavaScript pur.
- **Sortie dégradée** — Shadline est revenu avec le seul mot « Cependant ».
  Garde-fou : rejeter un résultat de moins de 18 caractères sans virgule.

**Toujours repasser les règles du §2 sur les mots-clés corrigés.** La
correction du 02/12 a fait apparaître 4 fiches à retirer, invisibles tant que
les mots-clés étaient faux : `hiscale` (`hiscale.agency`, génération de leads
et cold email), `moriah` (prospection B2B), `FLYAWAY` (conseil marketing),
`utopia` (structure étudiante de l'ESSCA, domaine réel `essca.eu`).

⚠️ **Ne JAMAIS re-scraper un échantillon : refaire les 100 %.** Le 02/12 j'ai
re-scrapé 84 des 173 contacts à domaine discordant, « les plus suspects ».
Les **118 restants** sont partis en production avec de faux mots-clés, et
c'est Charles qui les a trouvés au téléphone le 03/12 — COMIT (« gestion CSE »
au lieu de recrutement IT), Holis (« éco-conception » au lieu de logiciel de
gestion de crise) et **Veltech**, qui est en réalité une agence web/SEO, donc
un concurrent passé à travers le filtre.

Re-scrape complet des 118 le 03/12 : 108 exploitables, 107 changés, et
**7 fiches à retirer** dont 6 concurrents (`veltech.io`, `marqueblanche.com`,
`ma-holding.fr`, `thank-you.io`, `ultimedia.fr`, `europeancitiesmarketing.com`)
et 1 hors cible (`fabpeda.org`). Script : `rescrape118.py`.

**Le signal le plus fiable pour détecter un mot-clé faux, ce sont les
commerciaux** : ils notent les vrais mots-clés dans les remarques HubSpot
(« vrai mots clés », « mauvais mots clés ») en taguant Brice. Relire ces notes
périodiquement et appliquer leurs corrections.

### Les contacts sans e-mail sont un angle mort du contrôle

Le contrôle « domaine de l'e-mail ≠ domaine Zeliq » ne peut rien dire des
contacts à `@fake-linkedin.com` : ils n'ont pas d'e-mail réel. Ils sont donc
**mécaniquement exclus de la vérification**, alors que le taux de domaine
Zeliq erroné mesuré sur les contacts vérifiables est de **19 %**.

**La parade : repasser FindKeywords par l'URL LinkedIn de la société**
(`linkedin`, avec `website` et `domain` vides), qui est une source
indépendante du domaine. Tous les contacts sourcés chez Zeliq en ont une,
récupérable dans les fichiers `NET-*.csv` — ⚠️ pas par `external_id`, qui
diffère entre le sourcing (`zeliq_123…`) et l'export des contacts (UUID),
mais par prénom + nom.

Mesure du 03/12 sur les 87 : 80 exploitables, **54 concordent**,
**18 corrections sûres**, **15 à arbitrer**. Script : `rescrape_fake87.py`.

Marqueur le plus parlant d'un domaine Zeliq faux : un **TLD étranger pour une
société française** — `nextgeneration.ie`, `minitel.pt`, `mirror.it` sont des
homonymes, pas les bonnes sociétés.

### L'import HubSpot du 02/12 : le téléphone n'est pas passé

Sur 503 contacts importés, **22 seulement avaient un numéro** dans HubSpot,
toutes propriétés confondues, alors que société, site et mots-clés étaient bien
arrivés. Seule la colonne téléphone a sauté au mapping.

**Mettre le numéro sur `phone` (« Numéro de téléphone »), pas sur
`mobilephone`** : c'est la propriété déjà utilisée par les fiches existantes et
celle qu'affiche la vue de liste des commerciaux.

### L'association contact ↔ entreprise : quatre pièges, mesurés le 04/12

Quatre imports successifs (87, 87, 78, puis 78) ont échoué à rattacher des
contacts à leur entreprise. Aucun n'était un problème de mappage. Dans l'ordre
où ils mordent :

1. **L'écran « Plusieurs objets » n'existe pas dans l'import simplifié.**
   Le flux par défaut s'intitule « Importer un fichier pour créer et mettre à
   jour **contacts** », en 3 étapes. Il ne sait faire qu'un seul objet, et ne
   dit jamais qu'il refuse les associations : la colonne **New Associations**
   de l'historique d'import reste simplement à `--`. La sortie est le lien
   **« flux d'import avancé »**, en bas de ce premier écran. Le flux avancé a
   4 étapes (Type → Chargement → Plan → Détails) et c'est à l'étape **Type**
   qu'on coche **Contacts ET Entreprises**.

2. **Un import de contacts seuls ne touche JAMAIS l'association.** Il réécrit
   la propriété texte `company` du contact — qui s'affiche dans la vue de
   liste — sans rien changer à l'entreprise rattachée, celle qu'affiche
   l'en-tête de la fiche. D'où le symptôme : « Kaspr » dans la liste,
   « Cto chez fake-linkedin.com » sur la fiche.

3. **L'outil d'import refuse la création d'entreprises, même à un super
   admin.** Au « Choisir comment importer Entreprises », les deux options
   *Créer* sont grisées : « Vous n'avez pas l'autorisation requise pour créer
   Entreprises ». La page Utilisateurs affiche pourtant l'encadré « Les super
   administrateurs peuvent accéder à presque tout », et
   `discover_hubspot_schema` renvoie `writeAccess: AVAILABLE` sur COMPANY.
   C'est donc une restriction propre à l'outil d'import, pas au compte.
   **La parade : passer par `manage_crm_objects`**, qui crée l'entreprise et
   l'association en un seul appel, par lots de 10 maximum. 78 fiches créées
   et associées en 8 appels, 0 échec.

4. **Recocher « Créer et associer des Entreprises à des Contacts » déclenche
   un balayage immédiat de toute la base.** Le libellé le dit : « Associer les
   Contacts **actuels** et nouvellement ajoutés ». Les fiches
   `fake-linkedin.com` (297 contacts) et `fake-linkedin.fr` ont été recréées
   à la seconde où la case a été recochée, avant que la liste noire ne soit
   enregistrée.
   **Toujours remplir la liste noire AVANT de recocher.** Le lien est
   accessible case décochée.

**La liste noire existe et c'est le bon outil** : ⚙ → Gestion des données →
Objets → **Entreprises** → Automatisation → **« Désactiver les associations
automatiques pour un domaine »**. Y figurent désormais `fake-linkedin.com`,
`fake-linkedin.fr` et `gmail.com`. Ne pas décocher la case elle-même : c'est
ce mécanisme qui rattache correctement `julien@modulotech.fr` à Modulotech.

⚠️ **Les ~219 autres contacts `@fake-linkedin.com` sont réparables
gratuitement.** Les vieilles fiches de l'import LinkedIn de 2024-2025 ont déjà
le bon nom dans le champ texte `company` — Moovency, Greenitsolutions, Bys
Maquillage… Il suffit de l'exporter et de le réinjecter par `manage_crm_objects`
comme pour les 78. Rien à chercher, rien à payer.

### Livraison finale du 02/12

| Liste | Contacts | Téléphone | E-mail | Mots-clés |
|---|---|---|---|---|
| `LISTE-A-TECH-SAAS-502` | **502** | 502 | 502 | 502, dont 3 « vos services » |
| `LISTE-B-FORMATION-221` | **221** | 221 | 221 | 221, dont 3 « vos services » |

Colonnes identiques, 100 % des numéros au format international. **37 numéros ne
sont pas français** (27 + 10) : dirigeants de sociétés françaises basés à
l'étranger, piège du filtre pays.

**Format des e-mails manquants**, arrêté par Brice : `prénom + initiale du nom
@fake-linkedin.com`, minuscules sans accents — Charles Albisson devient
`charlesa@fake-linkedin.com`. 87 posées, aucun doublon ; prévoir un suffixe
numérique en cas de collision.
