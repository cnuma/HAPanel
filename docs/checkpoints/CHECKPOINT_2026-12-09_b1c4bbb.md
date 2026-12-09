# Checkpoint du 9 décembre 2026 — `b1c4bbb`

Chauffage par agenda fusionné dans `main`, branches de travail supprimées, nouvelle
carte Guition JC2432W328C sur `feature/t28-jc2432w328c`. Remplace
`CHECKPOINT_2026-11-30_8bca605.md`.

## État

| Rubrique | Valeur |
|---|---|
| Branche | `feature/t28-jc2432w328c`, `b1c4bbb` (plus ce checkpoint), poussée et vérifiée sur le dépôt distant ; arbre propre |
| `main` | `1d99ba9` : fusion de `feature/chauffage-agenda` le 6 décembre 2026 (T23, T24, T27 ; D058, D061), essais Z14, Z15, Z17 à Z35 reportés avec l'accord du propriétaire. Seule autre branche : celle-ci (`docs/t20-fusion-t19`, `feature/t22-alarmes`, `feature/chauffage-agenda` supprimées) |
| Version | `VERSION` 0.15.0-dev (non publiée) |
| Binaire sur la JC2432W328C | `hapanel_jc2432w328c_public.yaml`, `e965929`, flashé par USB sans effacement le 8 décembre 2026 ; mise en service (point d'accès, ajout à HA, automatisation du module) en cours par le propriétaire |
| Home Assistant | Blueprint chauffage à supprimer puis importer de nouveau par le lien de `main` (sa branche n'existe plus, `CHAUFFAGE.md` § 4) |

## Depuis le checkpoint précédent

| Commit | Contenu |
|---|---|
| `1d99ba9` | Fusion de `feature/chauffage-agenda` dans `main` |
| `e965929` | T28, D062 : `packages/hardware_jc2432w328c.yaml` (brochage de la S024C, écran ST7789V), banc, binaire public, cahier AC ; T29 au TODO |
| `b1c4bbb` | Cahier AC1 à AC4, AC6, AC7 OK |

## Mesures

| Mesure | Valeur |
|---|---|
| Compilation banc JC2432W328C (`e965929`) | OK ; RAM 32,4 %, flash 65,0 % |
| Compilation public JC2432W328C (`e965929`) | OK ; RAM 34,3 %, flash 76,3 % |
| Mémoire libre (G6) | 146,8 Ko au démarrage (banc) ; relevé après quelques minutes : AC9 |
| `verifier_doc_technique.py --verifier`, `git diff --check` | 138 documentés, 0 manquant ; propre |

## Suite

- En cours : T28 (`docs/TODO.md`), AC5, AC8, AC9 une fois le module relié à HA. Si le
  point d'accès n'apparaît pas : réinstaller avec effacement complet.
- T29 : attendre l'essai de reproduction du propriétaire (Boost annulé au bout de 45 s).
- Ensuite : T04, T05, T06.
- Tests qui bloquent la fusion de la branche : AC5, AC8, AC9 (`docs/CAHIER_DE_TESTS.md`,
  partie AC). Publication du binaire (workflow, page d'installation, guides) après le
  banc (D062).
- Nouveaux pièges : journal HA sans attributs, ajouté à `docs/codex/09_PIEGES.md`.

Reprise : `docs/START_HERE.md`, branche `feature/t28-jc2432w328c`.
