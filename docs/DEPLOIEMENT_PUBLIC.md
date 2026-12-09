# Déploiement public — HAPanel (D039, D037 révisée)

Procédure du binaire public, sans secret : publication sur GitHub, page
d'installation (D044), première installation d'un module, adoption dans Home Assistant, mises à jour depuis Home
Assistant. C'est le mode de déploiement de **tous les modules de la maison** (D037
révisée), validé par la partie J du cahier de tests. Ce document s'adresse au
développeur ; le guide pas à pas pour un débutant est
[INSTALLATION.md](INSTALLATION.md).

Les configurations privées (`hapanel.yaml`, `hapanel_banc.yaml`, secrets compilés,
mise à jour depuis le PC par `tools/build.ps1 upload`) ne servent plus qu'aux modules
de test de l'atelier.

## 1. Publier une version

1. Le commit à publier est poussé sur GitHub. Le fichier `VERSION` donne la base de
   la version, par exemple `0.8.0-dev`. `NOUVEAUTES.md` contient une ligne courte pour
   cette version, sous `## <version>` (`## 0.8.0` suffit pour `0.8.0-dev.1`) : c'est le
   résumé affiché par le module avant l'installation et par HA (D047). Sans ligne,
   la publication le signale (avertissement dans Actions) et rien ne s'affiche.
2. Créer et pousser l'étiquette, dont la version commence par le contenu de
   `VERSION` :

   ```powershell
   git tag v0.8.0-dev.1
   git push origin v0.8.0-dev.1
   ```

3. GitHub Actions lance « Publication » (onglet **Actions** du dépôt, environ 6 min) :
   il compile une configuration publique par carte et crée la Release `v0.8.0-dev.1`
   avec, pour chaque carte, trois fichiers (D041) :

   | Carte | Configuration | Première installation | Mise à jour | Manifeste |
   |---|---|---|---|---|
   | ESP32-2432S024C (2,4", capacitif) | `hapanel_public.yaml` | `hapanel-2432s024c-factory.bin` | `hapanel-2432s024c-ota.bin` | `manifest.json` |
   | ESP32-2432S028, deux prises USB (2,8", résistif) | `hapanel_2432s028_public.yaml` | `hapanel-2432s028-factory.bin` | `hapanel-2432s028-ota.bin` | `manifest-2432s028.json` |
   | Guition JC4827W543 (4,3", ESP32-S3, D049) | `hapanel_jc4827w543_public.yaml` | `hapanel-jc4827w543-factory.bin` | `hapanel-jc4827w543-ota.bin` | `manifest-jc4827w543.json` |
   | Guition JC2432W328C (2,8", capacitif, D062), depuis 0.15.0 | `hapanel_jc2432w328c_public.yaml` | `hapanel-jc2432w328c-factory.bin` | `hapanel-jc2432w328c-ota.bin` | `manifest-jc2432w328c.json` |

   Le manifeste de la S024C garde le nom `manifest.json` : son adresse est compilée
   dans les modules déjà installés. Jusqu'à `v0.8.1` incluse, la Release ne contenait
   que la S024C, sous les noms `hapanel-factory.bin` et `hapanel-ota.bin`.
4. Vérifier la Release : les douze fichiers sont présents ; une version finale est
   marquée **Latest**, une version `-dev` (ou `-beta`, `-rc`) est une **préversion**,
   jamais « Latest » : ni HA ni les modules ne la voient (D055) ;
   `manifest-jc4827w543.json` porte `"chipFamily": "ESP32-S3"`, les trois
   autres `"ESP32"` (D049).
5. Version finale seulement (`0.12.0`, sans suffixe) : la tâche « page » publie la
   page d'installation par carte (D044). Vérifier que <https://cnuma.github.io/HAPanel/>
   affiche la nouvelle version. Une version `-dev` ne change pas la page.

### Réglage unique : GitHub Pages (D044)

À faire une fois, avant la première version finale publiée avec la page, avec un
compte qui administre le dépôt (`gh` connecté), dans PowerShell :

```powershell
gh api -X POST repos/cnuma/HAPanel/pages -f build_type=workflow
'{"deployment_branch_policy":{"protected_branches":false,"custom_branch_policies":true}}' | gh api -X PUT repos/cnuma/HAPanel/environments/github-pages --input -
gh api -X POST repos/cnuma/HAPanel/environments/github-pages/deployment-branch-policies -f name='v*' -f type=tag
gh api repos/cnuma/HAPanel/pages -q .html_url
```

La première ligne active GitHub Pages, publié par GitHub Actions. Les deux suivantes
ouvrent l'environnement `github-pages` aux étiquettes `v*` : sans elles, il n'accepte
que la branche par défaut, et la tâche « page » d'une publication serait refusée. La
dernière doit répondre `https://cnuma.github.io/HAPanel/`. Fait le 9 novembre 2026 ;
GitHub a aussi créé une règle pour la branche `main`, laissée en place.

### Essayer la page en local

Sans rien publier : construire la page avec les fichiers d'une Release finale déjà
publiée, puis l'ouvrir en local (le navigateur autorise l'accès au port USB depuis
`localhost`). Dans PowerShell, à la racine du dépôt :

```powershell
gh release download v0.11.0 -D "$env:TEMP\hapanel_rel" --clobber
& "$env:ProgramFiles\Git\bin\bash.exe" tools/construire_page.sh "$env:TEMP\hapanel_rel" 0.11.0 "$env:TEMP\hapanel_site"
.\.venv\Scripts\python -m http.server 8765 --bind 127.0.0.1 -d "$env:TEMP\hapanel_site"
```

Ouvrir <http://localhost:8765> dans Chrome ou Edge ; **Ctrl+C** arrête le serveur. La
page installe alors la version de cette Release.

### Captures de la fenêtre d'installation

Les captures 04 à 09 d'`INSTALLATION.md` sont des maquettes : le vrai composant d'ESP
Web Tools, placé dans chaque état sans carte branchée, avec un module et un réseau
fictifs (aucune donnée à masquer). Après avoir construit la page en local (ci-dessus) :

```powershell
Copy-Item tools\maquette_fenetre_installation.html "$env:TEMP\hapanel_site\"
```

Le serveur lancé, ouvrir
`http://localhost:8765/maquette_fenetre_installation.html?etat=<état>` pour chaque
état (`tableau`, `confirmation`, `ecriture`, `fin`, `wifi`, `connecte`), capturer
(Edge sans fenêtre, `09_PIEGES.md`, avec `--window-size=700,700`) et recadrer sur la
fenêtre. Le nom du fichier `install-dialog-….js` chargé par la maquette change avec la
version d'ESP Web Tools : le mettre à jour en même temps qu'`EWT_VERSION`.

**Forme des versions :** toujours `X.Y.Z-dev.N`, puis `X.Y.Z`, sans suffixe ajouté.
HA ne propose une mise à jour que si la version publiée est plus récente que
l'installée ; or il juge incomparables `0.8.0-dev.3-usb` et `0.8.0-dev.4` (constaté le
5 novembre 2026) : l'entité reste « À jour ». Un binaire de test local ne porte donc
pas de suffixe ; s'il en porte un, lancer l'action `update.install` de HA sur
l'entité Firmware (à confirmer, cahier J6).

Le binaire publié ne contient aucun secret : la configuration publique n'en lit
aucun (`secrets.yaml` n'existe pas sur GitHub).

## 2. Première installation d'un module

Il faut un ordinateur avec Chrome ou Edge, un câble USB de données et le module. Le
guide pas à pas, avec les captures, est [INSTALLATION.md](INSTALLATION.md).

1. Ouvrir la page d'installation <https://cnuma.github.io/HAPanel/> (D044), brancher
   le module, **Installer** sous sa carte, choisir son port (« USB Serial (COM…) »),
   **Connexion**.
2. Fenêtre d'ESP Web Tools : **Install HAPanel** ; **Confirm Installation**,
   **Install** (la page efface toujours le module, D044). Attendre **Installation
   complete!** (environ 2 min), puis **Next**. Module déjà connu de HA : le supprimer
   de HA avant, l'ajouter de nouveau ensuite, par son adresse IP si HA demande une clé
   (`09_PIEGES.md`).
3. Fenêtre « Configure Wi-Fi » (Improv) : choisir le réseau, saisir son mot de
   passe, **Connect**.
4. **Couper l'alimentation** (débrancher, rebrancher), puis seulement juger l'écran
   et le toucher : sans broche de remise à zéro (Guition 4,3"), l'écran garde l'état
   du logiciel précédent jusqu'à la coupure (couleurs inversées, image à 180°).

**Version `-dev` :** la page n'installe que la dernière version finale. Pour une
`-dev`, télécharger `hapanel-<carte>-factory.bin` de sa Release (tableau du § 1), ouvrir
<https://web.esphome.io>, **Connection**, choisir le port, petite flèche « Installer »
(pas « Préparation pour la première utilisation », qui installe le logiciel ESPHome de
base), **Choisir un fichier**, **Installer** ; puis le Wi-Fi comme au point 3. Un
binaire d'une autre carte s'installe, mais l'écran reste noir ou le tactile muet.

**Sans câble ou si Improv échoue :** dans les 15 min qui suivent la mise sous
tension, le module ouvre un point d'accès Wi-Fi à son nom (`hapanel-xxxxxx`). S'y
connecter avec un téléphone : une page s'ouvre pour choisir le réseau. Passé ce délai,
couper et rétablir l'alimentation pour rouvrir la fenêtre.

## 3. Adoption dans Home Assistant

1. **Paramètres › Appareils et services** : HA signale un appareil ESPHome découvert,
   `HAPanel xxxxxx (hapanel-xxxxxx)`. **Ajouter**, **Valider**, puis pièce et
   **Terminer**.
2. HA envoie au module une clé de chiffrement qu'il crée lui-même ; le module la garde
   et n'accepte plus que cette clé. Aucune clé n'est à saisir.
3. Importer le blueprint et créer l'automatisation du module :
   `docs/CONFIGURATION.md`.

Aucune clé n'a été demandée lors du test du 5 novembre 2026 (cahier J3, J4). **Si HA
en demande une**, noter ce que HA affiche et ne rien saisir.

**Module qui tournait avec le binaire privé** (passage au binaire public) : refaire
le § 2 ; le Wi-Fi est à ressaisir. Même démarche dans HA qu'au § 5.

## 4. Mettre à jour un module

1. Une fois la nouvelle Release publiée (§ 1), l'entité **Firmware** du module
   passe à « Mise à jour disponible » ; depuis 0.10.0, le module le montre aussi : flèche
   violette qui clignote dans la barre du haut, deux éclairs violets de la LED toutes les
   10 s (D045, [UTILISATION.md](UTILISATION.md)). Le module vérifie 10 s après sa
   première connexion au Wi-Fi, puis chaque nuit à 3 h, heure de HA (D047). Pour
   forcer : bouton « Rechercher une mise à jour » de la page À propos, ou redémarrer
   le module ; l'action « Mettre à jour l'entité » de HA ne déclenche pas la
   vérification (constaté le 5 nov.). Le module peut aussi installer lui-même :
   Menu, tuile violette « Mise à jour », Installer (D047).
   Juste après une publication, HA peut encore proposer la version précédente, vue
   à la dernière vérification : redémarrer le module, puis vérifier la version
   proposée avant d'installer (sinon, deux mises à jour successives, sans dégât).
2. **Mettre à jour** (fenêtre « Firmware »). Le module télécharge le binaire depuis GitHub, vérifie son
   empreinte (MD5), l'écrit et redémarre (2 à 3 min).
3. Vérifier l'entité **Version** : elle donne la nouvelle version et son SHA.

Le Wi-Fi et la clé ne sont pas à ressaisir : ils sont gardés en flash. Chaque module
lit le manifeste de sa carte : HA ne lui propose jamais le binaire d'une autre carte.

## 5. Remise à zéro

Pour céder un module ou repartir de zéro : refaire le § 2, dont l'écriture efface le
module. Le Wi-Fi et la clé sont effacés ; dans HA, supprimer l'ancien appareil
avant de l'adopter de nouveau, puis rouvrir l'automatisation du module et l'y choisir
de nouveau dans « Panneau » : sans cela, l'accueil n'affiche rien de la maison.
Sans suppression préalable, HA propose de réassocier le module en prévenant que la
connexion ne sera plus chiffrée : refuser (D010), supprimer l'appareil, puis
l'adopter de nouveau ; il reçoit une nouvelle clé (constaté le 7 novembre 2026,
cahier J14).
