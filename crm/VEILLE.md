# Veille CRM

Une entrée par jour. Cinq indicateurs d'hygiène, mesurés sur HubSpot,
en lecture seule. Les règles et les identifiants vérifiés sont dans
`CLAUDE.md`.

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
