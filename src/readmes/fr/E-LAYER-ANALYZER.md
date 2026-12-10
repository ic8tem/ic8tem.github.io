<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – analyse des modes de propagation VHF qui font intervenir la couche E : sporadique E (aussi multi-bond et intercontinental), FAI, meteor scatter (avec le programme YA-MS intégré) et aurore radio.
Par Costantino Cerrotta IC8TEM. .NET 8 + Avalonia, même aspect que YA-MS.
Aucune donnée dans AppData : tout reste dans le dossier `data` à côté du programme.

## Distributions et mises à jour

| Système | Paquet (page Releases) | Mise à jour automatique |
|---|---|---|
| Windows 10 et 11 : 64 bits, 32 bits, ARM64 (Snapdragon) | `-win-x64-setup.exe`, `-win-x86-`, `-win-arm64-` ou les zip portables | oui |
| Windows 7 SP1, 8 et 8.1 (64 et 32 bits, .NET 6) | `-win7-x64-setup.exe`, `-win7-x86-` ou les zip portables `-win7-...` | oui |
| Mac Apple Silicon et Intel | `-osx-arm64.dmg`, `-osx-x64.dmg` ou `-app.zip` | oui |
| Tout Linux x86_64 et aarch64 | `.AppImage` ou `-linux-x64-portatile.tar.gz`, `-linux-arm64-portatile.tar.gz` | oui |
| Raspberry Pi OS 64 et 32 bits, Linux armv7l | `-linux-arm64-`, `-linux-arm-`, `-linux-armv7l-portatile.tar.gz` | oui |
| Alpine Linux (musl) x86_64 et aarch64 | `-alpine-x64-portatile.tar.gz`, `-alpine-arm64-portatile.tar.gz` | oui |
| Debian, Ubuntu, Mint, Raspberry Pi OS | `_amd64.deb`, `_arm64.deb`, `_armhf.deb` | **non** : installez le nouveau `.deb` |
| Fedora, openSUSE | `.x86_64.rpm`, `.aarch64.rpm`, `.armv7hl.rpm` | **non** : installez le nouveau `.rpm` |
| Arch, Manjaro, EndeavourOS, Arch Linux ARM | `-x86_64.pkg.tar.zst`, `-aarch64.pkg.tar.zst` | **non** : installez le nouveau paquet |
| Slackware x86_64 et ARM64 | `-x86_64-1_ic8tem.txz`, `-aarch64-1_ic8tem.txz` | **non** : `upgradepkg` avec le nouveau paquet |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**expérimental, non testé**) | oui, si le programme démarre |

Les mises à jour automatiques et silencieuses fonctionnent avec tous les paquets **sauf ceux des gestionnaires de paquets du système** (`.deb`, `.rpm`, Arch, Slackware) : dans ce cas le programme annonce la nouvelle version, que vous installez avec le nouveau paquet, comme la première fois.
Il n'existe pas de versions pour Linux i686 (PC 32 bits) ni pour OpenBSD, car .NET n'existe pas pour ces systèmes.

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| Onglet | Contenu |
|---|---|
| SPORADIC-E | carte azimutale (bond unique ou distance maximale) ou carte rectangulaire, spots avec les premiers bonds des deux stations, nuages Es sur les carrés Maidenhead, table des bonds d'IK3XTV, règle des 144 MHz |
| BENCHMARK Es | un log ADIF complet (aussi d'autres stations) : QSO par jour et par heure, skip par secteur, foEs, contrôle multi-bond, déplacement des nuages |
| IONOSONDES | foEs, foF2 et MUF(D) en direct des ionosondes GIRO (toutes les 15 minutes), graphique sur 24 heures, MUF du sporadique E à 1000-2400 km avec les bandes qui s'ouvrent, comparaison avec la foEs déduite des spots |
| Es CLOUDS OVER TIME | nuages Es pas à pas (5-15 minutes) sur des cellules de 1-4°, foEs minimale et NmE avec la méthode Chartier 2022, à partir des spots de la session, d'un log ADIF ou de spots CSV |
| Chaînes multi-bond 50 MHz | dans SPORADIC-E, Précurseurs multi-bond : premier et dernier bond court avec une MUF autour de 50 MHz et bonds centraux (conditions d'IC8TEM), chaînes depuis votre QTH, corridors dans le monde entier et « trouver le nuage » (seulement là où il y a des stations), projection de votre propre signal (points roses), avertissement en haut, contrôle dans le BENCHMARK 50 MHz avec des spots CSV ; double bond égal jusqu'à environ 4700 km (bonds « 2 = », ITU-R P.534-6) |
| FAI | trace de diffusion des points de scatter pour une paire de stations et courbes d'iso-réflexion (IGRF-14) |
| METEOR SCATTER | le YA-MS complet (dernière version) |
| AURORA | ovale OVATION, Kp, vent solaire (NOAA SWPC), trace de diffusion aurorale et iso-réflexion, spots <AU>/<AUR> avec le calcul |
| DATA COLLECTION | 3 sessions telnet (cluster de votre choix, RBN, cluster DM4X avec PSKReporter), PSKReporter MQTT, WSJT-X UDP, spots collectés, archive CALL3 |
| SETTINGS | options générales (station, langue, couleurs, police, continent, heure, mises à jour) et répartition des spots entre les onglets, avec les filtres et un test sur une ligne |
| ADIF LOG | carrés contactés et confirmés, bande par bande à partir de 28 MHz |
| SOURCES | sources citées par le programme |
| SUMMARY OF CALCULATION CHOICES / USER MANUAL / TECHNICAL REPORT | formules et choix de calcul, manuel d'utilisation détaillé, rapport technique sur les choix (exportable vers Word) |
| HOP TABLE | nombre de bonds nécessaires sur 50 MHz de 500 à 12000 km (pas de 100 km), avec la foEs de chaque bond et les sources (exportable vers Word) |

Sources principales : G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011) ;
https://qsl.net/ic8fax/page4.html ; table des bonds Es de F. Egano IK3XTV.

## Compilation
Les installateurs sont produits par GitHub Actions (`.github/workflows/build.yml`) à chaque mise à jour de la branche `release`
(version tirée du fichier `VERSION`). À chaque push sur `main` : compilation de contrôle sous Linux, log sur la branche `ci-log`
et captures d'écran des onglets sur la branche `ci-screenshots`.
En local : `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true` ; paquets Linux avec `installer/make-deb.sh`, `make-rpm.sh`, `make-arch.sh`, `make-txz.sh`, `make-appimage.sh`.
Documents Word : `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`.

## Remerciements
Pour le développement du sporadique E sur 50 MHz : Johan IW2DNI et Fabio IZ7NLJ.

## Licence
E-LAYER ANALYZER est un logiciel libre : vous pouvez le redistribuer et le modifier selon les termes de la GNU General Public License version 3 ([COPYING](COPYING)), la même que YA-MS, que le programme contient. Il est distribué sans aucune garantie. Les données des sources externes restent la propriété de leurs organismes respectifs, selon leurs propres conditions (par exemple les données des ionosondes GIRO, CC BY-NC-SA 4.0, usage non commercial uniquement) ; la liste se trouve dans l'onglet SOURCES.

### Vérification de la licence (23/11/2026)
- **Code** : GNU GPL-3.0 ; `COPYING` est le texte officiel et non modifié de la Free Software Foundation, et GitHub reconnaît la licence.
- **Bibliothèques incluses** : Avalonia 11.2.3 (MIT), police Inter (SIL Open Font License 1.1), runtime .NET (MIT) : toutes compatibles avec la GPL-3.0.
- **Données incluses dans le paquet** : coefficients IGRF-14 (IAGA, distribués par NOAA NCEI comme matériel gouvernemental non soumis au droit d'auteur) ; `call3.txt` de JTDX (archive indicatif → locator, source [21]).
- **Données téléchargées pendant l'exécution du programme** (non incluses dans le paquet) : Natural Earth (domaine public) ; NOAA SWPC (données du gouvernement américain, domaine public) ; ionosondes GIRO (CC BY-NC-SA 4.0, usage non commercial uniquement) ; APRS-IS en lecture seule, sans mot de passe et sans envoi de paquets ; spots publics de DX cluster, RBN et PSKReporter. L'archive des spots reste sur l'ordinateur de l'utilisateur.

## Soutenir le projet
E-LAYER ANALYZER est gratuit. Si vous le trouvez utile, vous pouvez m'offrir un café sur **[Ko-fi](https://ko-fi.com/ic8tem)**.
