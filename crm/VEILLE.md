# Veille CRM

Une entrée par jour. Cinq indicateurs d'hygiène, mesurés sur HubSpot,
en lecture seule. Les règles et les identifiants vérifiés sont dans
`CLAUDE.md`.

---

## 2 janvier 2027, 17h44

Aucun mouvement. Treizième jour de chiffres identiques : 3 610 séquences
bloquées, 13 clients non étiquetés, 13 578 fiches Tyliann, 5 779 e-mails
fabriqués, 38 transactions à l'étape Mbrice dont 1 sans contact.

---

## 1er janvier 2027, 17h44

Aucun mouvement. Douzième jour de chiffres identiques : 3 610 séquences
bloquées, 13 clients non étiquetés, 13 578 fiches Tyliann, 5 779 e-mails
fabriqués, 38 transactions à l'étape Mbrice dont 1 sans contact.

---

## 31 décembre 2026, 17h44

Aucun mouvement. Onzième jour de chiffres identiques : 3 610 séquences
bloquées, 13 clients non étiquetés, 13 578 fiches Tyliann, 5 779 e-mails
fabriqués, 38 transactions à l'étape Mbrice dont 1 sans contact.

Bilan des onze jours de veille, du 21 au 31 décembre : un seul indicateur a
bougé sur la période, les séquences bloquées, de 3 577 à 3 610 entre le 21 et
le 22, soit 33 inscriptions de plus. Rien depuis. Les treize clients non
étiquetés sont les mêmes treize depuis le premier jour, et la transaction
Mbrice sans contact associé est toujours `300721358048`.

---

## 30 décembre 2026, 17h44

Aucun mouvement. Dixième jour de chiffres identiques : 3 610 séquences
bloquées, 13 clients non étiquetés, 13 578 fiches Tyliann, 5 779 e-mails
fabriqués, 38 transactions à l'étape Mbrice dont 1 sans contact.

---

## 29 décembre 2026, 17h44

Aucun mouvement. Neuvième jour de chiffres identiques : 3 610 séquences
bloquées, 13 clients non étiquetés, 13 578 fiches Tyliann, 5 779 e-mails
fabriqués, 38 transactions à l'étape Mbrice dont 1 sans contact.

---

## 28 décembre 2026, 17h44

Aucun mouvement. Huitième jour de chiffres identiques : 3 610 séquences
bloquées, 13 clients non étiquetés, 13 578 fiches Tyliann, 5 779 e-mails
fabriqués, 38 transactions à l'étape Mbrice dont 1 sans contact.

---

## 27 décembre 2026, 17h44

Aucun mouvement. Septième jour de chiffres identiques : 3 610 séquences
bloquées, 13 clients non étiquetés, 13 578 fiches Tyliann, 5 779 e-mails
fabriqués, 38 transactions à l'étape Mbrice dont 1 sans contact.

---

## 26 décembre 2026, 17h44

Aucun mouvement sur les cinq indicateurs.

| indicateur | 25/12 | 26/12 | écart |
|---|---|---|---|
| Séquences bloquées | 3 610 | 3 610 | 0 |
| Clients non étiquetés | 13 | 13 | 0 |
| Héritage Tyliann | 13 578 | 13 578 | 0 |
| E-mails fabriqués | 5 779 | 5 779 | 0 |
| Étape Mbrice | 38, dont 1 sans contact | 38, dont 1 | 0 |

Sixième jour consécutif sans changement. Les cinq chiffres sont figés depuis le
21 décembre, ce qui est cohérent avec une base à l'arrêt pendant les fêtes :
c'est l'absence d'activité qui est mesurée ici, pas une amélioration.

---

## 25 décembre 2026, 17h44

Aucun mouvement sur les cinq indicateurs.

| indicateur | 24/12 | 25/12 | écart |
|---|---|---|---|
| Séquences bloquées | 3 610 | 3 610 | 0 |
| Clients non étiquetés | 13 | 13 | 0 |
| Héritage Tyliann | 13 578 | 13 578 | 0 |
| E-mails fabriqués | 5 779 | 5 779 | 0 |
| Étape Mbrice | 38, dont 1 sans contact | 38, dont 1 | 0 |

Cinquième jour consécutif sans le moindre changement, jour férié compris. Les
treize clients non étiquetés sont les mêmes depuis le 21 décembre, et la seule
entreprise que remonte la variante `!= 'Client'` reste `Nazar-Seo`, en
« Ne jamais recontacter », à ne jamais écraser. La transaction Mbrice sans
contact associé est toujours « welcome serive » (`300721358048`).

---

## 24 décembre 2026, 17h44

Aucun mouvement sur les cinq indicateurs.

| indicateur | 23/12 | 24/12 | écart |
|---|---|---|---|
| Séquences bloquées | 3 610 | 3 610 | 0 |
| Clients non étiquetés | 13 | 13 | 0 |
| Héritage Tyliann | 13 578 | 13 578 | 0 |
| E-mails fabriqués | 5 779 | 5 779 | 0 |
| Étape Mbrice | 38, dont 1 sans contact | 38, dont 1 | 0 |

L'indicateur 2 est lu sur la liste des lignes, pas sur le `COUNT`, conformément
au piège consigné hier. Le `COUNT` répond toujours 10 au lieu de 13.

Quatrième jour consécutif sans changement sur les treize clients non étiquetés.

---

## 23 décembre 2026, 17h44

| indicateur | 22/12 | 23/12 | écart |
|---|---|---|---|
| Séquences bloquées | 3 610 | 3 610 | 0 |
| Clients non étiquetés | 13 | 13 | 0 |
| Héritage Tyliann | 13 578 | 13 578 | 0 |
| E-mails fabriqués | 5 779 | 5 779 | 0 |
| Étape Mbrice | 38, dont 1 sans contact | 38, dont 1 | 0 |

Journée sans mouvement. Les treize clients non étiquetés sont identiques pour le
troisième jour consécutif.

### ⚠️ Piège de comptage découvert aujourd'hui, à ne pas reproduire

Sur l'indicateur 2, le `COUNT(*)` a répondu **10** là où la liste des lignes en
renvoyait **13**, les mêmes qu'hier. Sans vérification, la veille annonçait une
amélioration de trois qui n'existe pas.

Cause mesurée : **un `COUNT` portant sur une propriété d'objet associé supprime
silencieusement les enregistrements qui n'ont aucune association.** Trois contacts
clients n'ont pas d'entreprise rattachée du tout. Vérifié :

    SELECT COUNT(*) FROM CONTACT
    WHERE lifecyclestage = 'customer' AND associations.COMPANY IS NULL
    -> 3

Et 13 moins 3 égale exactement 10.

Règle : sur un filtre croisé, ne jamais lire le `COUNT`. Lire la ligne
« Showing N of N total results » de la liste, comme le dit déjà le §4 de
`CLAUDE.md` pour la sortie TSV. Le piège est le même, par un autre chemin.

---

## 22 décembre 2026, 17h44

| indicateur | 21/12 17h44 | 22/12 17h44 | écart |
|---|---|---|---|
| Séquences bloquées | 3 526 | **3 610** | **+84** |
| Clients non étiquetés | 13 | 13 | 0 |
| Héritage Tyliann | 13 657 | **13 578** | **-79** |
| E-mails fabriqués | 5 779 | 5 779 | 0 |
| Étape Mbrice | 38, dont 1 sans contact | 38, dont 1 | 0 |

Les deux chiffres qui bougent sont probablement le même événement. Quatre-vingt-quatre
contacts entrent en séquence, soixante-dix-neuf sortent du portefeuille de Tyliann :
l'ordre de grandeur et le sens vont dans celui d'une réattribution suivie d'une
inscription. C'est du travail de prospection, pas une dégradation.

Pour le confirmer, il faudrait croiser les deux ensembles, ce que la veille ne fait pas
aujourd'hui. À ajouter si l'hypothèse se répète.

⚠️ Réserve sur l'indicateur 1. Il compte `hs_sequences_is_enrolled = true`, ce qui
mélange les inscriptions actives et les inscriptions réellement bloquées au sens du §4
de CLAUDE.md. Une hausse n'est donc pas mécaniquement une mauvaise nouvelle. Tant que
les deux ne sont pas séparés, lire cette ligne comme un volume, pas comme une alerte.

Les treize clients non étiquetés sont identiques pour le deuxième jour : mêmes
entreprises, mêmes Record ID. Personne n'y a touché. C'est le seul indicateur qui
appelle une action manuelle, et il ne bouge pas.

---

## 21 décembre 2026, 17h44

Premier déclenchement réussi de la tâche depuis sa création le 16 novembre.
Écart mesuré par rapport à la ligne de 9h45, le même jour.

| indicateur | 9h45 | 17h44 | écart |
|---|---|---|---|
| Séquences bloquées | 3 577 | **3 526** | **-51** |
| Clients non étiquetés | 13 | 13 | 0 |
| Héritage Tyliann | 13 657 | 13 657 | 0 |
| E-mails fabriqués | 5 779 | 5 779 | 0 |
| Étape Mbrice | 38, dont 1 sans contact | 38, dont 1 | 0 |

Cinquante et un contacts sont sortis de l'état « inscrit en séquence » dans la
journée. C'est le seul mouvement, et il va dans le bon sens. Rien ne s'est
dégradé.

Les treize clients non étiquetés sont exactement les mêmes qu'à 9h45, mêmes
entreprises, mêmes Record ID. Voir la liste dans l'entrée précédente.

---

## 21 décembre 2026, 9h45

Première entrée. La veille était programmée depuis le 16 novembre mais
n'avait jamais produit de ligne : elle lisait `CLAUDE.md`, qui vivait
dans une pull request restée ouverte 35 jours. Elle s'arrêtait donc
proprement chaque soir, en rapportant « réussi ». Corrigé aujourd'hui.

Pas d'écart mesurable : il n'y a pas de veille précédente.

| indicateur | valeur | écart |
|---|---|---|
| Séquences bloquées | 3 577 | première mesure |
| Clients non étiquetés | 13 | première mesure |
| Héritage Tyliann | 13 657 | première mesure |
| E-mails fabriqués | 5 779 | première mesure |
| Étape Mbrice | 38, dont 1 sans contact | première mesure |

### Les treize clients prospectables

Contacts en `lifecyclestage = customer` dont l'entreprise n'a aucun
`statut_prospection`. Ce sont des clients que la prospection peut
rappeler comme des inconnus.

| entreprise | Record ID entreprise |
|---|---|
| Ubigreen | 11362507737 |
| Moortgat | 11362973411 |
| Smalltox | 11364185281 |
| Licorne Society | 11666577595 |
| Topi Games | 11666885867 |
| Mf Construction | 15612745201 (deux contacts) |
| Pro Epargne | 28103589061 |
| Allance | 97791158483 |
| Cryotera | 466459418825 |

Trois autres contacts clients n'ont aucune entreprise rattachée :
21027513822, 21027514322, 20996720370.

### Piège de requête, à ne pas reproduire

L'énoncé d'origine demandait les entreprises dont le statut « n'est pas
Client ». Posée littéralement, cette requête ne remonte qu'un seul
enregistrement, la fiche interne de Nazar-Seo. La quasi-totalité des
vrais cas ont un statut **vide**, que l'opérateur « différent de » ne
capture pas.

Il faut donc deux requêtes, `!= 'Client'` et `IS NULL`. Sans cela, la
veille aurait rapporté « 1 » chaque jour et conclu que tout allait bien.
