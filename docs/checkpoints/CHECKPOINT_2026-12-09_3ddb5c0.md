# Checkpoint du 9 décembre 2026 — `3ddb5c0`

Carte JC2432W328C (T28) et module radiateur ou clim (T30) fusionnés, version 0.15.0
publiée pour toutes les cartes, branches de travail supprimées. Remplace
`CHECKPOINT_2026-12-09_b1c4bbb.md`.

## État

| Rubrique | Valeur |
|---|---|
| Branche | `main`, `3ddb5c0` (plus ce checkpoint), poussée et vérifiée sur le dépôt distant ; arbre propre ; seule branche (`feature/t28-jc2432w328c`, `feature/t30-clim-module`, `chore/publication-0.15.0`, `docs/statuts-0.15.0`, `docs/checkpoint-2026-12-09` supprimées après fusion) |
| Version | `VERSION` 0.15.0, Release `v0.15.0` (`eb17fad`) « Latest », 12 fichiers, page d'installation en 0.15.0 |
| Binaire sur la JC2432W328C | `0.15.0-dev (a8adf08)`, binaire public flashé par USB sans effacement ; module relié à HA, pilote la clim de la chambre de Charlotte |
| Autres modules | En 0.14.0 ou 0.15.0-dev : la 0.15.0 leur est proposée après la vérification de 3 h (ou un redémarrage, ou « Rechercher une mise à jour ») ; installation par le propriétaire |
| Home Assistant | Blueprint `module.yaml` importé depuis la branche T30, supprimée : le réimporter depuis `main` (`CONFIGURATION.md`) ; les modules de radiateur gardent leur réglage (Radiateur par défaut) |

## Depuis le checkpoint précédent

| Commit | Contenu |
|---|---|
| `ceb4edf` | Fusion de `feature/t28-jc2432w328c` (AC1 à AC9 OK) |
| `a8adf08` | T30, D063 : firmware, blueprint, guides, cahier AD |
| `8d42667` | Fusion de `feature/t30-clim-module` (AD1 à AD11, AD14 OK) |
| `eb17fad` | Fusion de la publication 0.15.0 : JC2432W328C dans le workflow, la page et les guides |
| `1e83f2b` | Statuts : T28 et T30 dans l'historique |
| `3ddb5c0` | Pièges : blueprint d'une branche supprimée, Release « Latest » avec `gh` |

## Mesures

| Mesure | Valeur |
|---|---|
| Compilation public JC2432W328C (`a8adf08`) | OK ; RAM 34,3 %, flash 76,4 % |
| Compilation 4,3" paysage (`a8adf08`) | OK ; RAM 36,7 %, flash 76,7 % |
| Mémoire libre (G6), JC2432W328C avec la clim | 132 Ko, plus grand bloc 76 Ko (AD14) |
| Publication GitHub `v0.15.0` | Réussie en 9 min 50 s : les quatre configurations publiques compilent ; firmware inchangé depuis (`eb17fad`) |

## Suite

- Mise à jour des modules en 0.15.0 depuis HA : AC10 (JC2432W328C), AD13 (un module
  de radiateur : rien ne doit changer) ; AD12 (agenda « Froid 24 ») à l'occasion.
- T29 : attendre l'essai de reproduction du propriétaire (Boost annulé au bout de 45 s).
- Ensuite : T04, T05, T06 (`docs/TODO.md`).
- Aucune fusion en attente.

Reprise : `docs/START_HERE.md`, branche `main`.
