<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

Contrôle à distance d'un transceiver HF par internet : audio bidirectionnel chiffré en AES-256 (Opus à partir de 0.3.6, PCM 8 kHz avec les versions précédentes et le navigateur), contrôle CAT avec Hamlib ou TCI (aussi l'audio du transceiver via TCI, sans cartes son ni câbles), PTT (CAT, RTS, DTR, VOX, TCI), keyer avec messages WAV en SSB et macros texte en CW, waterfall et décodeur CW, VFO B avec split, puissance d'émission, accès aussi depuis le navigateur d'un téléphone, d'une tablette ou d'un PC sans rien installer (à partir de 0.3.1), protection ROS (avertissement et blocage de l'émission), durée maximale d'émission, priorité à celui qui est à la radio, clients en écoute seule, commandes du transceiver (NR, NB, Notch, ATT, préampli, AGC, compresseur, squelch, ALC), bandes, pas et mémoires, panadapter du transceiver (Icom via CI-V, SDR via TCI), coupure du son des cartes son du serveur. Côté client : programmes numériques (WSJT-X, JTDX, fldigi…) avec un rigctld local et des câbles audio virtuels, pédale PTT et manipulateur CW mécanique sur port série, manipulateurs CW USB et MIDI (VBand, Vail) avec keyer iambique, log des QSO envoyé en UDP aux logiciels de log (GridTracker, JTAlert, Log4OM) et export ADIF. Côté serveur : plusieurs auditeurs en même temps pendant qu'un opérateur trafique, et transceivers Icom connectés au réseau (IC-7610, IC-9700, IC-705…) sans câbles USB, comme wfview (à partir de 0.3.6). À partir de 0.3.9 : décodage CW avec le réseau neuronal DeepCW (aussi sous le bruit, avec accord fin automatique), waterfall CW à la manière de SkyRoof (VE3NEA) avec contraste et palettes, moins de RAM et pas de CPU gaspillé à chercher le routeur. À partir de 0.3.8 : liaison chiffrée (TLS) avec les brokers MQTT, clés éphémères pour chaque session et limite globale des tentatives de code. À partir de 0.3.7 : réduction de bruit neuronale (HamNoise) pour la phonie et la CW, VOX avec le bouton à côté du PTT, squelch phonie, notes entre opérateur et auditeurs, enregistrement des QSO, connexion IPv6 directe avec PCP, serveur sans fenêtre (Raspberry Pi headless, service systemd) et émulation WinKeyer pour les logiciels de log. Ports ouverts avec UPnP et vérifiés depuis l'extérieur, connexion inverse et audio en UDP quand c'est possible.

Un seul programme pour les deux PC : **serveur** (le transceiver y est connecté) et **client** (l'opérateur). Les rôles sont choisis au premier démarrage et peuvent être inversés.

Versions : Windows 10/11 64 et 32 bits et ARM, Windows 7 SP1, 8 et 8.1 (64 et 32 bits), Linux (Debian et dérivées, Fedora, openSUSE, Arch, Slackware, Alpine, AppImage pour toutes), Raspberry Pi 64 et 32 bits, macOS Apple Silicon et Intel.

## Téléchargement

Les fichiers se trouvent sur la page **Releases** ; en haut de chaque release il y a le tableau « Téléchargez la version pour votre système » avec un lien direct vers chaque paquet.

| Distribution | Fichier à télécharger | Se met à jour seul | Remarques |
|---|---|---|---|
| **Windows 64 bits** | `IP-TRX-CTRL-…-win-x64-setup.exe` (portable : `…-win-x64-portatile.zip`) | oui | Hamlib inclus ; le setup propose aussi le câble audio virtuel VB-CABLE pour les programmes numériques |
| **Windows 32 bits** | `IP-TRX-CTRL-…-win-x86-setup.exe` (portable : `…-win-x86-portatile.zip`) | oui | Hamlib inclus |
| **Windows 7 SP1, 8, 8.1** (64 et 32 bits) | `IP-TRX-CTRL-…-win7-x64-setup.exe` ou `…-win7-x86-setup.exe` (portable : `…-win7-x64-portatile.zip`, `…-win7-x86-portatile.zip`) | oui | à partir de 0.3.5, avec .NET 6 (le dernier qui fonctionne sur ces versions de Windows) ; Hamlib inclus. Les paquets `-win-` nécessitent Windows 10 ou 11 |
| **Windows ARM** (Snapdragon) | `IP-TRX-CTRL-…-win-arm64-setup.exe` (portable : `…-win-arm64-portatile.zip`) | oui | Hamlib inclus (rigctld x64, exécuté par l'émulation de Windows 11) |
| **Debian, Ubuntu, Mint** (x86_64) | `ip-trx-ctrl_…_amd64.deb` | non, il le signale | `sudo apt install ./<file>.deb` installe aussi Hamlib |
| **Fedora, openSUSE, RHEL** | `ip-trx-ctrl-….x86_64.rpm` (ou `.aarch64.rpm`, `.armv7hl.rpm`) | non, il le signale | `sudo dnf install ./<file>.rpm` ou `sudo zypper install ./<file>.rpm` ; Hamlib recommandé (`hamlib`) |
| **Arch, Manjaro, EndeavourOS, Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst` (ou `-aarch64`) | non, il le signale | `sudo pacman -U ./<file>.pkg.tar.zst` installe aussi Hamlib |
| **Slackware** (x86_64 et ARM64) | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz` (ou `-aarch64-`) | non, il le signale | en root `installpkg <file>.txz` (versions suivantes : `upgradepkg`) ; Hamlib depuis SlackBuilds |
| **Tout Linux** (x86_64 et ARM64) | `IP-TRX-CTRL-…-x86_64.AppImage` (ou `-aarch64`) | oui | un seul fichier : rendez-le exécutable et lancez-le ; Hamlib et ALSA du système |
| **Linux x86_64 portable** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | oui | décompressez et lancez ; Hamlib depuis le gestionnaire de paquets |
| **Linux i686** (32 bits) | — | — | non disponible : .NET 8, sur lequel le programme est construit, n'existe pas pour Linux 32 bits sur PC |
| **Alpine Linux** (musl, x86_64 et ARM64) | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz` (ou `-linux-musl-arm64-`) | oui | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi (ARM)** | `ip-trx-ctrl_…_arm64.deb` (Raspberry Pi OS 64 bits) ou `…_armhf.deb` (32 bits) | non, il le signale | `sudo apt install ./<file>.deb` installe aussi Hamlib ; pour les mises à jour automatiques il y a le portable `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` ou `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | le portable, oui | Hamlib depuis SlackBuilds (`hamlib`) |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`, `ip-trx-ctrl-….armv7hl.rpm` ou `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | le portable, oui | ARM 32 bits ; Hamlib depuis le gestionnaire de paquets |
| **FreeBSD amd64** | — | — | non disponible : .NET 8 n'a pas de version officielle pour FreeBSD (seulement des builds communautaires, pas adaptés à un programme qui commande un émetteur) |
| **macOS** | `…-osx-arm64.dmg` (Apple Silicon) ou `…-osx-x64.dmg` (Intel) ; application seule : `…-app.zip` | oui, si l'application est dans Applications ou un autre dossier accessible en écriture | Hamlib avec `brew install hamlib` ; au premier démarrage clic droit sur l'application › Ouvrir |

### Installation avec un gestionnaire de paquets

**macOS — Homebrew** (Apple Silicon et Intel, [ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)) :

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget** : `winget install ic8tem.IP-TRX-CTRL` (x64, x86 et ARM64), dès que Microsoft aura accepté le paquet ([demande](https://github.com/microsoft/winget-pkgs/pull/494933)).

## Mises à jour automatiques

À partir de **0.3.2** le programme se met à jour tout seul. Au démarrage, puis toutes les 6 heures, il vérifie la dernière version publiée ici sur GitHub ; si elle est plus récente, il télécharge le paquet pour le PC, en vérifie la taille et l'empreinte SHA-256 et redémarre dans la nouvelle version. Il ne le fait **que lorsqu'aucune session n'est en cours et que rien n'est en émission** : si une session est ouverte, la nouvelle version attend et s'installe dès qu'elle se termine. Un serveur laissé allumé se met à jour et redémarre tout seul, avec les mêmes réglages. Les réglages, les clés, les appairages et les journaux ne sont pas touchés.

Se mettent à jour tout seuls : l'installateur et le zip portable Windows, les archives tar.gz portables (Linux, Raspberry Pi, Alpine), l'AppImage, IP-TRX-CTRL.app sur Mac (déplacé dans Applications ou dans un autre dossier où l'utilisateur peut écrire).

Les paquets des gestionnaires de paquets du système ne se mettent **pas** à jour tout seuls : **.deb** (Debian, Ubuntu, Mint, Raspberry Pi OS), **.rpm** (Fedora, openSUSE), **Arch** et **Slackware**. Ils sont installés par root dans `/opt` et appartiennent au gestionnaire de paquets : le programme affiche seulement l'avis de nouvelle version, et vous l'installez avec la même commande que la première fois. Si vous voulez les mises à jour automatiques, utilisez l'AppImage ou le tar.gz portable.

Elles peuvent être désactivées dans **Réglages › Fenêtre principale** (case « Mises à jour automatiques ») : l'avis reste, avec le bouton « Mettre à jour maintenant ». Les versions 0.3.0 et 0.3.1 ne se mettent pas à jour toutes seules : installez une fois 0.3.2 à la main, et les versions suivantes arriveront toutes seules. Les nouvelles versions du même protocole dialoguent avec les précédentes ; si un jour le protocole change, les deux PC s'alignent au premier contrôle (au démarrage ou dans les 6 heures).

Vous pouvez aussi utiliser le **navigateur** sans rien installer (à partir de 0.3.1) : voir [docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md).

## Erreurs et journaux

Le programme écrit les erreurs dans `errori.log` et le journal des connexions dans `sessioni.log`, dans le dossier des données :

- Windows : `%APPDATA%\IP-TRX-CTRL` (Win+R, tapez le chemin et appuyez sur Entrée)
- Linux et Raspberry Pi : `~/.config/IP-TRX-CTRL`
- macOS : `~/.config/IP-TRX-CTRL`

Depuis le programme : **Réglages › Ouvrir le dossier des données**. Pour signaler un problème, ouvrez une **Issue** et joignez `errori.log` (et `sessioni.log` pour les problèmes de connexion). Détails dans `docs/Registri-e-risoluzione-problemi.md`.

La documentation se trouve dans le dossier `docs`. Les notes de licence des composants tiers sont dans `THIRD-PARTY-NOTICES.txt` et dans la fenêtre « À propos et licences » du programme.

Usage déclaré : activité radioamateur.

## Versions compatibles

Le serveur et le client doivent avoir des versions du même protocole :

| Versions | Protocole | Compatible avec |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | seulement 0.1.x |
| 0.2.0 – 0.2.8 | 2 | toutes les 0.2.x (certaines fonctions nécessitent une version minimale sur les deux PC) |
| 0.3.0 – 0.3.9 | 3 | seulement 0.3.x (numéro à 10 chiffres, code serveur fixe, plusieurs clients sur le serveur, sécurité en émission, panadapter ; à partir de 0.3.1 accès par navigateur ; à partir de 0.3.2 mises à jour automatiques) |

Détails et contrôle automatique : [docs/Versioni-compatibili.md](docs/Versioni-compatibili.md).

## Soutenir le projet

IP-TRX-CTRL est gratuit. Si vous le trouvez utile et voulez soutenir son développement : [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem).

## Licence

IP-TRX-CTRL est un logiciel libre, Copyright (C) 2026 Costantino Cerrotta IC8TEM, distribué sous la **GNU Affero General Public License version 3 ou ultérieure** (AGPL-3.0-or-later, fichier [`LICENSE`](LICENSE)), sans aucune garantie. C'est la GPL 3 avec une clause supplémentaire pour les programmes utilisés via un réseau : quiconque modifie le programme et permet à d'autres d'utiliser sa version via le réseau (par exemple la page « Accès par navigateur ») doit aussi leur proposer le code source. À partir de 0.3.6 ; les versions jusqu'à 0.3.5 restent sous GPL 3.0 ou ultérieure. Le code GPL 3 d'autres projets (par exemple wfview) peut toujours être utilisé, car les deux licences peuvent être combinées. Les licences des composants tiers sont dans `THIRD-PARTY-NOTICES.txt`.
