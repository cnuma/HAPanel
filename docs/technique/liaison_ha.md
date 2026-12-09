# packages/liaison_ha.yaml

## Rôle

La réception des valeurs envoyées par Home Assistant, et leur état. Le module ne
connaît **aucune entité** de HA (D012) : un blueprint de HA
(`blueprints/automation/hapanel/module.yaml`, D021) lui pousse des paires
**clé / valeur** par l'action `maj_valeur`. Ce fichier :

- reçoit chaque clé, la vérifie et la range dans une variable `liaison_…` ;
- tient pour chaque groupe de valeurs un **état** : non reçue, valide, indisponible,
  périmée (P3) ;
- efface tout à la déconnexion de HA (P2) et une valeur trop ancienne
  (`liaison_peremption_ms`) ;
- demande au blueprint de tout renvoyer à chaque connexion ;
- appelle le script de rafraîchissement de la page concernée.

Il n'affiche rien lui-même (sauf le nom de la pièce) et n'envoie aucune commande : les
commandes partent des pages, par l'événement `esphome.hapanel_commande` (D014).

Sans lui, aucune valeur de HA n'arrive : toutes les pages restent « non reçu ».

## Dépendances

- **Utilise :**
  - `liaison_connectee` et `liaison_deconnectee` sont appelés par le suivi de connexion
    de [lvgl.md](lvgl.md) ;
  - les scripts de rafraîchissement des pages : `accueil_rafraichir`,
    `meteo_rafraichir`, `planning_rafraichir`, `scenarios_rafraichir`,
    `reglages_rafraichir` ;
  - `lbl_acc_sejour` (nom de la pièce, `pages/accueil.yaml`) ;
  - `scenarios_retour` et `scenarios_retour_ms` (`pages/scenarios.yaml`) ;
  - les entités de réglage de `led_veille.yaml` (`led_mode`, `led_intensite`,
    `led_alerte_active`, `ecran_intensite`, `message_intensite`), leurs drapeaux
    `reglage_impose_…` et la substitution `ecran_intensite_min` ;
  - `verrou_enfants` (`verrou_enfants.yaml`) ;
  - `message_fermer` (`message_accueil.yaml`).
- **Fournit :** toutes les variables `liaison_…`, lues par les pages ; l'action API
  `maj_valeur` ; l'événement `esphome.hapanel_demande_valeurs`.

## Le principe des états (P3)

Chaque groupe de valeurs a trois variables :

| Variable | Contenu |
|---|---|
| `liaison_<groupe>_etat` | 0 non reçue, 1 valide, 2 indisponible, 3 périmée |
| `liaison_<groupe>_ms` | `millis()` de la dernière valeur valide ; 0 : aucune, donc rien à périmer |
| la ou les valeurs | `NAN`, -1 ou texte vide quand elles ne sont pas connues |

Les pages affichent l'état tel quel (« -- », « indisponible », « périmé ») et ne
calculent aucune commande sur une valeur inconnue (P4).

`maintenant` vaut `millis()`, jamais 0 (0 signifie « aucune ») : passé à 1 si besoin.

## Bloc par bloc

### Bloc `substitutions`

| Substitution | Valeur | Rôle |
|---|---|---|
| `liaison_peremption_ms` | `900000` (15 min) | Sans nouvelle valeur valide pendant ce délai, la valeur est périmée. Le blueprint renvoie tout toutes les 5 min : trois envois manqués. Réglage listé dans [05_BUILD_AND_TEST.md](../codex/05_BUILD_AND_TEST.md). |

### Bloc `globals`

**Températures (D014, D016)** : une valeur, son état et son instant, chacune
indépendante.

| id | Type | Initial | Rôle | Lu par |
|---|---|---|---|---|
| `liaison_temperature` | `float` | `NAN` | Température de la pièce (clé `temperature`) | `pages/accueil.yaml` |
| `liaison_temperature_etat` | `int` | 0 | État (0 à 3) | `pages/accueil.yaml`, `pages/alarmes.yaml` |
| `liaison_temperature_ms` | `uint32_t` | 0 | Instant de la dernière valeur valide | Péremption |
| `liaison_exterieure` | `float` | `NAN` | Température extérieure (clé `temperature_exterieure`) | `pages/accueil.yaml` |
| `liaison_exterieure_etat` | `int` | 0 | État | `pages/accueil.yaml`, `pages/alarmes.yaml` |
| `liaison_exterieure_ms` | `uint32_t` | 0 | Instant | Péremption |

**Chauffage ou clim (D014, D015, D063)** : toutes les clés `chauffage_…`, `consigne_…`,
`appareil` et `prereglages` arrivent ensemble ; l'état et la péremption portent sur le
groupe.

| id | Type | Initial | Valeurs | Lu par |
|---|---|---|---|---|
| `liaison_chauffage_etat` | `int` | 0 | État du groupe (0 à 3) | `pages/accueil.yaml`, `pages/alarmes.yaml` |
| `liaison_chauffage_ms` | `uint32_t` | 0 | Instant de la dernière clé du groupe | Péremption |
| `liaison_chauffage_mode` | `int` | -1 | -1 inconnu, 0 `off`, 1 `heat`, 2 `cool`, 3 `heat_cool` ou `auto`, 4 `dry`, 5 `fan_only` ; 2 à 5 ne sont commandés que pour une clim (D063) | `pages/accueil.yaml` |
| `liaison_chauffage_action` | `int` | -1 | -1 inconnue, 0 `off`, 1 `heating`, 2 `idle`, 3 autre (`cooling`…) | réservé : aucune page ne le lit aujourd'hui |
| `liaison_chauffage_consigne` | `float` | `NAN` | Consigne en °C | `pages/accueil.yaml` |
| `liaison_chauffage_prereglage` | `std::string` | vide | Préréglage brut de HA (`none`, `frost`, `eco`, `comfort`, `boost`…) ; vide : inconnu | `pages/accueil.yaml` |
| `liaison_chauffage_verrou` | `int` | -1 | -1 inconnu, 0 libre, 1 verrouillé | `pages/accueil.yaml` |
| `liaison_consigne_min` / `liaison_consigne_max` | `float` | `NAN` | Bornes de la consigne (15 et 25 °C par défaut dans le blueprint) | `pages/accueil.yaml` |
| `liaison_appareil` | `int` | 0 | 0 radiateur, 1 clim (D063). **Gardé** à la péremption et à la déconnexion : c'est un réglage du blueprint, pas un état | `pages/accueil.yaml` |
| `liaison_consigne_pas` | `float` | `NAN` | Pas de la consigne (`target_temp_step`), de 0,1 à 5 ; `NAN` : 0,5 °C | `pages/accueil.yaml` |
| `liaison_prereglages` | `std::string` | vide | Préréglages de l'appareil, noms du module séparés par des virgules ; vide : non reçus | `pages/accueil.yaml` |

**Météo (D019)** : l'état est donné par `meteo_condition` ; la péremption porte sur le
groupe.

| id | Type | Initial | Valeurs | Lu par |
|---|---|---|---|---|
| `liaison_meteo_etat` | `int` | 0 | 1 si la condition actuelle est connue, 2 sinon | `pages/meteo.yaml` |
| `liaison_meteo_ms` | `uint32_t` | 0 | Instant ; remis à 0 si la condition est indisponible | Péremption |
| `liaison_meteo_condition` | `int` | -1 | Indice dans la liste des 15 conditions de HA (voir `maj_valeur`) ; -1 inconnue | `pages/meteo.yaml` |
| `liaison_meteo_temperature` | `float` | `NAN` | Température actuelle | `pages/meteo.yaml` |
| `liaison_meteo_jour` | `std::array<int, 3>` | -1 | Jour de la semaine des 3 prévisions, 0 lundi | `pages/meteo.yaml` |
| `liaison_meteo_jour_condition` | `std::array<int, 3>` | -1 | Condition de chaque jour | `pages/meteo.yaml` |
| `liaison_meteo_max` / `liaison_meteo_min` | `std::array<float, 3>` | `NAN` | Températures maximale et minimale de chaque jour | `pages/meteo.yaml` |

**Planning (D020)** : 4 agendas au plus.

| id | Type | Initial | Valeurs | Lu par |
|---|---|---|---|---|
| `liaison_planning_etat` | `int` | 0 | 1 dès qu'une clé `plan_…` arrive | `pages/planning.yaml` |
| `liaison_planning_ms` | `uint32_t` | 0 | Instant | Péremption |
| `liaison_planning_nom` | `std::array<std::string, 4>` | vides | Nom de l'agenda ; vide : non reçu ; « - » : pas d'agenda à cette place | `pages/planning.yaml` |
| `liaison_planning_creneaux` | `std::array<std::string, 4>` | vides | « h » suivi de 24 chiffres hexadécimaux (96 quarts d'heure de la journée, un bit chacun) ; « ? » : valeur reçue illisible | `pages/planning.yaml` |

**Scénarios (D024, D026)** : 6 scénarios au plus.

| id | Type | Initial | Valeurs | Lu par |
|---|---|---|---|---|
| `liaison_scenarios_etat` | `int` | 0 | 1 dès qu'un nom arrive | `pages/scenarios.yaml` |
| `liaison_scenarios_ms` | `uint32_t` | 0 | Instant du dernier nom | Péremption |
| `liaison_scenarios_nom` | `std::array<std::string, 6>` | vides | Nom ; vide : non reçu ; « - » : pas de scénario ; « ? » : indisponible | `pages/scenarios.yaml` |
| `liaison_scenarios_icone` / `liaison_scenarios_couleur` | `std::array<std::string, 6>` | vides | Valeurs brutes du blueprint, traduites par `scenarios_rafraichir` | `pages/scenarios.yaml` |

### Bloc `api` : action `maj_valeur`

Appelée par le blueprint, pour chaque clé : `cle` (texte) et `valeur` (texte). Dans HA,
elle s'appelle `esphome.hapanel_xxxxxx_maj_valeur`.

**Préparation, commune à toutes les clés :**

1. `cle` et `valeur` sont copiées dans des tampons bornés `k` (24 caractères) et `v`
   (32) : elles pointent dans le tampon de réception, sans zéro final. Une valeur plus
   longue est **tronquée**.
2. `v` est lue comme nombre (`strtof`). `nombre` n'est vrai que si toute la valeur est
   un nombre : `unavailable`, `unknown` ou un texte donnent faux (P3).
3. `maintenant` = `millis()`, jamais 0.

**Aiguillage**, dans l'ordre du code. Chaque branche se termine par une ligne de journal
`hapanel.liaison` (`INFO` « clé valeur » ; `WARN` « clé inconnue » ou « valeur
inconnue », sans rien changer).

| Clés | Traitement | Rafraîchit |
|---|---|---|
| `piece` (D040) | Écrit le texte dans `lbl_acc_sejour`. Sans état ni péremption ; un nom vide garde le précédent | rien |
| `meteo_condition` | Cherche la valeur dans les 15 conditions de HA (`clear-night`, `cloudy`, `exceptional`, `fog`, `hail`, `lightning`, `lightning-rainy`, `partlycloudy`, `pouring`, `rainy`, `snowy`, `snowy-rainy`, `sunny`, `windy`, `windy-variant`) ; état 1 si trouvée, 2 sinon | `meteo_rafraichir` |
| `meteo_temperature` | Nombre ou `NAN` | `meteo_rafraichir` |
| `meteo_jN_jour`, `meteo_jN_condition`, `meteo_jN_max`, `meteo_jN_min` (N de 1 à 3) | Jour de 0 à 6, sinon -1 ; condition comme ci-dessus ; nombres ou `NAN` | `meteo_rafraichir` |
| `verrou_enfants` (D056) | `on` ou `off` : allume ou éteint l'entité `verrou_enfants` si elle n'est pas déjà dans cet état ; `libre` : rien (le module décide) | rien |
| `led_mode` (`respiration`, `eteinte`), `led_intensite` (0 à 100), `led_alerte` (`on`, `off`), `ecran_intensite` et `message_intensite` (`ecran_intensite_min` à 100) ; ou `libre` (D027, D031) | Met le drapeau `reglage_impose_…` (faux pour `libre`), puis applique la valeur à l'entité du module **seulement si elle diffère** : pas d'écriture en flash toutes les 5 min (G3) | `reglages_rafraichir` |
| `plan_N_nom`, `plan_N_creneaux` (N de 1 à 4) | Nom copié tel quel ; créneaux vérifiés (25 caractères, « h » puis 24 chiffres hexadécimaux), sinon « ? » ; état 1 | `planning_rafraichir` |
| `scen_resultat` | Réponse au dernier scénario lancé : `ok` donne 2 (lancé), autre chose 4 (refusé). **Ignorée** si `scenarios_retour` ≠ 1 (pas d'attente en cours) : une réponse tardive ne remplace pas « pas de réponse » (3) | `scenarios_rafraichir` |
| `scen_N_nom`, `scen_N_icone`, `scen_N_couleur` (N de 1 à 6) | Copiés tels quels ; un nom met l'état à 1 et l'instant à jour | `scenarios_rafraichir` |
| `temperature`, `temperature_exterieure` | Nombre : valeur, état 1, instant. Sinon : `NAN`, état 2 (indisponible), instant 0 | `accueil_rafraichir` |
| `chauffage_mode` | `off`, `heat`, `cool`, `heat_cool`, `dry`, `fan_only` donnent 0 à 5, `auto` donne 3, autre chose -1 | `accueil_rafraichir` |
| `chauffage_action` | `off` 0, `heating` 1, `idle` 2, `unavailable` ou `unknown` -1, autre chose 3 | `accueil_rafraichir` |
| `chauffage_consigne`, `consigne_min`, `consigne_max` | Nombre ou `NAN` | `accueil_rafraichir` |
| `chauffage_prereglage`, `prereglages` | Texte ; `unavailable` ou `unknown` donnent vide | `accueil_rafraichir` |
| `chauffage_verrou` | `on` 1, `off` 0, autre chose -1 | `accueil_rafraichir` |
| `appareil` (D063) | `clim` 1, `radiateur` 0 ; autre valeur refusée (`WARN`), l'ancienne reste | `accueil_rafraichir` |
| `consigne_pas` | Nombre de 0,1 à 5, sinon `NAN` (0,5 °C par défaut) | `accueil_rafraichir` |

Pour toutes les clés du groupe chauffage (tout ce qui ne commence pas par
`temperature`), `liaison_chauffage_etat` passe à 1 et `liaison_chauffage_ms` à
`maintenant`. Une clé chauffage reçue `unavailable` ne rend donc pas le groupe
« indisponible » : c'est la valeur elle-même qui devient inconnue (`NAN`, -1 ou vide), et
la page l'affiche comme telle.

La météo, le planning, les scénarios et les réglages sont traités **avant** le
chauffage et se terminent par `return` : une valeur météo ne relance pas
`accueil_rafraichir` et ne remet pas le chauffage à valide (P3).

### Bloc `script`

| id | Paramètre | Appelé par | Actions |
|---|---|---|---|
| `liaison_connectee` | — | Suivi de connexion ([lvgl.md](lvgl.md)), au passage à connecté | Rafraîchit l'accueil, la météo, le planning et les scénarios (la connexion change ce qui est permis), puis envoie l'événement `esphome.hapanel_demande_valeurs` : le blueprint répond en renvoyant toutes les valeurs (D012) |
| `liaison_deconnectee` | — | Suivi de connexion, au passage à non connecté | Ferme le message d'accueil (`message_fermer`), efface les deux températures (état 0), puis efface et rafraîchit chauffage, météo, planning et scénarios avec l'état 0 : sans HA, rien ne garantit plus les valeurs (P2, P3) |
| `liaison_chauffage_effacer` | `etat` (0 ou 3) | `liaison_deconnectee` (0), péremption (3) | Remet toutes les valeurs du chauffage à inconnu, sauf `liaison_appareil` |
| `liaison_meteo_effacer` | `etat` | idem | Remet toutes les valeurs de la météo à inconnu |
| `liaison_planning_effacer` | `etat` | idem | Vide noms et créneaux |
| `liaison_scenarios_effacer` | `etat` | idem | Vide noms, icônes et couleurs ; remet `scenarios_retour` à 0 (une attente en cours est abandonnée) |

L'événement `esphome.hapanel_demande_valeurs` ne demande pas l'autorisation « actions
Home Assistant » de l'intégration ESPHome (testé le 2 novembre 2026,
[04_DEVELOPMENT_RULES.md](../codex/04_DEVELOPMENT_RULES.md)).

### Bloc `interval` : péremption

**Toutes les 30 s**, pour chaque groupe (température, température extérieure,
chauffage, météo, planning, scénarios) : si `liaison_<groupe>_ms` ≠ 0 et que la dernière
valeur date de plus de `liaison_peremption_ms`, la valeur est effacée avec l'état 3
(périmée), un `WARN` est écrit (« température périmée »…) et la page est rafraîchie.

`millis() - t` reste juste quand `millis()` repasse par zéro (au bout de 49 jours) :
calcul en entier non signé. La péremption est donc détectée entre 15 min et 15 min 30 s.

## Maintenance

| Pour | Faire |
|---|---|
| Ajouter une clé | 1. La traiter dans `maj_valeur`, dans la branche de son groupe (ou une nouvelle branche terminée par `return` si elle ne doit pas toucher au chauffage) ; 2. sa variable dans `globals`, avec une valeur « inconnue » ; 3. l'effacer dans le script `…_effacer` du groupe ; 4. l'envoyer depuis le blueprint `module.yaml` ; 5. la lister dans le commentaire en tête du fichier, dans la décision et dans `00_CONTEXT.md` ([04_DEVELOPMENT_RULES.md](../codex/04_DEVELOPMENT_RULES.md)) ; 6. ajouter ses tests au cahier (G13). |
| Ajouter un groupe de valeurs | Ses trois variables (`_etat`, `_ms`, valeurs), son script `…_effacer`, son appel dans `liaison_deconnectee`, son bloc de péremption dans l'intervalle de 30 s. |
| Changer le délai de péremption | `liaison_peremption_ms`. Garder au moins deux fois la période d'envoi du blueprint (5 min). |
| Suivre ce que HA envoie | `.\tools\build.ps1 logs -Device <IP_PANNEAU>` : une ligne `hapanel.liaison` par clé reçue ; les `WARN` signalent une clé inconnue (blueprint plus récent que le firmware) ou une valeur refusée. |

**Pièges :**

- **Longueur des clés et valeurs** : 23 et 31 caractères au plus (tampons `k[24]` et
  `v[32]`). Au-delà, la valeur est tronquée sans message ; une clé tronquée devient
  « inconnue ». Un nom de pièce, d'agenda ou de scénario long est donc coupé : agrandir
  le tampon coûte de la pile, à mesurer.
- **Ordre de l'aiguillage** : `strncmp(k, "led_", 4)` attrape toute clé qui commence par
  `led_` ; une nouvelle clé du groupe chauffage ne doit pas commencer par `meteo_`,
  `led_`, `plan_`, `scen_` ni `temperature`.
- `liaison_appareil` n'est jamais effacé : un module passé de clim à radiateur dans le
  blueprint ne change qu'à la réception de la clé `appareil`.
- Le nom de l'action vu par HA (`maj_valeur`) et celui de l'événement
  (`esphome.hapanel_demande_valeurs`) sont des contrats avec le blueprint : ne pas les
  renommer (G10).

**Contrôle après modification :** `.\tools\build.ps1 config`, puis `compile` ; sur le
module : connexion (toutes les valeurs arrivent), déconnexion de HA (tout s'efface),
entité indisponible (« indisponible »), et péremption si elle a été touchée (cahier F).
