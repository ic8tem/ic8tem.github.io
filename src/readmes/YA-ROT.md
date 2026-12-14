# YA-ROT

![YA-ROT, continental map](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

Antenna rotator control with an azimuthal map, for Windows (7 too), Linux, Raspberry Pi and Mac.
By Costantino Cerrotta IC8TEM, licence GPL-3.0-or-later. First public version 0.1.0, **experimental**.

## What it does

- **Azimuthal equidistant map** centred on your locator, in two general layouts: **continental** (radius of your choice, mouse-wheel zoom, grid squares) and **worldwide**. It shows land, coasts and borders (Natural Earth), distance circles, the greyline, Sun and Moon, the antenna lobe with the beamwidth you choose and the commanded direction. A click on a point gives its locator, distance and bearing; a double click turns the antenna.
- **Rotators**: Prosistel (D and Combi-Track), Yaesu GS-232A/B (also k3ng, ERC and similar), SPID Rot1Prog/Rot2Prog, EasyComm I/II, Hy-Gain DCU-1 / Rotor-EZ, and any Hamlib rotator through **rotctld**. The protocols are rewritten from the Hamlib drivers.
- **Travel and overlap**: the default travel is the driver's (0–360°, 0–450°, −180…540°); with rotctld it is read from the configured rotator. It can also be typed by hand (450, 500, 540°…). With overlap the program picks the shortest turn and, when the rotator is past 360°, shows the **OVERLAP** warning.
- **Forbidden sectors**: the antenna never points into them or passes through them. A command that needs them is refused with a warning.
- **Terrain horizon** (optional, for information only). It uses Copernicus DEM GLO-90 heights through Open-Meteo. It warns you when you point where the horizon is closed, but does not stop you.
- **Tracking** of the Moon (YAEC ephemeris), the Sun, satellites and radio sources (YAEC table).
  - Satellites use SGP4 (SGP.NET), with CelesTrak Keplerian elements updated automatically and SatNOGS frequencies corrected for Doppler.
  - Without an elevation rotator, tracking is done in azimuth only.
- **Commands from other programs**:
  - PstRotator UDP (port 12000)
  - N1MM Logger+ (12040)
  - Win-Test (9871)
  - AirScout (9872): aircraft tracking works without elevation too
  - WSJT-X/JTDX/MSHV over UDP (2237)
  - the status files `wsjtx_status.txt` (WSJT-X, JTDX, NBMODES-IC8TEM) and `mshv_status.txt` (MSHV): when you pick a station in your FT8 program, the antenna turns to it, if the limits allow.
- **CALL3.TXT**: callsign → locator lookup, updated from the same sources as LIVETROPOVHF. Hand-made entries stay at the top.

![YA-ROT, worldwide map with Moon tracking](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## Manual

The manual (in Italian) is in the [wiki](https://github.com/ic8tem/YA-ROT/wiki): installation, first start, rotators, limits and overlap, map, tracking, other programs, CALL3.TXT, data and files.

📄 [Raspberry guide (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Arduino/ESP32 guide (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## Building

You need the [.NET 8 SDK](https://dotnet.microsoft.com/download).

- Windows 10/11: `compila.bat` (or `avvia.bat`, which builds on first start)
- Windows 7/8: `compila_win7.bat`
- Linux, Raspberry Pi, Mac: `./compila.sh`

All data (settings, maps, CALL3.TXT, TLEs, horizon, log) live in the `Dati` folder next to the program, never in AppData.

## Credits

- Rotator protocols: [Hamlib](https://github.com/Hamlib/Hamlib) (Prosistel driver by IZ7CRX, gs232a, spid, easycomm, rotorez).
- Satellites: [SGP.NET](https://github.com/parzivail/SGP.NET) (MIT), [CelesTrak](https://celestrak.org), [SatNOGS DB](https://db.satnogs.org).
- Maps: [Natural Earth](https://www.naturalearthdata.com) (public domain).
- Heights: Copernicus DEM GLO-90 (© DLR and Airbus, provided under Copernicus) through [Open-Meteo](https://open-meteo.com).
- Win-Test/AirScout messages: [AirScout](https://github.com/dl2alf/AirScout) by DL2ALF.
- Moon, Sun and radio sources: YAEC by IC8TEM.

## Thanks

- IU6PPX Cristian and IC8FAX Giacobbe for the idea and for asking for the program.
- IK7FPV Giuseppe (Pino) and IK7IMK Nicola for the very first tests and for their help.
- IU5HIU Simona for testing on Linux and for her help: thanks to her, YA-ROT got the self-refreshing serial port list, rotctld host and port in the first setup, the command-line options (--help, --version, --view-cfg, --force-setup), the warning when settings cannot be saved and the automatic test with real mouse clicks.
