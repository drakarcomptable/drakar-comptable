# Journal des chantiers CRM

Dernière mise à jour : 16/11/2026.
Chaque entrée dit ce qui a été fait, ce qui est livré, et ce qui reste ouvert.

---

## Liste de suppression (clients / anciens clients / concurrents)

**But** : empêcher définitivement clients, anciens clients et concurrents de
retomber dans une séquence de prospection, via le mécanisme décrit au §3 de
`CLAUDE.md`.

**Livré — `crm/suppression/`**

| Fichier | Contenu |
|---|---|
| `SUPPRESSION-TOTALE.csv` | **717 contacts** : 156 clients, 30 anciens clients, 531 concurrents |
| `SUPPRESSION-IMPORT-HUBSPOT.csv` | les mêmes, format d'import contact (Record ID) |
| `IMPORT-ENTREPRISES-STATUT-PROSPECTION.csv` | **476 entreprises** à étiqueter : 469 `Concurrent`, 7 `Client` |
| `SUPPRESSION-CONCURRENTS-A-VALIDER.csv` | 196 cas capturés par un terme large, à trancher |

**Comment l'appliquer**
1. Import *Entreprises* : mapper `Record ID` et `Statut prospection`. Ne pas
   mapper les colonnes `..._ne_pas_importer`.
2. Import *Contacts* + cocher « Créer une liste à partir de cet import ».
3. Inscrire la liste dans la séquence d'appels de Maël (aucune étape e-mail).

**Reste ouvert**
- La liste des 469 concurrents n'a pas été relue ligne à ligne. Au moins un faux
  positif repéré : **ACBB Handball** (club sportif). La colonne `mots_cles`
  permet d'arbitrer vite.
- **73 contacts sont déjà marqués en séquence** et seront refusés : à
  désinscrire d'abord.
- Un segment **« NE PAS PROSPECTER »** existe déjà dans le portail (Franck
  Delaunay y a été ajouté le 15/10/2026). Son contenu n'a pas été inspecté —
  à réconcilier pour éviter deux listes de blocage divergentes.

---

## Clients MRR Pilot absents ou mal classés dans HubSpot

MRR Pilot est la source de vérité des clients actifs. 10 des 28 clients actifs
n'étaient pas marqués « Client » dans HubSpot — donc prospectables.

**Identifiés et rattachés**

| MRR Pilot | Réalité CRM | Contact |
|---|---|---|
| Junr Studio | Junr · `junr.studio` | Aline Gorce |
| Delauney Acoustique | **Delaunay** · `delaunay-acoustique.fr` | Franck Delaunay |
| Extense | **Excense** · `excense.fr` | Amandine Dupuydauby, Pascal Fresnay |
| D2 Holding | **Energywise** | Adrien Lafond (2 fiches en double) |
| Melly | **Meylly** · `meylly.com` | Alexandre Anitei |
| Cloud giraffe | **Cloud Ambiance** · `cloudambiance.com` | Anthony Kallassy |
| Cryo Mlv | **Cryotera** · `cryotera.fr` | Marion Arend (encore en *Lead*) |
| Isybot | Isybot · `isybot.com` | Yvan Measson, Philippe Van De Sompele (en *Opportunité*) |
| Euro info | Euro Informatique · `euroinfo.fr` | Pierre-Yves Lambelin (en *Lead*) |

**Reste ouvert** : `Le bon logiciel` et `Skapane` n'ont pas été vérifiés.

---

## Listes d'appel

**Livré — `crm/listes-appel/`**

| Fichier | Lignes | Contenu |
|---|---|---|
| `A1-VERIFIEE-A-APPELER.csv` | **68** | contacts certifiés encore en poste |
| `A1-A-SORTIR.csv` | 40 | partis, retraités, organismes, concurrents |
| `A1-NON-VERIFIABLES.csv` | 50 | profil LinkedIn introuvable |
| `A1-A-ARBITRER.csv` | 10 | cumul de mandats, à trancher |
| `LISTE-A2-DEJA-APPELES-SANS-REPONSE.csv` | 353 | déjà composés, sans réponse |
| `LISTE-B-A-ENRICHIR.csv` | 4 035 | dont 4 023 sans mots-clés |
| `LISTE-C-ECARTES.csv` | 386 | écartés, avec le motif |

**Résultat de la passe « encore en poste » sur A1** : 24 % de fiches mortes.

**Reste ouvert**
- **A2 (353 contacts) n'a pas eu cette passe.** 155 étaient déjà introuvables au
  SIREN ; au taux constaté, ~85 fiches mortes attendues.
- Liste B : 4 023 contacts sans mots-clés, gros chantier d'enrichissement.

---

## Étape Mbrice — pipeline CA Nazar 2026-2027

**Livré — `crm/mbrice/`** : les **31 transactions ont chacune un contact**,
aucun orphelin. 27 ont un mobile valide. 11 fiches ont un défaut bloquant
(2 e-mails `@fake-linkedin.com`, 3 champs téléphone contenant un nom de société,
1 fiche quasi vide, 13 contacts encore attribués à Tyliann).

---

## Tâches « 000 » et désinscriptions

**Livré — `crm/taches-000/`**

Établi que ces tâches n'ont jamais été une campagne d'appels : seulement 30
appels avec disposition sur 314 contacts. Diagnostic de la panne de séquences
(§4 de `CLAUDE.md`) : ~6 000 contacts étaient invisibles aux listes dynamiques.

---

## Annonceurs Google Ads

**Livré — `crm/ads/`**

3 000 annonceurs extraits de BigQuery
(`bigquery-public-data.google_ads_transparency_center.creative_stats`), croisés
avec les 32 598 entreprises du CRM, puis enrichis au SIREN.

**Vérification** : 42 des 44 domaines du CRM confirmés comme annonceurs actifs
via SerpApi. 4 domaines sont annoncés par un tiers (une agence détient déjà le
budget) — information commercialement utile.

**Reste ouvert** : `GCP_SA_KEY_B64` est corrompue (ni base64 ni JSON valide), donc
BigQuery reste manuel. La limite de 3 000 lignes n'a pas été dépassée ; le TAM
estimé est de 3 800 à 4 500 annonceurs sur la liste de mots-clés actuelle.

---

## Reliquats équipe

**Livré — `crm/equipe/`** : 178 tâches d'appel jamais faites par Tyliann
(100 % mobiles, 96 % dirigeants, 10 opportunités) et les 3 listes issues de la
séquence de Maël.

---

## Les listes HubSpot existent déjà — mais c'est la version non vérifiée

**Question posée** : les contacts sont-ils déjà inscrits dans des listes ? Si oui,
la mission « OKAY PROSP » est-elle déjà faite ?

**Réponse : à moitié.** La liste existe et les commerciaux travaillent dessus,
mais c'est la version **d'avant** la passe « encore en poste ».

### Ce qui existe dans le portail

| ID | Liste | Type | Taille |
|---|---|---|---|
| 318 | `LISTE-A1-JAMAIS-APPELES.csv` | DYNAMIQUE | **125** |
| 240 | `OKAY Prosp Nazar From Scratch to 30 juin 2025` | DYNAMIQUE | **4 068** |
| 311–316 | `OKP-P1` à `OKP-P6` | DYNAMIQUES | — |
| 323 | `DON'T TOUCH-LISTE-1-CLIENTS-ET-ANCIENS` | STATIQUE | importée |
| 284 | `NE PAS PROSPECTER` | DYNAMIQUE | — |

`LISTE-2-CONCURRENTS` n'est **pas** encore importée.

Filtre de la 318 : `IN_LIST(import = '180801297')` + pas d'inscription en séquence
en cours. L'import 180801297, c'est **les 168 contacts non vérifiés**, pas les 68
certifiés. D'où le problème.

### Décomposition exacte des 125 membres de la liste 318

| Origine | Dans la 318 | Absents |
|---|---|---|
| `A1-VERIFIEE-A-APPELER.csv` (68) | **53** | 15 |
| `A1-A-SORTIR.csv` (40) | **32** | 8 |
| `A1-NON-VERIFIABLES.csv` (50) | 32 | 18 |
| `A1-A-ARBITRER.csv` (10) | 8 | 2 |

53 + 32 + 32 + 8 = 125. Tout est tracé, rien d'inexpliqué.

Les **15 bons contacts absents** ne sont pas perdus : ils ont tous été inscrits
dans une séquence le **10/11/2026**, donc le filtre dynamique les sort. Ils sont
déjà travaillés.

### Ce qui reste à faire

**32 fiches mortes sont dans la liste que les commerciaux appellent.**
Livré : `crm/listes-appel/A1-FICHES-MORTES-ENCORE-DANS-LES-LISTES.csv`.

- **16 d'entre elles sont aussi dans la liste 240** (4 068 contacts) — donc elles
  circulent dans plus d'une liste de travail.
- **7 ne sont pas inscriptibles en séquence** (e-mail `@fake-linkedin.com`).

**Le levier** : les listes 318 et OKP-P1→P6 excluent les contacts inscrits en
séquence. Inscrire ces fiches dans la séquence de blocage de Maël (§3 de
`CLAUDE.md`) les fait **tomber automatiquement** de ces listes — vérifié par
simulation : la 318 passerait de 125 à 93.

⚠️ **La liste 240 ne se nettoie pas comme ça** : son filtre est
`notes_last_updated < '2025-07-02' AND IN_LIST(import = '176883042')`, il ne
regarde pas les séquences. Les 16 doivent y être retirées à la main
(exclusion de fiches dans les réglages de la liste).

Les 7 fiches à e-mail bidon ne sont joignables par aucun des deux mécanismes :
elles demandent une décision (suppression de la fiche, ou exclusion manuelle).

---

## Liste d'emailing — 1 062 adresses prêtes

**Demande** : 1 000 à 1 200 adresses e-mail pour une campagne, tirées de la data
la plus récente, dans les secteurs cibles, en évitant les concurrents, les
clients et les `@fake-linkedin.com`.

### Correction d'une prémisse

La consigne de départ était « des contacts frais, **sans numéro de téléphone** ».
Mesuré : **sur les 14 961 contacts du CRM qui ont un e-mail et aucun téléphone,
32 seulement ont été créés dans les 12 derniers mois — et 1 seul dans les 60
derniers jours.** Le « sans téléphone » ne sélectionne pas la data fraîche, il
sélectionne la plus vieille. Les scrapes récents sont **tous** livrés avec un
mobile, parce qu'ils ont été faits pour le cold call.

Le bon critère de fraîcheur, c'est la date de création de la fiche et la date du
dernier appel, pas l'absence de téléphone.

### Source retenue

Les 7 listes travaillées depuis septembre (hors OKAY Prosp, qui est de la vieille
data — sauf OKP-P2 qui a été retravaillée) :

`301` LISTE-A-TECH-SAAS-B2B · `302` LISTE-B-FINTECH-FINANCE · `303` LISTE-C-ENERGIE ·
`304` LISTE-D-ALARME-SECURITE · `291` Data Tech B2B + autres · `281` SaaS et Tech ·
`312` OKP-P2-Tech-SaaS

**2 420 contacts**, dont 974 créés en novembre 2026. Aucun n'a jamais reçu
d'e-mail de notre part et aucun n'est désinscrit.

### Filtrage

| Écarté | Nombre |
|---|---|
| e-mail `@fake-linkedin.com` | 173 |
| aucun e-mail | 138 |
| mots-clés = concurrent | 68 |
| fiche de la liste de suppression (client / ancien / concurrent) | 29 |
| fiche morte identifiée sur A1 | 12 |
| société cliente ou concurrente | 5 |
| hors cible (fédération, association, ordre…) | 5 |
| **a déjà décroché** (appel connecté entre le 01/09 et le 18/11/2026) | 112 |

Reste **1 878**, répartis en trois lots par fraîcheur.

### Livré — `crm/emailing/`

| Fichier | Lignes | Contenu |
|---|---|---|
| `EMAIL-LOT1-1062-PRETS.csv` | **1 062** | prêts à shooter |
| `EMAIL-LOT2-816-A-VERIFIER.csv` | 816 | réserve, dernier contact avril–juin 2025 |

Lot 1 = **A** (759 fiches créées en oct/nov 2026) + **B** (303 fiches plus
anciennes mais rappelées entre le 01/09 et le 18/11/2026 sans jamais décrocher).
Dans les deux cas la fiche a été touchée il y a moins de trois mois.

1 049 domaines distincts sur 1 062 adresses, 3 adresses génériques seulement.

Répartition : Industrie/Services 508 · Tech/SaaS/B2B 370 · Formation 99 ·
Énergie/Renouvelable 54 · Sécurité/Alarme 31.

### Reste ouvert

Le **lot 2 (816)** n'a pas eu la passe « encore en poste ». Dernier contact
avril–juin 2025 : au taux constaté sur A1 (24 % de fiches mortes), il faut
compter ~200 fiches à sortir avant de s'en servir.

### Limite de méthode à connaître

Le filtre « a déjà décroché » couvre les appels connectés du **01/09 au
18/11/2026**. Pour le lot 1 c'est complet (les fiches sont plus récentes que ça
ou ont été rappelées dans cette fenêtre). Pour le lot 2, un contact qui aurait
décroché avant septembre 2026 n'est pas détecté.

---

## Taxonomie de mots-clés et références clients

**But** : qu'un commercial en call puisse dire « on travaille déjà là-dessus, par
exemple avec X » dès que le prospect se décrit avec un mot-clé donné.

**Livré — `crm/references/REFERENCES-CLIENTS-PAR-MOT-CLE.xlsx`**

**20 catégories chapeau**, construites sur le comptage réel des mots-clés des
2 420 contacts des listes scrapées (A, B, C, D, Data Tech B2B, SaaS et Tech,
OKP-P2), pas sur une intuition. Pour chacune : les mots-clés qui la déclenchent,
la fréquence à laquelle le sujet tombe en prospection, et **31 clients à citer**
(actifs et anciens), avec leur activité.

Le fichier ne contient **aucun montant** : c'est un outil de call, pas un reporting.

### Les quatre trous

Quatre catégories n'ont aucune référence client identifiée :

| Catégorie | Fréquence en prospection |
|---|---|
| **Formation professionnelle** | **247** |
| **Cybersécurité** | **184** |
| Sûreté & sécurité des sites | 93 |
| (Cloud, couvert seulement via Allance) | 166 |

La formation est le 4ᵉ sujet le plus fréquent dans la data et on n'a rien à
citer dessus. C'est le trou le plus coûteux.

### Pourquoi ce n'est pas plus complet

**54 des 76 lignes de MRR Pilot n'ont aucun mot-clé dans HubSpot.** Rien n'a été
inventé pour combler : un commercial qui cite une référence à côté se fait
reprendre. Pour les compléter il faut ouvrir les sites un par un.

Host ajouté à l'allowlist de l'environnement : `mrr-pilot.onrender.com`.
Un point de sécurité sur cet outil a été signalé directement à Brice.

---

## OKAY PROSP : les 68 répartis par industrie

**Demande** : caler les 68 contacts vérifiés sur le découpage OKP-P2 à P6 déjà en
place dans le portail.

**Livré — `crm/okay-prosp/`**

| Fichier | Contacts |
|---|---|
| `OKP-P2-Tech-SaaS-68.csv` | 21 |
| `OKP-P3-Formation-68.csv` | **1** |
| `OKP-P4-Services-entreprises-68.csv` | 17 |
| `OKP-P5-Industrie-Energie-68.csv` | 11 |
| `OKP-P6-B2C-Commerce-68.csv` | 18 |

Chaque ligne porte le mobile, les mots-clés, le poste vérifié et la provenance
(tâche 000 / ColdCall-Charles / ColdCall-Tyliann / ColdCall-Maël).

**La colonne `secteur` du fichier source était fausse sur 11 fiches** et a été
reprise à la main : Deyrolle et Murati Merchandising étaient classés en
« Formation », Aktea et Medecom en « Tech-SaaS », Beau Comme Un Camion en
« Industrie-Énergie »… Les cas réellement limites (biotech, medtech, financement
auto, promotion immobilière, gestion de flotte) portent « à confirmer » dans la
colonne `Note de classement` : 5 fiches.

**P3-Formation ne contient qu'un seul contact.** Cohérent avec le constat fait sur
les références clients : la formation est le 4ᵉ sujet le plus fréquent de la data
de prospection et c'est le secteur où l'on est le plus démuni.

**Point de vigilance** : Hello Business (`hellobusiness.agency`) a un domaine en
`.agency`. Ses mots-clés parlent de prospection commerciale et de closing, pas de
marketing ni de SEO — ce n'est donc pas un concurrent au sens de la règle, mais la
fiche mérite un coup d'œil avant l'appel.

**Reste ouvert** : les **9 contacts encore attribués à Tyliann** (2 en P2, 1 en P4,
1 en P5, 5 en P6) doivent être réattribués, il a quitté la société.

---

## Règle finance appliquée aux lots d'emailing

Nouvelle règle permanente (§2.7 de `CLAUDE.md`) : en finance, écarter banque
d'affaires, M&A, capital-investissement, capital-risque et family office pur ;
garder la gestion de patrimoine et toute boîte tech / SaaS du secteur.

Appliquée aux deux lots. **9 fiches sorties du lot 1**, toutes des cabinets de
conseil en opérations : Canovia, Sycomore Corporate Finance, Trianon Corporate
Finance, MGT Partners, LT Capital, La Baume Finance, Euro Latina Finance,
Aertus Finance, Arlane.

**Gardés volontairement** parce que ce sont des éditeurs de logiciel qui servent
ce secteur, pas des conseils : Eurostep Digital et PE Cube (plateformes de
gestion de fonds), Edda (gestion de dealflow). Même logique pour Champeil
(gestion de portefeuille) et Sydel, qui relèvent de la gestion de patrimoine.

**6 fiches en arbitrage** (`FINANCE-ECARTES-LOT1.csv` / `-LOT2.csv`, colonne
`Décision`) : Eurallia Finance, Delta Alternative Management, Fin'Up,
Baseqamper, Gololutic, Arcéane. Elles parlent de levée de fonds ou de
transmission sans être clairement des banques d'affaires. Elles sont **hors**
des lots à shooter tant que ce n'est pas tranché.

| Fichier | Avant | Après |
|---|---|---|
| `EMAIL-LOT1-1048-PRETS.csv` | 1 062 | **1 048** |
| `EMAIL-LOT2-815-A-VERIFIER.csv` | 816 | 815 |

---

## Quelle liste produit réellement des transactions

**Mesure sur les 22 transactions créées du 17 au 23 novembre 2026.**

| Liste | Taille | Transactions | Taux |
|---|---|---|---|
| **`LISTE-A-TECH-SAAS-B2B` (301)** | 533 | **12** | **2,25 %** |
| Les 5 autres listes récentes, hors doublons avec la 301 | 1 096 | 3 | 0,27 % |
| `OKP-P2-Tech-SaaS` (312) | 768 | 0 | 0 % |
| `OKAY Prosp Nazar` (240) | 4 068 | 0 | 0 % |

**La 301 porte 55 % des transactions de la semaine et convertit 8 fois mieux
que les autres listes récentes.** Les deux gros stocks n'ont rien produit :
OKAY Prosp et ses 4 068 contacts ont fait zéro.

Les 7 transactions restantes viennent d'ailleurs : Bsecure et Beapi par mail,
Damien Féraud via ChatGPT Ads, plus Hyperion, Contours, Micelia et Blitz.

**Réserves** : « transaction créée » = rendez-vous pris, pas affaire signée —
sur les 12 il y a déjà 3 no-shows. Et une semaine de 22 transactions reste un
petit échantillon : le chiffre peut bouger nettement la semaine suivante.

**Conséquence pratique** : pour refaire du volume, relancer un scrape du même
type que la 301 (novembre 2026, mots-clés propres sur chaque fiche) plutôt que
de puiser dans les anciens stocks.

---

## Transactions No Show 2024-2025 à rappeler

**Demande** : les transactions encore en phase No Show sur les pipelines
antérieurs, avec le contact rattaché et son numéro, filtrées par tous les
critères en vigueur, et en sachant qui est encore en poste.

**Périmètre** : phases `No Show` (`1556262136`, `3127957711`) et `R2 No Show`
(`1750771918`, `3127957713`) sur les pipelines CA Nazar 2023-2024, 2024-2025 et
2025-2026. **226 transactions**, 155 sur le pipeline 2025-2026 et 71 sur
2024-2025. Aucune sur 2023-2024.

### Filtrage

| Écarté | |
|---|---|
| e-mail `@fake-linkedin.com` | 17 |
| concurrent (règle mots-clés) | 9 |
| pas de numéro de téléphone | 7 |
| client, ancien client ou concurrent déjà listé | 3 |
| hors cible (organisme, ESN) | 1 |
| transaction sans contact rattaché | 14 |

Après dédoublonnage par contact (la transaction la plus récente est conservée) :
**176 contacts rappelables**.

### Classement

Le rang A reprend le profil qui a réellement converti la semaine du 17 au 23
novembre sur la liste 301 : infogérance, maintenance informatique,
cybersécurité, télécom, cloud, développement logiciel sur mesure, transformation
digitale, formation professionnelle, paie et facturation.

| Rang | Contacts |
|---|---|
| **A — profil qui convertit + dirigeant** | 12 |
| **A — profil qui convertit** | 3 |
| B — dirigeant, autre secteur | 89 |
| B — autre | 8 |
| C — mots-clés manquants dans le CRM | 64 |

Répartition OKP : P4 Services-entreprises 106 · P2 Tech-SaaS 46 ·
P5 Industrie-Énergie 12 · P3 Formation 8 · P6 B2C-Commerce 4.

### Vérification « encore en poste »

Passe FullEnrich sur le rang A : **15 sur 15 encore en poste**, aucune fiche
morte. Cohérent avec l'âge des transactions (2025-2026), bien plus récentes que
la liste A1 où le taux de mortalité était de 24 %.

Deux corrections de données au passage : le domaine réel d'Optimistik est
`optimistik.com` et non `.fr`, celui de Smart Booster est `smartbooster.io`.

**Reste ouvert** : les rangs B (97) et C (64) n'ont pas eu la passe « encore en
poste ». Et les 64 du rang C n'ont aucun mot-clé dans HubSpot, donc aucun angle
d'accroche : il faut les enrichir avant de les appeler.

**Livré** (hors dépôt, fichiers nominatifs) : `NO-SHOW-A-RAPPELER-176.csv` et
`NO-SHOW-RANG-A-15-VERIFIES.csv`.

---

## No Show : contrôle « indépendants » et taille d'entreprise

Remontée terrain : sur la liste OKP Formation, les commerciaux sont tombés sur
beaucoup de coachs en bien-être et de praticiens isolés — hors cible, temps
perdu. Règle ajoutée en §2.8 et §2.9 de `CLAUDE.md`, puis appliquée aux no-shows.

| | |
|---|---|
| Appelables (numéro valide) | 166 |
| **Dans la cible** | **150** |
| Écartés : indépendant ou structure solo | 3 |
| Écartés : plus de 60 salariés | 13 |
| Numéro à retrouver | 10 |

Les 13 au-delà de 60 salariés seraient passées sans ce contrôle : Wakam (1 000),
Soraia (625), Thecodingmachine (250), Kali Group (250), Blunomy (250),
Isp System (250), Cuisines Elite (250), Vega IM (200), Systemis (200),
ABCD International (130), Martineau (64), et deux fiches sans nom.

**Méthode qui ne marche pas** : chercher les termes « bien-être », « indépendant »
ou « freelance » dans la `description` de l'entreprise. Essayé, quatre faux
positifs sur quatre (Ecomac Construction, ABCD International, ForTeam IT,
Gym Compagnie). Seuls l'intitulé de poste, les mots-clés du contact et
l'effectif sont exploitables.

**Erreur de rattachement repérée** : le contact de Corepulse (Hakim Merchichi,
rang A) est relié dans HubSpot à une fiche entreprise « New Brands », domaine
`prnewswire.com`, 5 000 salariés. L'effectif affiché sur cette fiche est faux.

**Reste ouvert** : l'effectif est inconnu pour 17 fiches, et la vérification
« encore en poste » n'a été faite que sur le rang A. Les rangs B et C
(130 contacts) restent à vérifier.

---

## Modèle de priorisation à trois degrés

**Demande** : combien de degrés de priorité peut-on faire, et sur quelle base ?
Réponse mesurée plutôt que supposée — détail complet au §2bis de `CLAUDE.md`.

Population : les 2 420 contacts des sept listes travaillées. Résultat observé :
une transaction créée entre le 1er septembre et le 25 novembre 2026. 33 au total.

| Degré | Vivier | Transactions | Taux |
|---|---|---|---|
| **P1** — fiche d'octobre 2026 ou après, famille porteuse | 386 | **20** | **5,2 %** |
| **P2** — fiche récente, autre secteur | 590 | 7 | 1,2 % |
| **P3** — fiche antérieure à octobre | 1 444 | 6 | 0,4 % |

**Trois degrés, pas plus** : au-delà, les effectifs deviennent trop petits pour
que les écarts veuillent dire quelque chose.

Deux enseignements qui vont contre ce qu'on pensait :

1. **La fraîcheur de la fiche pèse ×6,6**, bien plus que n'importe quel critère
   de secteur. C'est le premier axe de tri.
2. **La formation convertit le mieux : 3,2 %**, devant le patrimoine (1,8 %) et
   l'IT (1,5 %). On avait annoncé l'inverse en se fiant au volume.

**Règle corrigée** : au-delà de 60 salariés n'est plus bloquant, c'est un signal
de priorité basse. Brice a tranché.

**Réserve de méthode** : la fraîcheur est confondue avec l'effort commercial —
les listes récentes ont été travaillées en priorité. Il faudra refaire la mesure
dans un mois, quand les mêmes listes auront vieilli, pour séparer les deux.

---

## Correction de comptage + découpage P1/P2/P3 des no-shows

### Le bug

`CONTAINS 'formation'` dans HubSpot est une recherche de sous-chaîne : il
capture **trans**formation et in**formation**s. Le vivier « formation » était
donc compté à 348 au lieu de 224. Corrigé au §2bis de `CLAUDE.md` : la famille
formation passe de 3,2 % à **4,0 %**, soit trois fois la moyenne du vivier.
Le bug jouait donc *contre* la conclusion, qui en sort renforcée.

Même piège sur « placement » : Bluecoders (recrutement de développeurs) était
classé en patrimoine à cause de « Placement profils data ».

### Les 150 no-shows découpés

| Degré | Contacts | dont R2 No Show |
|---|---|---|
| **P1** — les trois signaux | **8** | 2 |
| **P2** — deux signaux sur trois | **47** | 9 |
| **P3** — un seul ou aucun | **95** | 25 |

Les trois signaux : famille porteuse (formation, patrimoine/compta, IT) ·
dirigeant · rendez-vous manqué en 2026.

**P1** : Geocom Networks, SIG-Image, 6netic, Addixi, Kytl Security,
Smart Booster, Pédagogie Plus École, Urban Gaming.

**Le vrai frein, c'est les mots-clés** : 121 des 150 n'ont aucune famille
identifiable, dont 64 sans le moindre mot-clé dans HubSpot. Impossible de les
prioriser autrement que par défaut. Les enrichir ferait remonter une partie du
P3 vers le P2.

⚠️ Ce découpage n'a **pas** la même valeur prédictive que celui du §2bis : le
critère de fraîcheur de fiche, qui est le plus fort (×6,6), ne s'applique pas
ici puisque tous les no-shows sont des fiches anciennes par construction. Il a
été remplacé par la date du rendez-vous manqué, qui n'a pas été validée comme
prédicteur.

---

## No Show : reclassement par secteur (et non par date)

Brice a tranché : **la date du rendez-vous manqué ne compte pas**, seul le type
d'entreprise compte. P1 = tech, SaaS, logiciel, data, service tech B2B et
formation. P3 = finance, énergies renouvelables, construction, B2C. Et un P3
doit rester prospectable, pas hors cible.

| Degré | Contacts | dont R2 No Show |
|---|---|---|
| **P1** — tech / SaaS / data / formation | **71** | 16 |
| **P2** — B2B à trancher | **29** | 7 |
| **P3** — finance, énergie, construction, B2C | **50** | 13 |

### Sur quoi repose le classement

Trois sources, dans cet ordre : mots-clés du contact, puis `industry` de
l'entreprise dans HubSpot, puis sa `description`.

| Source | P1 | P3 |
|---|---|---|
| mots-clés du contact | 41 | 16 |
| secteur HubSpot | 20 | 29 |
| description de la société | 6 | 1 |
| relecture manuelle | 4 | — |
| aucune information | — | 4 |

**Seules 4 fiches sur 150 n'ont aucune des trois sources** : Q7leader,
Kaba Impact et deux fiches sans nom de société. Elles sont en P3 par défaut,
signalées comme telles dans la colonne `Base du classement` — ce n'est pas un
jugement sur elles.

Le chiffre de « 121 non classables » annoncé la veille était faux : il ne
regardait que les mots-clés du contact et ignorait les deux autres sources.

### Composition du P3

Construction 10 · Vêtements et mode 5 · Génie mécanique 5 · Immobilier 3 ·
Services financiers 3 · Assurance 2 · Tourisme 2 · Génie civil 2 ·
secteur non renseigné 8 · divers 8.

Aucun concurrent, aucun organisme, aucun indépendant : ils ont été écartés en
amont. **Le P3 reste intégralement prospectable**, il est juste plus loin du
profil qui convertit.

### Défaut de données repéré

Quelques fiches ont un champ mots-clés contenant une phrase d'IA au lieu de
mots-clés (« Je ne dispose pas d'informations suffisantes sur… » — Robinswood).
Colonne `Mots-clés cassés` dans les fichiers livrés.

---

## No Show : arbitrages de Brice et extraction pour enrichissement

**Arbitrages** (26/11) : cabinet d'avocats non · banque non · family office non ·
gestion de patrimoine oui · le reste des services B2B, bon.

**2 fiches écartées** sur 150 : Novlaw Avocats et Techmind. Techmind était passé
à travers la règle finance parce qu'elle ne couvrait que « capital-risque » en
français et pas « venture capital » — règle élargie au §2.7 de `CLAUDE.md`.

| Degré | Contacts |
|---|---|
| **P1** — tech, SaaS, logiciel, data, service tech B2B, formation | **71** |
| **P2** — autres services B2B | **28** |
| **P3** — finance, énergie, construction, B2C | **49** |
| écartés | 2 |

### Les mots-clés manquants

**56 des 148 n'ont pas de « Notes sur l'inscription » exploitable** — soit le
champ est vide, soit il contient une phrase d'IA du type « Je ne dispose pas
d'informations suffisantes… ». Répartition : 14 en P1, 17 en P2, 25 en P3.

Livré : `A-ENRICHIR-MOTS-CLES-56.csv`, avec pour chaque fiche le Record ID,
nom, prénom, société, **site web**, e-mail, téléphone, fonction, secteur
HubSpot, ville, effectif et description de la société.

**Les 56 ont toutes un site web** — reconstruit depuis le domaine de
l'entreprise, ou à défaut depuis le domaine de l'e-mail. 38 ont aussi un secteur
HubSpot et 51 une description, de quoi recouper le résultat de l'outil.

**Prochaine étape** : Brice passe le fichier dans son outil de mots-clés, me
rend le résultat, je le fusionne sur le `Record ID contact` et je régénère les
trois listes avec un classement fondé sur la donnée réelle plutôt que sur le
secteur HubSpot.

---

## No Show : fusion des mots-clés de l'outil de Brice

Fichier reçu : `A-ENRICHIR-MOTS-CLES-56_enriched.csv`, clé de fusion `Record ID`.

**48 mots-clés sur 56 exploitables.** Les 8 autres sont des artefacts de
l'outil, pas des mots-clés : « vos services » (One Lease), « traductions »
(Weedoohub, Delbert), « documentation technique GA4 » (Bio-Meca, FnB Crew),
« Cependant, références de produits » (UKB), « Cependant, selon les règles
strictes énoncées » (Cantoo), « solutions numériques » (Robinswood). Traités
comme vides.

À repérer sur les prochains passages : quand l'outil ne trouve rien, il rend
une bribe de la page au lieu de rendre vide. Filtrer sur ces motifs.

### Reclassement sur les mots-clés réels

| Degré | Avant (secteur HubSpot) | Après (mots-clés) |
|---|---|---|
| **P1** | 71 | **75** |
| **P2** | 28 | **33** |
| **P3** | 49 | **40** |

Le classement repose maintenant sur les mots-clés pour **141 des 148** fiches,
contre 57 avant. Seules 8 restent sans mots-clés exploitables.

**Coopeo et Bouture**, les deux cas douteux signalés — classés P1 sur le seul
secteur HubSpot alors que leurs mots-clés parlaient de boulangerie et de
paysagisme — sont désormais tranchés par leurs mots-clés réels.

### Livré

| Fichier | |
|---|---|
| `NO-SHOW-P1-75.csv` | à appeler en premier |
| `NO-SHOW-P2-33.csv` | services B2B, ni tech ni secteur froid |
| `NO-SHOW-P3-40.csv` | finance, énergie, construction, B2C |
| `MOTS-CLES-TOUJOURS-MANQUANTS-8.csv` | les 8 artefacts |
| `IMPORT-HUBSPOT-MOTS-CLES-48.csv` | `Record ID` + `Notes sur l'inscription`, à réimporter dans HubSpot |

**Important** : les 48 mots-clés ne sont pour l'instant que dans ces fichiers.
Tant que l'import HubSpot n'est pas fait, le CRM reste vide sur ces fiches et le
prochain export repartira de zéro.

---

## No Show : arbitrages recrutement, réseautage et secteur public

Trois décisions de Brice, appliquées aux 148 :

- **le recrutement est quali** → 4 fiches remontées en P1 : Pragmatike,
  Reseauprosante, Talented People Group, We Find ;
- **le réseautage n'est pas quali** → Les Cafés Business écarté ;
- **le secteur public et les associations ne sont pas quali** → Pragma 9
  (marchés publics, commande publique) écarté.

| Degré | Contacts |
|---|---|
| **P1** | **79** |
| **P2** | 27 |
| **P3** | 40 |
| écartés au total | 4 |

### Le piège de la description, à nouveau

Le premier passage du filtre « association » sortait 5 fiches dont **3 faux
positifs** : Teamr et Claris Conseil sont des cabinets comptables qui *servent*
des associations, SIG-Image édite des logiciels pour les travaux publics. Le
terme décrivait leur clientèle, pas leur nature.

Règle élargie au §2.2 de `CLAUDE.md` : pour ce type de test, ne regarder que les
**mots-clés du contact et le nom de la société**. C'est exactement le même piège
que pour les indépendants (§2.8) — deux fois en deux jours.

---

## No Show : arbitrages de Brice sur les cas limites

**Écartés** : Alvéole (culture cellulaire) · Eletech Industrie · Navys
(ingénierie navale) · Reparalux (horlogerie) · Circus Music · Terrart.

**Gardés et rangés en P3** — dans la cible mais loin du profil qui convertit :
Esthi France (anti-inondation) · Mtk Échafaudage · Courtois Paris (chapellerie) ·
Le Chanvrier Français (CBD).

**Une agence de communication repérée en P1** : la fiche sans nom de société
rattachée à `agence-nocta.fr`, dont les mots-clés fraîchement enrichis disent
« Stratégie de communication digitale, Campagnes publicitaires multicanales,
Identité de marque et branding ». Elle était passée à travers la règle §2.1
parce que son nom de société était vide dans HubSpot et qu'elle n'avait pas de
mots-clés avant l'enrichissement. Écartée.

**Leçon** : une fiche sans nom de société et sans mots-clés échappe à toutes
les règles d'exclusion. L'enrichissement n'est pas qu'un confort de ciblage, il
est nécessaire pour que les garde-fous fonctionnent.

### Dernier tour : les six cas restants

Six fiches que je ne savais pas trancher seul ont été soumises à Brice.
Sa réponse : **Efficio, Gym Compagnie et Linote hors cible**, le reste garde.

- **Efficio** — conseil en performance / achats, structure solo.
- **Gym Compagnie** — déjà le faux positif de la règle §2.8 (le terme
  « bien-être » venait de la description, pas du contact) ; Brice l'écarte sur
  le fond : c'est bien du bien-être.
- **Linote** — téléphone simplifié pour seniors, B2C.
- Gardés en P2 : **Alatis** (dépôt de marques), **Kaba Impact** (RSE,
  sensibilisation climat), **Capta Prod**.

| Degré | Contacts | dont R2 No Show |
|---|---|---|
| **P1** | **78** | 21 |
| **P2** | 14 | 2 |
| **P3** | 44 | 10 |
| écartés au total | 14 | — |

**Livré** : `NO-SHOW-P1-78.csv`, `NO-SHOW-P2-14.csv`, `NO-SHOW-P3-44.csv`,
`NO-SHOW-ECARTES-14.csv` — 19 colonnes chacun (ID HubSpot, nom, téléphone,
e-mail, société, site, fonction, effectif, mots-clés, phase, date et ID de la
transaction, déjà en séquence ou non).

**Reste à faire côté Brice** : importer `IMPORT-HUBSPOT-MOTS-CLES-48.csv` dans
HubSpot. Les 48 mots-clés récupérés n'existent que dans les fichiers livrés —
le prochain export repartirait de zéro.

---

## Racheter de la data : cadrage et dédoublonnage

**Demande de Brice** : refaire du scrape sur le profil de la `LISTE-A-TECH-SAAS-B2B`,
au moins 500 contacts nouveaux, sans retomber sur des sociétés déjà en stock,
puis les ranger en 4 familles sur le modèle des listes A / B / C / D.

### Base de dédoublonnage

`crm/dedup/CRM-DOMAINES.csv` — 31 156 sociétés du CRM avec domaine, 31 120
domaines distincts après normalisation, 36 doublons écrasés (dont `groupeh4.fr`
sur 4 fiches, `mobile.club` et `mobiwire.com` sur 3).

Extraction par `query_crm_data`. **`OFFSET` plafonne à 10 000** — il a fallu
paginer par clé sur `hs_object_id` en trois ancres puis repartir à `OFFSET 0`.
Complétude vérifiée : aucune société au-delà du dernier id extrait, et 31 156
ids distincts, au compte exact.

Script : `parse_crm_domaines.py`. Il lit les fichiers de résultats sauvegardés
sous `tool-results/`, qui est un cache, pas un stockage durable : si ce cache
est purgé, il faut relancer les 63 requêtes.

### Vivier FullEnrich par famille

France · 3 à 60 salariés · dirigeant / C-level / fondateur / associé / directeur ·
un contact par société. Mesuré sans consommer un crédit (`metadata.total`).

| Famille | Vivier | Codes industrie |
|---|---|---|
| **A — Tech / SaaS / B2B** | **9 752** | Software Development · IT Services and IT Consulting · Information Technology & Services · Technology, Information and Internet · IT System Custom Software Development · Data Infrastructure and Analytics · Business Intelligence Platforms · Computer Networking · Telecommunications · Embedded Software Products |
| **B — Fintech / Finance** | 4 457 | Financial Services · Accounting · Insurance Agencies and Brokerages · Investment Advice · Insurance — **sans** Banking, Investment Banking, Capital Markets, Venture Capital and Private Equity Principals, Funds and Trusts, Pension Funds (§2.7) |
| **C — Énergie / environnement** | 3 124 | Services for Renewable Energy · Renewable Energy Power Generation · Renewable Energy Equipment Manufacturing · Solar Electric Power Generation · Renewable Energy Semiconductor Manufacturing · Renewables & Environment · Energy Technology · Utilities · Environmental Services · Electric Power Generation · Wind Electric Power Generation |
| **D — Alarme / Sécurité** | 1 160 | Security and Investigations · Security Systems Services · Fire Protection · Public Safety · Security Guards and Patrol Services · Data Security Software Products · Computer and Network Security |
| *(Formation)* | *3 273* | *Professional Training and Coaching · E-Learning Providers · E-learning · Technical and Vocational Training · Education Management* |

Restreindre aux seuls C-level divise le vivier par deux (famille A : 5 298 au
lieu de 9 752). Le profil de la 301 étant à 97 % dirigeants au sens large —
gérants, fondateurs, associés compris — le périmètre élargi est le bon.

**La formation n'entre dans aucune des 4 familles** telles que la taxonomie
FullEnrich les découpe. Or c'est la famille qui convertit le mieux (4,0 %,
§2bis) et 25 % de la 301. À trancher : cinquième liste, ou fondue dans la A.

### Contrôle du filtre finance

Sur 10 fiches tirées de la famille B, **2 à écarter** : `cau-se.com`
(cession-acquisition d'entreprises → M&A, §2.7) et French Assurtech (cluster
assurantiel → association, §2.2). Le filtre industrie ne suffit pas, les règles
doivent être repassées après export.

### Bloqué

L'`export_contacts` a été refusé par la validation de l'environnement (il
consomme des crédits). Rien n'a été dépensé. Solde FullEnrich : **500 crédits**
(il était à 0, il a été rechargé entre-temps).

### Sourcing Zeliq — familles A et B

Sourcing gratuit via `search_new_contacts` (France, 11-50 salariés, décideurs,
une société par contact). **899 lignes brutes** : 625 en A (tech/SaaS, vivier
annoncé 12 635), 274 en B (finance, vivier 4 758).

Filtrage par `filtre_sourcing.py` : dédoublonnage contre les 31 120 domaines du
CRM, puis règles §2.1, §2.2, §2.7, §2.8 sur le nom de société et l'intitulé de
poste.

| | |
|---|---|
| **Déjà dans le CRM** | **375 (42 %)** |
| Domaine manquant, donc non dédoublonnable | 58 |
| Organisme, association, junior-entreprise (§2.2) | 16 |
| École ou structure étudiante (§2.2) | 13 |
| Finance écartée (§2.7) | 6 |
| Concurrent (§2.1) | 6 |
| Indépendant (§2.8) | 2 |
| **Nets à prospecter** | **423** — 284 en A, 139 en B |

**Le taux de recouvrement avec le CRM est de 42 %.** Pour 100 contacts sourcés,
47 sont exploitables. Pour 500 nets il faut en sourcer ~1 060.

⚠️ **Trois concurrents SEO ont franchi le filtre par nom** : `empirik`,
`semjuice`, `omniarank`. Aucun ne contient « agence », « seo » comme mot ni
« référencement ». Ils ont été ajoutés en dur à la liste `CONC_NOM` du script,
mais c'est un rustine : **seul l'enrichissement des mots-clés par lecture du
site attrape ce cas**, comme pour Nocta.

16 fiches portent une alerte : 11 personnes hors France (société française,
personne à l'étranger) et 5 noms évoquant une agence web — à arbitrer sur le
site, pas à écarter sur le nom seul.

**Les 58 lignes sans domaine sont perdues pour le dédoublonnage** : on ne peut
pas savoir si elles sont déjà au CRM. Elles sont dans le fichier des écartés.

### Sourcing Zeliq — familles C et D, et filtrage des quatre

1 346 lignes brutes au total (A 625, B 274, C 272, D 175). Après filtrage :
**604 contacts nets** — A 284, B 139, C 145, D 36.

| Écarté | |
|---|---|
| Déjà dans le CRM | 456 |
| Domaine manquant | 113 |
| Famille D, route `search_text` (bruit) | 99 |
| Organisme, association, junior-entreprise (§2.2) | 38 |
| École ou structure étudiante (§2.2) | 14 |
| Finance écartée (§2.7) | 6 |
| Concurrent (§2.1) | 7 |
| Société au nom de la personne (§2.8) | 4 |
| Domaine mutualisé | 3 |
| **Client protégé §8** | **1 — Publidata** |
| Indépendant (§2.8) | 1 |

**Publidata est remonté dans le sourcing énergie** (`publidata.io`, Guillaume
Juvenet, CTO). Il a bien été attrapé par le dédoublonnage CRM, mais un filet
de sécurité en dur sur les neuf domaines du §8 a été ajouté au script : ces
sociétés ne doivent jamais ressortir, quel que soit l'état du CRM.

La famille C est chargée à ~10 % d'agences locales de l'énergie, de syndicats
mixtes, de conservatoires et de CPIE — tous publics ou associatifs, donc §2.2.
Les motifs d'exclusion du §2.1 n'y ont trouvé aucun vrai concurrent : les
« agences » y sont toutes des agences locales de l'énergie, faux positif déjà
arbitré.

### Famille formation : analyse des deux clients de référence

Brice a donné `metisports.com` et `oteria.fr` comme étalon. Analyse et
marqueurs discriminants dans CLAUDE.md §10.

Nomenclature arrêtée : **A tech · B formation · C finance · D énergie,
environnement, construction, BTP**. La sécurité physique est abandonnée
(428 contacts, insuffisant).

**Changement de règle** : les écoles privées et organismes de formation
deviennent des cibles, alors que le §2.2 écartait les « organismes ». La ligne
passe entre une structure qui vend des places dans un cursus (cible) et une
association étudiante, un réseau d'alumni ou l'enseignement public (hors
cible).

**Le filtre école a été refait.** La première version écartait sur le nom
d'école seul et sortait des faux positifs : `hegotech.fr` (audit informatique,
attrapé par « telecom »), `avipur.com` (dératisation, par « dauphine »),
`ypareo.com` (logiciel pour centres de formation, par « campus »). Désormais
les mots courants exigent en plus un marqueur étudiant ; les noms d'école sans
ambiguïté suffisent seuls. Contrôle passé : les 10 associations étudiantes
connues sont bien écartées, les 4 faux positifs bien gardés.

Après correction : **606 contacts nets** — A 287, B 139, C 144, D 36.

### Lancement du scrape du 1er décembre

**Objectif fixé par Brice : 700 numéros** — 450 en famille A (tech/SaaS) et
250 en famille B (formation). Familles C et D non concernées pour ce lot.
Cibles : **C-level uniquement** cette fois, e-mail **et** téléphone.

Crédits Zeliq au lancement : **10 771** (pack 10 000 souscrit le 01/12 à
442,80 € TTC/mois via Stripe, plus le solde de 771).

| | Crédits |
|---|---|
| 700 numéros × 10 | 7 000 |
| ~840 e-mails × 1 | ~840 |
| **Estimé** | **~7 840** |
| Pire cas (930 contacts rendant les deux) | 10 230 |

Ça tient, mais le pire cas ne laisse que 541 crédits de marge :
**enrichir par lots de 100**, mesurer le taux de réussite réel sur le premier
lot, ajuster ensuite.

Pour obtenir 700 numéros il faut en soumettre ~930 (taux de réussite ~75 %), et
le filtrage mange ~55 % du brut. D'où le besoin de sourcer ~700 lignes brutes
en A et ~1 100 en B.

⚠️ **À résilier** : la ligne Stripe « Credit subscription (×10000) » à
442,80 €/mois, prochaine facture le 1er janvier 2027. Les crédits restent
acquis sans expiration. **Ne pas résilier** la ligne « Starter » à 70,80 €/mois
(prochaine facture le 26 décembre), c'est le plan de base. Rappel programmé.

### Sourcing C-level du 01/12 — famille A

753 lignes brutes sorties en C-level strict sur la famille A (vivier annoncé
**6 414** avec la restriction c-level, contre 12 635 tous niveaux — la
restriction coupe le vivier de moitié). 17 pages sur 65.

Cumulé avec le premier passage : **2 099 lignes brutes**, **780 contacts nets**
— A 491, C finance 145, D énergie 144, B formation en cours.

**Le filtre concurrents a été renforcé.** Le sourcing a remonté ~35 agences SEO
ou web en famille A, et le nom de société ne les trahit pas : `webloom` a pour
slug LinkedIn *webloom-seo-sea*, `blackswan technology` pour domaine
*agence-blackswan.com*, `luneos` pour slug *agence-luneos*. Le filtre cherche
désormais dans **le nom, le slug LinkedIn et le domaine** réunis, et couvre
aussi netlinking, SEA, Google Ads, lead gen, influence, brand strategy.
Résultat du test : 10 agences sur 19 attrapées automatiquement. Les 9 autres
(`semjuice`, `abaseo`, `target web`, `edilead`, `oka media`, `kaizzen`,
`i-media`, `netdev`, `la fabrique du net`) n'ont rien d'exploitable dans leur
nom — les cas certains sont en dur, les autres passent en alerte.
**Seule la lecture du site tranche de façon fiable.**

⚠️ **`nb_employes` vaut toujours la borne haute du bucket** (50 ou 200), jamais
l'effectif réel. Inutilisable pour le critère « moins de 3 salariés » du §2.8.

⚠️ **Nomenclature** : les fichiers bruts portent l'ancien étiquetage. Le
remappage se fait à la lecture dans `filtre_sourcing.py` — l'ancien
`ZELIQ-BRUT-B-FINANCE.csv` devient la famille **C**, `ZELIQ-BRUT-C-ENERGIE.csv`
la famille **D**, et la sécurité passe en **E**, abandonnée.

### Famille B sourcée, filtres élargis, premier enrichissement lancé

**649 lignes brutes** en formation, les quatre passes épuisées.

⚠️ **Erreur de paramétrage de ma part** : `limit_per_page: 100` avec
`number_to_return: 50` fait avancer la pagination de 100 mais n'en restitue
que 50 — **la moitié de chaque page est perdue**. Sur 1 544 contacts
disponibles, seuls ~770 bruts ont été récupérés. Toujours aligner les deux
valeurs.

**Trois filtres ajoutés** à partir du bruit mesuré sur la formation :
- `COACH` — coaching, bien-être, trading academy, closing, setting,
  préparation mentale, PNL, sophrologie, hypnose, mastermind, infopreneur.
  C'est exactement ce que Brice refuse.
- `PUBLIC2` — composantes universitaires : COMUE, IUT, IAE, UFR, STAPS, CNAM,
  CPGE, groupe scolaire, campus des métiers, CHU, CESU.
- `EDTECH` — **réaffectation, pas exclusion.** Les ~65 éditeurs de logiciels
  pour la formation (Didask, Edflex, Beedeez, Unow, GlobalExam, TestWe,
  Schoolmouv, Lalilo…) basculent de B vers **A** : ce sont des boîtes tech.

**État après filtrage, sur 2 748 lignes brutes cumulées :**

| Famille | Nets |
|---|---|
| **A — Tech / SaaS** | **537** |
| **B — Formation** | **388** |
| C — Finance | 145 |
| D — Énergie, BTP | 144 |
| **Total** | **1 214** |

Dont 881 C-level. 95 fiches portent une alerte à arbitrer.

**409 contacts de la famille A enregistrés dans Zeliq** (`ZELIQ-IDS-A.csv`).
Aucun plafond de prospects sur le plan STARTER, contrairement au FREE.

⚠️ **Ne pas se fier au domaine que Zeliq déduit tout seul** du nom de société :
`catalog` → `biomemory.com`, `integral` → `integral.de`, `ascend` →
`ascendleadership.org`. Le domaine de notre CSV fait foi pour le dédoublonnage.

**Lot 1 d'enrichissement lancé** : 100 contacts famille A, mode ADVANCED
(e-mail + téléphone), `enrichment_id` `0a0327f7-0ba6-48f8-800f-209a6fe1b67d`,
estimation Zeliq **1 000 crédits**. Solde avant : 10 771.

### Télécom et infogérance ajoutés à la famille A

658 lignes de plus. **Quatre codes industrie absents de la documentation Zeliq
mais acceptés par le back-end** : `telecommunications` (261 fiches),
`information technology & services` (383), `computer networking` (4),
`blockchain services` (10). Vivier : 746 en 11-50 (épuisé) et 413 en 51-200
(entamé sur 137).

C'était le seul écart identifié avec le profil de la liste 301, où
l'IT / infogérance / cloud / télécom pesait 24 % des mots-clés.

**Trois filtres ajoutés** à partir de ce lot :
- **ESN / régie / staffing** (§2.2) — `esn`, régie informatique, portage
  salarial, staffing, plus une liste de sociétés auto-déclarées (Ceoris se
  présente littéralement comme « l'ESN lyonnaise », Easylink a pour slug
  `esn-easylink`). 9 écartées.
- **Faux noms de personne** (§5) — « Satoshi Nakamoto » chez Ternoa, « France
  Telecom » en prénom+nom, « Ano Nyme », « Jules Dupond ». 7 écartées. Deux
  sociétés concentrent des faux comptes en série, `saloon` (6) et `granit` (4),
  sans domaine : elles ne rendraient rien à l'enrichissement.
- **Groupes hors calibre PME** (§2.9) — Orange et ses filiales, SFR, Oppo,
  Honor, Alcatel, Netgem, Telehouse, Axians, Eutelsat, Apave. **Signalés, pas
  écartés**, conformément à la règle.

La liste des domaines mutualisés est passée de 7 à 33 entrées : `koesio.com`
portait deux sociétés différentes, `maniacpanda.com` est un domaine parking,
`tylebongdakeonhacai.com` un site de paris sportifs vietnamien détourné.

**État après filtrage, sur 3 406 lignes brutes cumulées :**

| Famille | Nets |
|---|---|
| **A — Tech, SaaS, cyber, IA, télécom, infogérance** | **854** |
| **B — Formation** | **382** |
| C — Finance (hors périmètre de ce lot) | 145 |
| D — Énergie, BTP (hors périmètre) | 144 |

1 192 contacts sont C-level. 152 portent une alerte à arbitrer.

**Taux de réussite mesuré sur le lot 1 (100 contacts)** : 78 % de numéros
(73 français, 5 étrangers), 88 % d'e-mails, **868 crédits**, soit **0,32 € le
contact complet**. Meilleur que les 75 % supposés.

### Enrichissement terminé — 702 numéros, objectif atteint

| Lot | Contacts | Crédits | Solde après |
|---|---|---|---|
| 1 (test) | 100 | 868 | 9 903 |
| E1 à E7 | 700 | 6 927 | 2 965 |
| E8 | 50 | 441 | 2 524 |
| **Total** | **850** | **8 236** | **2 524** |

| | |
|---|---|
| **Numéros français** | **702** — 496 en famille A, 206 en famille B |
| **E-mails vérifiés** | **712** |
| Taux numéro | 82,6 % |
| Taux e-mail | 83,8 % |
| Coût par numéro | **0,43 €** |

L'objectif de 700 numéros est atteint. La répartition penche vers la tech
(496 au lieu des 450 visés) au détriment de la formation (206 au lieu de 250).

**Arrêt volontaire au plancher de crédits** : 52 contacts de la famille B
restent à enrichir, listés dans `ZELIQ-RESTE-A-ENRICHIR-52.csv`. Un lot de plus
aurait fait passer le solde sous le plancher de 2 400.

**Reste à faire** : les mots-clés par lecture des sites, le désherbage des
4 fiches §2.2 confirmées en famille B, et la mise en forme pour import HubSpot.

### Oteria est un ancien client

Signalé par Brice le 02/12. Il reste l'étalon du profil formation recherché —
diplômant, RNCP, alternance, campus, besoin d'admissions — mais il est ajouté
au §8 : **ne doit jamais ressortir en prospection**. Vérifié, il n'était
présent dans aucun fichier de sourcing, c'était uniquement un exemple.

### Mots-clés : l'outil FindKeywords plutôt que SerpApi

Trois routes examinées. **Zeliq** ne stocke aucune description d'entreprise,
piste fermée. **SerpApi** est déjà payé (plan Developer, 3 137 recherches
restantes) et donne titres et extraits, mais c'est un extrait de résultat de
recherche, pas le site. **FindKeywords**, l'outil de Brice, scrape le site et
rend exactement le format attendu — retenu. Son API est appelable directement,
détails en §10 de CLAUDE.md.

Brice a préféré passer le fichier lui-même dans son interface. Livré :
`POUR-FINDKEYWORDS-750.csv`, aux colonnes attendues par l'outil, avec la
colonne `contact_id` en tête pour pouvoir refusionner le résultat sans
ambiguïté.

### Listes finales livrées

Brice a passé les 750 contacts dans son outil FindKeywords : **750 / 750 ont
des mots-clés**, couverture totale.

**La passe par les mots-clés a révélé 10 concurrents que le nom ne trahissait
pas** — c'était tout l'enjeu de l'étape :

| Société | Ce que les mots-clés révèlent |
|---|---|
| `develink` | « Achat de backlinks, Articles sponsorisés, Monitoring de liens SEO » |
| `kubiweb` | « Création site web, Référencement SEO, Gestion réseaux sociaux » |
| `mahi-mahi` | « Développement web, Optimisation performance et SEO » |
| `hirondo` | « Consulting marketing, Fractional CMO, Expertise SEO » |
| `#nocomment` | « Stratégie Social Media, Publicité digitale » |
| `restopro` | « Site internet restaurant, Référencement local » |
| `ctrl+reach`, `discordera`, `team-x` | publicité, community management, création de sites |

Aucun n'aurait été attrapé par le filtre sur le nom.

**Trois faux positifs de mes propres règles, corrigés** — tous le même piège :
le terme décrit la **clientèle ou le sujet**, pas l'entreprise.
- **PE Cube** — « Logiciel portfolio monitoring, Reporting investisseurs ».
  Éditeur pour fonds, **explicitement listé comme à garder au §2.7**. Ma règle
  finance l'avait écarté.
- **iformap** — organisme de formation privé dont le sujet est la commande
  publique. Ma règle « marchés publics » l'avait écarté.
- **octopusmind** — éditeur d'IA pour la commande publique, même motif.

**Quatre écoles mises de côté pour arbitrage** : Ades Bootcamp, ESCM, le quatre
by ISCOM, Educademy, Stratégie Escape. Elles **enseignent** le marketing ou la
communication sans vendre de prestation SEO. La règle §2.1 les attrape à la
lettre, mais c'est le même piège que ci-dessus. **À trancher par Brice.**

| Liste | Contacts |
|---|---|
| **LISTE-A-TECH** | **505** |
| **LISTE-B-FORMATION** | **222** |
| Écartés | 23 |

15 colonnes : nom, fonction, société, site, domaine, deux téléphones, deux
e-mails, **Notes sur l'inscription**, LinkedIn, pays, ID Zeliq.

### Contacts avec e-mail mais sans numéro — pour la séquence d'e-mails

**58 contacts** : 39 en famille A, 19 en famille B. Ils ont un e-mail vérifié
mais aucun numéro n'a été trouvé à l'enrichissement — inexploitables au
téléphone, exploitables en cold email.

Écartés au passage : les 10 clients du §8, et les adresses `@fake-linkedin.com`
du §5. Aucun n'est sans domaine.

⚠️ **Ils n'ont pas de mots-clés** : ils n'étaient pas dans le fichier envoyé à
FindKeywords, qui ne couvrait que les 750 appelables. À repasser dans l'outil
si on veut personnaliser les e-mails.

⚠️ **Les règles du §2 n'ont pas été repassées sur leurs mots-clés**, faute de
mots-clés. Seuls le nom et le domaine ont été filtrés au sourcing. Le risque
qu'un concurrent du type Develink s'y cache est donc réel — 10 en ont été
sortis sur 750 par cette seule passe.

Livré : `EMAIL-SANS-NUMERO-58.csv`.

### Reste ouvert au 02/12

1. **152 fiches en alerte** du sourcing — noms évoquant une agence web,
   personnes hors de France malgré une société française, groupes hors calibre
   PME (Orange, Axians, Eutelsat…). Brice veut qu'on les lui rappelle.
2. **52 contacts formation non enrichis**, arrêtés au plancher de crédits.
   Solde Zeliq 2 524, le lot coûterait ~520 crédits.
3. **4 écoles à arbitrer** : Ades Bootcamp, ESCM, Le Quatre by ISCOM,
   Educademy, Stratégie Escape — elles enseignent le marketing sans vendre de
   prestation SEO.
4. **Résilier l'abonnement crédits Zeliq** — « Credit subscription (×10000) »
   à 442,80 €, prochaine facture le 1er janvier 2027.

### Arbitrage écoles + correction sur les fiches en alerte

Brice tranche : **seule ESCM est gardée** sur les cinq écoles soumises. Ades
Bootcamp, Le Quatre by ISCOM, Stratégie Escape et Educademy sont écartées —
leur enseignement porte spécifiquement sur le marketing ou l'acquisition.
Règle consignée au §10.

ESCM ne justifie pas de régénérer les listes : elle part avec le lot suivant,
soit **53 contacts à rajouter au prochain scrape** (52 formation non enrichis
+ ESCM). Rappel demandé par Brice.

**Correction sur les « 152 fiches en alerte »** : elles avaient été présentées
comme à arbitrer avant livraison. C'est faux — la sélection pour Zeliq exigeait
`_alerte` vide, donc aucune n'a jamais été enrichie ni livrée. Vérifié : 0 sur
les 727 livrés. Il y en a 297 au total, c'est une réserve inexploitée, pas un
défaut des listes. Détail et traitement recommandé au §10.

---

## 02/12 — Le domaine Zeliq ment : mots-clés refaits et trou de dédoublonnage

### Signalé par Brice sur les mots-clés

« parcontre rien a voir les mots clés » — sur la fiche `zola`, mots-clés
« Site web mariage, registre cadeaux mariage » alors que le contact est
`raphael@zola.fr`, un logiciel RH français. Zeliq avait enregistré `zola.com`,
le site de mariage américain.

**Cause racine** : FindKeywords scrape le domaine fourni. On lui avait donné
celui de Zeliq, qui est reconstruit à partir du *nom* de société et se trompe
souvent (`twist sas` → `twistlab.ch`, `quicksort` → `netlify.com`).

**Mesure** : sur 727 contacts, **173 ont un domaine d'e-mail différent** de
celui de Zeliq, dont 16 un domaine étranger (`utopia.sa`, `promatec.it`,
`orizon.com.br`).

**Correction** : re-scrape des 84 fiches les plus suspectes sur le domaine de
l'e-mail → **68 corrigées**. Exemples : `PAIRE` passait de « vêtements haute
performance » à « détection automatique de lésions TEP-Scanner », `signos` de
« capteurs glucose » à « formation management », `nocturne` de « mode
féminine » à « jeux vidéo », `KAPSDATA` de « vos services » à « analyse de
données massives, audit de solvabilité ».

**Règle consignée au §10** : le domaine de l'e-mail prime toujours sur celui
de Zeliq.

**4 fiches à retirer, invisibles tant que les mots-clés étaient faux** :
`hiscale` (`hiscale.agency`, génération de leads et cold email), `moriah`
(prospection B2B), `FLYAWAY` (conseil marketing), `utopia` (structure
étudiante de l'ESSCA, domaine réel `essca.eu`).

**Garde-fou ajouté sur les sorties FindKeywords** : rejeter un résultat de
moins de 18 caractères sans virgule — Shadline était revenu avec le seul mot
« Cependant ». Et `vos services` reste la sortie par défaut d'un scrape
infructueux : 6 cas sur 723 après correction.

### Le trou de dédoublonnage, soulevé par Brice

Il signale Laurent Dumont / `podcastics.com`, contact depuis janvier 2025,
alors que le dédoublonnage l'avait laissé passer.

**Cause** : on dédoublonnait sur `CRM-DOMAINES.csv`, soit les **31 156
sociétés**. Mais le CRM compte **43 108 contacts** : des milliers n'ont pas de
société rattachée, ou une société sans domaine, et sont donc invisibles à ce
croisement.

**Extraction faite** :

| Fichier | Contenu |
|---|---|
| `crm/dedup/CRM-EMAILS.csv` | 43 108 e-mails de contacts, avec id, nom, date |
| `crm/dedup/CRM-DOMAINES-EMAIL.csv` | 28 841 domaines distincts tirés de ces e-mails |

Les deux ensembles se recouvrent largement mais **aucun ne contient l'autre**.
Croisement des 727 livrés sur le nouveau fichier : **40 contacts** avaient un
domaine d'e-mail déjà en base alors que leur domaine Zeliq n'y était pas.

**Deux correctifs de chiffres au passage** :
- **5 781 contacts** ont un e-mail `@fake-linkedin` — **13,4 % de la base**.
  CLAUDE.md §5 disait « ~70 » : faux d'un facteur 80. Corrigé.
- Seules **39 adresses sur 43 108** sont chez un fournisseur grand public
  (0,09 %). Le dédoublonnage par domaine d'e-mail est donc presque sans perte.

**Position de Brice** : ce n'est pas bloquant. Ses filtres de segment excluent
déjà quiconque est ou a été en séquence, donc un doublon jamais appelé ne gêne
personne. **L'enjeu est l'argent** — ne pas repayer 0,43 € le numéro pour un
contact déjà en base.

### L'import HubSpot : le téléphone n'est pas passé

Brice : « Je pense savoir ce que tu as fait, tu n'as pas mis les numéros sur
la même colonne. » Vérification : sur 503 contacts importés, **22 seulement
ont un numéro**, et il n'est **dans aucune** propriété téléphone (`phone`,
`mobilephone`, WhatsApp toutes vides) alors que société, site et mots-clés
sont bien arrivés. La colonne a sauté au mapping.

**À refaire** : réimport avec `E-mail` + `Téléphone` seuls, mappés sur
**`phone`** (« Numéro de téléphone »), pas sur `mobilephone` — c'est la
propriété des fiches existantes et celle qu'affiche la vue de liste des
commerciaux.

### Livraison finale

| Liste | Contacts | Téléphone | E-mail | Mots-clés |
|---|---|---|---|---|
| `LISTE-A-TECH-SAAS-502.csv` | 502 | 502 | 502 | 502 |
| `LISTE-B-FORMATION-221.csv` | 221 | 221 | 221 | 221 |

E-mails manquants comblés au format arrêté par Brice : `prénom + initiale du
nom@fake-linkedin.com` — 87 posées, aucune collision.

### Reste ouvert

1. **Réimporter le téléphone dans HubSpot** sur `phone`.
2. **Résilier l'abonnement crédits Zeliq** — 442,80 €, prochaine facture le
   1er janvier 2027. Ne pas toucher à « Starter » (70,80 €, le 26 décembre).
3. **53 contacts à rajouter au prochain scrape** : les 52 formation non
   enrichis + ESCM.
4. **297 fiches en alerte** — réserve inexploitée. Question ouverte pour
   Brice : les dirigeants de sociétés françaises vivant à l'étranger (221 des
   297) sont-ils prospectables ?
5. **Les 58 contacts e-mail-sans-numéro n'ont pas de mots-clés** : à passer
   dans FindKeywords avant toute séquence e-mail, sinon les règles du §2 ne
   peuvent pas être appliquées.

### Correction du 02/12 : 155 fiches en alerte, pas 297

Brice demande si on a leur numéro. **Non — aucune n'a de numéro ni d'e-mail.**
Vérifié : 0 des fiches en alerte figure dans `ZELIQ-ENRICHI-A/B` ni dans les
deux listes livrées. Ce sont des lignes de sourcing brut (nom, poste, société,
domaine, ville, pays, LinkedIn). Les enrichir coûte 10 crédits la fiche.

**Et le compte était faux** : « 297 » était une somme de lignes sur quatre
passes successives du même pipeline — `NET-A-287 / 491 / 537 / 854` se
recouvrent. Sur `external_id` distinct il y a **155 fiches**, dont **120
« personne hors France »** (et non 221).

Répartition des 120 : 69 famille A, 49 famille B, 2 famille C. Pays : us 30,
ca 8, de 7, in 6, it 5, tn 5, ch 4, tr 4. Soit 49 en zone anglophone, 22 en
zone francophone, 49 ailleurs.

Coût pour les enrichir : ~1 200 crédits sur les 2 524 restants.

### 02/12 — Abonnement crédits Zeliq résilié, et la règle sur les expatriés

**Résiliation.** Brice résilie « Credit subscription (×10000) » à 442,80 €/mois
sur Stripe / GetHeroes. Active jusqu'au 1er janvier 2027, pas de nouvelle
facture ensuite. L'abonnement « Starter » à 70,80 € (accès à l'outil) est
conservé. Solde acquis : **2 721 crédits**, qui n'expirent jamais.

Le downgrade à 500 crédits / 25 € que proposait l'interface a été écarté :
0,050 € le crédit contre 0,037 € au palier 10K. La bonne manœuvre, documentée
par Zeliq, est de resouscrire le palier 10K le mois du scrape puis de résilier
aussitôt — on ne paie que les mois de production.

**Règle nouvelle sur les dirigeants expatriés.** Brice : « si c'est dans notre
cible et que juste ils vivent aux États-Unis, mais ils ont des numéros
français, on les garde ». Le pays de résidence n'est donc plus un motif
d'exclusion, **seul le préfixe du numéro l'est**.

⚠️ Conséquence : on ne peut pas trancher au sourcing, le numéro n'apparaît
qu'après enrichissement — 10 crédits la fiche, dépensés même si le numéro
revient étranger. Méthode retenue : enrichir une vingtaine de fiches
(~200 crédits) pour mesurer le taux de `+33`, puis décider du reste.

**Les 120 rejoignent donc la liste de rappel du prochain scrape**, qui passe de
53 à **173 contacts** : 52 formation non enrichis + ESCM + les 120 expatriés.

---

## 03-04/12 — Relecture des 723 sites dans un vrai navigateur

### Le déclencheur

Charles remonte trois fiches aux mots-clés faux (COMIT, Holis, Veltech) et
Brice montre son extension FindKeywords qui, elle, trouve les bons mots-clés
sur `as-coproma.fr`. Diagnostic : **l'API lit le HTML brut côté serveur**, donc
sur un site en JavaScript elle ne trouve rien et bascule en « Recherche web »,
c'est-à-dire qu'elle devine. L'extension, elle, lit la page **rendue**.

Le champ `source` de l'API le disait depuis le début : sur les 118 re-scrapés,
seuls 75 venaient de « Site web », 34 de « Recherche web » et 9 de rien.

### Ce qui a été fait

Réseau de la session ouvert (liste blanche → accès libre, approuvé par Brice),
puis `render_sites.cjs` : les 723 sites rendus avec Playwright, 6 en parallèle,
titre + meta + H1/H2/H3 + menu extraits.

⚠️ **Piège Playwright** : réutiliser une page d'un site à l'autre provoque des
« Execution context was destroyed » dès qu'un site redirige. Taux de lecture
5 % avec une page partagée, **86 % avec un contexte neuf par site**.

**643 sites lus (89 %)**, 618 exploitables, 25 bloqués (Cloudflare, pages
vides). Mots-clés rédigés depuis le texte réel, règles du §2 appliquées dans
la même passe.

| | Nombre |
|---|---|
| Mots-clés refaits | **486** |
| Fiches proposées à l'exclusion | 64 |
| À arbitrer | 43 |
| Domaine douteux (le site lu n'est pas celui de la société) | 25 |

### Arbitrage de Brice sur les 64

**Seules les 14 agences marketing / web sont écartées.** Les 17 ESN, les
organismes et le reste sont conservés — « au pire on les a déjà, autant
essayer ». Le §2.2 est modifié en conséquence.

### Le mécanisme de blocage, remis d'aplomb

Les 14 concurrents étaient pour 5 d'entre eux **dans les séquences de
prospection actives d'Adam et Charles**. Breeze les a désinscrits, puis :

1. les 14 entreprises passées en `statut_prospection = Concurrent` ;
2. les 14 contacts exclus **des deux listes d'appel seulement** ;
3. ⚠️ refus de la proposition de Breeze d'exclure des **76 listes actives, dont
   NE PAS PROSPECTER** — cette liste est dynamique sur
   `statut_prospection ∈ (Ne jamais recontacter, Concurrent, Client)`, elle
   doit justement les contenir ;
4. **`NE PAS PROSPECTER` ajoutée en exclusion sur les listes 345 et 346.**
   Vérifié : `excludedSegmentIds = [284]`.

C'est le point le plus durable de la journée : toute entreprise marquée
Concurrent, Client ou Ne jamais recontacter sort désormais automatiquement des
listes d'appel, pour ce lot comme pour les suivants.

### Imports HubSpot

486 mots-clés (485 mises à jour, 1 création), puis 38 récupérés. Vérifiés dans
le CRM à chaque fois.

⚠️ **Un doublon créé** : `eugenie.billette@relaisante.com` au lieu de mettre à
jour `contact@relaisante.com`. Mon fichier portait une adresse, le CRM une
autre. La fiche créée est vide, à supprimer.

### Reste ouvert

1. **57 noms de société à raccourcir** (`NOMS-SOCIETES-A-NETTOYER.csv`).
2. **43 fiches à arbitrer** et **25 au domaine douteux**.
3. **12 fiches illisibles** gardent des mots-clés faux : à vider ou à refaire.
4. Filtre « Dernier contact est inconnu » sur les deux listes, pour sortir les
   26 déjà appelés.
5. Supprimer le doublon RelaiSanté.
6. Prochain scrape : **173 contacts** à rajouter (52 formation + ESCM + 120
   expatriés).

---

## 04/12 — Réparation des associations entreprise (87 fiches sans e-mail réel)

### Passe « encore en poste » sur les 87

`mcp__FullEnrich__search_people`, gratuit, un appel par personne. Méthode
retenue après un faux départ : **nom seul + `limit: 3` sort des homonymes qui
saturent les résultats** (Giuseppe De Santis : 186 fiches, toutes italiennes,
la bonne n'apparaissait pas). La bonne requête est **`person_names` +
`current_company_domains`, `limit: 1`** — un résultat = en poste, zéro = à
vérifier. Les 5 « suspects » de la première passe étaient tous des faux
positifs.

| Verdict | Nb |
|---|---|
| Plus en poste (confirmé) | 3 |
| Fiche à jeter (pas une personne / société étrangère) | 3 |
| Hors cible (§2) | 3 |
| Introuvable (doute, pas preuve) | 11 |
| Domaine faux | 2 |
| À arbitrer | 6 |
| En poste, propre | 59 |

Soit **9 retraits fermes sur 87 (10 %)**, 23 % avec les introuvables. Ordre de
grandeur cohérent avec les 24 % mesurés sur la liste A1.

Hypothèse validée : **l'absence d'e-mail professionnel trouvé par
l'enrichisseur est un marqueur de départ**. Omar Ghorbel (Kaspr, parti en mai
2025) venait de ce lot. C'est pourquoi les 87 ont été traités en priorité
plutôt que les 723.

⚠️ **Limite de l'outil** : `search_people` plafonne à 10 résultats sans
pagination, donc un appel par contact. 87 passent dans une session, 723 non.
Pour les 636 restants il faudra une clé API FullEnrich et un script.

Fichiers : `crm/sourcing/VERIF-POSTE-FAKE-87.csv` / `.xlsx`,
`crm/sourcing/CORRECTION-SOCIETES-FAKE-78.csv` / `.xlsx` (les 87 moins les 9
retraits, plus la correction `mirror.it` → `mirrorforfashion.com`).

### L'association réparée par l'API, pas par l'import

Quatre imports pour rien avant de comprendre — détail des quatre pièges dans
CLAUDE.md §10. Résumé : l'import simplifié ne fait qu'un objet, un import de
contacts ne touche pas l'association, l'outil d'import refuse la création
d'entreprises même à un super admin, et recocher l'association automatique
relance un balayage de toute la base.

Fait par `manage_crm_objects`, 8 lots de 10 : **78 entreprises créées, 78
associations, 0 échec.** Puis suppression des deux fiches `fake-linkedin`
(297 + 1 contacts), liste noire posée sur `fake-linkedin.com`,
`fake-linkedin.fr` et `gmail.com`.

Vérifié après coup : les 78 pointent sur leur vraie société, les deux fiches
bidon n'existent plus.

### Reste à faire

- **219 contacts `@fake-linkedin.com`** encore sans entreprise : réparables
  gratuitement depuis leur champ texte `company`, même méthode.
- **9 fiches à retirer** des listes d'appel (voir `VERIF-POSTE-FAKE-87`).
- **6 fiches à arbitrer** par Brice.
- **636 contacts** à passer en vérification « encore en poste » — nécessite
  une clé API FullEnrich.
- Imports en attente : `MOTSCLES-ARBITRES-37`, `MOTSCLES-A-VIDER-37`,
  `NOMS-SOCIETES-A-NETTOYER` (57), `CORRECTION-NOMS-ENTREPRISES` (47).
- Filtre « Dernier contact — est inconnu » à ajouter aux listes 345 et 346.
- Doublon RelaiSanté à supprimer (`945656029381`).
