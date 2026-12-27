[English](Data-Collection) · [Italiano](Data-Collection-it) · [Deutsch](Data-Collection-de) · [Nederlands](Data-Collection-nl) · **Français** · [Español](Data-Collection-es) · [Português](Data-Collection-pt) · [Português (Brasil)](Data-Collection-pt-br) · [Dansk](Data-Collection-da) · [Norsk](Data-Collection-nb) · [Svenska](Data-Collection-sv) · [Íslenska](Data-Collection-is) · [Eesti](Data-Collection-et) · [Lietuvių](Data-Collection-lt) · [Latviešu](Data-Collection-lv) · [Polski](Data-Collection-pl) · [Čeština](Data-Collection-cs) · [Magyar](Data-Collection-hu) · [Română](Data-Collection-ro) · [Ελληνικά](Data-Collection-el) · [Русский](Data-Collection-ru) · [Українська](Data-Collection-uk) · [Türkçe](Data-Collection-tr) · [Afrikaans](Data-Collection-af) · [العربية](Data-Collection-ar) · [עברית](Data-Collection-he) · [اردو](Data-Collection-ur) · [हिन्दी](Data-Collection-hi) · [বাংলা](Data-Collection-bn) · [ไทย](Data-Collection-th) · [Bahasa Indonesia](Data-Collection-id) · [Tagalog](Data-Collection-tl) · [日本語](Data-Collection-ja) · [한국어](Data-Collection-ko) · [中文](Data-Collection-zh) · [中文 (繁體)](Data-Collection-zh-tw)

# Collecte de données

*Onglet : Direct et données en temps réel › Collecte de données.*

[![Collecte de données](https://raw.githubusercontent.com/ic8tem/YA-MS/main/docs/screenshots/en-1_4.png)](https://raw.githubusercontent.com/ic8tem/YA-MS/main/docs/screenshots/en-1_4.png)

## Quatre sources

L'onglet recueille les **spots meteor scatter** de trois flux telnet et du flux MQTT de PSKReporter, chacun dans son propre sous-onglet :

| Sous-onglet | Par défaut | Remarques |
|---|---|---|
| **1. DX cluster** | on0dxk.dyndns.org : 8000 | Un cluster au choix. Sur ON0DXK, les bandes VHF sont filtrées : activez-les avec `set/filter dxbm/pass 6` (puis 4, 2…). |
| **2. RBN** | telnet.reversebeacon.net : 7001 | Reverse Beacon Network (7000 = CW/RTTY, 7001 = FT8). Les skimmers décodent rarement les modes MS. |
| **3. DM4X (PSKReporter)** | dm4x.ddns.net : 8500 | Cluster DM4X qui relaie les spots de **PSKReporter** : c'est là qu'arrivent les décodages MSK144 de WSJT-X et de MSHV. |
| **4. PSKReporter MQTT** | mqtt.pskreporter.info : 1883 | Spots PSKReporter en direct via **MQTT** (service de M0LTE) : pas de login, chaque spot contient déjà les locators de la station émettrice et de la station réceptrice. Sujets par défaut : MSK144 sur 6 m, 4 m, 2 m, 1,25 m, 70 cm et FSK441 sur 2 m (`pskr/filter/v2/band/mode/#`) ; *Sujets par défaut* les rétablit. |
| **5. WSJT-X / JTDX / MSHV via UDP** | 127.0.0.1 : 2237 → 2238 | Comme dans LIVETROPOVHF : le programme écoute les messages UDP du logiciel numérique (dans WSJT-X : Paramètres, Reporting, UDP Server 127.0.0.1 port 2237) et les répète à l'identique sur le port de renvoi pour les autres programmes (GridTracker, JTAlert, log). Chaque station décodée devient un spot entendu par votre station ; les messages de clôture (RR73, 73, RRR) entre deux autres stations deviennent le trajet de leur QSO. Les spots passent par les mêmes filtres que les autres. |
| **Spots MS collectés** | – | Tableau des spots acceptés, les plus récents en premier. |

Chaque flux a son hôte, son port, les commandes envoyées après le login, *Reconnecter*, *Connecter au démarrage*, une console et une ligne pour envoyer des commandes. Saisissez votre **indicatif pour le login** en haut. La source MQTT a son hôte, son port, ses sujets (un par ligne ou séparés par `;`), *Reconnecter* et *Connecter au démarrage* (désactivé par défaut) et une console avec les spots reçus ; ses spots passent par le même filtre. Un bandeau montre l'état des quatre sources (point vert = connectée). Les sessions restent ouvertes quand vous changez de langue ou de schéma de couleurs.

## Le filtre (40 % de la fenêtre)

- **Filtre local facultatif :** les lignes du cluster sous **27990,0 kHz** sont écartées d'emblée (ni affichées, ni enregistrées).
- Les spots CW sont écartés tout de suite (CW ou WPM dans le commentaire, ou 28000-28070 kHz) : ils n'apparaissent pas dans la console et ne sont pas enregistrés, sauf s'ils sont marqués <MS>. La case peut être désactivée.

Base CALL3 avec les règles de LIVETROPOVHF. « Mettre à jour maintenant » télécharge CALL3.TXT depuis MMMonVHF (au moins 100 000 lignes valides, le précédent reste dans data/call3.bak) ; avec « Mise à jour automatique toutes les 12 heures » cela se fait au démarrage. Au-dessus du fichier, dans l'ordre : entrées manuelles (data/CALL3-MANUALE.TXT), corrections du cluster (le locator à 6 caractères que le spotteur déclare pour lui-même), fichiers ajoutés (data/CALL3-AGGIUNTE), puis CALL3.TXT et les locators à 6 caractères appris en direct (data/LOC6.TXT). Un locator reçu à 4 caractères, ou finissant par LL ou MM, est remplacé par celui à 6 caractères de la base ; les portables (avec une barre) seulement avec l'entrée exacte. Depuis la version 1.8.34, un locator à 4 caractères n'est remplacé que si celui de la base tombe dans le même carré ; sinon on garde le centre du carré reçu.

Dernière source, comme dans LIVETROPOVHF : pour les indicatifs sans locator à 6 caractères dans aucune autre source, le programme interroge automatiquement toutes les 30 minutes l'API publique de G7VRD (api.g7vrd.co.uk), par groupes de 40 indicatifs ; chaque indicatif au plus une fois par jour. Seul un locator à 6 caractères est accepté, pas le centre du carré (LL ou MM), dans le même carré que celui reçu. Les résultats sont dans data/CALL3-G7VRD.TXT et, comme toutes les corrections, sont aussi écrits dans data/call3.txt.

Après G7VRD vient la couche JTDX (data/grid_data.bin, environ 365 000 indicatifs) : elle ne sert qu'aux indicatifs sans locator à 6 caractères dans toutes les autres sources, seulement dans le même carré que celui reçu, et n'est jamais écrite dans data/call3.txt.
- Les spots entre stations distantes de moins de 500 km (≥ 144 MHz: 650 km) sont rejetés immédiatement, car à cette distance la liaison est directe ou troposphérique et non meteor scatter : ils n'apparaissent pas dans la console et ne sont pas enregistrés. Si un locator manque, le spot est conservé. La distance se modifie sous la case.
- **1er critère – fréquences typiques du MS :** 50190–50300, 70100–70400, 144290–144399 kHz. Un spot dans ces fenêtres est accepté même sans nom de mode, sauf si le commentaire déclare une autre propagation : `<TR> <AS> <ACS> <AU> <ES> <FAI> <F2>`. Fenêtres et balises sont modifiables.
- **2e critère – modes MS :** hors des fenêtres, ou avec l'une de ces balises, un spot n'est conservé que s'il contient **MSK144, FSK441, FSK41, PSK2K, JTMS, JT6M** (modes numériques utilisés uniquement en MS) ou **\<MS\>**, en majuscules, minuscules ou casse mixte. Les mots peuvent être désactivés, ajoutés et supprimés ; chacun a son compteur.
- **Bandes** 28, 50, 70, 144, 222, 432 MHz ; **test du filtre** sur une ligne collée ; **compteurs**.

## Locators et archivage

Les locators manquants sont pris dans l'archive **CALL3** (`data/call3.txt`, fichier de JTDX, plus d'un million d'indicatifs) ; un locator à 4 caractères n'est remplacé par celui à 6 caractères de CALL3 que s'il tombe dans le même carré, sinon on garde le centre du carré du spot. Les spots acceptés sont enregistrés dans `data/spot_ms`, un fichier CSV par jour, et alimentent la carte du [Trafic en direct](Live-Traffic-fr).

## Vérification sur les spots

Spots de la collecte de données sur la bande choisie en haut, trajets entre 300 et 2300 km. Observé : trajets avec spots divisés par les stations qui émettent dans l'heure (retire l'effet de l'activité). Prévu : indice des essaims sur les 60 trajets les plus utilisés, avec les réglages actuels. Courbes ramenées à leur propre maximum : c'est la forme qui compte. Les météores sporadiques ne sont pas dans la prévision.
