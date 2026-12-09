# packages/infrarouge.yaml

## Rôle

L'émetteur infrarouge du module (D064, TODO T05) : une diode branchée sur la carte
envoie à la clim de la pièce les ordres que Home Assistant donne. Le module ne décide
rien : il expose à HA une entité `climate` par protocole infrarouge, et c'est HA (le
blueprint `module.yaml`, l'agenda, une automatisation) qui la commande (P1, D007).

Montage électronique et réglage dans HA : [INFRAROUGE.md](../INFRAROUGE.md).

Sans ce fichier, rien ne change sur l'écran : le module commande toujours une clim
d'une autre intégration par le blueprint (D063).

## Dépendances

- **Utilise :** la substitution `pin_ir` du fichier matériel de la carte (GPIO22 sur
  les cartes ESP32, D064) ; aucun autre fichier du panneau.
- **Inclus par :** `hapanel_jc2432w328c_banc.yaml` seulement, tant que le cahier AE
  n'est pas validé. Une configuration qui l'inclut doit avoir `pin_ir` dans son fichier
  matériel, sinon la compilation échoue.
- **Fournit :** l'émetteur `emetteur_ir` et vingt entités `climate` dans HA. Aucun
  autre fichier ne les lit.

## Bloc par bloc

### Bloc `remote_transmitter`

| Clé | Valeur | Rôle |
|---|---|---|
| `id` | `emetteur_ir` | Émetteur commun à toutes les clims de ce fichier. |
| `pin` | `${pin_ir}` | Broche de la carte, reliée à la base du transistor par 1 kΩ. Au repos, à l'état bas : diode éteinte. |
| `carrier_duty_percent` | `50%` | Rapport cyclique de la porteuse (38 kHz pour la plupart des protocoles), comme l'émetteur séparé `clim-parents` validé avec la clim de banc. |
| `non_blocking` | `true` | La trame part en tâche de fond (RMT de l'ESP32) : la boucle principale, donc l'écran, n'attend pas (G1). Mis explicitement : ESPHome 2026.10 prévient s'il est absent. |

### Bloc `climate`

Une entrée par protocole d'ESPHome compatible ESP-IDF (`heatpumpir`, Arduino seulement,
est exclu : D008). Toutes ont `transmitter_id: emetteur_ir` et
`disabled_by_default: true` : HA les crée **désactivées**, le propriétaire active la
seule qui correspond à sa clim (R15).

| id | Plateforme | Nom dans HA |
|---|---|---|
| `clim_ir_midea` | `midea_ir` | Clim IR Midea |
| `clim_ir_coolix` | `coolix` | Clim IR Coolix |
| `clim_ir_ballu` | `ballu` | Clim IR Ballu |
| `clim_ir_lg` | `climate_ir_lg` | Clim IR LG |
| `clim_ir_daikin` | `daikin` | Clim IR Daikin |
| `clim_ir_daikin_arc` | `daikin_arc` | Clim IR Daikin ARC |
| `clim_ir_daikin_brc` | `daikin_brc` | Clim IR Daikin BRC |
| `clim_ir_delonghi` | `delonghi` | Clim IR Delonghi |
| `clim_ir_emmeti` | `emmeti` | Clim IR Emmeti |
| `clim_ir_fujitsu` | `fujitsu_general` | Clim IR Fujitsu |
| `clim_ir_gree` | `gree`, `model: generic` (modèle obligatoire) | Clim IR Gree |
| `clim_ir_hitachi_344` | `hitachi_ac344` | Clim IR Hitachi 344 |
| `clim_ir_hitachi_424` | `hitachi_ac424` | Clim IR Hitachi 424 |
| `clim_ir_mitsubishi` | `mitsubishi` | Clim IR Mitsubishi |
| `clim_ir_noblex` | `noblex` | Clim IR Noblex |
| `clim_ir_tcl112` | `tcl112` | Clim IR TCL |
| `clim_ir_toshiba` | `toshiba` | Clim IR Toshiba |
| `clim_ir_whirlpool` | `whirlpool` | Clim IR Whirlpool |
| `clim_ir_whynter` | `whynter` | Clim IR Whynter |
| `clim_ir_zhlt01` | `zhlt01` | Clim IR ZHLT01 |

Chaque entité :

- émet une trame complète (mode, consigne, ventilation) à chaque ordre de HA ;
- garde son dernier état en flash et le reprend au démarrage, **sans émettre** (cahier
  AE11) ; l'écriture suit `flash_write_interval` de [base.md](base.md) et n'a lieu qu'à
  un ordre de l'utilisateur (G3) ;
- ne sait pas ce que fait la clim : sans récepteur, son état est le dernier ordre
  envoyé (R14). Aucune entrée n'a de `sensor` : la température de la pièce vient du
  thermomètre choisi dans le blueprint.

## Maintenance

| Pour | Faire |
|---|---|
| Ajouter un protocole | Une entrée de plus, sur le modèle des autres (`id` `clim_ir_…`, nom « Clim IR … », `transmitter_id`, `disabled_by_default`) ; compiler et noter le coût en flash (G6) ; compléter le tableau ci-dessus et celui de [INFRAROUGE.md](../INFRAROUGE.md). |
| Retirer un protocole | Seulement s'il n'est actif sur aucun module : l'entité disparaîtrait de HA et le blueprint perdrait son thermostat (G10). Décision à inscrire. |
| Inclure l'émetteur dans une carte | Ajouter `pin_ir` à son fichier matériel (une broche libre, sortie sur un connecteur, jamais une broche de démarrage), puis `infrarouge: !include packages/infrarouge.yaml` à sa configuration. Pas de GPIO22 sur l'ESP32-S3 (Guition 4,3"). |
| Changer le modèle Gree, Toshiba ou Mitsubishi | Clé `model` de l'entrée (valeurs dans la documentation d'ESPHome) ; un seul modèle par protocole tant qu'il n'y a qu'une entrée. |

**Pièges :**

- Pas de « / » dans un nom d'entité ([09_PIEGES.md](../codex/09_PIEGES.md)).
- Deux entités actives commandent la même diode : HA aurait deux états pour une seule
  clim. N'en activer qu'une.
- Coût mesuré le 9 décembre 2026 au banc de la JC2432W328C : flash +57,8 Ko (+3,1
  points), RAM statique +3 Ko (D064).

**Contrôle après modification :** `.\tools\build.ps1 config -Config
hapanel_jc2432w328c_banc.yaml`, puis `compile` ; sur le module : cahier AE6 à AE11.
