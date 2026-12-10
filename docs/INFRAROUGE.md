# Émetteur infrarouge d'un module (TODO T05)

**État :** validé au banc sur la Guition JC2432W328C (essais AE1 à AE13 et AE15 réussis
le 10 décembre 2026, D064), puis ajouté à tous les binaires sur la branche
`feature/t05-infrarouge-public` (essais AE16 à AE20) : pas encore dans les binaires
publiés. Ce guide donne le montage électronique, ses essais sur table, puis le firmware
et le réglage dans Home Assistant.

## À quoi sert ce montage

Une diode infrarouge branchée sur le module lui permet de commander la clim de la
pièce, à la place d'un émetteur séparé (ESP-01). Le module reste un relais de Home
Assistant (choix du propriétaire du 9 décembre 2026, option A) : HA commande la clim,
le module émet l'ordre. L'écran passe toujours par HA, comme pour un radiateur (P1,
D007).

L'infrarouge ne traverse ni mur ni meuble : la diode doit **voir** la clim, à quelques
mètres au plus.

## Matériel

| Repère | Composant | Valeur | Remarque |
|---|---|---|---|
| D1 | Diode émettrice infrarouge, 5 mm | 940 nm, 100 mA en continu (TSAL6200, TSAL6100, SFH 4544 ou diode « IR 940 nm » générique) | **Pas** une diode réceptrice ni une LED visible. Patte longue : anode (+). |
| Q1 | Transistor NPN, boîtier TO-92 | **2N4401** (conseillé), 2N2222A, PN2222A, S8050 ou BC337 ; BC547 possible | L'ordre des pattes **change d'un modèle à l'autre** : voir « Câblage ». BC547 : 100 mA au plus en continu, juste au-dessus des 80 mA du montage ; il convient, avec moins de marge. |
| R1 | Résistance | 33 Ω, 1/4 W (choix du propriétaire, 9 décembre 2026) | Fixe le courant de la diode : environ 50 mA, avec une large marge. 22 Ω pour porter plus loin (environ 80 mA), jamais sous 18 Ω. |
| R2 | Résistance | 1 kΩ, 1/4 W | Limite le courant pris à la broche de l'ESP32. |
| R3 | Résistance | 10 kΩ, 1/4 W | Garde la diode éteinte tant que l'ESP32 démarre. |
| — | Fils et connecteur | Connecteur de la carte (souvent JST 1,25 mm) | Fils courts : quelques centimètres jusqu'à la diode ; la diode peut être déportée par un fil plus long. |

## Schéma

![Schéma de l'émetteur infrarouge](images/infrarouge_schema.svg)

Le même schéma en texte :

```
 3,3 V ───────────────┐
                      │
                     [R1] 33 Ω
                      │
                      ▼  D1, diode IR 940 nm (anode en haut)
                      │
                      │ C
 Broche IR ──[R2]──┬──┤ B   Q1, NPN
            1 kΩ   │  │ E
                 [R3] │
                10 kΩ │
                   │  │
 GND ──────────────┴──┘
```

**Fonctionnement :** quand la broche passe à 3,3 V, un faible courant traverse R2 et
ouvre Q1 ; le courant de la diode passe alors par Q1 vers la masse. La diode n'est
jamais alimentée par la broche elle-même : une broche d'ESP32 ne fournit que quelques
dizaines de milliampères, une diode infrarouge en veut une centaine pour porter loin.

**Calcul :**

- courant de la diode : (3,3 V − 1,35 V de la diode − 0,2 V de Q1) / 33 Ω ≈ **53 mA**
  en crête. L'émission est faite d'éclats à 38 kHz pendant environ 0,1 s par ordre : la
  diode, R1 et Q1 ne chauffent pas ;
- courant de base : (3,3 V − 0,7 V) / 1 kΩ ≈ **2,6 mA**, sans danger pour la broche, et
  assez pour saturer Q1 ;
- R3 tire la base à la masse : pendant le démarrage, la broche flotte un instant, la
  diode ne doit pas s'allumer.

**Portée :** environ 4 m face à la clim avec 33 Ω, environ 5 m avec 22 Ω (80 mA). Ne
pas descendre sous 18 Ω (diode à 100 mA en continu) ; orienter la diode vers le
récepteur de la clim gagne davantage qu'une résistance plus faible.

## Câblage

1. **Diode :** patte longue (anode) vers R1, patte courte (cathode, côté du méplat)
   vers le collecteur de Q1.
2. **Transistor :** vérifier l'ordre des pattes **dans la fiche technique du modèle
   acheté**, face plate vers soi, pattes en bas :

   | Modèle | Gauche | Milieu | Droite |
   |---|---|---|---|
   | 2N4401, PN2222A, S8050 | E | B | C |
   | BC337, BC547 | C | B | E |
   | 2N2222A en boîtier plastique | selon le fabricant : vérifier | | |

   Un transistor monté à l'envers ne casse en général rien, mais la diode ne s'allume
   pas.
3. **R2** entre la broche IR et la base ; **R3** entre la base et GND.
4. **Connecteur :** 3,3 V, GND et la broche IR de la carte. **Jamais de 5 V sur la
   broche IR** : l'ESP32 ne supporte que 3,3 V.

## Broche de la carte

**GPIO22 sur toutes les cartes ESP32** (choix du propriétaire du 9 décembre 2026) :
aucun fichier matériel ne l'utilise, et les cartes de type 2432 la sortent sur un
connecteur qui porte aussi 3,3 V et GND.

| Carte | Broche | État |
|---|---|---|
| Guition JC2432W328C | GPIO22 | Validée (AE1 à AE13, 10 décembre 2026) |
| ESP32-2432S024C | GPIO22, déjà retenue le 3 novembre 2026 | Non câblée ; AE1 sur cette carte avant le montage (AE16) |
| ESP32-2432S028 | GPIO22 | Non câblée ; connecteur à repérer, puis AE1 (AE17) |
| Guition JC4827W543 (4,3") | **GPIO17**, sortie sur un connecteur de la carte (propriétaire, 10 décembre 2026) ; GPIO18 en repli. L'ESP32-S3 n'a pas de GPIO22 | Non câblée ; AE1 sur GPIO17 avant le montage (AE18) |

Sur la 4,3", la mesure AE1 se fait sur GPIO17 au lieu de GPIO22. Si GPIO17 est pilotée
(proche de 3,3 V), me le signaler : le binaire passera sur GPIO18.

La broche est fixée à la compilation, dans le fichier matériel de chaque carte
(substitution `pin_ir`, D041, D064) : le blueprint ne la choisit pas.

**Ne pas prendre GPIO21 :** interruption du tactile sur la S024C et la JC2432W328C,
rétroéclairage sur la S028, ligne de l'écran sur la 4,3".

## Essais sur table, sans module

Codes AE du [cahier de tests](CAHIER_DE_TESTS.md). Matériel : le montage, une
alimentation 3,3 V (une carte HAPanel alimentée sert de source : prendre 3,3 V et GND
sur son connecteur, **sans** relier la broche IR), un multimètre et un téléphone.

**Voir l'infrarouge :** l'œil ne voit pas 940 nm, mais la caméra d'un téléphone le
montre en général comme une lueur violette. Essayer d'abord avec une télécommande
du téléviseur : si la caméra principale ne montre rien, essayer la caméra avant
(selfie).

1. **AE1, GPIO22 libre ?** Module alimenté avec son firmware actuel (qui ne se sert
   pas de GPIO22). Brancher une résistance de 10 kΩ entre GPIO22 et GND sur le
   connecteur, mesurer la tension entre GPIO22 et GND :

   | Tension | Signification | Suite |
   |---|---|---|
   | Proche de 0 V | Rien ne pilote la broche | GPIO22 utilisable |
   | Entre 0,5 et 2,5 V | Résistance de rappel sur la carte | Utilisable ; la diode peut s'allumer un instant au démarrage, sans danger |
   | Proche de 3,3 V | Quelque chose pilote la broche | Ne pas brancher : me le signaler |

2. **AE2, au repos :** montage alimenté, extrémité libre de R2 en l'air : diode éteinte
   (aucune lueur à la caméra), tension aux bornes de R1 proche de 0 V.
3. **AE3, allumé :** relier l'extrémité libre de R2 au 3,3 V, **10 s au plus** : lueur
   à la caméra, tension aux bornes de R1 entre 1,5 et 2,0 V (45 à 60 mA avec 33 Ω ; 70 à 90 mA avec
   22 Ω).
4. **AE4, extinction :** retirer le fil : la diode s'éteint aussitôt.
5. **AE5, échauffement :** juste après AE3, toucher R1 et Q1 : tièdes au plus.

Un essai raté : vérifier le sens de la diode, puis l'ordre des pattes de Q1.

## Firmware

Le package `packages/infrarouge.yaml` (D064) déclare l'émetteur sur `pin_ir` et une clim
par protocole infrarouge d'ESPHome, **toutes désactivées** dans Home Assistant :

| Entité dans HA | Pour les clims |
|---|---|
| Clim IR Midea | Midea et les nombreuses marques qui en reprennent la télécommande |
| Clim IR Coolix | Télécommandes « Coolix » (Midea, Kaysun, Electrolux, Beko…) |
| Clim IR Ballu, Delonghi, Emmeti, Fujitsu, Gree, LG, Mitsubishi, Noblex, TCL, Toshiba, Whirlpool, Whynter, ZHLT01 | La marque du nom |
| Clim IR Daikin, Daikin ARC, Daikin BRC | Daikin, selon le modèle de télécommande |
| Clim IR Hitachi 344, Hitachi 424 | Hitachi, selon le modèle de télécommande |

Toutes émettent par la même diode ; seule celle qui est activée et commandée émet.

`packages/application.yaml` l'inclut : toutes les configurations le contiennent, binaires
publics compris, avec la broche de leur carte. Un module sans montage a les mêmes 20
entités désactivées ; tant qu'aucune n'est activée, la broche reste à l'état bas.

Une fois publié, le binaire arrive par la mise à jour habituelle de Home Assistant.
Avant, au banc : premier téléversement **par USB**, car le binaire public déjà installé
n'accepte pas d'OTA depuis un PC. Après le flash, débrancher puis rebrancher le module
avant de juger l'écran et le toucher ([05_BUILD_AND_TEST.md](codex/05_BUILD_AND_TEST.md)).

```powershell
.\.venv\Scripts\Activate.ps1
.\tools\build.ps1 run -Config hapanel_jc2432w328c_banc.yaml -Device <PORT_COM>
```

Si Home Assistant signale ensuite que le module demande une autre clé : **Paramètres ›
Appareils et services › ESPHome**, le module, **Reconfigurer**, et saisir la clé de
`secrets.yaml`.

## Réglage dans Home Assistant

1. **Activer la clim de votre protocole.** Les 20 entités « Clim IR … » arrivent
   désactivées. Deux façons d'en activer une :
   - **Depuis la page du module :** **Paramètres › Appareils et services**, ouvrir
     **ESPHome**, puis l'appareil du module (par exemple **HAPanel a0ce48**). Dans la
     carte **Contrôles**, cliquer tout en bas sur la ligne « **+20 entités
     désactivées** ». Cliquer sur « Clim IR Midea » (ou celle de votre marque), puis
     sur la **roue dentée** en haut à droite de la fenêtre ; activer l'interrupteur
     **Activé**, puis **Mettre à jour**.
   - **Depuis la liste des entités :** **Paramètres › Appareils et services**, onglet
     **Entités** ; dans les filtres, afficher les entités désactivées ; rechercher
     « Clim IR Midea », cocher sa ligne, puis **Activer la sélection**.

   HA prévient que l'activation prend 30 s environ : attendre, puis recharger la page.
   La clim apparaît dans **Contrôles**.
2. **L'essayer seule :** ouvrir l'entité, choisir **Froid** et 24 °C. La diode émet (lueur
   à la caméra du téléphone) et la clim répond par son bip. Sans réponse : rapprocher
   le module ou orienter la diode ; toujours rien, désactiver l'entité et essayer un
   autre protocole (Coolix pour une clim de type Midea).
3. **La donner au module :** ouvrir l'automatisation du module (blueprint **HAPanel —
   module**, [CONFIGURATION.md](CONFIGURATION.md) § 3), champ **Thermostat** : la clim
   infrarouge du module ; **Type d'appareil : Clim** ; **Enregistrer**. L'accueil du
   module affiche Arrêt / Chaud / Froid.
4. **L'agenda de la pièce**, s'il commande cette clim ([CHAUFFAGE.md](CHAUFFAGE.md)) :
   ouvrir son automatisation et remplacer l'ancienne clim par la clim infrarouge du
   module.
5. **Retirer l'ancien émetteur** une fois tout validé (cahier AE) : débrancher l'ESP-01
   et supprimer son appareil dans HA. Deux émetteurs commandés par deux entités
   différentes donneraient deux états différents dans HA.

Une seule clim infrarouge active par module : laisser les autres désactivées (R15).

Limite connue, traitée plus tard (R14, choix du propriétaire du 9 décembre 2026) : sans
récepteur infrarouge, un réglage fait avec la télécommande d'origine n'est pas vu par
HA ni par le module. Ne plus se servir de la télécommande d'origine.

## Essais avec le module

Codes AE6 et suivants du [cahier de tests](CAHIER_DE_TESTS.md), après AE1 à AE5 et le
câblage du montage sur GPIO22.
