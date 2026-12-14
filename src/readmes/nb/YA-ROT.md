<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT, kontinentalt kart](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

Styring av antennerotor med asimutalt kart, for Windows (også 7), Linux, Raspberry Pi og Mac.
Av Costantino Cerrotta IC8TEM, lisens GPL-3.0-or-later. Første offentlige versjon 0.1.0, **eksperimentell**.

## Hva det gjør

- **Asimutalt ekvidistant kart** sentrert på lokatoren din, i to hovedoppsett: **kontinentalt** (valgfri radius, zoom med musehjulet, lokatorruter) og **hele verden**. Det viser land, kyster og grenser (Natural Earth), avstandssirkler, gråsonen (greyline), Sol og Måne, antennelobben med strålebredden du velger og den kommanderte retningen. Et klikk på et punkt gir lokator, avstand og retning; et dobbeltklikk dreier antennen.
- **Rotorer**: Prosistel (D og Combi-Track), Yaesu GS-232A/B (også k3ng, ERC og lignende), SPID Rot1Prog/Rot2Prog, EasyComm I/II, Hy-Gain DCU-1 / Rotor-EZ, og enhver Hamlib-rotor via **rotctld**. Protokollene er skrevet på nytt fra Hamlib-driverne.
- **Dreieområde og overlapp**: standard dreieområde er driverens (0–360°, 0–450°, −180…540°); med rotctld leses det fra den konfigurerte rotoren. Det kan også skrives inn manuelt (450, 500, 540°…). Med overlapp velger programmet korteste dreining og, når rotoren er forbi 360°, viser varselet **OVERLAP**.
- **Forbudte sektorer**: antennen peker aldri inn i dem eller passerer gjennom dem. En kommando som krever dem, avvises med et varsel.
- **Terrenghorisont** (valgfri, kun til informasjon). Den bruker høyder fra Copernicus DEM GLO-90 via Open-Meteo. Den varsler deg når du peker der horisonten er stengt, men stopper deg ikke.
- **Følging** av Månen (YAEC-efemerider), Solen, satellitter og radiokilder (YAEC-tabell).
  - Satellitter bruker SGP4 (SGP.NET), med Kepler-elementer fra CelesTrak oppdatert automatisk og SatNOGS-frekvenser korrigert for Doppler.
  - Uten elevasjonsrotor følges det bare i asimut.
- **Kommandoer fra andre programmer**:
  - PstRotator UDP (port 12000)
  - N1MM Logger+ (12040)
  - Win-Test (9871)
  - AirScout (9872): flyfølging fungerer også uten elevasjon
  - WSJT-X/JTDX/MSHV over UDP (2237)
  - statusfilene `wsjtx_status.txt` (WSJT-X, JTDX, NBMODES-IC8TEM) og `mshv_status.txt` (MSHV): når du velger en stasjon i FT8-programmet ditt, dreier antennen mot den, hvis grensene tillater det.
- **CALL3.TXT**: oppslag kallesignal → lokator, oppdatert fra de samme kildene som LIVETROPOVHF. Manuelle oppføringer blir liggende øverst.

![YA-ROT, verdenskart med månefølging](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## Manual

Manualen (på italiensk) ligger i [wikien](https://github.com/ic8tem/YA-ROT/wiki): installasjon, første oppstart, rotorer, grenser og overlapp, kart, følging, andre programmer, CALL3.TXT, data og filer.

📄 [Raspberry-guide (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Arduino/ESP32-guide (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## Bygging

Du trenger [.NET 8 SDK](https://dotnet.microsoft.com/download).

- Windows 10/11: `compila.bat` (eller `avvia.bat`, som bygger ved første oppstart)
- Windows 7/8: `compila_win7.bat`
- Linux, Raspberry Pi, Mac: `./compila.sh`

Alle data (innstillinger, kart, CALL3.TXT, TLE-er, horisont, logg) ligger i mappen `Dati` ved siden av programmet, aldri i AppData.

## Takk

- Rotorprotokoller: [Hamlib](https://github.com/Hamlib/Hamlib) (Prosistel-driver av IZ7CRX, gs232a, spid, easycomm, rotorez).
- Satellitter: [SGP.NET](https://github.com/parzivail/SGP.NET) (MIT), [CelesTrak](https://celestrak.org), [SatNOGS DB](https://db.satnogs.org).
- Kart: [Natural Earth](https://www.naturalearthdata.com) (public domain).
- Høyder: Copernicus DEM GLO-90 (© DLR og Airbus, levert under Copernicus) via [Open-Meteo](https://open-meteo.com).
- Win-Test/AirScout-meldinger: [AirScout](https://github.com/dl2alf/AirScout) av DL2ALF.
- Måne, Sol og radiokilder: YAEC av IC8TEM.

## Takk

- IU6PPX Cristian og IC8FAX Giacobbe for ideen og ønsket om programmet.
- IK7FPV Giuseppe (Pino) og IK7IMK Nicola for de aller første testene og hjelpen.
- IU5HIU Simona for testene på Linux og hjelpen: takket være henne har YA-ROT en liste over serieporter som oppdaterer seg selv, rotctld-vert og port i første oppsett, kommandolinjevalgene (--help, --version, --view-cfg, --force-setup), varselet når innstillingene ikke kan lagres og den automatiske testen med ekte museklikk.
