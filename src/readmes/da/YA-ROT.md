<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT, kontinentalt kort](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

Styring af antennerotor med et azimutalt kort, til Windows (også 7), Linux, Raspberry Pi og Mac.
Af Costantino Cerrotta IC8TEM, licens GPL-3.0-or-later. Første offentlige version 0.1.0, **eksperimentel**.

## Hvad det gør

- **Azimutalt ækvidistant kort** centreret på din locator, i to overordnede layouts: **kontinentalt** (radius efter eget valg, zoom med musehjulet, locatorfelter) og **verdensomspændende**. Det viser land, kyster og grænser (Natural Earth), afstandscirkler, greyline, Sol og Måne, antennens strålingslap med den åbningsvinkel, du vælger, og den kommanderede retning. Et klik på et punkt giver dets locator, afstand og retning; et dobbeltklik drejer antennen.
- **Rotorer**: Prosistel (D og Combi-Track), Yaesu GS-232A/B (også k3ng, ERC og lignende), SPID Rot1Prog/Rot2Prog, EasyComm I/II, Hy-Gain DCU-1 / Rotor-EZ og enhver Hamlib-rotor via **rotctld**. Protokollerne er omskrevet fra Hamlib-driverne.
- **Drejeområde og overlap**: standard-drejeområdet er driverens (0–360°, 0–450°, −180…540°); med rotctld læses det fra den konfigurerede rotor. Det kan også indtastes manuelt (450, 500, 540°…). Med overlap vælger programmet den korteste drejning og viser, når rotoren er forbi 360°, advarslen **OVERLAP**.
- **Forbudte sektorer**: antennen peger aldrig ind i dem og passerer aldrig gennem dem. En kommando, der kræver dem, afvises med en advarsel.
- **Terrænhorisont** (valgfri, kun til information). Den bruger Copernicus DEM GLO-90-højder via Open-Meteo. Den advarer dig, når du peger, hvor horisonten er lukket, men stopper dig ikke.
- **Sporing** af Månen (YAEC-efemerider), Solen, satellitter og radiokilder (YAEC-tabel).
  - Satellitter bruger SGP4 (SGP.NET), med Kepler-elementer fra CelesTrak opdateret automatisk og SatNOGS-frekvenser korrigeret for Doppler.
  - Uden elevationsrotor sker sporingen kun i azimut.
- **Kommandoer fra andre programmer**:
  - PstRotator UDP (port 12000)
  - N1MM Logger+ (12040)
  - Win-Test (9871)
  - AirScout (9872): flysporing fungerer også uden elevation
  - WSJT-X/JTDX/MSHV over UDP (2237)
  - statusfilerne `wsjtx_status.txt` (WSJT-X, JTDX, NBMODES-IC8TEM) og `mshv_status.txt` (MSHV): når du vælger en station i dit FT8-program, drejer antennen mod den, hvis grænserne tillader det.
- **CALL3.TXT**: opslag kaldesignal → locator, opdateret fra de samme kilder som LIVETROPOVHF. Manuelle indtastninger forbliver øverst.

![YA-ROT, verdenskort med månesporing](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## Manual

Manualen (på italiensk) findes i [wiki](https://github.com/ic8tem/YA-ROT/wiki): installation, første start, rotorer, grænser og overlap, kort, sporing, andre programmer, CALL3.TXT, data og filer.

📄 [Raspberry-guide (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Arduino/ESP32-guide (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## Kompilering

Du skal bruge [.NET 8 SDK](https://dotnet.microsoft.com/download).

- Windows 10/11: `compila.bat` (eller `avvia.bat`, som kompilerer ved første start)
- Windows 7/8: `compila_win7.bat`
- Linux, Raspberry Pi, Mac: `./compila.sh`

Alle data (indstillinger, kort, CALL3.TXT, TLE'er, horisont, log) ligger i mappen `Dati` ved siden af programmet, aldrig i AppData.

## Tak

- Rotorprotokoller: [Hamlib](https://github.com/Hamlib/Hamlib) (Prosistel-driver af IZ7CRX, gs232a, spid, easycomm, rotorez).
- Satellitter: [SGP.NET](https://github.com/parzivail/SGP.NET) (MIT), [CelesTrak](https://celestrak.org), [SatNOGS DB](https://db.satnogs.org).
- Kort: [Natural Earth](https://www.naturalearthdata.com) (public domain).
- Højder: Copernicus DEM GLO-90 (© DLR og Airbus, leveret under Copernicus) via [Open-Meteo](https://open-meteo.com).
- Win-Test/AirScout-meddelelser: [AirScout](https://github.com/dl2alf/AirScout) af DL2ALF.
- Måne, Sol og radiokilder: YAEC af IC8TEM.

## Tak

- IU6PPX Cristian og IC8FAX Giacobbe for idéen og ønsket om programmet.
- IK7FPV Giuseppe (Pino) og IK7IMK Nicola for de allerførste test og deres hjælp.
- IU5HIU Simona for testene på Linux og hendes hjælp: takket være hende har YA-ROT en liste over serielle porte, der opdaterer sig selv, rotctld-vært og port i første opsætning, kommandolinjeindstillingerne (--help, --version, --view-cfg, --force-setup), advarslen når indstillingerne ikke kan gemmes, og den automatiske test med rigtige museklik.
