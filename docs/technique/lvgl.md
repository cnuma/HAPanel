# packages/lvgl.yaml

## Rôle

Le socle graphique commun à toutes les cartes et à toutes les pages :

- les **polices** (texte, titre, icônes) ;
- la configuration de **LVGL** (écran, tactile, mémoire de dessin) ;
- la **barre d'état** en haut et le **bouton Accueil** en bas, communs à toutes les
  pages (D036) ;
- la page **« À propos »** : version, SHA, connexion à Home Assistant, adresse IP,
  mémoire, recherche de mise à jour et bouton Alarmes ;
- le **suivi de la connexion à Home Assistant**, qui déclenche la liaison
  ([liaison_ha.md](liaison_ha.md)) ;
- le signal « enregistrement » (disquette) et la rotation des icônes de la barre.

Sans lui, aucune page ne s'affiche et le module ne sait jamais qu'il est connecté
à Home Assistant (P2).

## Dépendances

- **Utilise :**
  - `ecran` et `tactile`, déclarés par le fichier matériel de la carte
    ([hardware.md](hardware.md)) ;
  - les substitutions de format `ecran_largeur`, `fmt_texte_largeur`, `fmt_apr_…` et
    `fmt_barre_…`, déclarées dans `format_portrait.yaml` ou `format_paysage.yaml`
    (D053) ;
  - `version` et `git_sha`, injectées par `tools/build.ps1` (G5) ;
  - des éléments d'autres fichiers : `page_accueil` et `page_menu` (navigation),
    `page_alarmes` et `alarmes_actives` (`pages/alarmes.yaml`), `verrou_enfants`
    (`verrou_enfants.yaml`), `maj_rechercher` (`acces_public.yaml`),
    `liaison_connectee` et `liaison_deconnectee` (`liaison_ha.yaml`).
- **Fournit :**
  - `police_texte`, `police_titre`, `police_icones` à toutes les pages ;
  - `lbl_barre_titre`, que chaque page met à jour dans son `on_load` ;
  - `ha_connecte_affiche`, l'état de connexion lu par l'accueil, la météo, le
    planning, les scénarios et la veille ;
  - `enregistrement_signaler`, appelé par `led_veille.yaml`, `message_accueil.yaml`
    et `verrou_enfants.yaml` ;
  - `maj_disponible` et `apropos_maj_trouvee`, écrits par `acces_public.yaml`.

## Bloc par bloc

### Bloc `font`

| id | Police | Taille | Glyphes | Usage |
|---|---|---|---|---|
| `police_texte` | Roboto | 16 | `GF_Latin_Core` (latin avec accents) | Police par défaut de LVGL (`text_font`) et de la barre d'état |
| `police_titre` | Roboto 500 (demi-gras) | 22 | `GF_Latin_Core` | Grandes valeurs : températures, titres de la météo et du planning |
| `police_icones` | Material Design Icons 7.4.47 (celles de Home Assistant) | 24 | 20 glyphes listés un par un | Toutes les icônes |

Les polices sont téléchargées à la première compilation (Google Fonts, jsDelivr) :
accès Internet requis ([05_BUILD_AND_TEST.md](../codex/05_BUILD_AND_TEST.md)).

**Glyphes de `police_icones`**, dans l'ordre de la liste `glyphs` (G6 : seuls ceux-ci
sont compilés, un caractère absent s'affiche vide) :

| Code | Icône MDI | Usage |
|---|---|---|
| `F02DC` | home | Bouton Accueil |
| `F09DE` | circle-medium | Préréglage Manuel |
| `F0717` | snowflake | Hors-gel |
| `F032A` | leaf | Éco |
| `F04B9` | sofa | Confort |
| `F14DE` | rocket-launch | Boost |
| `F05AA` | wifi-off | Wi-Fi absent (D015) |
| `F0319` | lan-disconnect | HA déconnecté (D015) |
| `F0595` | weather-partly-cloudy | Tuile Météo (D019) |
| `F00F0` | calendar-clock | Tuile Planning (D020) |
| `F0D19` | play-box-multiple | Tuile Scénarios (D024) |
| `F035C` | menu | Bouton Menu de la barre |
| `F02FD` | information-outline | Tuile À propos (D025) |
| `F0156` | close | Fermeture du message d'accueil (D028) |
| `F0493` | cog | Tuile Réglages (D031) |
| `F033E` | lock | Réglage imposé (D031) et verrouillage enfants (D056) |
| `F0193` | content-save | Enregistrement en cours (D035) |
| `F005F` | arrow-up-bold-circle | Mise à jour disponible (D045) |
| `F0026` | alert | Alarmes (D057) |
| `F0594` | weather-night | Préréglage Nuit d'une clim (D063) |

### Bloc `text_sensor`

| id | Type | Nom dans HA | Rôle |
|---|---|---|---|
| `apropos_ip` | `wifi_info`, `ip_address` | aucun (`internal: true`) | Adresse IP du module, publiée par ESPHome à chaque changement. Son `on_value` écrit « Adresse IP : … » dans `lbl_apropos_ip`, ou « aucune » pour une adresse vide ou `0.0.0.0`. Interne : aucune entité de plus dans HA (G10). |

### Bloc `globals`

| id | Type | Initial | Rôle | Écrit par | Lu par |
|---|---|---|---|---|---|
| `maj_disponible` | `bool` | `false` | Une mise à jour du firmware attend (D045) | `acces_public.yaml` (entité `maj_firmware`) ; toujours faux dans le binaire privé | Rotation des icônes (ci-dessous), `led_veille.yaml`, `pages/alarmes.yaml` |
| `apropos_maj_trouvee` | `bool` | `false` | La recherche a trouvé une version : le toucher suivant ouvre la confirmation au lieu de chercher de nouveau (D047) | `acces_public.yaml` ; remis à faux par l'`on_load` de `page_apropos` | `acces_public.yaml` |
| `ha_connecte_affiche` | `int` | `0` | État de connexion affiché : 0 non connecté, 1 connecté. Sert aussi à ne redessiner qu'au changement | Suivi de connexion (intervalle de 2 s) | Accueil, météo, planning, scénarios, veille de `led_veille.yaml` |

Aucun n'est gardé en flash : tout repart de l'état « non connecté » au démarrage (P3).

### Bloc `lvgl` : réglages généraux

| Clé | Valeur | Rôle |
|---|---|---|
| `displays` / `touchscreens` | `ecran` / `tactile` | Écran et tactile du fichier matériel ; mêmes `id` sur toutes les cartes. |
| `buffer_size` | `25%` | Mémoire de dessin : un quart de l'écran. Valeur recommandée sans PSRAM ; explicite, donc sans repli : un échec d'allocation met LVGL en échec, visible dans les journaux ([04_DEVELOPMENT_RULES.md](../codex/04_DEVELOPMENT_RULES.md)). |
| `resume_on_input` | `false` | Le toucher ne réveille pas LVGL de lui-même : le réveil est fait par `led_veille.yaml`, au relâchement du doigt, pour que le toucher qui rallume l'écran n'actionne pas un bouton (D017). |
| `bg_color` / `text_color` | noir / blanc | Couleurs par défaut des pages. |
| `text_font` | `police_texte` | Police par défaut. |

### Page `page_apropos`

**`on_load`** : écrit « À propos » dans `lbl_barre_titre`, remet « Rechercher une mise à
jour » dans `lbl_apropos_maj`, remet `apropos_maj_trouvee` à faux et retire la couleur
violette du bouton (`lv_obj_remove_local_style_prop`) : le résultat d'une recherche
précédente ne reste pas affiché (D047).

| id | Type | Position | Contenu | Mis à jour par |
|---|---|---|---|---|
| `lbl_apropos_version` | label | `fmt_apr_version_y` | `HAPanel ${version}` | Fixe, à la compilation |
| `lbl_apropos_sha` | label | `fmt_apr_sha_y` | `SHA ${git_sha}` ; `+modif` si des fichiers n'étaient pas commités | Fixe |
| `lbl_apropos_connexion` | label | `fmt_apr_connexion_y` | « Home Assistant : connecté » en vert ou « non connecté » en rouge | Suivi de connexion |
| `lbl_apropos_ip` | label | `fmt_apr_ip_y` | « Adresse IP : … » | `apropos_ip` |
| `lbl_apropos_memoire` | label | `fmt_apr_memoire_x`, `fmt_apr_memoire_y`, largeur 216, retour à la ligne | Mémoire interne libre et plus grand bloc libre, en Ko (G6) | Intervalle de 10 s |
| `btn_apropos_maj` | bouton | `fmt_apr_maj_y`, largeur `fmt_texte_largeur`, hauteur `fmt_apr_maj_h` | Recherche d'une mise à jour (D047) ; `on_click` : `maj_rechercher`. **Masqué** par défaut : seul le binaire public l'affiche | `acces_public.yaml` (affichage, couleur) ; `verrou_enfants.yaml` (grisé) |
| `lbl_apropos_maj` | label du bouton | centré | Libellé, puis résultat de la recherche | `acces_public.yaml` |
| `btn_apropos_alarmes` | bouton | `fmt_apr_alarmes_x`, `fmt_apr_alarmes_y`, `fmt_apr_alarmes_l` × `fmt_apr_alarmes_h` | Ouvre `page_alarmes` (D057). Toujours visible | `pages/alarmes.yaml` (rouge avec le nombre d'alarmes, gris sinon) |
| `lbl_apropos_alarmes` | label du bouton | centré | « Aucune alarme » ou le nombre d'alarmes | `pages/alarmes.yaml` (`alarmes_rafraichir`) |

### Couche commune `top_layer`

Dessinée par-dessus toutes les pages. Les pages commencent sous la barre (y ≥ 38).

**Bouton Accueil, `obj_nav`** : bandeau gris de 42 px en bas, `y: -2` (dernières
rangées laissées noires, voir le piège plus bas), largeur `ecran_largeur`. **Masqué au
démarrage** : la page de démarrage est l'accueil, qui n'en a pas (D036) ;
`pages/accueil.yaml` le montre en quittant l'accueil et le masque en y revenant.

| id | Type | Rôle |
|---|---|---|
| `obj_nav` | obj | Bandeau du bas |
| `btn_nav_accueil` | bouton, icône maison | Affiche `page_accueil`, sans animation |

**Barre d'état, `obj_barre`** : bandeau gris de 34 px en haut, `y: 2`, largeur
`ecran_largeur`. Particularités :

- `text_color` et `text_font` sont redonnés : la couche commune n'hérite pas du texte
  blanc des pages, et le titre serait invisible sur le gris ;
- `overflow_visible: true` laisse la zone de toucher du bouton Menu déborder sous la
  barre.

| id | Type | Position | Rôle | Mis à jour par |
|---|---|---|---|---|
| `btn_nav_menu` | bouton, icône menu | à gauche, 48 × 34, zone de toucher élargie de 6 px (`ext_click_area`) | Affiche `page_menu`. Sans fond, gris pendant l'appui. Masqué sur la page Menu | `pages/menu.yaml` |
| `lbl_barre_date` | label | x 52 | Date et heure, **accueil seulement** | `accueil_heure` (`pages/accueil.yaml`) |
| `lbl_barre_titre` | label, masqué | x 52 | Titre des autres pages | `on_load` de chaque page |
| `ico_barre_enregistrement` | icône disquette | `fmt_barre_icone_x` | Réglage en cours d'enregistrement : gris, puis vert 2 s (D035) | `enregistrement_signaler` |
| `ico_barre_maj` | icône violette | `fmt_barre_icone_x` | Mise à jour disponible (D045) | Rotation des icônes |
| `ico_barre_verrou` | icône cadenas orange | `fmt_barre_icone_x` | Verrouillage enfants actif (D056) | Rotation des icônes |
| `ico_barre_alarme` | icône rouge | `fmt_barre_icone_x` | Alarme en cours, acquittée ou non (D057) | Rotation des icônes |
| `obj_barre_wifi_1`, `obj_barre_wifi_2`, `obj_barre_wifi_3`, `obj_barre_wifi_4` | obj, 4 barres de hauteur croissante | `fmt_barre_wifi_1_x` à `fmt_barre_wifi_4_x` | Force du signal Wi-Fi | `accueil_wifi` (`pages/accueil.yaml`) |
| `obj_barre_point_ha` | obj rond, 13 px | `fmt_barre_ha_x` | Connexion à HA : vert ou rouge (P2) | `accueil_rafraichir` (`pages/accueil.yaml`) |

Les quatre icônes d'état partagent **une seule place** (`fmt_barre_icone_x`) : voir la
rotation ci-dessous.

### Bloc `script`

**`enregistrement_signaler`** (`mode: restart`) : appelé à chaque changement d'un
réglage gardé en flash (D027, D028, D031).

1. Si le démarrage n'est pas terminé (`App.is_setup_complete()`) ou que l'icône n'existe
   pas encore, ne fait rien : au démarrage, les entités publient la valeur relue en
   flash, il n'y a rien à enregistrer.
2. Montre la disquette en gris.
3. Attend 5 s, puis force l'écriture (`global_preferences->sync()`).
4. Passe la disquette au vert, attend 2 s, la masque.

`mode: restart` relance l'attente à chaque appel : un curseur déplacé donne une seule
écriture, 5 s après le dernier mouvement (G3).

### Bloc `interval`

**Toutes les 2 s : suivi de la connexion à Home Assistant (P2, D013).**

La condition parcourt les clients de l'API (`api::global_api_server->active_clients()`)
et ne compte comme connecté qu'un client dont le nom commence par « Home Assistant ».
Un `esphome logs` lancé depuis un PC est aussi un client abonné aux états : il ne doit
pas faire croire que HA est là.

| Passage | Actions |
|---|---|
| à connecté (`ha_connecte_affiche` ≠ 1) | `ha_connecte_affiche` = 1, libellé vert, `liaison_connectee` |
| à non connecté (`ha_connecte_affiche` ≠ 0) | `ha_connecte_affiche` = 0, libellé rouge, `liaison_deconnectee` |

Rien n'est fait tant que l'état ne change pas. Le retard de détection est donc de 2 s
au plus.

**Toutes les 500 ms : rotation des icônes d'état (D035, D045, D056, D057).**

La lambda tient un compteur `tic` (variable `static`), puis :

1. liste les icônes actives, dans l'ordre alarme (`alarmes_actives` ≠ 0), mise à jour
   (`maj_disponible`), cadenas (`verrou_enfants`) ;
2. si la disquette est affichée, n'en montre aucune : la disquette passe devant ;
3. sinon, avec plusieurs icônes actives, montre l'une après l'autre (`tic % n`) ; avec
   une seule, l'alarme et la mise à jour clignotent (une demi-seconde sur deux,
   `tic & 1`), le cadenas reste fixe ;
4. ne change le drapeau `HIDDEN` d'une icône que s'il doit changer : sans icône active,
   rien n'est redessiné.

**Toutes les 10 s : mémoire.** Écrit dans `lbl_apropos_memoire` la mémoire interne
libre (`heap_caps_get_free_size(MALLOC_CAP_INTERNAL)`) et le plus grand bloc libre
(`heap_caps_get_largest_free_block`), en Ko. Ce sont les valeurs relevées à chaque
palier (G6).

## Maintenance

| Pour | Faire |
|---|---|
| Ajouter une icône | Ajouter son code à `glyphs` de `police_icones`, la décrire en commentaire, compléter le tableau des glyphes ci-dessus ; mesurer la mémoire (G6). Les codes sont ceux de la page de l'icône sur pictogrammers.com (Material Design Icons). |
| Ajouter un caractère accentué ou un symbole | Vérifier qu'il est dans `GF_Latin_Core`, sinon ajouter un `glyphs` ; vérifier à l'écran ([04_DEVELOPMENT_RULES.md](../codex/04_DEVELOPMENT_RULES.md), encodage). |
| Ajouter une ligne à « À propos » | Un label avec sa position `fmt_apr_…` dans **chaque** fichier de format (D053), puis régénérer les maquettes (`tools/generer_images_doc.py`, `tools/generer_maquettes_paysage.py`). |
| Ajouter une icône d'état dans la barre | Même place (`fmt_barre_icone_x`), puis l'ajouter aux tableaux `icones` et `actives` de l'intervalle de 500 ms (et passer les bornes de 3 à 4). |
| Ajouter une page | Son `on_load` écrit son titre dans `lbl_barre_titre` ; le contenu commence à y ≥ 38 et s'arrête au-dessus de `obj_nav` (42 px plus 2 px en bas). |
| Changer le délai d'enregistrement | `delay: 5s` de `enregistrement_signaler` ; jamais sous 1 s (G3). Garder en accord avec `flash_write_interval` de [base.md](base.md). |
| Détecter HA autrement | Ne pas utiliser `api.connected` ni `state_subscription_only` : un `esphome logs` les rend vrais (D013). |

**Pièges :**

- **Rangées noires en haut et en bas** : `obj_barre` à `y: 2` et `obj_nav` à `y: -2`
  laissent deux rangées de pixels noires ; allumée, la première rangée de la dalle montre
  une ligne claire fugace (cahier I11). Ne pas les « recaler » à 0.
- `buffer_size` : l'augmenter coûte de la mémoire interne, rare sans PSRAM ; le baisser
  ralentit le dessin. Mesurer la mémoire après tout changement (G6).
- Un `label` dont le texte change et qui n'est pas aligné à gauche doit avoir une
  largeur fixe et un `text_align` ([04_DEVELOPMENT_RULES.md](../codex/04_DEVELOPMENT_RULES.md)).
- Un `id` est global : un widget d'une page ne peut pas reprendre un `id` d'ici.
- Le suivi de connexion utilise des fonctions internes d'ESPHome (`active_clients()`,
  `get_name()`, R5) : à vérifier à chaque changement de version d'ESPHome. Une évolution
  casserait la compilation ; si HA changeait le nom de son client, l'écran afficherait
  « non connecté » à tort, dans le sens prudent (D013).

**Contrôle après modification :** `.\tools\build.ps1 config`, puis `compile` ; sur le
module : page À propos (version, SHA, connexion, adresse IP, mémoire), barre d'état sur
chaque page, passage connecté / déconnecté (cahier M).
