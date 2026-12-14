<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT, kontinental karta](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

Styrning av antennrotor med azimutal karta, för Windows (även 7), Linux, Raspberry Pi och Mac.
Av Costantino Cerrotta IC8TEM, licens GPL-3.0-or-later. Första offentliga version 0.1.0, **experimentell**.

## Vad det gör

- **Azimutal ekvidistant karta** centrerad på din lokator, i två huvudlayouter: **kontinental** (valfri radie, zoom med mushjulet, lokatorrutor) och **världsomfattande**. Den visar land, kuster och gränser (Natural Earth), avståndscirklar, gråzonen (greyline), solen och månen, antennloben med den lobbredd du väljer och den kommenderade riktningen. Ett klick på en punkt ger dess lokator, avstånd och riktning; ett dubbelklick vrider antennen.
- **Rotorer**: Prosistel (D och Combi-Track), Yaesu GS-232A/B (även k3ng, ERC och liknande), SPID Rot1Prog/Rot2Prog, EasyComm I/II, Hy-Gain DCU-1 / Rotor-EZ, och alla Hamlib-rotorer via **rotctld**. Protokollen är omskrivna från Hamlib-drivrutinerna.
- **Vridområde och overlap**: standardvridområdet är drivrutinens (0–360°, 0–450°, −180…540°); med rotctld läses det från den konfigurerade rotorn. Det kan också skrivas in för hand (450, 500, 540°…). Med overlap väljer programmet den kortaste vridningen och, när rotorn är förbi 360°, visar det varningen **OVERLAP**.
- **Förbjudna sektorer**: antennen pekar aldrig in i dem eller passerar genom dem. Ett kommando som kräver dem avvisas med en varning.
- **Terränghorisont** (valfri, endast som information). Den använder höjddata från Copernicus DEM GLO-90 via Open-Meteo. Den varnar dig när du pekar dit horisonten är skymd, men hindrar dig inte.
- **Följning** av månen (YAEC-efemerider), solen, satelliter och radiokällor (YAEC-tabell).
  - Satelliter använder SGP4 (SGP.NET), med Keplerelement från CelesTrak som uppdateras automatiskt och SatNOGS-frekvenser korrigerade för doppler.
  - Utan elevationsrotor sker följningen endast i azimut.
- **Kommandon från andra program**:
  - PstRotator UDP (port 12000)
  - N1MM Logger+ (12040)
  - Win-Test (9871)
  - AirScout (9872): följning av flygplan fungerar även utan elevation
  - WSJT-X/JTDX/MSHV via UDP (2237)
  - statusfilerna `wsjtx_status.txt` (WSJT-X, JTDX, NBMODES-IC8TEM) och `mshv_status.txt` (MSHV): när du väljer en station i ditt FT8-program vrids antennen mot den, om gränserna tillåter.
- **CALL3.TXT**: uppslagning anropssignal → lokator, uppdaterad från samma källor som LIVETROPOVHF. Handgjorda poster stannar överst.

![YA-ROT, världskarta med följning av månen](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## Manual

Manualen (på italienska) finns i [wikin](https://github.com/ic8tem/YA-ROT/wiki): installation, första start, rotorer, gränser och overlap, karta, följning, andra program, CALL3.TXT, data och filer.

📄 [Raspberry-guide (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Arduino/ESP32-guide (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## Bygga

Du behöver [.NET 8 SDK](https://dotnet.microsoft.com/download).

- Windows 10/11: `compila.bat` (eller `avvia.bat`, som bygger vid första starten)
- Windows 7/8: `compila_win7.bat`
- Linux, Raspberry Pi, Mac: `./compila.sh`

Alla data (inställningar, kartor, CALL3.TXT, TLE, horisont, logg) ligger i mappen `Dati` bredvid programmet, aldrig i AppData.

## Tack

- Rotorprotokoll: [Hamlib](https://github.com/Hamlib/Hamlib) (Prosistel-drivrutin av IZ7CRX, gs232a, spid, easycomm, rotorez).
- Satelliter: [SGP.NET](https://github.com/parzivail/SGP.NET) (MIT), [CelesTrak](https://celestrak.org), [SatNOGS DB](https://db.satnogs.org).
- Kartor: [Natural Earth](https://www.naturalearthdata.com) (public domain).
- Höjder: Copernicus DEM GLO-90 (© DLR och Airbus, tillhandahållen under Copernicus) via [Open-Meteo](https://open-meteo.com).
- Win-Test/AirScout-meddelanden: [AirScout](https://github.com/dl2alf/AirScout) av DL2ALF.
- Månen, solen och radiokällor: YAEC av IC8TEM.

## Tack

- IU6PPX Cristian och IC8FAX Giacobbe för idén och önskemålet om programmet.
- IK7FPV Giuseppe (Pino) och IK7IMK Nicola för de allra första testerna och deras hjälp.
- IU5HIU Simona för testerna på Linux och hennes hjälp: tack vare henne har YA-ROT en lista över serieportar som uppdateras själv, rotctld-värd och port i första inställningen, kommandoradsflaggorna (--help, --version, --view-cfg, --force-setup), varningen när inställningarna inte kan sparas och det automatiska testet med riktiga musklick.
