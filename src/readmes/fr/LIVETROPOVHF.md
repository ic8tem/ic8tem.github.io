<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**Propagation troposphérique VHF/UHF en temps réel pour radioamateurs — par IC8TEM**

LIVETROPOVHF réunit sur une seule carte la prévision tropo et ce qui se passe réellement sur l'air à partir de 144 MHz.

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## Ce qu'il fait
- **Prévision** – cartes tropo de Hepburn et F5LEN, fusionnées à l'échelle mondiale ; isobares, isothermes à 850 hPa et inversion thermique (Open-Meteo).
- **En direct** – spots des DX clusters (ON0DXK, DXMAPS avec skimmer RBN, S50CLX), RBN et DM4X, PSKReporter (MQTT), vos propres décodages WSJT-X / JTDX / MSHV (UDP), QSO déduits des RR73/73.
- **Données propres** – seulement 144 MHz et au-dessus (GRAVES 143.050 conservé) ; meteor scatter, EME, QO-100 et faux écouteurs filtrés ; trajets de plus de 1000 km retenus jusqu'à confirmation.
- **Locators** – toujours 6 caractères : CALL3.TXT, saisies manuelles, fichiers en couches, corrections automatiques depuis DM4X/RBN, mises à jour MMMonVHF et G7VRD comme dernière source.
- **Prévision propre (expérimentale, 1.2.0)** – carte de gain calculée à partir des profils verticaux GFS (Bean & Dutton, Kerr), prédiction du signal entre deux stations sur le terrain Copernicus GLO-30 (SRTM1 avant 1.3.2) (diffraction, troposcatter, conduits, bruit ITU-R P.372), contours de gain optionnels, isobares et lignes d'inversion. Aussi dans la version Windows 7 à partir de 1.2.3.
- **Onglets (cinq groupes)** – Carte ; Prévisions (propre β, Hepburn, F5LEN) ; GRAVES ; Données et sources ; Guides. Ancienne liste : Carte, Hepburn, F5LEN, Prévision (expérimentale), GRAVES, Rapports suspects (auto-apprentissage), Collecte des données, trois manuels techniques avec les sources.
- **Portable** – tout à côté du programme (LIVETROPOVHF.ini, LIVETROPOVHF.db, Dati\\) : pas de registre, pas d'AppData. Interface en 36 langues.

## Téléchargement
Téléchargez la dernière version depuis **[Releases](../../releases/latest)** :
- **Windows 10/11** : `LIVETROPOVHF-…-windows-x64-setup.exe` (s'installe dans `C:\LIVETROPOVHF`, sans droits d'administrateur) ou le zip portable ; versions x86 et ARM64 aussi.
- **Windows 7 SP1 / 8.1** : `LIVETROPOVHF-…-windows7-x64-setup.exe` (ou x86, ou le zip portable) : une version native .NET Framework 4.8.
- **Linux** : `.deb`, `.rpm`, Arch `.pkg.tar.zst`, Slackware `.txz`, `AppImage`, `tar.gz` ; **Raspberry Pi** 64/32 bits ; **Alpine**.
- **Mac** : `.dmg` pour Apple Silicon ou Intel.

Pour compiler à partir des sources sous Windows : double-cliquez sur `build-win64.bat` (il installe le SDK .NET 10 localement s'il manque).

## Windows 7 SP1 / 8.1
La version Windows standard utilise .NET 10, qui ne démarre pas sous Windows 7 (*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*) ; les paquets .NET 6 de la 1.0.1 ne démarraient pas non plus sur tous les Windows 7.
- À partir de **1.0.2** les paquets **`-windows7-x64`** et **`-windows7-x86`** (setup ou zip portable) sont un programme distinct écrit pour **.NET Framework 4.8** avec une fenêtre WinForms (dossier `Win7` dans les sources). Le moteur, la carte et la vue GRAVES sont le même code que la version standard ; la fenêtre et le dessin (GDI+) sont réécrits. Mêmes onglets, mêmes 36 langues.
- Il nécessite **Microsoft .NET Framework 4.8** (inclus dans Windows 10/11, téléchargement gratuit pour Windows 7 SP1 et 8.1) : le setup le vérifie et ouvre la page de téléchargement de Microsoft s'il manque.
- Absent sous Windows 7 : la lecture OCR des axes des cartes et le banc d'étalonnage manuel (les régions de Hepburn et F5LEN ont des étendues d'usine, donc en pratique rien ne change).
- Si vous avez installé la 1.0.0 ou la 1.0.1 sous Windows 7, téléchargez manuellement le setup `windows7` et installez-le par-dessus l'ancien. Les réglages et les données sont conservés ; ensuite les mises à jour sont automatiques. Détails : [Wiki – Windows 7 e 8.1](../../wiki/Windows-7-e-8.1).

## Mises à jour automatiques
Toutes les 30 minutes le programme vérifie la dernière Release et, si elle est plus récente, télécharge le paquet portable pour sa plateforme et remplace silencieusement ses propres fichiers ; la nouvelle version démarre au lancement suivant. Les réglages, l'archive, `Dati\` et `CALL3.TXT` ne sont jamais touchés.

## Documentation
- [Wiki](../../wiki) – démarrage rapide, critères de rejet, couleurs de la carte.
- [CHANGELOG.md](CHANGELOG.md) – historique des versions.
- Dans le programme : onglets *Funzionamento*, *Costruzione della mappa*, *Come si forma la tropo* (en italien, exportables vers Word).

## Remerciements
Cartes tropo : W. R. Hepburn (DX Info Centre), F5LEN. Météo : NOAA GFS (NOMADS) et Open-Meteo ; climat radio d'ECMWF ERA5 via Open-Meteo (Copernicus Climate Change Service, CC BY 4.0). Terrain : Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 et © Airbus Defence and Space GmbH 2014–2018, fourni dans le cadre de COPERNICUS par l'Union européenne et l'ESA). Modèles de propagation : NTIA/ITS Irregular Terrain Model (œuvre du gouvernement américain), ITU-R P.452, P.617, P.453, NBS TN101. Côtes : Natural Earth. Spots : DX clusters, Reverse Beacon Network, DM4X, PSKReporter. Base de données des indicatifs : CALL3.TXT / MMMonVHF, API de locators G7VRD. Données GRAVES : PE1ITR et le projet YA-MS.

Merci à **I5MZY Massimo Zannoni** pour les essais sous Windows 7 et Windows 8.

## Licence
LIVETROPOVHF est un logiciel libre sous **GNU General Public License v3.0** ([LICENSE](LICENSE)) : vous pouvez l'utiliser, l'étudier, le partager et le modifier ; les versions modifiées que vous distribuez doivent rester sous GPL-3.0, avec leur code source. Aucune garantie.

Composants tiers (tous compatibles GPL-3.0) : Avalonia (MIT), MQTTnet (MIT), Microsoft.Data.Sqlite et System.Text.Json (MIT), SQLite (domaine public), portage d'ITM à partir du code NTIA/ITS (œuvre du gouvernement américain). Les données sont téléchargées pendant l'exécution auprès de leurs fournisseurs et ne sont pas redistribuées ici (données ITU-R, Copernicus DEM, GFS, ERA5, cartes et réseaux de spots conservent leurs propres conditions).

---
*Logiciel à usage radioamateur. Les prévisions sont des indications, pas des garanties.*
