# Émetteur infrarouge d'un module (TODO T05)

**État :** en préparation sur la branche `feature/t05-infrarouge`. Ce guide donne le
montage électronique et ses essais sur table ; le firmware et le réglage dans Home
Assistant viendront après la décision du propriétaire (D064, à rédiger). Rien de ce
guide n'est encore dans `main`.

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
| Q1 | Transistor NPN, boîtier TO-92 | 2N2222A, PN2222A, S8050 ou BC337 | L'ordre des pattes **change d'un modèle à l'autre** : voir « Câblage ». |
| R1 | Résistance | 22 Ω, 1/4 W | Fixe le courant de la diode. |
| R2 | Résistance | 1 kΩ, 1/4 W | Limite le courant pris à la broche de l'ESP32. |
| R3 | Résistance | 10 kΩ, 1/4 W | Garde la diode éteinte tant que l'ESP32 démarre. |
| — | Fils et connecteur | Connecteur de la carte (souvent JST 1,25 mm) | Fils courts : quelques centimètres jusqu'à la diode ; la diode peut être déportée par un fil plus long. |

## Schéma

![Schéma de l'émetteur infrarouge](images/infrarouge_schema.svg)

Le même schéma en texte :

```
 3,3 V ───────────────┐
                      │
                     [R1] 22 Ω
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

- courant de la diode : (3,3 V − 1,35 V de la diode − 0,2 V de Q1) / 22 Ω ≈ **80 mA**
  en crête. L'émission est faite d'éclats à 38 kHz pendant environ 0,1 s par ordre : la
  diode, R1 et Q1 ne chauffent pas ;
- courant de base : (3,3 V − 0,7 V) / 1 kΩ ≈ **2,6 mA**, sans danger pour la broche, et
  assez pour saturer Q1 ;
- R3 tire la base à la masse : pendant le démarrage, la broche flotte un instant, la
  diode ne doit pas s'allumer.

**Portée :** environ 5 m face à la clim. Pour porter plus loin, ne pas baisser R1
sous 18 Ω (diode à 100 mA) ; mieux vaut orienter la diode vers le récepteur de la clim.

## Câblage

1. **Diode :** patte longue (anode) vers R1, patte courte (cathode, côté du méplat)
   vers le collecteur de Q1.
2. **Transistor :** vérifier l'ordre des pattes **dans la fiche technique du modèle
   acheté**, face plate vers soi, pattes en bas :

   | Modèle | Gauche | Milieu | Droite |
   |---|---|---|---|
   | PN2222A, S8050 | E | B | C |
   | BC337 | C | B | E |
   | 2N2222A en boîtier plastique | selon le fabricant : vérifier | | |

   Un transistor monté à l'envers ne casse en général rien, mais la diode ne s'allume
   pas.
3. **R2** entre la broche IR et la base ; **R3** entre la base et GND.
4. **Connecteur :** 3,3 V, GND et la broche IR de la carte. **Jamais de 5 V sur la
   broche IR** : l'ESP32 ne supporte que 3,3 V.

## Broche de la carte

| Carte | Broche | État |
|---|---|---|
| Guition JC2432W328C | **GPIO21, broche d'essai** (propriétaire, 9 décembre 2026) | À vérifier avant de souder (ci-dessous) |
| ESP32-2432S024C | GPIO22, choisie le 3 novembre 2026, sur un connecteur qui porte aussi 3,3 V et GND | Non câblée |
| ESP32-2432S028 | **Pas GPIO21** : c'est le rétroéclairage de cette carte | À choisir |
| Guition JC4827W543 (4,3") | **Pas GPIO21** : ligne de données de l'écran | À choisir |

**GPIO21 sur la JC2432W328C et la S024C :** la fiche de ces cartes la donne comme
ligne d'interruption du tactile (`pin_tactile_int`). Le firmware ne s'en sert pas
(aucune interruption n'arrive, D009), mais la piste peut encore relier la broche à la
puce du tactile. Si c'est le cas, l'ESP32 et la puce du tactile pilotent le même fil
et se contrarient. Avant de souder, faire l'essai AE1 du cahier. Si le doute reste,
prendre une autre broche libre du connecteur (GPIO22 sur les cartes qui la sortent).

La broche est fixée à la compilation, dans le fichier matériel de chaque carte (D041).
Le choix par le blueprint, demandé par le propriétaire, est à trancher dans D064.

## Essais sur table, sans module

Codes AE du [cahier de tests](CAHIER_DE_TESTS.md). Matériel : le montage, une
alimentation 3,3 V (une carte HAPanel alimentée sert de source : prendre 3,3 V et GND
sur son connecteur, **sans** relier la broche IR), un multimètre et un téléphone.

**Voir l'infrarouge :** l'œil ne voit pas 940 nm, mais la caméra d'un téléphone le
montre en général comme une lueur violette. Essayer d'abord avec une télécommande
du téléviseur : si la caméra principale ne montre rien, essayer la caméra avant
(selfie).

1. **AE1, broche GPIO21 libre ?** Module alimenté avec son firmware actuel (qui ne
   se sert pas de GPIO21). Brancher une résistance de 10 kΩ entre GPIO21 et GND sur le
   connecteur, mesurer la tension entre GPIO21 et GND, en touchant aussi l'écran :

   | Tension | Signification | Suite |
   |---|---|---|
   | Proche de 0 V, stable | Rien ne pilote la broche | GPIO21 utilisable |
   | Entre 0,5 et 2,5 V, stable | Résistance de rappel sur la carte | Utilisable ; la diode peut s'allumer un instant au démarrage, sans danger |
   | Proche de 3,3 V, ou qui change au toucher | La puce du tactile pilote la broche | **Ne pas utiliser GPIO21** : prendre une autre broche |
2. **AE2, au repos :** montage alimenté, extrémité libre de R2 en l'air : diode éteinte
   (aucune lueur à la caméra), tension aux bornes de R1 proche de 0 V.
3. **AE3, allumé :** relier l'extrémité libre de R2 au 3,3 V, **10 s au plus** : lueur
   à la caméra, tension aux bornes de R1 entre 1,5 et 2,0 V (70 à 90 mA).
4. **AE4, extinction :** retirer le fil : la diode s'éteint aussitôt.
5. **AE5, échauffement :** juste après AE3, toucher R1 et Q1 : tièdes au plus.

Un essai raté : vérifier le sens de la diode, puis l'ordre des pattes de Q1.

## Suite (firmware, Home Assistant)

Après la décision D064 : émetteur sur la broche de la carte, clim infrarouge exposée à
HA, choix de cette clim dans le blueprint du module, puis retrait de l'émetteur
séparé. Les essais avec le module s'ajouteront au cahier (AE6 et suivants).

Limite connue, traitée plus tard (R14, choix du propriétaire du 9 décembre 2026) : sans
récepteur infrarouge, un réglage fait avec la télécommande d'origine n'est pas vu par
HA ni par le module.
