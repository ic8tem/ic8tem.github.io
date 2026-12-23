<!-- orig -->
# YA-MS

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

**YA-MS** calcule, en direct et en prévision, l'efficacité des essaims météoritiques pour les liaisons radioamateurs en **meteor scatter** (50–432 MHz) : où se trouvent les radiants, quels hot spots utiliser, quand le trajet fonctionne le mieux et quel signal arrive.
Par Costantino Cerrotta IC8TEM. Gratuit, pour Windows, Linux, Raspberry Pi et Mac. Interface en 37 langues (le slovaque ajouté le 27/11/2026), wiki et manuels en 36.

![Calcul de prévision : voûte céleste, plan du trajet et hot spots](docs/screenshots/readme/fr-1.png)

## Ce qu'il fait
- **Calcul de prévision** : voûte céleste avec les radiants, plan du trajet avec Hot A / Hot B, lobe d'antenne, zones PREV et meilleures directions ; un bandeau de synthèse avec l'efficacité au moment choisi (date et heures de −12 à +36 h).
- **Calcul de l'efficacité** heure par heure pour chaque essaim, comparé à la formule de DH9GCD, avec les réglages prêts *Prudent* (par défaut) et *Comme DJ5HG*.
- **Géométrie et affaiblissement** : affaiblissement du trajet (McKinley, ITU-R P.843) et bilan de liaison avec des valeurs prudentes.
- **Données en direct** : flux des radars météoriques SKiYMET (Collm, Sodankylä) avec une estimation à 50/144/432 MHz, le radar GRAVES, collecte des spots MS depuis le DX cluster, le Reverse Beacon Network et PSKReporter (aussi MQTT), trafic en direct sur carte.
- **Documents techniques** : sources avec comparaisons, manuel des calculs et explication de l'efficacité avec toutes les équations.

![Calcul de l'efficacité heure par heure](docs/screenshots/readme/fr-2.png)

![Flux des radars météoriques](docs/screenshots/readme/fr-3.png)

## Installation
Depuis la page **[Releases](https://github.com/ic8tem/YA-MS/releases/latest)** :
- **Windows** : `...-windows-x64-setup.exe` (32 bits : `...-windows-x86-setup.exe`, ARM/Snapdragon : `...-windows-arm64-setup.exe`) ou le zip portable ;
- **Linux** : `ya-ms_..._amd64.deb` ou `...-linux-x64.tar.gz` ;
- **Fedora, openSUSE** : `ya-ms-....x86_64.rpm` ou `.aarch64.rpm` / `.armv7hl.rpm` (`sudo dnf install` / `sudo zypper install`) ;
- **Arch, Manjaro, Arch Linux ARM** : `ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst` (`sudo pacman -U`) ;
- **Slackware64, Slackware ARM64** : `ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz` (`installpkg`) ;
- **AppImage** : `YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage` ;
- **Flatpak** (Linux x86_64) : `YA-MS-...-linux-x86_64.flatpak` (`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak` ; mise à jour en installant le nouveau paquet) ;
- **FreeBSD amd64** (expérimental, non testé) : `YA-MS-...-freebsd-amd64-sperimentale.tar.gz` (voir `LEGGIMI-FREEBSD.txt`) ;
- **Alpine Linux** (musl) : `YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz` ;
- **Raspberry Pi** : `ya-ms_..._arm64.deb` / `_armhf.deb` ou les tar.gz 64 et 32 bits ;
- **Linux ARM** (p. ex. Slackware ARM64, cartes armv7l) : `...-linux-arm64.tar.gz` ou `...-linux-armv7l.tar.gz` ;
- **Mac** : `...-mac-apple-silicon.dmg` ou `...-mac-intel.dmg` (ou l'app.zip). Si macOS bloque le premier lancement : Réglages Système > Confidentialité et sécurité > **Ouvrir quand même**. Sous macOS 11-13 : les paquets `...-mac-legacy-...` (.NET 8).
- **Mac avec Homebrew** : `brew tap ic8tem/tap`, `brew trust --cask ic8tem/tap/ya-ms`, `brew install --cask ic8tem/tap/ya-ms` (installe dans Applications/YA-MS) ;

Les données restent dans le dossier `data` à côté du programme. Instructions complètes dans le **[wiki](https://github.com/ic8tem/YA-MS/wiki/Home-fr)** et dans `LEGGIMI.txt`.

Depuis la 1.8.0, YA-MS vérifie lui-même sur GitHub s'il existe une nouvelle version et se met à jour en un clic (bouton **Mises à jour** en bas), en conservant le dossier `data` ; s'il manque des fichiers du programme, il propose de les télécharger à nouveau.

## Source principale
C. Cerrotta IC8TEM, G. Sartori IV3GTH, « METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese » – Radio Rivista 12/2026, 1/2027 (Meteor scatter : relier toute l'Europe en VHF toute l'année sans grands moyens). Les autres sources sont listées dans le programme et dans le wiki.

## Compilation
Les installateurs sont produits par GitHub Actions (`.github/workflows/build.yml`) à chaque mise à jour de la branche `release` (version tirée du fichier `VERSION`). En local : `dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`. Les documents dans toutes les langues se régénèrent avec `tools/build_documenti.sh`.

Les données radar appartiennent à leurs propriétaires (Université de Leipzig / IAP Kühlungsborn, Sodankylä Geophysical Observatory).

## Licence
YA-MS est gratuit pour toute utilisation non commerciale (personnelle, radioamateur, études et recherche, y compris par des écoles, des associations et des organismes publics) selon la PolyForm Noncommercial License 1.0.0 (fichier [LICENSE.md](LICENSE.md) ; seul le texte anglais fait foi). Toute utilisation commerciale est interdite sans l'autorisation de l'auteur. Il est distribué sans aucune garantie. Les versions jusqu'à la 1.8.27 restent sous GNU GPL-3.0. Avis et parties tierces : [NOTICE.md](NOTICE.md).

## Soutenir le projet
YA-MS est gratuit. S'il vous est utile, vous pouvez m'offrir un café sur **[Ko-fi](https://ko-fi.com/ic8tem)**.
