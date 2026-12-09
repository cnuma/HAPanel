# packages/hardware_jc2432w328c.yaml

## Rôle

La description de la carte Guition JC2432W328C (SKU 10130001) : écran 2,8" de
240 × 320, tactile **capacitif**, module ESP-32S, LED RVB et capteur de lumière en face
avant (D062, TODO T28). Même rôle que [hardware.md](hardware.md) pour l'ESP32-2432S024C :
seul fichier qui nomme une broche ou un bus pour cette carte (G2).

Il déclare **les mêmes `id`** que `hardware.yaml`. Le reste du panneau (pages, LVGL,
veille, LED) les utilise sans savoir quelle carte est montée. Une configuration inclut
un seul fichier matériel : leurs `id` se heurteraient.

**État : à valider au banc** (cahier AC). Puce lue le 8 décembre 2026 : ESP32-D0WD-V3,
révision 3.1, 4 Mo de flash. Le brochage vient de sources publiques concordantes
(D062) ; c'est celui de la S024C, avec l'écran ST7789V de la S028.

## Dépendances

- **Utilise :** rien des autres fichiers.
- **Fournit :** exactement les mêmes `id` que `hardware.yaml` (tableau « Dépendances »
  de [hardware.md](hardware.md)), `bus_i2c_tactile` compris.
- **Inclus par :** `hapanel_jc2432w328c_banc.yaml` et `hapanel_jc2432w328c_public.yaml`
  (D041, D062).

## Différences avec la S024C

| Élément | S024C (`hardware.yaml`) | JC2432W328C (ce fichier) |
|---|---|---|
| Taille de l'écran | 2,4" | 2,8", même définition 240 × 320 |
| Contrôleur de l'écran (`display_model`) | `ILI9341` | `ESP32-2432S028-7789` : ST7789V, modèle ESPHome de la S028 (mêmes CS GPIO15 et DC GPIO2) |
| Puce tactile | CST820 (pilote `cst816`) | CST816 ou CST820 selon les sources ; le pilote `cst816` reconnaît les deux et journalise l'identifiant lu au démarrage |
| Bus de l'écran, rétroéclairage GPIO27, tactile I²C (SDA 33, SCL 32, RST 25, sans interruption), LED 4/16/17, LDR 34 | — | Identiques |

## Bloc par bloc

| Bloc | Clés et `id` | Valeur |
|---|---|---|
| `substitutions` | `display_model` | `ESP32-2432S028-7789` |
| | `pin_spi_clk`, `pin_spi_mosi`, `pin_spi_miso` | `GPIO14`, `GPIO13`, `GPIO12` |
| | `pin_ecran_cs`, `pin_ecran_dc` | `GPIO15`, `GPIO2` |
| | `pin_retroeclairage` | `GPIO27` |
| | `pin_i2c_sda`, `pin_i2c_scl`, `pin_tactile_rst` | `GPIO33`, `GPIO32`, `GPIO25` |
| | `pin_tactile_int` | `GPIO21`, non utilisée (D009) |
| | `pin_led_rouge`, `pin_led_vert`, `pin_led_bleu` | `GPIO4`, `GPIO16`, `GPIO17` |
| | `pin_ldr` | `GPIO34` |
| | `pin_ir` | `GPIO22` : émetteur infrarouge (D064), lu seulement par `infrarouge.yaml` |
| `spi`, `i2c` | `bus_spi_ecran`, `bus_i2c_tactile` | Bus de l'écran et du tactile |
| `output` | `sortie_retroeclairage`, `sortie_led_rouge`, `sortie_led_vert`, `sortie_led_bleu` | PWM `ledc`, LED inversées |
| `sensor` | `ldr_tension` | ADC, 0 dB |
| `light` | `retroeclairage` | Rétroéclairage, interne à l'ESP |
| `display` | `ecran` | `mipi_spi`, 40 MHz |
| `touchscreen` | `tactile` | `cst816`, 20 ms |

Tous les blocs (`substitutions`, `packages`, `esp32`, `spi`, `i2c`, `output`, `sensor`,
`light`, `display`, `touchscreen`) sont ceux de `hardware.yaml`, valeur pour valeur, sauf
`display_model`. Voir [hardware.md](hardware.md) pour le détail ; seuls les points à
vérifier au banc sont repris ici.

| Point | Valeur | À vérifier (cahier AC) |
|---|---|---|
| `display_model` | `ESP32-2432S028-7789` | Couleurs justes (rouge, bleu, blanc) ; sinon ordre des couleurs ou inversion à régler |
| `touchscreen` | `cst816`, sans `transform` | Le toucher tombe sous le doigt aux quatre coins ; sinon `transform` (`swap_xy`, `mirror_x`, `mirror_y`) |
| `pin_tactile_int` | GPIO21, non déclarée | Comme la S024C (D009) : lecture toutes les 20 ms |
| LED RVB | allumée à l'état bas | Couleurs des préréglages (D017) |
| LDR | GPIO34, atténuation 0 dB | La tension monte dans le noir, comme sur la S024C (D023) |
| `esp32.minimum_chip_revision` | `"3.1"` | Puce lue en révision 3.1 : convient |
