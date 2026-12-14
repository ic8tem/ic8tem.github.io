<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT, carte continentale](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

Commande de rotor d'antenne avec carte azimutale, pour Windows (7 aussi), Linux, Raspberry Pi et Mac.
Par Costantino Cerrotta IC8TEM, licence GPL-3.0-or-later. Première version publique 0.1.0, **expérimentale**.

## Ce qu'il fait

- **Carte azimutale équidistante** centrée sur votre locator, en deux présentations générales : **continentale** (rayon au choix, zoom à la molette de la souris, carrés locator) et **mondiale**. Elle montre les terres, les côtes et les frontières (Natural Earth), les cercles de distance, la greyline, le Soleil et la Lune, le lobe de l'antenne avec l'ouverture que vous choisissez et la direction commandée. Un clic sur un point donne son locator, sa distance et son azimut ; un double clic tourne l'antenne.
- **Rotors** : Prosistel (D et Combi-Track), Yaesu GS-232A/B (aussi k3ng, ERC et similaires), SPID Rot1Prog/Rot2Prog, EasyComm I/II, Hy-Gain DCU-1 / Rotor-EZ, et tout rotor Hamlib via **rotctld**. Les protocoles sont réécrits à partir des pilotes Hamlib.
- **Course et overlap** : la course par défaut est celle du pilote (0–360°, 0–450°, −180…540°) ; avec rotctld elle est lue depuis le rotor configuré. Elle peut aussi être saisie à la main (450, 500, 540°…). Avec l'overlap, le programme choisit la rotation la plus courte et, quand le rotor a dépassé 360°, affiche l'avertissement **OVERLAP**.
- **Secteurs interdits** : l'antenne n'y pointe jamais et ne les traverse jamais. Une commande qui en aurait besoin est refusée avec un avertissement.
- **Horizon du terrain** (optionnel, à titre informatif uniquement). Il utilise les altitudes Copernicus DEM GLO-90 via Open-Meteo. Il vous avertit quand vous pointez là où l'horizon est fermé, mais ne vous en empêche pas.
- **Poursuite** de la Lune (éphémérides YAEC), du Soleil, des satellites et des radiosources (table YAEC).
  - Les satellites utilisent SGP4 (SGP.NET), avec les éléments képlériens CelesTrak mis à jour automatiquement et les fréquences SatNOGS corrigées de l'effet Doppler.
  - Sans rotor d'élévation, la poursuite se fait en azimut seulement.
- **Commandes depuis d'autres programmes** :
  - PstRotator UDP (port 12000)
  - N1MM Logger+ (12040)
  - Win-Test (9871)
  - AirScout (9872) : la poursuite des avions fonctionne aussi sans élévation
  - WSJT-X/JTDX/MSHV en UDP (2237)
  - les fichiers d'état `wsjtx_status.txt` (WSJT-X, JTDX, NBMODES-IC8TEM) et `mshv_status.txt` (MSHV) : quand vous choisissez une station dans votre programme FT8, l'antenne se tourne vers elle, si les limites le permettent.
- **CALL3.TXT** : recherche indicatif → locator, mise à jour à partir des mêmes sources que LIVETROPOVHF. Les entrées saisies à la main restent en tête.

![YA-ROT, carte mondiale avec poursuite de la Lune](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## Manuel

Le manuel (en italien) se trouve dans le [wiki](https://github.com/ic8tem/YA-ROT/wiki) : installation, premier démarrage, rotors, limites et overlap, carte, poursuite, autres programmes, CALL3.TXT, données et fichiers.

📄 [Guide Raspberry (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Guide Arduino/ESP32 (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## Compilation

Il vous faut le [SDK .NET 8](https://dotnet.microsoft.com/download).

- Windows 10/11 : `compila.bat` (ou `avvia.bat`, qui compile au premier démarrage)
- Windows 7/8 : `compila_win7.bat`
- Linux, Raspberry Pi, Mac : `./compila.sh`

Toutes les données (réglages, cartes, CALL3.TXT, TLE, horizon, journal) se trouvent dans le dossier `Dati` à côté du programme, jamais dans AppData.

## Remerciements

- Protocoles des rotors : [Hamlib](https://github.com/Hamlib/Hamlib) (pilote Prosistel par IZ7CRX, gs232a, spid, easycomm, rotorez).
- Satellites : [SGP.NET](https://github.com/parzivail/SGP.NET) (MIT), [CelesTrak](https://celestrak.org), [SatNOGS DB](https://db.satnogs.org).
- Cartes : [Natural Earth](https://www.naturalearthdata.com) (domaine public).
- Altitudes : Copernicus DEM GLO-90 (© DLR et Airbus, fourni dans le cadre de Copernicus) via [Open-Meteo](https://open-meteo.com).
- Messages Win-Test/AirScout : [AirScout](https://github.com/dl2alf/AirScout) de DL2ALF.
- Lune, Soleil et radiosources : YAEC d'IC8TEM.

## Remerciements

- IU6PPX Cristian et IC8FAX Giacobbe pour l'idée et la demande du programme.
- IK7FPV Giuseppe (Pino) et IK7IMK Nicola pour les tout premiers tests et pour leur aide.
- IU5HIU Simona pour les essais sous Linux et pour son aide : grâce à elle, YA-ROT a la liste des ports série qui se met à jour seule, l'hôte et le port rotctld dans la première configuration, les options de ligne de commande (--help, --version, --view-cfg, --force-setup), l'avertissement quand les réglages ne peuvent pas être enregistrés et le test automatique avec de vrais clics de souris.
