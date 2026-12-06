# Checkpoint du 30 novembre 2026 — `8bca605`

Branche `feature/chauffage-agenda` (chauffage et clim pilotés par agenda, présence),
avant le changement de poste de travail du propriétaire. Remplace
`CHECKPOINT_2026-11-22_b49137c.md`. Entre-temps, `main` a reçu T25 et T26 depuis un
autre chat (`a015ffb`), sans checkpoint : leur état est dans le cahier de `main`.

## État

| Rubrique | Valeur |
|---|---|
| Branche | `feature/chauffage-agenda`, `8bca605`, poussée et vérifiée sur le dépôt distant ; arbre propre, aucune remise (`stash`) |
| Base de la branche | `7c96660` ; **`main` a avancé** jusqu'à `a015ffb` (T25 touchers fantômes, T26 verrouillage à deux choix, `VERSION` 0.15.0-dev) : la branche n'est pas à jour de `main` |
| `main` | `a015ffb`, local identique au distant. Branches fusionnées encore présentes : `docs/t20-fusion-t19`, `feature/t22-alarmes` (suppression avec l'accord du propriétaire) |
| Version | `VERSION` 0.14.0 sur la branche (firmware non modifié par elle) ; 0.15.0-dev sur `main` |
| Home Assistant | Versatile Thermostat désinstallé (cahier Z13) ; thermostats génériques pilotés par le blueprint de la branche. **Ne pas réimporter `module.yaml` depuis cette branche** : celui de `main` contient déjà la traduction away/activity (`e252862`) et T26 (`09_PIEGES.md`, blueprint importé depuis une branche) |
| Poste de travail | Nouveau PC : recréer `.venv` (`05_BUILD_AND_TEST.md`, « Outil ») et `secrets.yaml` depuis `secrets.example.yaml` (valeurs à redemander au propriétaire, G9). La mémoire locale de l'agent ne suit pas : les règles sont dans `AGENTS.md` |

## Depuis le checkpoint précédent

| Commit | Contenu |
|---|---|
| `e58c7dc` à `6916490` | T23 (D058) : blueprint `chauffage/agenda_piece.yaml`, guide `docs/CHAUFFAGE.md`, traduction des préréglages dans `module.yaml`, Boost porté par `activity` |
| `44b19ee` à `c7b3e71` | T24 : présence (option désactivée par défaut, plusieurs déclencheurs de types mélangés) |
| `6aece0a` à `c1c7495` | T27 (D061) : clim, mode et consigne dans le titre, « Préréglages de l'appareil » ou « Températures fixées ici », « Arrêt » hors événement |
| `80f1b2b`, `e845c70` | Cahier : Z5 à Z13 OK, Z16 sans objet |
| `8817406` à `8bca605` | Clim renumérotée T27 et D061 (T25 et D059 pris sur `main`) ; pièges HA ; simulateur `tools/tester_blueprint_chauffage.py` ; deux commandes de `05_BUILD_AND_TEST.md` corrigées |

## Mesures

| Mesure | Valeur |
|---|---|
| Compilation | Non refaite : la branche ne touche que les blueprints et la documentation (`git diff --stat 7c96660`) |
| `tools/tester_blueprint_chauffage.py` | 36 cas, TOUT OK |
| `verifier_doc_technique.py --verifier`, `git diff --check` | 100 documentés, 0 manquant ; propre |

## Suite

- Avant la fusion de la branche : la mettre à jour de `main` (conflits attendus dans
  `module.yaml`, `TODO.md` — prochain numéro `T28` —, `02_DECISIONS.md`, cahier,
  `09_PIEGES.md`) ; garder le `module.yaml` de `main`. Fusion dans `main` seulement
  avec l'accord du propriétaire.
- Tests qui bloquent la fusion : Z14, Z15, Z17 à Z35 (`docs/CAHIER_DE_TESTS.md`,
  partie Z) ; blueprint à réimporter par le lien de la branche.
- Ensuite : T04, T05, T06 de `docs/TODO.md`.
- Nouveaux pièges : ajoutés à `docs/codex/09_PIEGES.md` (`8817406`).

Reprise : `docs/START_HERE.md`, branche `feature/chauffage-agenda`.
