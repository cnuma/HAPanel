# Cahier de tests — HAPanel

Tous les tests lancés et pas encore confirmés, en un seul endroit, pour n'en oublier
aucun. Chaque ligne se coche **OK** ou **KO** ; en cas de KO, noter ce qui a été vu
(et l'heure, pour retrouver les journaux).

- **Module :** `hapanel-a85bfc`, binaire de banc `0.7.0-dev (7642307)`, branche
  `feature/barre-etat` (fusionnée dans `main` le 4 novembre 2026), flashé le 4 novembre 2026. Vérifier l'entité « Version » sur la page de l'appareil avant de
  commencer.
- **Ordre :** d'abord les tests qui bloquent une fusion (colonne « Bloque la fusion
  de ») ; les autres se font quand l'occasion se présente.
- **Codes (G13) :** une lettre par fonction, puis un numéro. Un code n'est jamais
  réattribué : un test retiré est barré, un test ajouté prend le numéro suivant.
- **Colonne « Bloque la fusion de » (G13) :** la branche que ce test doit valider
  avant sa fusion dans `main` ; « (fusionnée) » une fois fusionnée ; « — » si le
  test ne bloque aucune fusion.
- **Rapport :** donner les numéros KO (par exemple « A7 KO : … ») ; les tests non faits
  restent vides.

## Résultats

| Date | Binaire | Partie | Résultat | Suite |
|---|---|---|---|---|
| 10 décembre 2026 | Banc `hapanel_jc2432w328c_banc.yaml`, `9a1e77d` (couvre `1864e67`), Guition JC2432W328C par USB | AE | **AE6 à AE13 et AE15 OK** (propriétaire) : 20 entités « Clim IR … » désactivées ; « Clim IR Midea » commande la clim depuis HA et depuis le module (thermostat du blueprint, Type Clim) ; aucune émission au redémarrage ; portée 3 m environ à la place définitive ; 132 Ko libres et 80 Ko de plus grand bloc après 10 min ; aucune émission au démarrage ; clim commandée sans l'ESP-01. Journal série de AE6 lu par l'agent | Fusion de `feature/t05-infrarouge` dans `main` (accord du propriétaire) ; AE14 (agenda) ; binaires publics ESP32 (D064) |
| 9 décembre 2026 | Public `hapanel_jc2432w328c_public.yaml`, `a8adf08`, Guition JC2432W328C (firmware sans infrarouge) | AE | **AE1 OK** (propriétaire) : GPIO22 libre, utilisable pour l'émetteur. **AE2 à AE5 OK** (propriétaire) : montage sur table, R1 33 Ω, transistor 2N4401 | Câblage sur GPIO22, puis firmware de banc par USB (AE6) |
| 9 décembre 2026 | Release `v0.15.0` (`eb17fad`), vérifiée par l'agent | Publication | Tâches « publier » et « page » réussies ; Release « Latest », 12 fichiers ; les quatre manifestes en 0.15.0 avec la ligne de nouveautés (`manifest-jc4827w543.json` en ESP32-S3, les autres en ESP32) ; page d'installation en 0.15.0 avec la JC2432W328C | Mise à jour des modules par HA (détection à 3 h) ; AC10, AD13 |
| 9 décembre 2026 | Public `hapanel_jc2432w328c_public.yaml`, `a8adf08`, Guition JC2432W328C reliée à HA, clim de la chambre de Charlotte (infrarouge) | AD | **AD1 à AD11, AD14 OK** (propriétaire) ; mémoire libre 132 Ko, plus grand bloc 76 Ko : tous les tests qui bloquent la fusion de `feature/t30-clim-module` sont OK | Fusion dans `main` (accord du propriétaire) ; AD12 (agenda), AD13 (radiateur après publication) |
| 9 décembre 2026 | Public `hapanel_jc2432w328c_public.yaml`, `e965929`, Guition JC2432W328C reliée à HA | AC | **AC5, AC8, AC9 OK** (propriétaire) : tous les tests qui bloquent la fusion de `feature/t28-jc2432w328c` sont OK | Fusion dans `main` (accord du propriétaire) ; publication du binaire, puis AC10 |
| 8 décembre 2026 | Banc `hapanel_jc2432w328c_banc.yaml`, `e965929`, Guition JC2432W328C | AC | **AC1 à AC4, AC6, AC7 OK** (propriétaire et journal) ; mémoire libre au démarrage 146,8 Ko | AC5 (module relié à HA), AC8, AC9 ; AC10 à la publication |
| 6 décembre 2026 | Fusion de `feature/chauffage-agenda` dans `main` | Z | **Z14, Z15, Z17 à Z35 reportés** (accord du propriétaire) : fusion demandée avant les essais | Essais à faire depuis `main`, blueprint importé de nouveau par le lien de `main` (`CHAUFFAGE.md` § 4) |
| 25 novembre 2026 | Branche `feature/chauffage-agenda` | Z | **Z16 sans objet** (accord du propriétaire) : plus aucun module sur Versatile Thermostat depuis sa désinstallation (Z13) | Restent Z14, Z15, Z17 à Z35 |
| 25 novembre 2026 | Blueprint `chauffage/agenda_piece.yaml` et `module.yaml` de la branche `feature/chauffage-agenda` | Z | **Z5 à Z12 OK** (propriétaire). **Z13 OK** (propriétaire) : Versatile Thermostat désinstallé (guide § 5), avant la fusion | Restent Z14 à Z25 (Z17 à Z25 : présence, T24, blueprint à réimporter) |
| 23 novembre 2026 | Blueprint `chauffage/agenda_piece.yaml`, salle de bain (deuxième pièce) | Z | **Anomalie** (propriétaire) : l'automatisation de la salle de bain « ne veut pas se déclencher » | **Close, sans défaut** : le propriétaire signale que son test n'était pas bon et que tout fonctionne. Rappel : l'ajout d'un événement ne déclenche l'automatisation que s'il devient le prochain du calendrier (effet de bord, sans conséquence) ; seuls le début et la fin comptent |
| 23 novembre 2026 | Blueprint `chauffage/agenda_piece.yaml` (`78b682c`), salle de douche | Z | **Z2 et Z3 OK** (propriétaire) : après réimport, préréglage Activité (23 °C) saisi, événement « Boost » : le radiateur s'est lancé. **Z4 OK** : fin de l'événement avancée à 21 h 32, radiateur coupé à l'heure | Z5 à Z12 à faire ; guide : mot-clé au début du titre |
| 23 novembre 2026 | Blueprint `chauffage/agenda_piece.yaml` (`e58c7dc`), une pièce | Z | **Z1 OK** (automatisation créée). **Z3 KO** (propriétaire) : le préréglage Boost ne s'est pas appliqué | Cause établie (captures) : événement « boost » reconnu, thermostat en `heat`, mais `preset_modes` = `none, away, comfort, eco, sleep` ; trace : branche du journal (préréglage inconnu). Le thermostat générique de HA n'a pas de préréglage `boost` (erreur du guide) : Boost porté par `activity` (blueprint, guide, D058). Z2 et Z3 à refaire après saisie de la température Activité |
| 24 novembre 2026 | Release `v0.14.0` (`30f932d`), fichier `factory` de la 4,3", écrit par l'agent par USB à 0x0 sans effacement (Wi-Fi et clé gardés, NVS à 0x390000) | Mise à jour | Avant : `0.13.0-dev`, journal « version d'essai : pas de recherche automatique » (D055), mise à jour par le Wi-Fi non détectée selon le propriétaire ; après : « recherche du demarrage », liaison HA reçue | Débrancher puis rebrancher ; Y15 et Y16 sur la 4,3" |
| 22 novembre 2026 | Release `v0.14.0` (`30f932d`), vérifiée par l'agent | Publication | Tâches « publier » et « page » réussies ; Release « Latest », 9 fichiers ; `manifest.json` en 0.14.0 avec la ligne de nouveautés | Mise à jour des autres modules par HA ; Y13 à la prochaine publication (module en 0.14.0 avec une mise à jour en attente) |
| 22 novembre 2026 | `0.14.0-dev (85cef6d)`, public S024C, cuisine, par USB | Y | Détails de la page Alarmes en blanc (photo précédente prise avant le redémarrage). Alarmes réelles vues : extérieur indisponible (identifiant d'entité changé par ZHA), thermostat en sécurité ; acquittement OK | Publication `v0.14.0` demandée par le propriétaire ; Y1, Y5 à Y9, Y11, Y12, Y16 reportés aux modules mis à jour ; Y13 et Y15 à la mise à jour |
| 22 novembre 2026 | `0.14.0-dev (c53307c)`, public S024C, cuisine, par USB puis coupure | Y | **Y14 OK** (propriétaire) : version, SHA et disposition d'À propos. Alarmes réelles du jour (extérieur indisponible, thermostat en sécurité) acquittées au journal. **Remarque :** texte complémentaire de la page Alarmes peu lisible, gris sur noir | Cause : le conteneur de la liste n'hérite pas du texte blanc des pages ; corrigé (`e30a8b7`, détails en blanc), réécrit par USB. Suite de la partie Y sur `e30a8b7` |
| 11 novembre 2026 | Release `v0.13.0` (`1500d0c`), vérifiée par l'agent | Publication | Tâches « publier » et « page » réussies ; Release « Latest », 9 fichiers ; `manifest-jc4827w543.json` en `ESP32-S3`, les deux autres en `ESP32`, version 0.13.0 et résumé de `NOUVEAUTES.md` dans les trois ; page d'installation en 0.13.0 | X10, O15, O17 à la mise à jour des modules (propriétaire) ; W2, W4 à la prochaine étiquette `-dev` |
| 11 novembre 2026 | `0.13.0-dev (6405191)`, Guition 4,3" (binaire public de la carte), par USB ; blueprint de la branche | X | **X1 à X9, X11 à X13 OK** (propriétaire) | X10 à la publication ; essai fait sur la 4,3" et non sur une S024C |
| 9 novembre 2026 | `0.11.0-dev (807f372)`, module de la cuisine, par USB | O | OK : O1, O2, O4 à O7, O12 ; O3 sans retour | Demandes du propriétaire : bouton violet (O13), descriptif dans la confirmation (O14, `NOUVEAUTES.md`). Module revenu sur `0.10.0 (99a9a10)` par O7 |
| 9 novembre 2026 | `0.11.0-dev (e1407a4)`, module de la cuisine | O3, O13, O14 | **OK** (propriétaire) | — |
| 9 novembre 2026 | `0.11.0-dev (d06100e)`, Guition 4,3", par USB | Q1 à Q4 | Q1 partiel, **Q2 et Q3 KO** (image et toucher à 180° après coupure ; couleurs inversées avant coupure, piège de l'écran sans remise à zéro), Q4 OK (point d'accès instable) | Rotation 270 et axes du GT911 inversés ; Q2, Q3 à refaire après coupure |
| 9 novembre 2026 | `0.11.0-dev (a3e2065)`, Guition 4,3", par USB puis coupure | Q2, Q3, Q5 à Q9 | **OK** (propriétaire) | Remarque : les pages n'occupent qu'environ 60 % de la dalle (attendu en portrait provisoire, D049) ; pages pour la grande dalle : T04 |
| 9 novembre 2026 | Release `v0.11.0`, les quatre modules (cuisine, séjour, salle de bain, 4,3"), par HA | O15, Q10 à Q12 | **Q10 à Q12 OK** par HA (en 0.10.0, pas de tuile à l'écran) ; O15 non fait | Cuisine : tactile muet après la mise à jour, revenu après un redémarrage (T17). Installation depuis l'écran (O15, Q10, Q12) à la prochaine Release |
| 3 novembre 2026 | `6ec8bc4` | A | OK, sauf texte gris sombre sur noir, illisible | Corrigé (`5134e69`) : texte blanc ; à revoir après flash |
| 3 novembre 2026 | `6ec8bc4` | B | OK, même défaut de couleur | Idem |
| 3 novembre 2026 | `6ec8bc4` | C | KO : « pas de menu de réglage sur le module » | À préciser : les réglages D027 sont sur la page de l'appareil dans HA, pas sur l'écran du module |
| 3 novembre 2026 | `6ec8bc4` | D | OK | |
| 3 novembre 2026 | `6ec8bc4` | E | KO, sans détail | Numéros et constats à préciser |
| 3 novembre 2026 | `d67b9c0` | A1 | Couleur OK ; accent de « écran » absent du pied de page | Corrigé (`bade90a`) : police du projet sur tout le message |
| 3 novembre 2026 | `dec159c` | A1 | OK : **A et B validés**, fusion dans `main` | |
| 3 novembre 2026 | `dec159c` | E | KO : aucune variation de la LED ni de l'écran | Journaux à 22 h 30 : `LDR 1.094 V` fixe, plafond de l'ADC en `0db` (relevés du 31 octobre : 0,075 à 0,26 V). Mesure saturée, donc obscurité toujours maximale. Diagnostic : éclairer la LDR à la lampe pendant la lecture des journaux |
| 3 novembre 2026 | `bc6f66e` | H | Page Réglages OK, tactile bien plus réactif, luminosité suit la pièce mais trop lentement ; tuile Accueil du Menu en doublon ; interrupteur à l'arrêt gris confondu avec « grisé = imposé » et peu lisible ; « Alerte LED » bloquée | Corrigé (`20dda6e`) : tuile retirée, cadenas, interrupteur sur fond sombre, LDR moyennée sur 5 s. « Alerte LED » était imposée par l'automatisation (`led_alerte on` dans les journaux) : la mettre sur « Ne pas imposer » |
| 4 novembre 2026 | `20dda6e` | C, E, G, H | OK : C1, C6, C7 ; **E1 à E7** (E levé) ; G3 ; H1 à H9, H15 | Restent : C2 à C5, F, G1, G2, G4, H10 à H14 |
| 4 novembre 2026 | `20dda6e` | P | OK : P1, P2, P4, P5 | P3 (liste « Messages uniques ») non rapporté |
| 4 novembre 2026 | `20dda6e` | A | OK : A1 à A5, cochés un à un (A et B validés en bloc le 3 novembre) | A6 à A13 non rapportés un à un |
| 4 novembre 2026 | `20dda6e` | B | OK : B1, B2. B3 : l'écran se rallume (l'automatisation a bien envoyé) mais le texte est le même qu'en B1 | Tirage au hasard parmi 7 à 10 messages selon l'heure : une répétition est possible (environ 1 fois sur 9). À refaire 3 fois en notant les textes ; toujours le même : message unique non coché (P3) ou défaut du tirage, voir la trace |
| 4 novembre 2026 | `420fdbe` | H | OK : H16 à H19 (disquette). Interfaces non uniformes : barre du haut sur l'Accueil seulement, titres différents d'une page à l'autre ; la disquette verte s'affiche par-dessus le contenu de la page quand on change vite de page | Proposition du propriétaire : barre d'état commune (titre, Wi-Fi, HA, disquette) ; TODO rang 2 |
| 4 novembre 2026 | `7642307` | I | **I12 OK** : partie I validée | **Fusion de `feature/barre-etat` dans `main`**, accord du propriétaire |
| 4 novembre 2026 | `c95f6b8` | I | **I1 à I11 OK**. ☰ « un peu capricieux à attraper », trop petit | Zone tactile agrandie : bouton de toute la hauteur de la barre, 48 px de large, plus 6 px autour (I12) |
| 4 novembre 2026 | `8d21d4e` | I | **I11 OK** : « plus de point blanc, plus de ligne blanche » | Diagnostic provisoire retiré du binaire de banc |
| 5 novembre 2026 | `67a2674` (public, `v0.8.0-dev.1`) | J | **J1 à J3 OK** : Release publiée par GitHub Actions en 2 min 35 ; carte neuve installée par web.esphome.io, Wi-Fi par Improv, adoption sans clé demandée. L'accueil affiche « Séjour » alors que le blueprint vise la cuisine (calendrier correct) | « Séjour » était écrit dans le firmware : clé `piece` envoyée par le blueprint (D040), à tester avec `v0.8.0-dev.2` (J6, J12, J13) |
| 5 novembre 2026 | `v0.8.0-dev.1`, puis local `0.8.0-dev.3-usb` | J6 | **J6 KO avec dev.1** : entité Firmware « À jour », versions vides ; au démarrage « HTTP_CLIENT: Out of buffer » puis « Failed to fetch manifest » ; « Mettre à jour l'entité » de HA ne relance pas la vérification | `buffer_size_tx: 2048` ; binaire local flashé par USB : démarrage sans erreur. Publication `v0.8.0-dev.3`, J6 à refaire |
| 7 novembre 2026 | `v0.8.1` (Release), module de la cuisine | J10, J14 | **J14** : accueil de la cuisine rétabli après choix du module dans « Panneau » ; blueprint réimporté depuis `main`. **J10 clôturé sans essai** par le propriétaire (point mineur) : la fermeture du point d'accès après 15 min reste non vérifiée sur le module | **Fusion de `docs/guide-installation` dans `main`**, accord du propriétaire |
| 7 novembre 2026 | `v0.8.1` (Release), module de la cuisine | J9, J14 | **J9 OK** : le module rejoint le Wi-Fi saisi depuis le téléphone. **J14 OK** : sans suppression préalable, HA propose de réassocier le module en prévenant que la connexion ne sera plus chiffrée (clé effacée par l'écriture) ; non accepté : appareil supprimé, module de nouveau dans « Découvertes », ajouté comme une première association | Piège ajouté au 09 ; `DEPLOIEMENT_PUBLIC.md` § 5 et dépannage de `CONFIGURATION.md` : refuser, supprimer puis rajouter l'appareil, le choisir de nouveau dans « Panneau ». Section « Remplacer le logiciel » retirée du guide : seul le propriétaire avait un module compilé sur son ordinateur. Accueil à confirmer après réassociation de l'automatisation (captures 16, 17). J10 reporté à une prochaine séance (propriétaire) |
| 7 novembre 2026 | `v0.8.1` (Release), module de la cuisine | J9, J14 | **Seconde passe, sans rien supprimer dans HA** : écriture par web.esphome.io, « Chip erase completed » puis « Installation finie » ; Wi-Fi par un iPhone : réseau `hapanel-583c28` sans mot de passe, page « Wi-Fi captif » ouverte seule, liste des réseaux, SSID et mot de passe, **Save** : « Saved. Connecting... » (6 h 43) | J9 : connexion du module au Wi-Fi à confirmer. J14 : comportement de HA à noter. J10 non fait (Wi-Fi saisi avant les 15 min). Captures 06, 07, 11, 12 dans le guide (noms des réseaux masqués) |
| 7 novembre 2026 | `v0.8.1` (Release), module de la cuisine | J14 | **Première passe, appareil supprimé d'abord dans HA par le propriétaire** : `hapanel-factory.bin` (empreinte de la Release vérifiée) écrit par web.esphome.io, Edge (petite flèche « Installer », fenêtre « Choisir un fichier », aucune case d'effacement) ; Wi-Fi saisi après l'écriture dans « Configure Wi-Fi » (« Provisioned! », version 0.8.1). HA : module dans « Découvertes », **aucune clé demandée**, nom de l'ancien appareil repris tout seul, pièce choisie à la main. L'accueil ne s'affiche pas correctement : l'automatisation désigne encore l'appareil supprimé | Réassocier « Panneau » dans l'automatisation (captures 16, 17). J14 à refaire **sans supprimer l'appareil dans HA**, avec la reprise de J10 puis J9 (module de nouveau effacé, Wi-Fi par le téléphone). Captures 03 à 05, 08, 09, 13 à 15 dans le guide |
| 6 novembre 2026 | `v0.8.1-dev.1` (`e1ed3f8`) | H20 | Accord du propriétaire | **Fusion de `fix/intensite-ecran-demarrage` dans `main`**, publication `v0.8.1` |
| 6 novembre 2026 | `v0.8.1-dev.1` (`e1ed3f8`), mise à jour depuis HA | H20 | **H20 OK** : réglage appliqué dès la fin du démarrage | Mise à jour depuis HA en deux temps : HA proposait encore `0.8.0`, vue à la dernière vérification du module ; installée sans erreur (manifeste lié à son étiquette), puis `0.8.1-dev.1` proposée au redémarrage. Piège ajouté au 09 et procédure (`DEPLOIEMENT_PUBLIC.md` § 4). Fusion de `fix/intensite-ecran-demarrage` à soumettre au propriétaire |
| 6 novembre 2026 | `0.8.0` et antérieurs | H | **KO, constaté par le propriétaire** : après un redémarrage, « Intensité écran » est conservée dans les réglages, mais l'écran reste à 100 % ou presque ; le réglage ne s'applique qu'après une mise en veille. H10 vérifiait la valeur, pas son effet | Cause : « Intensité écran » est restaurée avant le rétroéclairage, dont le démarrage à 100 % (`ALWAYS_ON`) écrase le réglage ; l'intervalle de la LDR ne corrige pas, sa valeur étant déjà jugée appliquée. Corrigé sur `fix/intensite-ecran-demarrage` ; test H20 |
| 5 novembre 2026 | `0.8.0-dev.3-usb` → `v0.8.0-dev.4-wifi` (`670e30e`) | J6, J7, J8 | **J6 OK** : HA juge `0.8.0-dev.3-usb` et `0.8.0-dev.3` incomparables (« À jour », `update.install` refusé) ; avec `0.8.0-dev.4-wifi`, « Mise à jour disponible », **Mettre à jour** : téléchargement par Wi-Fi depuis GitHub en 16 s, « Update complete », redémarrage, Wi-Fi et HA retrouvés sans rien ressaisir, À propos en `0.8.0-dev.4-wifi`. Aucune erreur au journal. Accueil « Intérieur » : blueprint de `main`, sans la clé `piece` | Versions sans suffixe (§ 1 de `DEPLOIEMENT_PUBLIC.md`). Le binaire est lu par `releases/latest/…` : une Release publiée entre la vérification et l'installation ferait échouer le MD5 (sans dégât) ; lien vers l'étiquette dans le manifeste, corrigé dans `publication.yml` (effet à la prochaine Release). J7 et J8 OK, constatés par le propriétaire |
| 5 novembre 2026 | `v0.8.0-dev.4-wifi`, blueprint de la branche | J12 | **J12 OK** : blueprint importé depuis la branche, « Nom de la pièce » vide : l'accueil affiche « Cuisine » | — |
| 5 novembre 2026 | `v0.8.0-dev.4-wifi` | J4, J5, J11, J13 | **OK** : clé enregistrée dans le module et dans HA, gardée après la mise à jour ; coupure d'alimentation sans rien ressaisir ; nom long coupé proprement ; depuis le PC, port de l'OTA (3232) fermé, API (6053) ouverte | J9, J10 et J14 reportés au guide d'installation, qui passera par ces écrans |
| 4 novembre 2026 | `4091687` | I | Titres visibles. Ligne du haut **bien plus fréquente à 20 MHz**, pas sur toute la largeur ; point du milieu qui clignote quand le bouton maison est affiché ; ligne au passage du Menu à une autre page | Diagnostic au banc : à l'écran immobile, aucun envoi de LVGL, donc pas un dessin du programme. Idée du propriétaire retenue : la dernière rangée de pixels réapparaît sur la première (le point est dans l'axe du bouton maison ; la ligne vient avec le redessin complet, dont le dernier morceau va jusqu'à la rangée 319). 40 MHz rétabli ; barre du haut et barre du bas décalées de 2 px des bords (I11 à refaire) |
| 4 novembre 2026 | `a3a8864` | I | Vidéo : **titre de la page absent** de la barre ; ligne claire fugace sur la première ligne de l'écran (une image, environ toutes les 4 s) et point fixe en haut au milieu | Titre : la couche commune n'hérite pas du texte blanc des pages, texte sombre sur gris ; corrigé (couleur sur la barre). Ligne : hypothèse d'écriture parasite sur le bus de l'écran, essai à 20 MHz au lieu de 40 (I11) |
| 4 novembre 2026 | `2f00f00` | I | Premier aperçu : fond bleu autour du ☰ disgracieux, ☰ préféré à gauche avant le titre ; **ligne blanche qui clignote en haut de l'écran** | Corrigé (`a3a8864`) : ☰ à gauche, sans fond. Ligne blanche : à décrire (quand, quelle page, toute la largeur ?) |
| 4 novembre 2026 | `420fdbe` | C, H | OK : C2, H10 à H14 | **Fusion de `feature/reglages-ecran` dans `main`**, accord du propriétaire |
| 4 novembre 2026 | `20dda6e` | A, C | OK : A13, C3, C5 ; C4 sauf redémarrage. **KO : C2**, réglages LED et écran perdus au redémarrage | Cause : ESPHome n'écrit la flash que toutes les 60 s, une coupure avant perd le réglage. Corrigé (D034) : écriture sous 5 s ; C2 à refaire après flash, en attendant 10 s avant de couper |

| Partie | Sujet | Bloque la fusion de |
|---|---|---|
| A | Message d'accueil, côté module (D028) | `feature/message-accueil` (fusionnée) |
| B | Message d'accueil, côté blueprint (D028) ; réglé dans le blueprint du module (D042, B10 à B19) | `feature/message-accueil` (fusionnée) ; B10 à B19 : `feature/accueil-blueprint-module` (fusionnée) |
| C | Réglages de la LED par module (D027) et bouton Accueil (D025) | `feature/reglages-ecran` (fusionnée ; C2 seulement) |
| D | Icônes et couleurs des scénarios (D026) | — |
| E | LED selon la lumière (D018) et rétroéclairage (D023) | — |
| F | Cas d'erreur jamais confirmés séparément | — |
| G | Cas qui demandent une date particulière | — |
| H | Page Réglages (D031), menu (D025 révisée), tactile (D009 révisée) ; intensité écran au démarrage (H20) | `feature/reglages-ecran` (fusionnée) ; H20 : `fix/intensite-ecran-demarrage` (fusionnée) |
| I | Barre d'état commune et navigation (D036, D025 révisée) | `feature/barre-etat` (fusionnée) |
| J | Déploiement public (D039) ; guide d'installation (J9, J10, J14) | `feature/poc-deploiement` (fusionnée) ; J9, J10, J14 : `docs/guide-installation` (fusionnée) |
| L | Mise à jour signalée par la barre d'état et la LED (D045) | `feature/maj-icone` (fusionnée) ; L11 sur la Release `v0.10.0` |
| M | Adresse IP sur la page À propos | `feature/maj-icone` (fusionnée) |
| R | Documentation publique sans élément personnel (D052) | `docs/t02-projet-publiable` (fusionnée) |
| S | Page d'installation par carte (D044) | `feature/page-installation` (fusionnée) ; S5, S6, S8 à la publication |
| Y | Alarmes et thermostat en sécurité (D057, T22, T21) | `feature/t22-alarmes` (Y1 à Y12, Y14, Y16) ; Y13 à la publication ; Y15 sur la 4,3" |
| AA | Commandes protégées des touchers fantômes (D059, T25) | `feature/t25-tactile` (fusionnée) ; AA8, AA11 et la S024C non faits |
| AB | Verrouillage enfants à deux choix dans le blueprint (D060, T26) | `feature/t25-tactile` (fusionnée) |
| 7 novembre 2026 | `9b78597` (S028, USB) | K1, K2, K3 | Écran et couleurs OK (contrôleur ST7789V, sans inversion) ; tactile : x brut décroît de gauche à droite (3605 à 449), y de 419 à 3662. Premier téléversement impossible avec le premier câble USB-C (aucune donnée reçue) ; OK avec un autre câble | Calibrage et `mirror_x` reportés ; K4 sur le binaire suivant |
| 7 novembre 2026 | `174aa99` (S028, USB) | K4 à K11 | Tout OK ; K5 : glissière Éteint / Chauffage capricieuse au doigt sur dalle résistive, boutons fiables. Mémoire libre 153 Ko, plus grand bloc 96 Ko. Remarque du propriétaire : avoir à configurer le blueprint du message d'accueil en plus de celui du module n'est pas pratique (TODO rang 1) | **Partie K validée**, fusion dans `main` (accord du propriétaire) ; glissière : TODO T04 |
| 7 novembre 2026 | `745126b` (blueprint, branche) | B10 à B19 | Tout OK : migration, module sans section, même texte sur deux modules, message unique, entité désactivée, météo, plage horaire ; B3 refait (B13) | **Fusion de `feature/accueil-blueprint-module` dans `main`**, accord du propriétaire |
| 7 novembre 2026 | `v0.9.0-dev.1` (`3ad92cc`, Release) | J16 (fichiers) | Vérifié par l'agent : six fichiers, Release marquée Latest, `manifest.json` en `0.9.0-dev.1` vers `hapanel-2432s024c-ota.bin` | Reste J16 (mise à jour de la cuisine depuis HA) et K12 à K15 ; puis `v0.9.0` |
| 7 novembre 2026 | `v0.9.0-dev.1` (Release), module de la cuisine | J16 | **J16 OK** (propriétaire) : mise à jour depuis HA | Publication de `v0.9.0` (accord du propriétaire) ; K12 à K15 (S028) restent à faire, K14 et K15 sur la mise à jour vers `v0.9.0` |
| 7 novembre 2026 | `v0.9.0-dev.1` puis `v0.9.0` (Release), S028 | K12 à K15 | **OK** (propriétaire) : installation par web.esphome.io, adoption dans HA, mise à jour vers `v0.9.0` depuis HA, réglages conservés | **Partie K terminée** ; binaire public S028 validé |
| 7 novembre 2026 | Public S028 `0.9.0-dev.99` (`66e0b4e`), écrit **par erreur** sur la S024C du banc (COM6) | L2 (partiel) | Écran noir (binaire d'une autre carte) ; LED : éclairs violets réguliers, donc mise à jour détectée et D045 actif côté LED | Erreur de l'agent (carte non demandée), piège ajouté au 09. Banc reflashé par USB en `hapanel_banc.yaml` `0.9.0 (66e0b4e)` : tactile CST820, Wi-Fi et HA retrouvés. L1 à L8 à faire sur la S028, L9 et M sur ce banc |
| 7 novembre 2026 | Banc S024C `hapanel_banc.yaml` `0.9.0 (66e0b4e)` | M1 à M3, L9 | **OK** (propriétaire) : adresse IP sur À propos, « aucune » puis l'adresse au démarrage, aucune entité de plus dans HA ; binaire privé sans flèche ni éclair, disquette normale | Restent L1 à L8 (bloquants) et L10 sur un binaire public |
| 7 novembre 2026 | Public S028 `0.9.0-dev.99` (`2aeb617`), par USB sur la S028 du banc (avant : banc privé `0.8.1`, réadoptée dans HA) | L1 à L8, L10 | **OK** (propriétaire) : flèche, éclairs, priorités, installation de `0.9.0` depuis HA. Mémoire : 149 Ko libres, plus grand bloc **60 Ko** (96 Ko en K10, binaire de banc privé) | **Partie L validée**, fusion de `feature/maj-icone` dans `main` (accord du propriétaire). Plus grand bloc à suivre sur le binaire public (TLS et tampons de la recherche de mise à jour, à mesurer) ; S028 désormais en public `0.9.0` |
| 8 novembre 2026 | `v0.10.0` (Release, `99a9a10`), les trois modules | — | Publiée par l'agent (accord du propriétaire). Le « banc S024C » du 7 novembre était **le module de la cuisine** : resté en binaire de banc privé `0.9.0 (66e0b4e)`, sans entité Firmware ; séjour installé par USB en public `0.9.0` (HA demandait une clé : fenêtre de 15 min dépassée) ; GitHub a répondu `504` une partie de la matinée, champs de l'entité Firmware vides. Cuisine reflashée en public par USB, puis les trois modules en `0.10.0` | Les trois modules en public `0.10.0` ; piège ajouté au 09 |
| 9 novembre 2026 | `v0.10.0`, manifestes de la Release annonçant `0.10.1` (binaire inchangé), les trois modules | L11 | **OK** (propriétaire) : mise à jour proposée dans HA, flèche et éclairs violets sur les trois modules, rien installé | Manifestes d'origine remis par l'agent, vérifiés (`0.10.0`). **Partie L terminée** |
| 9 novembre 2026 | `v0.10.0`, les trois modules | N1 à N3 | **N1, N2 OK** (propriétaire) : option « actions HA » décochée sur les trois modules, consigne et chauffage commandés depuis chacun. **N3 non fait** : aucun scénario choisi dans les blueprints | N3 reporté au premier scénario choisi (accord du propriétaire) ; N4 le 10 novembre, ne bloque pas la fusion |
| 9 novembre 2026 | `v0.11.1`, salle de bain (S028) et Guition 4,3", depuis l'écran | Q10, Q12 | **OK** (propriétaire) : mises à jour réussies | O15 (ligne de `NOUVEAUTES.md` sous le titre) à confirmer. Demande : bouton violet d'À propos qui ouvre la confirmation (O16) |
| 9 novembre 2026 | Release `v0.11.1` (`4b7e8e9`, firmware inchangé), publiée par l'agent (accord du propriétaire) | S5 | **OK** : Release « Latest », 9 fichiers, résumé de `NOUVEAUTES.md` dans les manifestes ; page en ligne | Salle de bain (S028) et 4,3" mis à jour depuis l'écran (O15, Q10, Q12) ; cuisine et séjour laissés pour la recherche de 3 h (O11) |
| 9 novembre 2026 | Page locale (`v0.11.0`, branche `feature/page-installation`), module de la cuisine (S024C) | S2 à S4 | Installation par la page réussie, Wi-Fi saisi. Premier passage **sans cocher Erase device** (appareil supprimé de HA avant) : clé gardée, HA en demande une. Second passage avec effacement : la découverte de HA demandait encore une clé, même après redémarrage ; **ajout par l'adresse IP réussi** | Pièges et dépannage ajoutés (`09`, `CONFIGURATION.md`). Proposé : effacement imposé par la page (HAP-R009). Libellés de la fenêtre et écran après coupure à confirmer |
| 9 novembre 2026 | Réglages du dépôt (agent, accord du propriétaire) | S5 (préalable) | GitHub Pages activé (source GitHub Actions), environnement `github-pages` ouvert aux étiquettes `v*` ; adresse `https://cnuma.github.io/HAPanel/`, vide jusqu'à la première publication | S5 à la publication de la première version finale |
| 9 novembre 2026 | `512ca63`, documentation (branche `docs/t02-projet-publiable`) | R | **R1, R2 OK** (propriétaire) | Fusion dans `main` à l'accord du propriétaire |
| 10 novembre 2026 | `0.11.2 (e4ec69b)`, branche `feature/t04-paysage`, Guition 4,3", par USB puis coupure | U1 à U11 | **OK** (propriétaire) : U1 à U4, U6 à U8, U11 ; U5 et U9 non testés, jugés bons par le propriétaire (U9 : pas de scénario configuré, page non modifiée hors positions) ; U10 OK pour la disposition | Avant les tests, la Release `v0.11.2` a remplacé le binaire d'essai par le bouton violet (même numéro de version) : D055, `VERSION` `0.12.0-dev`. Remarque U10 : réglages de LED sans objet sur cette carte, LED WS2812 optionnelle à prévoir (T19) |
| 10 novembre 2026 | `0.12.0-dev (4c035fd)`, Guition 4,3", par USB (agent) | W1 | Journal : « version d'essai : pas de recherche automatique » | Écran (pas de flèche violette) à confirmer par le propriétaire |
| 10 novembre 2026 | `feature/t04-paysage`, `5dbe9a9` | U14, V1 à V5, V7, W1 (écran), W3 | **Reportés** avec l'accord du propriétaire (« fusion et nouvelle release ») | La cuisine passe en 0.12.0 par la Release (U12, U14, V) ; V1 à V8 sur le premier module mis à jour |
| 10 novembre 2026 | Release `v0.12.0` (agent) | W5 | **OK** : Release « Latest », 9 fichiers, manifeste et page d'installation en 0.12.0 | |
| 11 novembre 2026 | `v0.12.0` et blueprint réimporté (propriétaire) | U12 à U15, V1 à V8 | **OK** | Premier essai du message (V3) refusé par le blueprint : déclencheur rallumé moins d'une minute après son extinction (« Période sans déclenchement »), comportement voulu (D028) |
| 11 novembre 2026 | Guition 4,3", de `0.12.0-dev` à `v0.12.0` par le bouton d'À propos (propriétaire) | W1 (écran), W3 | **OK** | O15, O17 non notés, gardés pour la prochaine mise à jour |
| 25 novembre 2026 | `feature/t25-tactile`, `1180b5e` (Guition 4,3", USB ; blueprint de la branche) | AA1 à AA7, AA9, AA10, AB1 à AB3, AB5 | **OK** ; premier import du blueprint de la branche : préréglages gris sur tous les modules (traduction D058 absente), corrigé par `e252862` | **Fusion de `feature/t25-tactile` dans `main`**, accord du propriétaire ; AA8, AA11, AB4 et l'essai sur une S024C non faits |

## Préparation (une fois, avant A et B)

| N° | Action | Attendu | Bloque la fusion de | OK / KO |
|---|---|---|---|---|
| P1 | Page de l'appareil `hapanel-a85bfc`, rubrique Configuration | Entité **Message d'accueil** présente et activée | `feature/message-accueil` (fusionnée) | OK 4 nov. |
| P2 | Créer la liste « Messages d'accueil » et exécuter **une fois** le script `docs/exemples/messages_accueil.yaml` (voir `CONFIGURATION.md` § 6) | 27 tâches dans la liste | `feature/message-accueil` (fusionnée) | OK 4 nov. |
| P3 | Créer la liste « Messages uniques » (vide pour l'instant) | Liste présente | `feature/message-accueil` (fusionnée) | |
| P4 | Importer le blueprint (lien de `CONFIGURATION.md` § 6) ; s'il a été importé depuis la branche `feature/message-accueil`, le réimporter depuis `main` | Blueprint « HAPanel — message d'accueil » listé | `feature/message-accueil` (fusionnée) | OK 4 nov. |
| P5 | Créer l'automatisation : Panneaux = le module ; Déclencheurs = `binary_sensor.entree_capteur_porte_entree` ; Période sans déclenchement = **1 min** pour les tests ; les deux listes ; Météo = l'entité `weather` | Automatisation enregistrée, sans erreur | `feature/message-accueil` (fusionnée) | OK 4 nov. |

## A — Message d'accueil, côté module

Sans passer par la porte : **Outils de développement › Actions**, action
`esphome.hapanel_a85bfc_message_accueil`, champs `texte` et `infos`.

| N° | Action | Attendu | Bloque la fusion de | OK / KO |
|---|---|---|---|---|
| A1 | Envoyer `texte` = « Test d'accueil », `infos` = « Dehors : 12 °C » | Message plein écran, fond noir, par-dessus la barre de navigation ; croix en haut à droite ; ligne grise d'informations ; « Touchez l'écran pour fermer » en bas | `feature/message-accueil` (fusionnée) | OK 4 nov. |
| A2 | Pendant A1, regarder la LED | Arc-en-ciel, si la LED est autorisée (entité « LED », D027) | `feature/message-accueil` (fusionnée) | OK 4 nov. |
| A3 | Toucher la croix | Le message se ferme ; la page d'en dessous revient | `feature/message-accueil` (fusionnée) | OK 4 nov. |
| A4 | Renvoyer, puis toucher l'écran **à l'endroit d'un bouton** de la page d'en dessous | Le message se ferme ; le bouton n'est **pas** actionné | `feature/message-accueil` (fusionnée) | OK 4 nov. |
| A5 | Renvoyer, ne rien toucher, chronométrer | Fermeture seule après 3 min (± 1 s) | `feature/message-accueil` (fusionnée) | OK 4 nov. |
| A6 | Attendre la mise en veille de l'écran (60 s sans toucher), puis envoyer | L'écran se rallume et montre le message | `feature/message-accueil` (fusionnée) | |
| A7 | Envoyer un texte d'environ 150 caractères avec accents | Texte coupé en lignes, centré, lisible ; aucun caractère bizarre | `feature/message-accueil` (fusionnée) | |
| A8 | Envoyer un texte de plus de 240 caractères | Texte tronqué proprement, sans caractère cassé à la fin | `feature/message-accueil` (fusionnée) | |
| A9 | Envoyer `texte` vide | Rien ne s'affiche | `feature/message-accueil` (fusionnée) | |
| A10 | Désactiver l'entité « Message d'accueil », puis envoyer | Rien ne s'affiche | `feature/message-accueil` (fusionnée) | |
| A11 | Message affiché, puis désactiver l'entité « Message d'accueil » | Le message se ferme | `feature/message-accueil` (fusionnée) | |
| A12 | Réactiver l'entité, redémarrer le module (bouton Redémarrer ou coupure) | Entité toujours activée après le redémarrage | `feature/message-accueil` (fusionnée) | |
| A13 | Message affiché, puis couper la liaison avec HA (Paramètres › Appareils et services › ESPHome › `hapanel-a85bfc` › ⋮ › Désactiver ; réactiver ensuite) | Le message se ferme ; l'écran « HA déconnecté » est visible | `feature/message-accueil` (fusionnée) | OK 4 nov. |

## B — Message d'accueil, côté blueprint

Chaque déclenchement : noter le message affiché. En cas d'absence, ouvrir les
**Traces** de l'automatisation : elles disent quelle condition a bloqué.

| N° | Action | Attendu | Bloque la fusion de | OK / KO |
|---|---|---|---|---|
| B1 | Porte fermée et rien touché depuis plus d'1 min, entre 6 h et 23 h : ouvrir la porte | Message tiré de la liste, avec la ligne météo | `feature/message-accueil` (fusionnée) | OK 4 nov. |
| B2 | Refermer et rouvrir aussitôt | **Pas** de nouveau message (période sans déclenchement) | `feature/message-accueil` (fusionnée) | OK 4 nov. |
| B3 | Après 1 min de calme, rouvrir | Nouveau message | `feature/message-accueil` (fusionnée) | À confirmer 4 nov. : même texte qu'en B1 |
| B4 | Ajouter une tâche « Test unique » dans « Messages uniques », attendre 1 min, ouvrir | « Test unique » s'affiche, puis la tâche est **cochée** dans la liste | `feature/message-accueil` (fusionnée) | |
| B5 | Attendre 1 min, ouvrir | De nouveau un message de la liste ordinaire | `feature/message-accueil` (fusionnée) | |
| B6 | Sur 4 ou 5 déclenchements, comparer les messages aux descriptions de leurs tâches | Seulement des messages sans étiquette, ou étiquetés « automne » et du moment de la journée (« soir » de 18 h à 22 h, « nuit » après 22 h) | `feature/message-accueil` (fusionnée) | |
| B7 | Changer temporairement la plage (« jusqu'à » une heure déjà passée), attendre 1 min, ouvrir | Pas de message ; la trace montre la condition d'horaire | `feature/message-accueil` (fusionnée) | |
| B8 | Remettre la plage ; mettre l'entité « LED » sur éteinte (D027), déclencher | Message affiché, **sans** arc-en-ciel | `feature/message-accueil` (fusionnée) | |
| B9 | **Fin des tests :** remettre la période sans déclenchement à 30 min et la LED à son réglage | Réglages de tous les jours rétablis | `feature/message-accueil` (fusionnée) | |
| B10 | Migration (`CONFIGURATION.md` § 6, « Venir de l'ancien blueprint ») : noter les réglages de l'automatisation « HAPanel — message d'accueil », la supprimer ; réimporter `module.yaml` depuis la branche `feature/accueil-blueprint-module` ; dans l'automatisation du module de l'atelier, section **Message d'accueil** : la porte d'entrée, période **1 min**, les deux listes ; enregistrer ; supprimer le blueprint « HAPanel — message d'accueil » | Automatisation enregistrée sans erreur ; plus aucune automatisation ni blueprint « message d'accueil » dans HA | `feature/accueil-blueprint-module` (fusionnée) | OK 7 nov. |
| B11 | Automatisation du module de la cuisine : l'ouvrir et l'enregistrer **sans** remplir la section Message d'accueil | Enregistrée sans erreur ; accueil, consigne (+/−), météo, planning et scénarios du module de la cuisine fonctionnent comme avant | `feature/accueil-blueprint-module` (fusionnée) | OK 7 nov. |
| B12 | Porte fermée, rien touché depuis plus d'1 min, entre 6 h et 23 h : ouvrir la porte | Message avec la ligne météo sur le module de l'atelier ; **rien** sur le module de la cuisine (pas de déclencheur) | `feature/accueil-blueprint-module` (fusionnée) | OK 7 nov. |
| B13 | B3 refait : trois fois, attendre 1 min de calme puis ouvrir ; noter les trois textes | Un message à chaque fois. Le même texte peut revenir deux fois de suite (accepté, D042) | `feature/accueil-blueprint-module` (fusionnée) | OK 7 nov. |
| B14 | Remplir la section Message d'accueil du module de la cuisine avec les mêmes réglages qu'en B10 ; attendre 1 min, ouvrir | Le **même** texte sur les deux modules | `feature/accueil-blueprint-module` (fusionnée) | OK 7 nov. |
| B15 | Ajouter une tâche « Test unique » dans « Messages uniques » ; attendre 1 min, ouvrir | « Test unique » sur les deux modules, puis la tâche est **cochée**. Si un module montre un autre texte, le noter (cas prévu en D042) | `feature/accueil-blueprint-module` (fusionnée) | OK 7 nov. |
| B16 | Désactiver l'entité « Message d'accueil » du module de la cuisine ; attendre 1 min, ouvrir | Message sur l'atelier seulement ; la trace de l'automatisation de la cuisine s'arrête sur la condition de l'entité | `feature/accueil-blueprint-module` (fusionnée) | OK 7 nov. |
| B17 | Section Message d'accueil de l'atelier : désactiver **Météo sous le message** ; attendre 1 min, ouvrir | Message sans ligne météo | `feature/accueil-blueprint-module` (fusionnée) | OK 7 nov. |
| B18 | Changer la plage (« jusqu'à » une heure déjà passée) ; attendre 1 min, ouvrir | Pas de message ; la trace montre la condition d'horaire | `feature/accueil-blueprint-module` (fusionnée) | OK 7 nov. |
| B19 | **Fin des tests :** remettre la plage, la météo, l'entité « Message d'accueil » de la cuisine et la période à 30 min sur les deux modules | Réglages de tous les jours rétablis | `feature/accueil-blueprint-module` (fusionnée) | OK 7 nov. |

## C — Réglages de la LED par module (D027) et bouton Accueil (D025)

Binaire `966fb2d` et suivants, jamais rapportés.

| N° | Action | Attendu | Bloque la fusion de | OK / KO |
|---|---|---|---|---|
| C1 | Page de l'appareil | Entités « LED », « Intensité LED » et « Alerte LED » présentes | — | OK 4 nov. |
| C2 | Changer « Intensité LED » et « Intensité écran », attendre 10 s, couper l'alimentation du module puis la rétablir | Valeurs conservées | `feature/reglages-ecran` (fusionnée) | KO 4 nov. (valeurs perdues) ; corrigé (D034), OK 4 nov. |
| C3 | Dans le blueprint « module », imposer une valeur LED, enregistrer | La valeur imposée apparaît sur la page de l'appareil | — | OK 4 nov. |
| C4 | Choisir « Ne pas imposer », régler à la main sur la page de l'appareil | Le réglage manuel reste | — | OK 4 nov. (sauf redémarrage, voir C2) |
| C5 | « Alerte LED » désactivée, puis couper HA (comme A13) | La LED reste muette (pas de rouge clignotant) | — | OK 4 nov. |
| C6 | Écran d'accueil | Pas de bouton maison dans la barre | — | OK 4 nov. |
| C7 | Aller sur une autre page, attendre le retour automatique à l'accueil | Toujours pas de bouton maison sur l'accueil | — | OK 4 nov. |

## D — Icônes et couleurs des scénarios (D026)

Après réimport du blueprint « module » depuis `main`.

| N° | Action | Attendu | Bloque la fusion de | OK / KO |
|---|---|---|---|---|
| D1 | Choisir une icône différente pour chaque bouton de scénario | Icônes affichées comme choisies | — | |
| D2 | Essayer plusieurs des 8 couleurs | Couleurs affichées comme choisies | — | |
| D3 | Donner un nom long à un scénario | Nom sur 2 lignes, sans débordement | — | |

## E — LED selon la lumière (D018) et rétroéclairage (D023)

À faire le soir, lumière allumée puis éteinte.

| N° | Action | Attendu | Bloque la fusion de | OK / KO |
|---|---|---|---|---|
| E1 | Pièce éclairée : regarder la respiration de la LED | Monte de 0 à environ 5 %, discrète ; couleur du préréglage lisible | — | OK 4 nov. |
| E2 | Pièce sombre (attendre 10 s, la mesure est moyennée) | Respiration plus faible (environ 1 %), couleur encore reconnaissable | — | OK 4 nov. |
| E3 | Préréglage Confort, puis Éco | Orange et vert bien distincts, de jour comme de nuit | — | OK 4 nov. |
| E4 | Boost, ou une alerte | Signal visible, y compris en pièce sombre | — | OK 4 nov. |
| E5 | Pièce sombre : lire l'écran | Lisible sans éblouir (niveau `retro_nuit`) | — | OK 4 nov. |
| E6 | Allumer puis éteindre la lumière de la pièce | Le rétroéclairage suit en moins de 10 s, sans clignoter ni varier sans cesse (binaire `20dda6e` et suivants ; 1 min avant) | — | OK 4 nov. |
| E7 | Pièce sombre, écran allumé puis en veille | La luminosité de l'écran ne fausse pas la mesure (pas de va-et-vient) | — | OK 4 nov. |

## F — Cas d'erreur jamais confirmés séparément

Méthode pour « indisponible » : **Outils de développement › États**, choisir l'entité,
mettre l'état à `unavailable`, **Définir l'état** (HA remet la vraie valeur à la
mesure suivante).

| N° | Action | Attendu | Bloque la fusion de | OK / KO |
|---|---|---|---|---|
| F1 | Accueil : désactiver l'automatisation « module » 16 min, sans redémarrer | Température « périmée » | — | |
| F2 | Scénarios : choisir un scénario dont l'entité est mise `unavailable`, l'actionner | « Refusé par HA » | — | |
| F3 | Scénarios : automatisation « module » désactivée, actionner un scénario | « Pas de réponse de HA » | — | |
| F4 | Scénarios et menu : HA coupé (comme A13) | Écran « HA déconnecté », aucune commande envoyée | — | |
| F5 | Scénarios : nom très long | Affiché sans déborder | — | |
| F6 | Météo : entité `weather` mise `unavailable` | « indisponible » | — | |
| F7 | Météo et planning : automatisation « module » désactivée 16 min | « périmé » | — | |
| F8 | Météo et planning : redémarrer le module, automatisation désactivée | « non reçu » | — | |
| F9 | Planning : regarder en soirée, après le dernier créneau | « Plus rien aujourd'hui », ou « Prochain à » | — | |
| F10 | Retour à l'accueil (D022) : HA coupé, écran resté allumé sur une autre page | Retour automatique à l'accueil quand même | — | |
| F11 | Fin : réactiver tout ce qui a été désactivé | Automatisations et intégration actives | — | |

## G — Cas qui demandent une date particulière

À noter quand l'occasion se présente.

| N° | Quand | Attendu | Bloque la fusion de | OK / KO |
|---|---|---|---|---|
| G1 | Passage à minuit, écran Planning ouvert | Le planning bascule sur le nouveau jour | — | |
| G2 | Changement d'heure (28 mars 2027) | Planning et heures justes | — | |
| G3 | 3 ou 4 calendriers dans le blueprint « module » | Tous affichés sur la page Planning | — | OK 4 nov. |
| G4 | Message d'accueil en hiver (à partir du 21 décembre) | Messages « hiver » tirés | — | |

## H — Page Réglages, menu et tactile

Fusionnée dans `main` le 4 novembre 2026. Avant H4 (pour mémoire) : **importer le blueprint « module »
depuis la branche** (Paramètres › Automatisations et scènes › Blueprints › Importer
un blueprint), en acceptant de remplacer l'existant, avec l'adresse
`https://github.com/cnuma/HAPanel/blob/feature/reglages-ecran/blueprints/automation/hapanel/module.yaml`.
**Pas** « Réimporter le blueprint » : il reprendrait la version de `main`. Rouvrir
ensuite l'automatisation du module et l'enregistrer.

| N° | Action | Attendu | Bloque la fusion de | OK / KO |
|---|---|---|---|---|
| H1 | Toucher brièvement, comme sur un téléphone, les boutons de la barre et des tuiles | Chaque toucher bref est pris en compte, sans laisser le doigt | `feature/reglages-ecran` (fusionnée) | OK 4 nov. |
| H2 | Ouvrir le Menu | Seul le bouton maison reste dans la barre ; pas de tuile Accueil ; tuiles Météo, Planning, Scénarios, **Réglages**, À propos | `feature/reglages-ecran` (fusionnée) | OK 4 nov. |
| H3 | Quitter le Menu par une tuile | Le bouton Menu revient sur la nouvelle page | `feature/reglages-ecran` (fusionnée) | OK 4 nov. |
| H4 | Ouvrir Réglages, blueprint sur « Ne pas imposer » partout | 4 réglages actifs, mêmes valeurs que la page de l'appareil dans HA ; aucun cadenas ; interrupteur à l'arrêt lisible (fond sombre bordé, bouton blanc) | `feature/reglages-ecran` (fusionnée) | OK 4 nov. |
| H5 | Basculer « LED » | La LED s'éteint ou reprend sa respiration ; « LED » change aussi sur la page de l'appareil | `feature/reglages-ecran` (fusionnée) | OK 4 nov. |
| H6 | Glisser « Intensité LED », relâcher | Valeur affichée pendant le glissement, par pas de 5 ; LED et page de l'appareil suivent au relâchement | `feature/reglages-ecran` (fusionnée) | OK 4 nov. |
| H7 | Basculer « Alerte LED » | Même valeur sur la page de l'appareil | `feature/reglages-ecran` (fusionnée) | OK 4 nov. |
| H8 | Glisser « Intensité écran » jusqu'à 20 % | L'écran baisse aussitôt sans devenir illisible (plancher) | `feature/reglages-ecran` (fusionnée) | OK 4 nov. |
| H9 | Changer « Intensité écran » sur la page de l'appareil | Le curseur de la page Réglages suit | `feature/reglages-ecran` (fusionnée) | OK 4 nov. |
| H10 | Redémarrer le module | Les 4 réglages sont conservés | `feature/reglages-ecran` (fusionnée) | OK 4 nov. |
| H11 | Dans le blueprint, imposer « Alerte LED », enregistrer | Sur l'écran, cadenas devant Alerte LED, qui ne réagit plus ; « imposé par HA » avec un cadenas en bas | `feature/reglages-ecran` (fusionnée) | OK 4 nov. |
| H12 | Remettre « Ne pas imposer », enregistrer | Alerte LED de nouveau modifiable, cadenas et mention disparus | `feature/reglages-ecran` (fusionnée) | OK 4 nov. |
| H13 | Rester 1 min sur Réglages sans toucher | Retour à l'accueil, puis écran éteint | `feature/reglages-ecran` (fusionnée) | OK 4 nov. |
| H14 | HA coupé (comme A13), ouvrir Réglages | La page marche, réglages modifiables | `feature/reglages-ecran` (fusionnée) | OK 4 nov. |
| H15 | Éteindre la lumière d'une pièce éclairée | L'écran baisse en moins de 10 s, sans clignoter ensuite | `feature/reglages-ecran` (fusionnée) | OK 4 nov. |
| H16 | Sur Réglages, déplacer « Intensité LED » et lever le doigt | Disquette **grise** au-dessus du bouton Menu, à droite ; **verte** 5 s après, puis disparaît 2 s plus tard | `feature/reglages-ecran` (fusionnée) | OK 4 nov. |
| H17 | Déplacer trois fois de suite un curseur, à 2 s d'intervalle | Disquette grise sans interruption, verte seulement 5 s après le dernier geste | `feature/reglages-ecran` (fusionnée) | OK 4 nov. |
| H18 | Écran sur l'Accueil, changer « Intensité écran » sur la page de l'appareil dans HA | La disquette apparaît sur l'Accueil, comme en H16 | `feature/reglages-ecran` (fusionnée) | OK 4 nov. |
| H19 | Couper puis rétablir le courant | Pas de disquette au démarrage | `feature/reglages-ecran` (fusionnée) | OK 4 nov. |
| H20 | Pièce éclairée : « Intensité écran » à 40 %, attendre 10 s, couper puis rétablir le courant ; comparer avec un réglage à 100 % | Dès la fin du démarrage, l'écran est aussi faible qu'avant la coupure, sans attendre une mise en veille | `fix/intensite-ecran-demarrage` (fusionnée) | OK 6 nov. |

## I — Barre d'état et navigation (D036)

| N° | Action | Attendu | Bloque la fusion de | OK / KO |
|---|---|---|---|---|
| I1 | Écran d'accueil | En haut : bouton ☰ à gauche, sans fond, puis date et heure (« 4 nov.  17:20 ») ; Wi-Fi et point vert à droite. **Pas de barre en bas** | `feature/barre-etat` (fusionnée) | OK 4 nov. |
| I2 | Toucher brièvement ☰ | Le Menu s'ouvre ; titre « Menu » dans la barre, pas de ☰ ; maison centrée en bas | `feature/barre-etat` (fusionnée) | OK 4 nov. |
| I3 | Ouvrir chaque tuile du Menu | Titre de la barre = nom de la page (Météo, Planning, Scénarios, Réglages, À propos) ; ☰ présent ; maison en bas | `feature/barre-etat` (fusionnée) | OK 4 nov. |
| I4 | Toucher la maison | Accueil : la date revient à la place du titre ; la barre du bas disparaît | `feature/barre-etat` (fusionnée) | OK 4 nov. |
| I5 | Sur Menu, Météo (3e jour), Planning (dernière ligne), Scénarios (6e bouton), Réglages, À propos | Rien n'est caché par la barre du haut ni par celle du bas ; rien ne déborde | `feature/barre-etat` (fusionnée) | OK 4 nov. |
| I6 | Couper HA (comme A13), ouvrir Météo puis Scénarios | Point rouge dans la barre sur chaque page ; texte orange « HA non connecté » sur la page | `feature/barre-etat` (fusionnée) | OK 4 nov. |
| I7 | Sur Réglages, déplacer un curseur puis ouvrir aussitôt une autre page | La disquette reste dans la barre, grise puis verte ; rien ne s'affiche par-dessus la page | `feature/barre-etat` (fusionnée) | OK 4 nov. |
| I8 | Laisser Météo 1 min sans toucher | Retour à l'accueil : date dans la barre, pas de barre du bas | `feature/barre-etat` (fusionnée) | OK 4 nov. |
| I9 | Envoyer un message d'accueil (comme A1) | Le message couvre tout l'écran, barre du haut comprise ; à la fermeture, la barre revient | `feature/barre-etat` (fusionnée) | OK 4 nov. |
| I10 | HA coupé, sur l'accueil (D015) | Message « Pas de communication » lisible sous la barre ; point rouge | `feature/barre-etat` (fusionnée) | OK 4 nov. |
| I11 | Observer 1 min la barre du haut sur Réglages, sur l'accueil, puis passer du Menu à chaque page | Aucune ligne ni point parasite en haut de l'écran (2 rangées noires en haut et en bas) | `feature/barre-etat` (fusionnée) | OK 4 nov. |
| I12 | Toucher le ☰ dix fois, vite, un peu à côté de l'icône (dessous, à droite) | Le Menu s'ouvre à chaque fois | `feature/barre-etat` (fusionnée) | OK 4 nov. |

## J — Déploiement public (D039)

Binaires publiés par GitHub (`hapanel_public.yaml`), sur une carte qui n'est pas le
module de banc. Procédure : `docs/DEPLOIEMENT_PUBLIC.md`.

| N° | Action | Attendu | Bloque la fusion de | OK / KO |
|---|---|---|---|---|
| J1 | Publication : pousser l'étiquette `v0.8.0-dev.1` (§ 1 de `DEPLOIEMENT_PUBLIC.md`) | Release créée, marquée Latest, avec `hapanel-factory.bin`, `hapanel-ota.bin` et `manifest.json` | `feature/poc-deploiement` | OK 5 nov. |
| J2 | Nouvelle carte : première installation par web.esphome.io, Wi-Fi par Improv (§ 2) | Le module démarre, l'écran d'accueil s'affiche, le module rejoint le Wi-Fi | `feature/poc-deploiement` | OK 5 nov. |
| J3 | Adoption dans HA (§ 3) | Appareil découvert ; **aucune clé demandée** (sinon noter le message) ; entités présentes, dont « Firmware » et « Version » (`0.8.0-dev.1 (sha)`) | `feature/poc-deploiement` | OK 5 nov. |
| J4 | Après J3, journaux du module ou une seconde adoption depuis un autre HA | La clé est enregistrée (« Noise PSK saved ») ; une connexion sans cette clé est refusée | `feature/poc-deploiement` | OK 5 nov. |
| J5 | Couper et rétablir l'alimentation | Le module rejoint le Wi-Fi et HA sans rien ressaisir | `feature/poc-deploiement` | OK 5 nov. |
| J6 | Publier `v0.8.0-dev.3`, redémarrer le module, puis dans HA : entité Firmware › Installer (§ 4) | « Mise à jour disponible 0.8.0-dev.3 » ; téléchargement depuis GitHub sans erreur ; redémarrage | `feature/poc-deploiement` | OK 5 nov. (avec `0.8.0-dev.4-wifi`) |
| J7 | Après J6 | Version `0.8.0-dev.2` ; Wi-Fi et HA reconnectés sans rien ressaisir ; réglages du module (LED, intensité) conservés | `feature/poc-deploiement` | OK 5 nov. (avec `0.8.0-dev.4-wifi`) |
| J8 | Pendant J6, journaux par USB ; page À propos avant et après | Pas de manque de mémoire ni de redémarrage pendant le téléchargement ; noter la mémoire libre (G6) | `feature/poc-deploiement` | OK 5 nov. |
| J9 | Nouvelle carte sans Improv : point d'accès `hapanel-xxxxxx` depuis un téléphone (§ 2) | Portail captif, choix du réseau, le module rejoint le Wi-Fi | `docs/guide-installation` (fusionnée) | OK 7 nov. |
| ~~J10~~ | Laisser une carte effacée sans Wi-Fi 16 min, puis tenter le point d'accès | Point d'accès fermé après 15 min ; rouvert après une coupure d'alimentation | `docs/guide-installation` (fusionnée) | Clôturé sans essai (propriétaire, 7 nov.) |
| J11 | Depuis le PC, `esphome upload` vers un module public par le réseau | Refusé : le binaire public n'a pas d'OTA depuis un PC | `feature/poc-deploiement` | OK 5 nov. (port 3232 fermé, API 6053 ouverte) |
| J12 | Après J6 : réimporter le blueprint depuis la branche (`CONFIGURATION.md` § 2), laisser « Nom de la pièce » vide, enregistrer l'automatisation | L'accueil affiche la zone du thermomètre (« Cuisine ») au lieu de « Séjour » | `feature/poc-deploiement` | OK 5 nov. |
| J13 | Saisir « Chambre des parents » dans « Nom de la pièce » | « Chambre des pa… » ou le nom coupé proprement, sans chevaucher « indisponible » à droite | `feature/poc-deploiement` | OK 5 nov. |
| J14 | Module de production : reflasher le binaire public par USB (`hapanel-factory.bin`), Wi-Fi par Improv, puis HA | Le module retrouve HA ; si HA demande une clé ou crée un nouvel appareil, le noter et réassocier l'automatisation du module | `docs/guide-installation` (fusionnée) | OK 7 nov. (connexion non chiffrée proposée par HA, refusée) |
| J16 | Release `v0.9.0-dev.1` (D041) : vérifier ses fichiers, puis mettre à jour le module de la cuisine depuis HA (§ 4) | Six fichiers : `hapanel-2432s024c-factory.bin`, `hapanel-2432s024c-ota.bin`, `manifest.json`, et les trois de la S028 ; la cuisine voit la mise à jour, l'installe et garde Wi-Fi, clé et réglages | — | OK 7 nov. |

## K — Carte ESP32-2432S028 (écran 2,8", tactile résistif)

Configuration `hapanel_2432s028_banc.yaml` (binaire privé, clé de `secrets.yaml`),
premier flash par USB. Fichier matériel `packages/hardware_2432s028.yaml`, brochage repris
d'AquaLook. Carte du banc à deux prises (USB-C et micro-USB) : modèle d'écran
`ESP32-2432S028-7789`.

| N° | Action | Attendu | Bloque la fusion de | OK / KO |
|---|---|---|---|---|
| K1 | Flasher par USB, alimentation sur bloc secteur | Écran allumé, page d'accueil lisible, barre d'état en haut | `feature/carte-2432s028` (fusionnée) | OK 7 nov. |
| K2 | Regarder les couleurs : barre d'état, icônes, température extérieure | Mêmes couleurs que sur la S024C (pas de négatif, pas de rouge et bleu échangés) | `feature/carte-2432s028` (fusionnée) | OK 7 nov. |
| K3 | Toucher les quatre coins de l'écran, puis le centre ; envoyer les lignes `toucher … brut` des journaux | Une ligne par toucher ; valeurs brutes relevées pour le calibrage | `feature/carte-2432s028` (fusionnée) | OK 7 nov. (x inversé, calibrage reporté) |
| K4 | Après calibrage et nouveau flash : ☰, puis chaque page du Menu, puis le bouton Accueil | Chaque bouton répond du premier coup, à l'endroit touché | `feature/carte-2432s028` (fusionnée) | OK 7 nov. |
| K5 | Accueil : glissière Éteint / Chauffage et consigne ± (HA connecté) | Même comportement que sur la S024C | `feature/carte-2432s028` (fusionnée) | OK 7 nov., avec réserve : glissière capricieuse (dalle résistive), boutons fiables |
| K6 | Laisser le module sans toucher 1 min, puis toucher l'écran | Écran éteint puis rallumé au toucher, retour à l'accueil | `feature/carte-2432s028` (fusionnée) | OK 7 nov. |
| K7 | LED : couleur à l'accueil selon le chauffage | LED allumée de la bonne couleur (pas éteinte quand elle devrait être allumée) | `feature/carte-2432s028` (fusionnée) | OK 7 nov. |
| K8 | Cacher puis éclairer la LDR, lire les lignes `LDR … V` | La tension monte dans le noir ; l'écran baisse dans le noir | `feature/carte-2432s028` (fusionnée) | OK 7 nov. |
| K9 | Bords haut et bas de l'écran pendant l'usage | Pas de ligne ni de point parasite en haut (piège des bords, D036) | `feature/carte-2432s028` (fusionnée) | OK 7 nov. |
| K10 | Page À propos ; entités « Mémoire libre » et « Plus grand bloc libre » dans HA | Version et SHA du binaire flashé ; mémoire notée (G6) | `feature/carte-2432s028` (fusionnée) | OK 7 nov. : mémoire libre 153 Ko, plus grand bloc 96 Ko |
| K11 | Après K1 à K10, refaire G ou un test d'accueil sur la S024C du banc avec le binaire de cette branche | Aucun changement sur la S024C (la configuration fusionnée est identique, à confirmer sur le module) | `feature/carte-2432s028` (fusionnée) | OK 7 nov. |
| K12 | Binaire public S028 (D041), Release `v0.9.0-dev.1` : installer `hapanel-2432s028-factory.bin` par web.esphome.io, Wi-Fi par Improv (`DEPLOIEMENT_PUBLIC.md` § 2) | Écran allumé, accueil lisible, tactile juste (mêmes réglages que le banc) | — | OK 7 nov. |
| K13 | Adoption dans HA (§ 3) | Aucune clé demandée ; entités « Firmware » et « Version » présentes | — | OK 7 nov. |
| K14 | Entité « Firmware » après une Release suivante (§ 4) | Mise à jour proposée depuis `manifest-2432s028.json` : le résumé cite la carte `2432s028` ; installée sans erreur, écran et tactile toujours justes | — | OK 7 nov. |
| K15 | Après K14 : Wi-Fi, clé et réglages du module (LED, intensité) | Conservés sans rien ressaisir | — | OK 7 nov. |

## L — Mise à jour signalée par la barre d'état et la LED (D045)

Binaire public (`hapanel_public.yaml` ou `hapanel_2432s028_public.yaml`) de la branche
`feature/maj-icone`, sur un module dont la version diffère de la Release « Latest » :
HA y propose une mise à jour (entité « Firmware »). L9 se fait sur le binaire privé du banc.

| N° | Action | Attendu | Bloque la fusion de | OK / KO |
|---|---|---|---|---|
| L1 | Mise à jour proposée dans HA : regarder la barre du haut sur l'accueil, le Menu, Réglages et À propos | Flèche violette dans un disque, à gauche du Wi-Fi, qui clignote (environ une fois par seconde) sur chaque page ; rien ne chevauche le titre ni le Wi-Fi | `feature/maj-icone` (fusionnée) | OK 7 nov. |
| L2 | Même état, chauffage allumé, observer la LED 30 s | Toutes les 10 s, deux éclairs violets brefs, puis la respiration habituelle de la couleur du préréglage ; chauffage éteint : les éclairs seuls | `feature/maj-icone` (fusionnée) | OK 7 nov. |
| L3 | Sur Réglages, déplacer « Intensité LED » | Disquette grise puis verte à la place de la flèche ; la flèche recommence à clignoter quand la disquette disparaît | `feature/maj-icone` (fusionnée) | OK 7 nov. |
| L4 | Réglages : « LED » arrêtée, puis remise en marche avec « Intensité LED » à 5 % | Arrêtée : aucun éclair, la flèche clignote toujours. 5 % : éclairs plus faibles qu'à 20 % | `feature/maj-icone` (fusionnée) | OK 7 nov. |
| L5 | Couper HA (comme A13) | LED : rouge clignotant seul, sans éclair violet ; point rouge ; la flèche clignote toujours | `feature/maj-icone` (fusionnée) | OK 7 nov. |
| L6 | Envoyer un message d'accueil (comme A1) | LED en arc-en-ciel, sans éclair violet ; à la fermeture, flèche et éclairs reviennent | `feature/maj-icone` (fusionnée) | OK 7 nov. |
| L7 | Laisser l'écran s'éteindre (1 min), observer la LED, puis toucher l'écran | Éclairs violets écran éteint ; au réveil, la flèche clignote | `feature/maj-icone` (fusionnée) | OK 7 nov. |
| L8 | Dans HA, entité « Firmware » › Installer (`DEPLOIEMENT_PUBLIC.md` § 4) | Flèche et éclairs s'arrêtent pendant le téléchargement ; après le redémarrage, À propos affiche la nouvelle version, sans flèche ni éclair | `feature/maj-icone` (fusionnée) | OK 7 nov. |
| L9 | Binaire privé du banc (`hapanel_banc.yaml`) : 2 min sur l'accueil, puis déplacer un curseur de Réglages | Jamais de flèche ni d'éclair violet ; disquette comme en H16 | `feature/maj-icone` (fusionnée) | OK 7 nov. |
| L10 | Page À propos pendant L1 (le binaire public n'a pas les entités de mémoire du banc) | Mémoire libre et plus grand bloc notés (G6), comparables à K10 | `feature/maj-icone` (fusionnée) | OK 7 nov. : 149 Ko libres, plus grand bloc 60 Ko |
| L11 | Module public à jour ; publier une Release suivante, puis redémarrer le module (ou attendre 6 h) | La flèche et les éclairs apparaissent sans autre action | `v0.10.0` (Release) | OK 9 nov. : manifestes de la Release passés en `0.10.1` le temps du test, puis rétablis |

## M — Adresse IP sur la page À propos

Demande du propriétaire du 7 novembre 2026. Tout binaire (public ou privé).

| N° | Action | Attendu | Bloque la fusion de | OK / KO |
|---|---|---|---|---|
| M1 | Module relié au Wi-Fi : ouvrir À propos | Ligne « Adresse IP : … » sous la connexion à HA, avec l'adresse du module (la même que dans la box ou dans HA) ; mémoire en dessous, sur deux lignes, sans chevauchement ni débordement sous la barre du bas | `feature/maj-icone` (fusionnée) | OK 7 nov. |
| M2 | Redémarrer le module, ouvrir aussitôt À propos | « Adresse IP : aucune », puis l'adresse dès que le Wi-Fi est rejoint | `feature/maj-icone` (fusionnée) | OK 7 nov. |
| M3 | Dans HA, liste des entités du module | Aucune nouvelle entité « Adresse IP » (capteur interne) | `feature/maj-icone` (fusionnée) | OK 7 nov. |

## N — Actions Home Assistant refusées aux modules (D046)

Sur les trois modules (cuisine, séjour, salle de bain), binaire public en service.
Procédure : `CONFIGURATION.md` § 1, « Module déjà ajouté ».

| N° | Action | Attendu | Bloque la fusion de | OK / KO |
|---|---|---|---|---|
| N1 | Pour chaque module : ESPHome › ⚙ Configurer | « Autoriser l'appareil à effectuer des actions Home Assistant » décochée (la décocher si besoin) ; noter pour chaque module si elle était cochée | `docs/securite-actions-ha` | OK 9 nov. |
| N2 | Sur chaque module, après N1 : régler la consigne de l'accueil, puis allumer et couper le chauffage | Le thermostat de la pièce suit dans HA ; l'écran affiche le nouvel état | `docs/securite-actions-ha` | OK 9 nov. |
| N3 | Sur chaque module : lancer un scénario | « OK » à l'écran, scénario exécuté dans HA | — (reporté) | Reporté le 9 nov. (accord du propriétaire) : aucun scénario choisi ; à faire avec le premier scénario. Même chemin (événement) que N2 |
| N4 | Le lendemain (10 novembre 2026) : Paramètres › Réparations, et journal de HA filtré sur `esphome` | Aucune réparation « … n'est pas autorisé à effectuer des actions » ni « Service call … rejected » : le panneau n'appelle aucune action | — | |

## O — Mise à jour depuis l'écran (D047)

Binaire public de la branche `feature/maj-ecran`, compilé avec une version différente
de la Release « Latest » (`0.11.0-dev`, procédure dans le message de livraison) et
écrit par USB : la Release `0.10.0` est alors proposée, et l'installer ramène le module
sur le binaire publié. O10 se fait sur le binaire privé du banc.

| N° | Action | Attendu | Bloque la fusion de | OK / KO |
|---|---|---|---|---|
| O1 | Démarrer le module, attendre 1 min, ouvrir À propos | Bouton « Rechercher une mise à jour » sous la mémoire, sans chevauchement ni débordement sous la barre du bas ; flèche violette dans la barre (recherche du démarrage) | `feature/maj-ecran` | OK 9 nov. (`807f372`) : journal « recherche du demarrage » 10 s après le Wi-Fi |
| O2 | Toucher « Rechercher une mise à jour » | « Recherche… », puis en quelques secondes « Version 0.10.0 disponible » ; journal : « recherche depuis l'ecran » | `feature/maj-ecran` | OK 9 nov. (`807f372`). Mémoire libre 98 Ko pendant la recherche (connexion chiffrée), 144 Ko après. Demande : bouton violet quand une version est trouvée (O13) |
| O3 | Quitter À propos, y revenir | Le bouton affiche de nouveau « Rechercher une mise à jour » | `feature/maj-ecran` | OK 9 nov. (`e1407a4`) |
| O4 | Ouvrir le Menu | Tuile violette « Mise à jour » à droite d'À propos ; les autres tuiles inchangées | `feature/maj-ecran` | OK 9 nov. (`807f372`) |
| O5 | Toucher la tuile, puis Annuler | Fenêtre « Installer la version 0.10.0 ? » ; Annuler la ferme, le Menu revient, rien n'est installé | `feature/maj-ecran` | OK 9 nov. (`807f372`). Demande : court descriptif de la version, titre remonté (O14) |
| O6 | Rouvrir la confirmation, ne rien toucher 1 min | La fenêtre se ferme ; l'accueil est affiché | `feature/maj-ecran` | OK 9 nov. (`807f372`) |
| O7 | Rouvrir la confirmation, toucher Installer | « Mise à jour en cours, module indisponible » jusqu'au redémarrage (2 à 3 min) ; ensuite, À propos affiche `0.10.0` avec le SHA de la Release, sans flèche ni tuile violette ; dans HA, « Firmware » à jour | `feature/maj-ecran` | OK 9 nov. (`807f372`) : journal « installation de la version 0.10.0 depuis l'ecran », téléchargement en 15 s, redémarrage en `0.10.0 (99a9a10)` |
| O8 | Binaire de la branche compilé à la version de la Release « Latest » : toucher « Rechercher » | « À jour » ; pas de tuile dans le Menu | — | |
| O9 | Module public sans Wi-Fi (box coupée ou module hors de portée) : toucher « Rechercher » | « Pas de Wi-Fi » ; l'écran reste réactif | — | |
| O10 | Binaire privé du banc (`hapanel_banc.yaml`) : ouvrir À propos et le Menu | Ni bouton de recherche, ni tuile « Mise à jour » | `feature/maj-ecran` | |
| O11 | Module public, mise à jour disponible, laissé la nuit, HA connecté | Historique de l'entité « Firmware » dans HA ou journal : une vérification vers 3 h | — | OK 10 nov. : cuisine et séjour (S024C, `v0.11.0`) ont trouvé `v0.11.1` dans la nuit (propriétaire) |
| O12 | Page À propos pendant O1 | Mémoire libre et plus grand bloc notés (G6), comparables à L10 (149 Ko, 60 Ko) | `feature/maj-ecran` | OK 9 nov. (`807f372`) : 144 Ko libres, plus grand bloc 54 Ko |
| O13 | Binaire de test suivant, mise à jour disponible : À propos, toucher « Rechercher », puis quitter et revenir | Bouton violet avec « Version … disponible » ; au retour, couleur d'origine et « Rechercher une mise à jour » | `feature/maj-ecran` | OK 9 nov. (`e1407a4`) |
| O14 | Même binaire : Menu, tuile « Mise à jour » | Titre « Installer la version 0.10.0 ? » plus haut ; en dessous, en gris : « HAPanel 0.10.0 (99a9a10), carte 2432s024c » (manifeste de `v0.10.0`, publié avant `NOUVEAUTES.md`) ; pendant l'installation, le résumé disparaît. Annuler | `feature/maj-ecran` | OK 9 nov. (`e1407a4`) |
| O16 | Binaire de la branche `feature/maj-bouton-violet`, mise à jour disponible : À propos, **Rechercher**, puis toucher de nouveau le bouton violet ; **Annuler** | Second toucher : confirmation « Installer la version … ? » avec le résumé, comme la tuile du Menu ; Annuler la ferme, rien n'est installé. Quitter À propos et revenir : bouton d'origine, et le toucher relance une recherche | `feature/maj-bouton-violet` | Reporté : fusion demandée le 10 nov. par le propriétaire sans essai sur module. À faire à la première Release après `v0.11.2`, sur un module en 0.11.2 |
| O17 | Même binaire, aucune mise à jour : À propos, **Rechercher**, toucher de nouveau | « À jour », puis nouvelle recherche (pas de confirmation) | `feature/maj-bouton-violet` | Non noté au passage en 0.12.0 (11 nov.) ; à la prochaine mise à jour |
| O15 | Première Release publiée avec `NOUVEAUTES.md` : un module encore sur la version précédente, Menu, tuile | Sous le titre, la ligne de `NOUVEAUTES.md` pour cette version ; même texte dans HA, fenêtre « Firmware » | — (à la publication) | Non noté au passage en 0.12.0 (11 nov.) ; à la prochaine mise à jour |

## Q — Carte Guition JC4827W543, 4,3" (D049)

Binaire public `hapanel_jc4827w543_public.yaml` de la branche
`feature/carte-jc4827w543`, écrit par USB sur une carte JC4827W543C_I neuve (procédure
dans le message de livraison). Q10 et Q11 se font après la publication de la Release.

| N° | Action | Attendu | Bloque la fusion de | OK / KO |
|---|---|---|---|---|
| Q1 | Écrire le binaire par USB, lire le journal du démarrage | « HAPanel … », PSRAM de 8 Mo détectée, aucun redémarrage en boucle | `feature/carte-jc4827w543` | Partiel 9 nov. (`d06100e`) : « Boot seems successful », pas de boucle ; début du démarrage invisible (USB de l'ESP32-S3) |
| Q2 | Regarder l'écran (accueil) | Image droite en portrait, couleurs justes (comme sur la S024C), accents lisibles ; pages centrées en largeur, barre d'état en haut, bouton Accueil à 320 px, bande noire en dessous | `feature/carte-jc4827w543` | KO 9 nov. (`d06100e`) : après coupure, image à 180° (barre côté USB), couleurs justes ; juste après le flash, couleurs inversées (état d'AquaLook gardé). Corrigé : rotation 270 ; **OK 9 nov. (`a3e2065`) après coupure** |
| Q3 | Toucher le bouton Menu (en haut à gauche), une tuile, puis le bouton Accueil | Chaque toucher agit là où le doigt appuie ; sinon noter le sens de l'écart (gauche-droite, haut-bas) | `feature/carte-jc4827w543` | KO 9 nov. (`d06100e`) après coupure : toucher à 180° de l'image. Corrigé : axes du GT911 inversés ; **OK 9 nov. (`a3e2065`) après coupure** |
| Q4 | Saisir le Wi-Fi (point d'accès du module ou USB), puis ajouter le module dans HA, option « actions HA » décochée (D046) | Module joint, point vert ; entité « Firmware » présente | `feature/carte-jc4827w543` | OK 9 nov. (`d06100e`), point d'accès du module instable (apparaît, disparaît, revient) ; ajout dans HA OK |
| Q5 | Blueprint `module.yaml` pour ce module, puis régler la consigne et lancer Météo, Planning | Mêmes affichages et commandes que la S024C | `feature/carte-jc4827w543` | OK 9 nov. (`a3e2065`) |
| Q6 | Réglages : déplacer « Intensité écran » ; puis ne rien toucher 1 min, et toucher l'écran | Luminosité qui suit le curseur ; écran éteint après 1 min, rallumé au toucher | `feature/carte-jc4827w543` | OK 9 nov. (`a3e2065`) |
| Q7 | Réglages de la LED | Affichés, sans effet (pas de LED sur la carte, D049) | — | OK 9 nov. (`a3e2065`) |
| Q8 | Laisser tourner 15 min, page À propos ouverte | Aucun redémarrage (le journal ne montre pas un nouveau « HAPanel … ») ; mémoire libre et plus grand bloc notés (G6) | `feature/carte-jc4827w543` | OK 9 nov. (`a3e2065`) |
| Q9 | Message d'accueil (comme A1) et confirmation de mise à jour (O5) | Plein écran dans la zone de 240 × 320, centrés comme les pages | `feature/carte-jc4827w543` | OK 9 nov. (`a3e2065`) |
| Q10 | Après la publication : sur la 4,3" en binaire de la branche, Menu, tuile « Mise à jour », Installer | Installation depuis `manifest-jc4827w543.json`, redémarrage dans la version publiée | — (à la publication) | OK 9 nov. par HA (`v0.11.0`) : installé depuis `manifest-jc4827w543.json`, redémarré en 0.11.0. Depuis l'écran : à la prochaine Release ; **depuis l'écran OK 9 nov. (`v0.11.1`, propriétaire)** |
| Q11 | Après la publication : Release | Neuf fichiers (trois par carte) ; dans `manifest-jc4827w543.json`, `"chipFamily": "ESP32-S3"` ; dans les deux autres, `"ESP32"` | — (à la publication) | OK 9 nov. (`v0.11.0`, vérifié par l'agent) : 9 fichiers ; `ESP32-S3` pour la 4,3", `ESP32` pour les deux autres ; résumé de `NOUVEAUTES.md` dans les trois |
| Q12 | Binaires S024C et S028 de la branche (bloc `esp32` déplacé) : un module de chaque, après la publication | Mise à jour depuis l'écran réussie, fonctions inchangées | — (à la publication) | OK 9 nov. par HA (`v0.11.0`) : cuisine, séjour (S024C), salle de bain (S028), fonctions inchangées ; cuisine : tactile muet après la mise à jour, revenu après un redémarrage (T17). Depuis l'écran : à la prochaine Release ; **S028 (salle de bain) depuis l'écran OK 9 nov. (`v0.11.1`, propriétaire)** ; **S024C (cuisine, séjour) depuis l'écran OK 10 nov. (`v0.11.1`, propriétaire)** |

## U — Pages en paysage sur la Guition 4,3" (D053, TODO T04)

Binaire public `hapanel_jc4827w543_public.yaml` de la branche `feature/t04-paysage`, écrit
par USB sur la 4,3" (puis **couper le courant** avant de juger l'écran, `09_PIEGES.md`).
Comparer chaque page à sa maquette (`docs/images/paysage/`). U12 à U14 vérifient le
portrait des autres cartes : accueil réparti sur toute la hauteur (T16), autres pages
inchangées.

| N° | Action | Attendu | Bloque la fusion de | OK / KO |
|---|---|---|---|---|
| U1 | Écrire le binaire par USB, couper le courant, rebrancher | Démarrage normal, « Boot seems successful » ; version `0.11.2` et SHA de la branche sur À propos | `feature/t04-paysage` | OK 10 nov. (`e4ec69b`, propriétaire) |
| U2 | Regarder l'accueil, prise USB à gauche | Image droite en paysage sur tout l'écran, barre d'état en haut ; sinon noter le sens (à l'envers : rotation 0 au lieu de 180) | `feature/t04-paysage` | OK 10 nov. (`e4ec69b`) : rotation 180 juste |
| U3 | Toucher le bouton Menu, une tuile, puis le bouton Accueil | Chaque toucher agit là où le doigt appuie ; sinon noter le sens de l'écart | `feature/t04-paysage` | OK 10 nov. (`e4ec69b`) |
| U4 | Accueil : préréglages, − et +, glissière (toucher le côté inactif, puis glisser) | Comme la maquette ; commandes appliquées par HA ; glissière : un tiers de la course suffit, le toucher de l'autre moitié bascule | `feature/t04-paysage` | OK 10 nov. (`e4ec69b`) |
| U5 | Accueil avec HA arrêté (ou Wi-Fi coupé) | Icône rouge et message centrés, sous la barre | `feature/t04-paysage` | Non testé ; jugé bon par le propriétaire (10 nov.) |
| U6 | Menu, avec et sans mise à jour en attente | 5 ou 6 tuiles sur 3 colonnes, tuile violette en bas à droite | `feature/t04-paysage` | OK 10 nov. (`e4ec69b`) |
| U7 | Météo | Temps actuel à gauche, 3 jours en colonnes ; une température négative (« -10° / -5° ») reste lisible (passage à la ligne admis) | `feature/t04-paysage` | OK 10 nov. (`e4ec69b`) |
| U8 | Planning, avec au moins deux calendriers | Résumé à droite du nom, frise sur toute la largeur, trait de l'heure au bon endroit, lignes des autres calendriers | `feature/t04-paysage` | OK 10 nov. (`e4ec69b`) |
| U9 | Scénarios : en lancer un | 6 boutons sur 3 colonnes, nom entier ; état « Lancé : … » en haut | `feature/t04-paysage` | Non testé (pas de scénario configuré) ; jugé bon par le propriétaire (10 nov.) |
| U10 | Réglages : interrupteurs et curseurs ; puis un réglage imposé par HA | LED, Alerte LED et Intensité LED à gauche, Intensité écran seule à droite ; disquette ; cadenas et « imposé par HA » en bas | `feature/t04-paysage` | OK 10 nov. pour la disposition ; réglages de LED sans objet sur cette carte : T19 |
| U11 | À propos ; message d'accueil (comme A1) ; confirmation de mise à jour (O5) | Infos sur deux colonnes, bouton sur toute la largeur ; message et confirmation sur tout l'écran | `feature/t04-paysage` | OK 10 nov. (`e4ec69b`) |
| U12 | Après la publication : S024C (cuisine ou séjour), mise à jour depuis l'écran | Pages autres que l'accueil et Réglages (V) identiques à avant, au pixel près | — (à la publication) | OK 11 nov. (`v0.12.0`, propriétaire) |
| U13 | Après la publication : S028 (salle de bain), mise à jour depuis l'écran | Pages autres que l'accueil et Réglages (V) identiques à avant | — (à la publication) | OK 11 nov. (`v0.12.0`, propriétaire) |
| U14 | Binaire S024C de la branche (par USB sur un module de test, ou à la publication) : accueil, puis préréglage, − / +, glissière (toucher et glisser) | Comme `docs/images/accueil.png` : tout l'écran utilisé, dernière ligne noire ; commandes inchangées | `feature/t04-paysage` | OK 11 nov. (`v0.12.0`, propriétaire) |
| U15 | Sur la S028 : glissière de l'accueil, plus haute (48 px) | Toucher et glisser fonctionnent au moins aussi bien qu'avant (K5) | — (à la publication) | OK 11 nov. (`v0.12.0`, propriétaire) |

## V — Intensité de l'écran pendant le message d'accueil (D054, TODO T13)

Même binaire que U (branche `feature/t04-paysage`), sur la 4,3" et sur une S024C ;
blueprint du module réimporté depuis la branche (`05_BUILD_AND_TEST.md`).

| N° | Action | Attendu | Bloque la fusion de | OK / KO |
|---|---|---|---|---|
| V1 | Page de l'appareil dans HA, rubrique Configuration | Entité « Intensité message », 100 % sur un module mis à jour | `feature/t04-paysage` | OK 11 nov. (propriétaire) |
| V2 | Réglages (S024C) : les cinq réglages | Tous visibles, sans chevauchement ; « imposé par HA » en bas, au-dessus de la barre | `feature/t04-paysage` | OK 11 nov. (propriétaire) |
| V3 | « Intensité écran » à 40 %, « Intensité message » à 100 %, puis un message d'accueil (comme A1) | L'écran monte pendant le message, puis revient à 40 % à la fermeture (toucher ou 3 min) | `feature/t04-paysage` | OK 11 nov. (propriétaire) |
| V4 | « Intensité message » à 20 %, message d'accueil, pièce sombre | Écran plus sombre pendant le message, jamais illisible (plancher) | `feature/t04-paysage` | OK 11 nov. (propriétaire) |
| V5 | Écran éteint (veille), puis un message d'accueil | L'écran se rallume directement à « Intensité message » | `feature/t04-paysage` | OK 11 nov. (propriétaire) |
| V6 | Déplacer le curseur pendant un message affiché | La luminosité suit au relâchement ; disquette | — | OK 11 nov. (propriétaire) |
| V7 | Blueprint : « Intensité message » imposée à 60 % | Valeur appliquée sous 5 min, cadenas sur le curseur, « imposé par HA » ; « Ne pas imposer » le libère | `feature/t04-paysage` | OK 11 nov. (propriétaire) |
| V8 | Redémarrer le module | « Intensité message » gardée | — | OK 11 nov. (propriétaire) |

## W — Versions d'essai sans recherche ni publication « Latest » (D055, TODO T18)

Binaire de la branche `feature/t04-paysage`, version `0.12.0-dev`.

| N° | Action | Attendu | Bloque la fusion de | OK / KO |
|---|---|---|---|---|
| W1 | Démarrer un module avec le binaire `0.12.0-dev` de la branche, journal ouvert | « version d'essai : pas de recherche automatique » ; pas de flèche violette ni de tuile « Mise à jour » | `feature/t04-paysage` | OK : journal 10 nov. (`4c035fd`), écran 11 nov. (propriétaire) |
| W2 | Laisser le module passer 3 h du matin | Pas de « recherche de 3 h » dans le journal ; toujours `0.12.0-dev` le matin | — | Non vérifiable en 0.12.0 ; à la prochaine version d'essai |
| W3 | À propos, « Rechercher une mise à jour » | « Version 0.11.2 disponible » (bouton violet) ; un second toucher ouvre la confirmation, « Annuler » garde la version d'essai | `feature/t04-paysage` | OK 11 nov. (propriétaire) : « Version 0.12.0 disponible », 4,3" passée en 0.12.0 par le bouton violet |
| W4 | À la prochaine étiquette `-dev` (publication) | Release en **préversion**, pas « Latest » ; `releases/latest` reste sur la dernière version finale ; aucun module ni HA ne la propose | — (à la publication) | |
| W5 | À la publication de 0.12.0 | Release « Latest », page d'installation en 0.12.0 (comme S5) | — (à la publication) | OK 10 nov. : Release « Latest », manifeste et page en 0.12.0 |

## X — Verrouillage enfants (D056, TODO T12)

Binaire de la branche `feature/t12-verrou-enfants`, version `0.13.0-dev`, sur une S024C
(essai fait sur la Guition 4,3", 11 novembre 2026) ; blueprint du module
réimporté depuis la branche. X10 demande le binaire public et une mise à jour en
attente : à la prochaine publication.

| N° | Action | Attendu | Bloque la fusion de | OK / KO |
|---|---|---|---|---|
| X1 | Page de l'appareil dans HA, rubrique Configuration | Entité « Verrouillage enfants », arrêtée ; aucun cadenas sur le module | `feature/t12-verrou-enfants` (fusionnée) | OK 11 nov. (propriétaire, 4,3") |
| X2 | Activer « Verrouillage enfants » dans HA | En 1 s environ : cadenas orange dans la barre d'état, sur toutes les pages ; disquette quelques secondes, puis le cadenas revient | `feature/t12-verrou-enfants` (fusionnée) | OK 11 nov. (propriétaire, 4,3") |
| X3 | Verrouillé, accueil, chauffage allumé : toucher un préréglage, − / +, la glissière (toucher et glisser) | Tout est gris (pastille grise), rien ne bouge ; dans HA, le thermostat ne change pas | `feature/t12-verrou-enfants` (fusionnée) | OK 11 nov. (propriétaire, 4,3") |
| X4 | Verrouillé, page Scénarios : toucher un bouton | Boutons gris, « Verrouillage enfants » en haut ; aucun scénario lancé dans HA | `feature/t12-verrou-enfants` (fusionnée) | OK 11 nov. (propriétaire, 4,3") |
| X5 | Verrouillé, page Réglages : toucher chaque interrupteur et curseur | Tous gris avec cadenas, « verrouillage enfants » en bas ; aucune valeur ne change | `feature/t12-verrou-enfants` (fusionnée) | OK 11 nov. (propriétaire, 4,3") |
| X6 | Verrouillé : Menu, Météo, Planning, À propos, retour à l'accueil ; laisser l'écran s'éteindre puis le toucher | Navigation et consultation normales ; l'écran se rallume | `feature/t12-verrou-enfants` (fusionnée) | OK 11 nov. (propriétaire, 4,3") |
| X7 | Verrouillé : couper l'alimentation, rebrancher | Toujours verrouillé au redémarrage (cadenas, commandes grises) | `feature/t12-verrou-enfants` (fusionnée) | OK 11 nov. (propriétaire, 4,3") |
| X8 | Verrouillé : couper HA (ou le Wi-Fi) quelques minutes, puis le rétablir | Cadenas toujours là, point rouge ; après retour, toujours verrouillé | `feature/t12-verrou-enfants` (fusionnée) | OK 11 nov. (propriétaire, 4,3") |
| X9 | Désactiver « Verrouillage enfants » dans HA | Cadenas parti ; accueil, scénarios et réglages commandent de nouveau | `feature/t12-verrou-enfants` (fusionnée) | OK 11 nov. (propriétaire, 4,3") |
| X10 | Binaire public, mise à jour en attente, verrouillé | Tuile violette du Menu et bouton d'À propos gris, sans effet ; flèche violette et cadenas alternent ; HA peut toujours installer | — (à la publication) | |
| X11 | Blueprint : « Verrouillé » imposé ; puis désactiver l'entité dans HA | Verrouillé sous 5 min ; l'entité revient à « activée » sous 5 min ; « Ne pas imposer » rend la main à l'entité | `feature/t12-verrou-enfants` (fusionnée) | OK 11 nov. (propriétaire, 4,3") |
| X12 | Verrouillé, message d'accueil (comme A1) : toucher l'écran | Le message se ferme | — | OK 11 nov. (propriétaire, 4,3") |
| X13 | Pendant l'attente d'une consigne (− / + puis verrouiller dans les 2 s) | La consigne n'est pas envoyée, l'affichage revient à la valeur réelle | — | OK 11 nov. (propriétaire, 4,3") |

## AE — Émetteur infrarouge du module (TODO T05)

Montage et essais sur table : [INFRAROUGE.md](INFRAROUGE.md), schéma et procédure de
chaque essai. Sans module pour AE2 à AE5 (alimentation 3,3 V seule) ; broche GPIO22,
carte d'essai Guition JC2432W328C (propriétaire, 9 décembre 2026). Les essais avec le
firmware (D064) : AE6 à AE15, après AE1 à AE5 ; binaires publics des autres cartes :
AE16 à AE20 ; guide de réglage dans HA :
[INFRAROUGE.md](INFRAROUGE.md).

| N° | Action | Attendu | Bloque la fusion de | OK / KO |
|---|---|---|---|---|
| AE1 | Module alimenté, firmware actuel : 10 kΩ entre GPIO22 et GND sur le connecteur, mesurer GPIO22 | Proche de 0 V, ou entre 0,5 et 2,5 V : GPIO22 utilisable. Proche de 3,3 V : broche pilotée, ne pas brancher | `feature/t05-infrarouge` | OK 9 déc. (`a8adf08`, propriétaire) |
| AE2 | Montage sous 3,3 V, extrémité libre de R2 en l'air | Diode éteinte à la caméra du téléphone ; tension aux bornes de R1 proche de 0 V | `feature/t05-infrarouge` | OK 9 déc. (montage sur table, R1 33 Ω, 2N4401, propriétaire) |
| AE3 | Extrémité libre de R2 reliée au 3,3 V, 10 s au plus | Lueur à la caméra ; tension aux bornes de R1 entre 1,5 et 2,0 V | `feature/t05-infrarouge` | OK 9 déc. (montage sur table, R1 33 Ω, 2N4401, propriétaire) |
| AE4 | Retirer le fil de AE3 | Diode éteinte aussitôt | `feature/t05-infrarouge` | OK 9 déc. (montage sur table, R1 33 Ω, 2N4401, propriétaire) |
| AE5 | Juste après AE3, toucher R1 et Q1 | Tièdes au plus | `feature/t05-infrarouge` | OK 9 déc. (montage sur table, R1 33 Ω, 2N4401, propriétaire) |
| AE6 | Montage câblé sur GPIO22, puis `.\tools\build.ps1 run -Config hapanel_jc2432w328c_banc.yaml -Device <PORT_COM>` (USB), débrancher et rebrancher | Journal : version et SHA du commit, aucune erreur `remote_transmitter` ; écran, toucher, LED et accueil comme avant ; diode éteinte au démarrage (caméra) | `feature/t05-infrarouge` | OK 10 déc. (`9a1e77d`) : journal lu par l'agent le 9 déc. (version et SHA, 20 climatisations IR, émetteur sur GPIO22, aucune erreur, 139,8 Ko libres au démarrage) ; écran, toucher, LED et aucune émission au démarrage (propriétaire) |
| AE7 | Dans HA, entités du module | 20 entités « Clim IR … », toutes désactivées ; aucune autre entité ajoutée ni renommée | `feature/t05-infrarouge` | OK 10 déc. (`9a1e77d`, propriétaire) |
| AE8 | Activer « Clim IR Midea », la mettre en Froid 24 °C depuis HA | Lueur à la caméra ; la clim de la chambre de Charlotte bipe et passe en froid à 24 °C | `feature/t05-infrarouge` | OK 10 déc. (`9a1e77d`, propriétaire) |
| AE9 | Depuis HA : Chaud, Arrêt, consigne +1, préréglages proposés par l'entité | La clim suit chaque ordre | `feature/t05-infrarouge` | OK 10 déc. (`9a1e77d`, propriétaire) |
| AE10 | Automatisation du module : Thermostat « Clim IR Midea », Type d'appareil : Clim | Accueil Arrêt / Chaud / Froid ; glissière, + / − et préréglages du module commandent la clim (comme AD3 à AD6) | `feature/t05-infrarouge` | OK 10 déc. (`9a1e77d`, propriétaire) |
| AE11 | Redémarrer le module (bouton de HA, puis coupure d'alimentation) | Aucune émission au démarrage (la clim ne bipe pas) ; l'entité garde son dernier état | `feature/t05-infrarouge` | OK 10 déc. (`9a1e77d`, propriétaire) |
| AE12 | Portée : module à sa place définitive, ordre depuis l'accueil | La clim répond à chaque ordre ; noter la distance | `feature/t05-infrarouge` | OK 10 déc. (`9a1e77d`, propriétaire) : 3 m environ |
| AE13 | Mémoire libre (G6) : entités « Mémoire libre » et « Plus grand bloc libre » après 10 min | Relevé noté ; au moins 100 Ko libres et 60 Ko de plus grand bloc | `feature/t05-infrarouge` | OK 10 déc. (`9a1e77d`, propriétaire) : 132 Ko libres, plus grand bloc 80 Ko |
| AE14 | Agenda de la pièce (`agenda_piece.yaml`) pointé sur « Clim IR Midea » : événement « Froid 24 » | La clim passe en froid à 24 °C ; le module l'affiche | — | |
| AE15 | ESP-01 `clim-parents` débranché, une journée d'usage | Module, HA et agenda commandent la clim sans lui | — | OK 10 déc. (`9a1e77d`, propriétaire) |
| AE16 | ESP32-2432S024C : AE1 sur GPIO22, puis binaire public de la branche par USB (`hapanel_public.yaml`), montage câblé, refaire AE6 à AE8 | Comme AE1, AE6 à AE8 | `feature/t05-infrarouge-public` | AE1 OK 11 déc. (0 V, propriétaire) ; flash USB de `81995c2` réussi, journal (agent) : version et SHA, Wi-Fi et HA connectés, valeurs reçues, aucune erreur ; AE6 à AE8 à faire |
| AE17 | ESP32-2432S028 : même suite avec `hapanel_2432s028_public.yaml` | Comme AE16 | `feature/t05-infrarouge-public` | |
| AE18 | Guition JC4827W543 (4,3") : AE1 sur **GPIO17**, puis même suite avec `hapanel_jc4827w543_public.yaml` | Comme AE16. GPIO17 proche de 3,3 V à AE1 : ne pas câbler, passer sur GPIO18 | `feature/t05-infrarouge-public` | |
| AE19 | Module **sans** montage, binaire public de la branche : une journée d'usage, puis mémoire libre (G6) | Rien ne change à l'écran ni dans HA, sauf 20 entités « Clim IR … » désactivées ; S024C : au moins 100 Ko libres et 60 Ko de plus grand bloc | `feature/t05-infrarouge-public` | |
| AE20 | Après publication : mise à jour d'un module par l'entité Firmware de HA | Nouvelle version installée ; clim infrarouge active conservée, si le module en a une | — | |

## AD — Module : radiateur ou clim (D063, TODO T30)

Banc : JC2432W328C, `.\tools\build.ps1 run -Config hapanel_jc2432w328c_banc.yaml -Device <PORT_COM ou IP_PANNEAU>` ;
blueprint `module.yaml` de la branche `feature/t30-clim-module` réimporté
(`05_BUILD_AND_TEST.md`, « Blueprint importé depuis une branche »), automatisation du
module sur la clim de la chambre de Charlotte, **Type d'appareil : Clim**. Firmware
d'abord, blueprint ensuite.

| N° | Action | Attendu | Bloque la fusion de | OK / KO |
|---|---|---|---|---|
| AD1 | Firmware flashé, blueprint encore en Radiateur (ou ancien blueprint) | Accueil comme avant : glissière Éteint / Chauffage, cinq préréglages ; la clim en froid donne « Chauffage : indisponible » (radiateur attendu) | `feature/t30-clim-module` (fusionnée) || OK 9 déc. (`a8adf08`, propriétaire) |
| AD2 | Blueprint réimporté, Type d'appareil : Clim, enregistrer | En quelques secondes : glissière Arrêt / Chaud / Froid, pastille sur le mode réel ; journal `appareil clim`, `consigne_pas 1.0`, `prereglages none,boost,sleep` | `feature/t30-clim-module` (fusionnée) | OK 9 déc. (`a8adf08`, propriétaire) |
| AD3 | Glisser de Arrêt à Chaud, puis de Chaud à Froid, puis de Froid à Arrêt | Chaque mode envoyé et confirmé (pastille orange) ; la clim suit ; dans HA, l'état change | `feature/t30-clim-module` (fusionnée) | OK 9 déc. (`a8adf08`, propriétaire) |
| AD4 | Glisser d'Arrêt directement à Froid (toute la course) | Froid envoyé en une fois | `feature/t30-clim-module` (fusionnée) | OK 9 déc. (`a8adf08`, propriétaire) |
| AD5 | Toucher sans glisser chaque position ; glisser de moins d'un tiers de position | Rien n'est envoyé (D059) | `feature/t30-clim-module` (fusionnée) | OK 9 déc. (`a8adf08`, propriétaire) |
| AD6 | En Chaud puis en Froid : **+** et **−** | Pas de 1 °C, bornes 17 °C et la consigne maximale du blueprint (30 °C au plus) ; la clim suit | `feature/t30-clim-module` (fusionnée) | OK 9 déc. (`a8adf08`, propriétaire) |
| AD7 | En Chaud puis en Froid : Manuel, Nuit, Boost | Trois boutons seulement (Nuit à la place d'Éco, icône lune) ; préréglage envoyé et entouré de blanc ; la clim suit | `feature/t30-clim-module` (fusionnée) | OK 9 déc. (`a8adf08`, propriétaire) |
| AD8 | Arrêt | Préréglages et consigne masqués, LED éteinte | `feature/t30-clim-module` (fusionnée) | OK 9 déc. (`a8adf08`, propriétaire) |
| AD9 | LED : Chaud, Froid, Boost | Couleur de Confort, bleu, rouge, en respiration | `feature/t30-clim-module` (fusionnée) | OK 9 déc. (`a8adf08`, propriétaire) |
| AD10 | Dans HA, mettre la clim en déshumidification, puis en ventilation et en automatique (`heat_cool`) | « Clim : déshumidification » (puis ventilation, automatique) ; glissière grise sans pastille ; ni consigne ni préréglage actifs ; pas d'alarme ; retour en Chaud depuis HA : tout revient | `feature/t30-clim-module` (fusionnée) | OK 9 déc. (`a8adf08`, propriétaire) |
| AD11 | Verrouillage enfants activé, puis HA déconnecté, puis redémarrage du module | Commandes grises ; écran « Pas de communication » ; après redémarrage, glissière à trois positions dès la réception des valeurs | `feature/t30-clim-module` (fusionnée) | OK 9 déc. (`a8adf08`, propriétaire) |
| AD12 | Agenda de la pièce (`agenda_piece.yaml`, « Températures fixées ici ») : événement « Froid 24 » | La clim passe en froid à 24 °C ; le module l'affiche (complète Z26 à Z35) | — | |
| AD13 | Module d'un radiateur (S024C ou 4,3"), nouveau firmware par la mise à jour de HA, blueprint réimporté en Radiateur | Aucun changement : glissière, préréglages, pas de 0,5 °C, LED (non-régression) | `feature/t30-clim-module` (fusionnée) | |
| AD14 | Page À propos après quelques minutes | Mémoire libre et plus grand bloc (G6), du même ordre qu'avant (146,8 Ko au démarrage) | `feature/t30-clim-module` (fusionnée) | OK 9 déc. (`a8adf08`) : 132 Ko libres, plus grand bloc 76 Ko |

## AC — Carte Guition JC2432W328C, 2,8" capacitive (D062, TODO T28)

Banc : `.\tools\build.ps1 run -Config hapanel_jc2432w328c_banc.yaml -Device <PORT_COM>`
(`05_BUILD_AND_TEST.md`) ; après le premier flash, débrancher et rebrancher la carte
avant de juger écran et toucher.

| N° | Action | Attendu | Bloque la fusion de | OK / KO |
|---|---|---|---|---|
| AC1 | Premier flash USB, puis coupure d'alimentation ; journal du démarrage | Démarrage sans erreur ; ligne du tactile `cst816` avec l'identifiant de la puce (CST816 ou CST820) | `feature/t28-jc2432w328c` (fusionnée) |OK 8 déc. (journal : CST820 à 0x15, démarrage sans erreur) |
| AC2 | Écran d'accueil | Image entière, droite, en portrait, pas de bande brouillée ; bords noirs en haut et en bas comme les autres cartes 2432 | `feature/t28-jc2432w328c` (fusionnée) |OK 8 déc. (propriétaire : droite, sans parasite) |
| AC3 | Couleurs : préréglages Boost (rouge), Hors-gel (bleu), Éco (vert), textes blancs | Couleurs justes, ni inversées (rouge ↔ bleu) ni en négatif | `feature/t28-jc2432w328c` (fusionnée) |OK 8 déc. (propriétaire) |
| AC4 | Toucher les quatre coins et le centre ; lire `toucher x=… y=…` au journal | Coordonnées sous le doigt (0,0 en haut à gauche, 240,320 en bas à droite) ; boutons qui répondent au premier appui | `feature/t28-jc2432w328c` (fusionnée) |OK 8 déc. (journal : coins 9,9 / 238,8 / 15,309 / 204,308, centre 119,158, sans transform) |
| AC5 | Glissière Éteint / Chauffage, boutons − / + | Commandes fiables au doigt, comme la S024C | `feature/t28-jc2432w328c` (fusionnée) |Glissière absente sans HA (8 déc.) ; OK 9 déc. (propriétaire, module relié à HA) |
| AC6 | LED de face avant : préréglage Éco, puis Boost | Vert puis rouge, respiration (D017, D018) | `feature/t28-jc2432w328c` (fusionnée) |OK 8 déc. (propriétaire) |
| AC7 | Cacher puis éclairer la LDR ; journal `LDR … V` | La tension monte dans le noir ; intensité de la LED et rétroéclairage suivent (D023) | `feature/t28-jc2432w328c` (fusionnée) |OK 8 déc. (propriétaire : la luminosité de l'écran suit le capteur) |
| AC8 | Veille : 60 s sans toucher, puis un toucher | Écran éteint, rallumé au toucher sans commande envoyée (P4) | `feature/t28-jc2432w328c` (fusionnée) | OK 9 déc. (propriétaire) |
| AC9 | Page À propos après quelques minutes | Mémoire libre et plus grand bloc relevés (G6), du même ordre que la S024C | `feature/t28-jc2432w328c` (fusionnée) | OK 9 déc. (propriétaire) |
| AC10 | Binaire public installé (après publication) | Module ajouté à HA, mise à jour depuis le module vers le manifeste `jc2432w328c` | — (à la publication, `v0.15.0` publiée le 9 déc.) | |

## AB — Verrouillage enfants à deux choix dans le blueprint (D060, TODO T26)

Blueprint de la branche `feature/t25-tactile` réimporté (`05_BUILD_AND_TEST.md`,
« Blueprint importé depuis une branche ») ; firmware inchangé pour ce point.

| N° | Action | Attendu | Bloque la fusion de | OK / KO |
|---|---|---|---|---|
| AB1 | Automatisation d'un module, section Verrouillage enfants | Deux choix seulement : « Verrouillage enfants désactivé » (par défaut) et « Verrouillage enfants activé » | `feature/t25-tactile` (fusionnée) || OK 25 nov. (propriétaire, 4,3" : mise à jour immédiate à l'enregistrement) |
| AB2 | Choisir « activé », enregistrer | Cadenas et commandes grises sur le module en quelques secondes ; entité « Verrouillage enfants » sur marche dans HA | `feature/t25-tactile` (fusionnée) || OK 25 nov. (propriétaire, 4,3" : mise à jour immédiate à l'enregistrement) |
| AB3 | Choisir « désactivé », enregistrer | Cadenas parti en quelques secondes ; entité sur arrêt | `feature/t25-tactile` (fusionnée) || OK 25 nov. (propriétaire, 4,3" : mise à jour immédiate à l'enregistrement) |
| AB4 | Module verrouillé par l'entité, automatisation restée sur l'ancien « Ne pas imposer » (Guition 4,3" du 25 novembre 2026) | Après réimport du blueprint et un enregistrement de l'automatisation : déverrouillé en quelques secondes ; l'automatisation s'ouvre sans erreur, sinon choisir de nouveau une valeur | `feature/t25-tactile` (fusionnée) | Non fait (fusion demandée par le propriétaire le 25 nov. 2026) |
| AB5 | Préréglages avec un thermostat générique (away, activity) après import du blueprint de la branche | Boutons de préréglage en couleur, LED de la couleur du préréglage, Hors-gel et Boost envoyés en away et activity (D058 conservé) | `feature/t25-tactile` (fusionnée) | OK le 25 nov. 2026 (tous modules, après e252862 ; régression du premier import corrigée) |

## AA — Commandes protégées des touchers fantômes (D059, TODO T25)

Binaire public de la S024C de la branche `feature/t25-tactile`, version `0.15.0-dev`,
écrit par USB, puis coupure de l'alimentation. Journal : `hapanel.tactile`. Pour
provoquer le coupe-circuit sans toucher fantôme : sept commandes en moins d'une minute
(par exemple préréglages Éco, Confort, Éco, Confort…), chauffage allumé.

| N° | Action | Attendu | Bloque la fusion de | OK / KO |
|---|---|---|---|---|
| AA1 | Accueil, chauffage allumé : toucher brièvement le côté « Éteint » de la glissière | Rien ne change, aucune commande dans HA | `feature/t25-tactile` (fusionnée) || OK le 25 nov. 2026 (Guition 4,3", 0.15.0-dev) |
| AA2 | Faire glisser la pastille vers « Éteint », puis vers « Chauffage » | Le mode change chaque fois, comme avant ; journal : « mode : toucher (x, y), N ms, n en 60 s » | `feature/t25-tactile` (fusionnée) || OK le 25 nov. 2026 (Guition 4,3", 0.15.0-dev) |
| AA3 | Glisser la pastille de moins d'un tiers, puis relâcher | La pastille revient, rien n'est envoyé | `feature/t25-tactile` (fusionnée) || OK le 25 nov. 2026 (Guition 4,3", 0.15.0-dev) |
| AA4 | Sept commandes en moins d'une minute (préréglages, consigne, scénarios mêlés) | Les six premières partent ; la 7e non (journal WARN « commandes coupées ») ; commandes de l'accueil et scénarios grisés, « Tactile instable » sur la page Scénarios ; triangle rouge, LED rouge, tuile « Alarmes » | `feature/t25-tactile` (fusionnée) || OK le 25 nov. 2026 (Guition 4,3", 0.15.0-dev) |
| AA5 | Page Alarmes pendant la coupure | « Tactile instable », « Depuis … Commandes bloquées. Vérifier l'alimentation ; rétablies après 10 min sans toucher ou par Acquitter. » ; bouton **Acquitter** visible, même avec « Alerte LED » arrêtée | `feature/t25-tactile` (fusionnée) || OK le 25 nov. 2026 (Guition 4,3", 0.15.0-dev) |
| AA6 | **Acquitter** | Commandes de nouveau actives en 1 s ; l'alarme disparaît ; journal « commandes rétablies (acquittement) » | `feature/t25-tactile` (fusionnée) || OK le 25 nov. 2026 (Guition 4,3", 0.15.0-dev) |
| AA7 | Refaire AA4, puis ne plus toucher l'écran pendant 10 min | Commandes rétablies seules ; journal « commandes rétablies (calme) » ; alarme partie | `feature/t25-tactile` (fusionnée) || OK le 25 nov. 2026 (Guition 4,3", 0.15.0-dev) |
| AA8 | Refaire AA4, puis toucher l'écran (sans commande) toutes les 5 min | Toujours coupé tant que les touchers continuent ; rétabli 10 min après le dernier | `feature/t25-tactile` (fusionnée) | Non fait (fusion demandée par le propriétaire le 25 nov. 2026) |
| AA9 | Refaire AA4, puis couper l'alimentation et rebrancher | Commandes actives au démarrage, sans alarme « Tactile instable » | `feature/t25-tactile` (fusionnée) || OK le 25 nov. 2026 (Guition 4,3", 0.15.0-dev) |
| AA10 | Guition 4,3" : AA1, AA2, AA4 et la page Alarmes | Comme sur la S024C ; texte de l'alarme lisible en paysage | — (à la mise à jour de la 4,3") || OK le 25 nov. 2026 (Guition 4,3", 0.15.0-dev) |
| AA11 | Page À propos du module de test, après quelques minutes | Mémoire libre et plus grand bloc relevés (G6) | `feature/t25-tactile` (fusionnée) | Non fait (fusion demandée par le propriétaire le 25 nov. 2026) |

## Y — Alarmes et thermostat en sécurité (D057, TODO T22 et T21)

Binaire public de la S024C de la branche `feature/t22-alarmes`, version `0.14.0-dev`,
écrit par USB sur le module de la cuisine, puis coupure de l'alimentation (`09_PIEGES.md`).
Pour faire apparaître une alarme sans toucher aux capteurs : Outils de développement ›
États, choisir l'entité, changer la valeur, **Définir l'état** ; la vraie valeur revient
à la prochaine mesure du capteur. Une version `-dev` ne cherche pas de mise à jour
(D055) : Y13 se fait à la publication.

| N° | Action | Attendu | Bloque la fusion de | OK / KO |
|---|---|---|---|---|
| Y1 | HA relié, aucune anomalie : barre d'état, Menu, À propos, page Alarmes | Pas de triangle rouge ; pas de tuile « Alarmes » ; bouton gris « Aucune alarme » ; la page dit « Aucune alarme en cours. » ; LED de la couleur du préréglage | `feature/t22-alarmes` (fusionnée) | Reporté aux modules mis à jour en 0.14.0 (accord du propriétaire, 22 nov.) |
| Y2 | Rendre le thermomètre extérieur indisponible (Outils de développement › États, valeur `unavailable`, ou capteur éteint) | Sous 5 min : « Extérieur : indisponible » en orange sur l'accueil ; LED rouge clignotante ; triangle rouge clignotant dans la barre ; tuile rouge « Alarmes » à la 6e place du Menu ; bouton « Alarmes : 1 » rouge dans À propos | `feature/t22-alarmes` (fusionnée) | Vu en réel 22 nov. (cuisine : extérieur indisponible, thermostat en sécurité, acquittement au journal) |
| Y3 | Ouvrir la page Alarmes (tuile, puis bouton d'À propos), attendre quelques minutes | « Extérieur : indisponible » en orange, puis « Depuis moins d'une minute. Vérifier le thermomètre extérieur (pile, liaison). » ; la durée avance (« Depuis 3 min ») ; bouton **Acquitter** en bas, au-dessus de la maison | `feature/t22-alarmes` (fusionnée) | Vu en réel 22 nov. (cuisine : extérieur indisponible, thermostat en sécurité, acquittement au journal) |
| Y4 | **Acquitter** | La LED s'éteint aussitôt, le bouton disparaît ; triangle, tuile, bouton d'À propos et ligne de la page restent | `feature/t22-alarmes` (fusionnée) | Vu en réel 22 nov. (cuisine : extérieur indisponible, thermostat en sécurité, acquittement au journal) |
| Y5 | Après Y4, rendre aussi la température de la pièce indisponible | La LED reclignote, **Acquitter** revient ; la page liste deux alarmes ; « Alarmes : 2 » | `feature/t22-alarmes` (fusionnée) | Reporté aux modules mis à jour en 0.14.0 (accord du propriétaire, 22 nov.) |
| Y6 | Rétablir les deux valeurs (nombre dans Outils de développement, ou capteur rallumé) | Sous 5 min : plus de triangle, de tuile ni de ligne ; « Aucune alarme » ; LED de nouveau à la couleur du préréglage | `feature/t22-alarmes` (fusionnée) | Reporté aux modules mis à jour en 0.14.0 (accord du propriétaire, 22 nov.) |
| Y7 | Acquitter une alarme, la faire disparaître, puis la refaire apparaître | La LED reclignote | `feature/t22-alarmes` (fusionnée) | Reporté aux modules mis à jour en 0.14.0 (accord du propriétaire, 22 nov.) |
| Y8 | Réglages : « Alerte LED » arrêtée, puis une alarme ; puis la réactiver | Arrêtée : pas de clignotement ni de bouton **Acquitter**, triangle, tuile et page présents ; réactivée : la LED clignote et le bouton revient | `feature/t22-alarmes` (fusionnée) | Reporté aux modules mis à jour en 0.14.0 (accord du propriétaire, 22 nov.) |
| Y9 | Couper Home Assistant (ou l'intégration ESPHome du module), puis le Wi-Fi | Une seule alarme : « Home Assistant : pas de liaison », puis « Wi-Fi : pas de réseau » ; les températures ne sont pas listées en plus | `feature/t22-alarmes` (fusionnée) | Reporté aux modules mis à jour en 0.14.0 (accord du propriétaire, 22 nov.) |
| Y10 | Thermostat en sécurité (T21) : à l'occasion, ou dans Outils de développement › États, attribut `preset_mode` du thermostat mis à `safety` en gardant les autres | Accueil : « Thermostat en sécurité » en orange à la place de la ligne Extérieur, préréglages grisés et aucun entouré, glissière et consigne utilisables ; page : « Thermostat en sécurité », « Un capteur du thermostat ne répond plus. » ; LED rouge clignotante | `feature/t22-alarmes` (fusionnée) | Vu en réel 22 nov. (cuisine : extérieur indisponible, thermostat en sécurité, acquittement au journal) |
| Y11 | Verrouillage enfants actif, une alarme : page Alarmes, **Acquitter** | L'acquittement fonctionne ; triangle et cadenas alternent dans la barre | `feature/t22-alarmes` (fusionnée) | Reporté aux modules mis à jour en 0.14.0 (accord du propriétaire, 22 nov.) |
| Y12 | Une alarme acquittée : redémarrer le module (coupure) | Après le démarrage, l'alarme toujours présente fait de nouveau clignoter la LED | `feature/t22-alarmes` (fusionnée) | Reporté aux modules mis à jour en 0.14.0 (accord du propriétaire, 22 nov.) |
| Y13 | Binaire public, mise à jour en attente et une alarme | Tuile rouge « Alarmes » à la place de la violette ; flèche violette et triangle alternent ; bouton violet d'À propos toujours utilisable ; sans alarme, la tuile violette revient | — (à la publication) | |
| Y14 | Page À propos, S024C | Version, SHA, connexion, adresse IP, mémoire (deux lignes), bouton « Alarmes », bouton de recherche : rien ne se chevauche, tout au-dessus de la maison | `feature/t22-alarmes` (fusionnée) | OK 22 nov. (propriétaire) |
| Y15 | Guition 4,3" : page À propos, page Alarmes avec deux alarmes | À propos : bouton « Alarmes » à droite, sous la mémoire ; Alarmes : lignes lisibles, **Acquitter** au-dessus de la maison | — (à la mise à jour de la 4,3") | |
| Y16 | Page À propos du module de test, après quelques minutes | Mémoire libre et plus grand bloc relevés (G6) | `feature/t22-alarmes` (fusionnée) | Reporté aux modules mis à jour en 0.14.0 (accord du propriétaire, 22 nov.) |

## Z — Chauffage piloté par agenda (D058, TODO T23 ; présence : T24, Z17 à Z25 ; clim : T27, D061, Z26 à Z35)

Dans Home Assistant, sur **une** pièce d'abord, selon `docs/CHAUFFAGE.md` : thermostat
générique créé (§ 2), calendrier de la pièce (§ 3), blueprint importé depuis `main`
(branche `feature/chauffage-agenda` jusqu'à sa fusion le 6 décembre 2026) et
automatisation créée (§ 4). Thermostat Versatile Thermostat
de la pièce éteint pendant l'essai. Suivre dans **Paramètres › Automatisations ›
⋮ › Traces** et l'historique de l'interrupteur du fil pilote.

| N° | Action | Attendu | Bloque la fusion de | OK / KO |
|---|---|---|---|---|
| Z1 | Importer le blueprint par son URL (branche), créer l'automatisation | Import sans erreur ; saisies Calendrier, Thermostat, Hors événement et Correspondance (repliée) ; textes en français lisibles | `feature/chauffage-agenda` (fusionnée) | OK 23 nov. (propriétaire) |
| Z2 | Outils de développement › États, thermostat générique | `preset_modes` contient `comfort`, `eco`, `away`, `activity` (pas de `boost` : D058, complément) ; mode `heat` | `feature/chauffage-agenda` (fusionnée) | OK 23 nov. (Activité 23 °C saisie, préréglage appliqué en Z3) |
| Z3 | Événement « Boost » qui commence dans 2 min | À l'heure dite, préréglage `activity` ; l'interrupteur s'allume si la pièce est sous la consigne | `feature/chauffage-agenda` (fusionnée) | KO 23 nov. : `boost` inconnu du thermostat générique ; corrigé (Boost → `activity`, `9d015be`) ; **OK 23 nov.** (propriétaire : radiateur lancé) |
| Z4 | Fin de l'événement de Z3, sans autre événement | Préréglage `eco` (hors événement par défaut) | `feature/chauffage-agenda` (fusionnée) | OK 23 nov. (propriétaire : fin avancée à 21 h 32, radiateur coupé à l'heure) |
| Z5 | Deux événements qui se suivent sans trou : « Confort » puis « Éco » | `comfort`, puis `eco` à la jonction | `feature/chauffage-agenda` (fusionnée) || OK 25 nov. (propriétaire) |
| Z6 | Titres « hors gel », « ECO », « Réunion » | `away`, `eco`, `comfort` | `feature/chauffage-agenda` (fusionnée) || OK 25 nov. (propriétaire) |
| Z7 | Thermostat éteint (`off`), un événement commence ; puis le rallumer | Éteint : rien ne change, le mode reste `off` ; rallumé : le préréglage du moment est appliqué | `feature/chauffage-agenda` (fusionnée) || OK 25 nov. (propriétaire) |
| Z8 | Pendant un événement, changer le préréglage à la main (tableau de bord ou module) | Le réglage manuel tient jusqu'au prochain début ou fin d'événement | `feature/chauffage-agenda` (fusionnée) || OK 25 nov. (propriétaire) |
| Z9 | Redémarrer Home Assistant pendant un événement | Après le démarrage, le préréglage de l'événement est appliqué | `feature/chauffage-agenda` (fusionnée) || OK 25 nov. (propriétaire) |
| Z10 | Désactiver l'intégration du calendrier (entité indisponible) | Aucune action ni erreur ; la trace s'arrête à la condition | `feature/chauffage-agenda` (fusionnée) || OK 25 nov. (propriétaire) |
| Z11 | Correspondance Boost mise à `frost`, événement « Boost » | Préréglage inchangé ; avertissement `chauffage.agenda` au journal (Paramètres › Système › Journaux) ; remettre `boost` ensuite | `feature/chauffage-agenda` (fusionnée) || OK 25 nov. (propriétaire) |
| Z12 | Module HAPanel de la pièce, `module.yaml` de la branche réimporté, automatisation du module sur le thermostat générique : boutons Éco, Confort, Boost, Hors-gel, Manuel | Chacun appliqué dans HA : `eco`, `comfort`, `activity`, `away`, `none` ; l'icône pressée reste entourée ; consigne du préréglage affichée | `feature/chauffage-agenda` (fusionnée) || OK 25 nov. (propriétaire) |
| Z13 | Après la désinstallation de Versatile Thermostat (guide § 5) | Plus de dossier `custom_components/versatile_thermostat`, ni d'entité, ni de ressource de tableau de bord, ni de réparation ; fils pilotes commandés par les thermostats génériques | — (propriétaire, après la fusion) || OK 25 nov. (propriétaire) |
| Z14 | Événement « Hors-gel » sur plusieurs jours, commencé avant un créneau quotidien « Boost » de la période | Pendant le créneau Boost, le préréglage reste `away` (Hors-gel) ; à la fin du Hors-gel, préréglage du moment | `feature/chauffage-agenda` (fusionnée) | |
| Z15 | Après Z12, événement « Boost » puis « Hors-gel » dans le calendrier de la pièce | Sur le module : icône Boost entourée et LED rouge, puis Hors-gel entourée et LED bleue (préréglages non grisés) | `feature/chauffage-agenda` (fusionnée) | |
| Z16 | Module d'une pièce encore sur Versatile Thermostat, `module.yaml` de la branche : boutons Hors-gel et Boost | Comme avant : `frost` et `boost` appliqués, affichés entourés (aucune traduction) | `feature/chauffage-agenda` (fusionnée) || Sans objet 25 nov. (accord du propriétaire, « Z16 ok ») : Versatile Thermostat désinstallé (Z13), plus de module sur VT |
| Z17 | Blueprint réimporté ; automatisation de la pièce, section **Présence (option)** : vérifier **Activer la présence** éteint par défaut ; choisir un capteur, laisser l'option éteinte et bouger hors événement ; puis l'allumer, durée 5 min, plage par défaut | Option éteinte à la création ; éteinte, le mouvement ne change rien (Z1 à Z16 inchangés) ; allumée, Z18 à Z23 | `feature/chauffage-agenda` (fusionnée) | |
| Z18 | Hors événement (Éco), passer devant le capteur | Préréglage `comfort` dans la minute ; trace : déclencheur `presence` | `feature/chauffage-agenda` (fusionnée) | |
| Z19 | Après Z18, ne plus bouger | Retour à `eco` entre 5 et 6 min après le dernier passage à « off » du capteur ; un nouveau mouvement entre-temps relance la durée | `feature/chauffage-agenda` (fusionnée) | |
| Z20 | Pendant un événement « Éco » ou « Hors-gel », passer devant le capteur | Préréglage de l'événement inchangé (le planning prime) | `feature/chauffage-agenda` (fusionnée) | |
| Z21 | Présence en cours (Confort), un événement « Boost » commence puis finit ; bouger encore pendant l'événement | `activity` au début ; à la fin, `comfort` (présence de moins de 5 min), puis `eco` 5 min après le dernier mouvement | `feature/chauffage-agenda` (fusionnée) | |
| Z22 | Hors événement, Boost réglé à la main (module ou tableau de bord), puis mouvement et attente de la durée | Le Boost manuel tient : ni le mouvement ni la fin de présence ne le changent | `feature/chauffage-agenda` (fusionnée) | |
| Z23 | Plage de détection réglée sur une heure passée (ex. 08:00 à 09:00 l'après-midi), mouvement ; puis plage qui couvre l'heure actuelle et finit dans 2 min | Hors plage : rien ; dans la plage : `comfort`, puis `eco` à l'heure de fin même si l'on bouge | `feature/chauffage-agenda` (fusionnée) | |
| Z24 | Option allumée, deux déclencheurs de types différents (capteur de mouvement et lumière de la pièce), hors événement : allumer la lumière sans bouger devant le capteur, l'éteindre ; puis bouger devant le capteur seul | Lumière allumée : `comfort`, tenu tant qu'elle reste allumée ; `eco` 5 min après l'avoir éteinte (sans mouvement) ; mouvement seul : `comfort` comme en Z18 ; la liste des déclencheurs propose capteurs binaires, lumières, interrupteurs, entrées booléennes et ventilateurs | `feature/chauffage-agenda` (fusionnée) | |
| Z25 | Option allumée, deux capteurs IR de la même pièce dans **Déclencheurs de présence**, hors événement : bouger devant le capteur A seul, attendre 3 min, bouger devant le capteur B seul, puis ne plus bouger | `comfort` dès A ; toujours `comfort` 5 min après A (B a relancé la durée) ; `eco` 5 min après le dernier passage à « off » de B | `feature/chauffage-agenda` (fusionnée) | |
| Z26 | Blueprint réimporté ; automatisation existante d'un radiateur, sans rien changer ; refaire Z3 et Z4 | Nom « Chauffage et clim — agenda d'une pièce » ; « Préréglages de l'appareil (plutôt radiateur) » choisi par défaut ; Boost puis Éco comme avant | `feature/chauffage-agenda` (fusionnée) | |
| Z27 | Automatisation d'une clim, « Comment appliquer » selon `preset_modes` ; clim éteinte ; événement « Froid 25 » qui commence dans 2 min | La clim s'allume en froid (`cool`), consigne 25 °C | `feature/chauffage-agenda` (fusionnée) | |
| Z28 | Événement « Chaud 21,5 », clim en froid | Passage en chaud (`heat`), consigne 21,5 °C | `feature/chauffage-agenda` (fusionnée) | |
| Z29 | « Températures fixées ici » ; événement « Froid éco », puis « Froid » seul | Consigne 28 °C, puis 25 °C (Confort froid par défaut) | `feature/chauffage-agenda` (fusionnée) | |
| Z30 | Hors événement **Arrêt** ; fin d'un événement « Froid 25 » | La clim s'éteint (`off`) à la fin de l'événement | `feature/chauffage-agenda` (fusionnée) | |
| Z31 | Hors événement **Arrêt**, clim éteinte ; événement « Confort » (sans mode) | La clim reste éteinte (le mode n'est changé que par Chaud, Froid ou Arrêt) | `feature/chauffage-agenda` (fusionnée) | |
| Z32 | Pendant « Froid 25 », passer la clim en chaud à la main ; puis l'éteindre à la main | Le mode manuel est respecté : ni retour en froid ni consigne changée ; la clim reste éteinte jusqu'au prochain changement du calendrier | `feature/chauffage-agenda` (fusionnée) | |
| Z33 | Événement « Arrêt » | La clim s'éteint | `feature/chauffage-agenda` (fusionnée) | |
| Z34 | Radiateur (thermostat générique), événement « Confort 21 » | Préréglage remis à `none`, consigne 21 °C ; à la fin, préréglage hors événement (`eco`) | `feature/chauffage-agenda` (fusionnée) | |
| Z35 | Clim limitée (par exemple 16 à 30 °C), « Températures fixées ici », événement « Froid hors-gel » | Consigne 30 °C (32 bornée au maximum) ; aucun message d'erreur | `feature/chauffage-agenda` (fusionnée) | |

## R — Documentation publique sans élément personnel (D052)

Sur GitHub, branche `docs/t02-projet-publiable` choisie dans le menu des branches.

| N° | Action | Attendu | Bloque la fusion de | OK / KO |
|---|---|---|---|---|
| R1 | Lire le README, puis `INSTALLATION.md`, `CONFIGURATION.md` et `UTILISATION.md` | Aucun nom réel de module (seulement `hapanel-1a2b3c` en exemple), aucune de vos pièces, aucun nom de réseau ; capture 11 d'`INSTALLATION.md` : suffixe du réseau du module masqué | `docs/t02-projet-publiable` (fusionnée) | OK 9 nov. (`512ca63`) |
| R2 | README, paragraphe sur le journal de développement | Clair pour un visiteur : il comprend que le reste de `docs/` décrit votre installation à titre d'exemple | `docs/t02-projet-publiable` (fusionnée) | OK 9 nov. (`512ca63`) |

## S — Page d'installation par carte (D044)

Avant la fusion : page construite et servie en local depuis la Release `v0.11.0`
(`DEPLOIEMENT_PUBLIC.md` § 1, « Essayer la page en local »), adresse
<http://localhost:8765>. S1 à S4 se font en suivant `INSTALLATION.md`, étapes 1 à 3,
en remplaçant l'adresse de la page par celle-ci. S2 efface la carte : si le module est
connu de HA, le supprimer de HA avant (`09_PIEGES.md`). S5 et S6 se font à la
publication.

| N° | Action | Attendu | Bloque la fusion de | OK / KO |
|---|---|---|---|---|
| S1 | Ouvrir la page dans Chrome ou Edge | Titre « Installer HAPanel », version `0.11.0`, trois cartes, un bouton **Installer** bleu sous chacune ; textes lisibles, rien qui déborde | `feature/page-installation` (fusionnée) | OK 9 nov. (propriétaire, page locale) |
| S2 | Carte branchée : **Installer** sous sa carte, port, **Install HAPanel**, **Install** | Libellés du guide ; **Installation complete!** après environ 2 min ; noter si une fenêtre ou un bouton diffère du guide | `feature/page-installation` (fusionnée) | OK 9 nov. (propriétaire), fenêtres conformes ; essai fait avec la case **Erase device**, retirée ensuite (effacement imposé). Sans la case : à revoir à la publication (S8) |
| S3 | **Next**, puis Wi-Fi : réseau, mot de passe, **Connect** | « Configure Wi-Fi » ; le module rejoint le Wi-Fi ; noter le message et les boutons de fin | `feature/page-installation` (fusionnée) | OK 9 nov. (propriétaire) |
| S4 | Couper l'alimentation, rebrancher sur le bloc secteur ; dans HA, ajouter le module (`CONFIGURATION.md` § 1) et le rattacher à son automatisation | Écran juste ; module découvert et ajouté sans clé à saisir ; accueil rempli | `feature/page-installation` (fusionnée) | OK 9 nov. (propriétaire) : écran et accueil justes ; **ajout seulement par l'adresse IP** (la découverte demandait une clé, `09_PIEGES.md`) |
| S5 | À la publication de la première version finale qui contient D044 : réglage unique fait (`DEPLOIEMENT_PUBLIC.md` § 1), puis Actions › Publication | Tâches « publier » et « page » réussies ; <https://cnuma.github.io/HAPanel/> affiche la nouvelle version ; S1 sur cette adresse | — (à la publication) || OK 9 nov. (`v0.11.1`, vérifié par l'agent) : tâches « publier » et « page » réussies ; page en 0.11.1, trois cartes, manifestes en `new_install_prompt_erase: false`, binaires et ESP Web Tools servis (200) |
| S6 | Première version `-dev` publiée après D044 | La Release est créée, la tâche « page » est sautée, la page garde la version finale | — (à la publication) | |
| S7 | Ouvrir la page sur un téléphone | « Navigateur non compatible… » à la place des boutons **Installer** | — | |
| S8 | Page publiée (après S5), une carte déjà dans HA : la supprimer de HA, l'installer par la page, l'ajouter dans HA | Pas de fenêtre **Erase device** ; **Confirm Installation** annonce l'effacement ; module ajouté (découverte ou adresse IP) | — (à la publication) | |
