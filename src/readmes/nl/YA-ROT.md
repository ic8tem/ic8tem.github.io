<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT, continentale kaart](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

Besturing van de antennerotor met een azimutale kaart, voor Windows (ook 7), Linux, Raspberry Pi en Mac.
Door Costantino Cerrotta IC8TEM, licentie GPL-3.0-or-later. Eerste publieke versie 0.1.0, **experimenteel**.

## Wat het doet

- **Azimutale equidistante kaart** gecentreerd op uw locator, in twee algemene weergaven: **continentaal** (straal naar keuze, zoomen met het scrollwiel, locatorvakken) en **wereldwijd**. Ze toont land, kusten en grenzen (Natural Earth), afstandscirkels, de greyline, Zon en Maan, de antennelob met de openingshoek die u kiest en de opgedragen richting. Een klik op een punt geeft de locator, afstand en richting ervan; een dubbelklik draait de antenne.
- **Rotors**: Prosistel (D en Combi-Track), Yaesu GS-232A/B (ook k3ng, ERC en vergelijkbare), SPID Rot1Prog/Rot2Prog, EasyComm I/II, Hy-Gain DCU-1 / Rotor-EZ, en elke Hamlib-rotor via **rotctld**. De protocollen zijn herschreven op basis van de Hamlib-drivers.
- **Draaibereik en overlap**: het standaard draaibereik is dat van de driver (0–360°, 0–450°, −180…540°); met rotctld wordt het uitgelezen uit de geconfigureerde rotor. Het kan ook met de hand worden ingevoerd (450, 500, 540°…). Met overlap kiest het programma de kortste draai en toont het, als de rotor voorbij 360° staat, de waarschuwing **OVERLAP**.
- **Verboden sectoren**: de antenne wijst er nooit in en draait er nooit doorheen. Een commando waarvoor dat nodig is, wordt met een waarschuwing geweigerd.
- **Terreinhorizon** (optioneel, alleen ter informatie). Gebruikt hoogtes uit Copernicus DEM GLO-90 via Open-Meteo. Waarschuwt u als u richt waar de horizon dicht is, maar houdt u niet tegen.
- **Volgen** van de Maan (YAEC-efemeriden), de Zon, satellieten en radiobronnen (YAEC-tabel).
  - Satellieten gebruiken SGP4 (SGP.NET), met automatisch bijgewerkte Kepler-elementen van CelesTrak en SatNOGS-frequenties gecorrigeerd voor Doppler.
  - Zonder elevatierotor wordt alleen in azimut gevolgd.
- **Commando's van andere programma's**:
  - PstRotator UDP (poort 12000)
  - N1MM Logger+ (12040)
  - Win-Test (9871)
  - AirScout (9872): het volgen van vliegtuigen werkt ook zonder elevatie
  - WSJT-X/JTDX/MSHV via UDP (2237)
  - de statusbestanden `wsjtx_status.txt` (WSJT-X, JTDX, NBMODES-IC8TEM) en `mshv_status.txt` (MSHV): als u in uw FT8-programma een station kiest, draait de antenne ernaartoe, als de grenzen dat toelaten.
- **CALL3.TXT**: opzoeken roepnaam → locator, bijgewerkt uit dezelfde bronnen als LIVETROPOVHF. Handmatige invoer blijft bovenaan.

![YA-ROT, wereldkaart met het volgen van de Maan](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## Handleiding

De handleiding (in het Italiaans) staat in de [wiki](https://github.com/ic8tem/YA-ROT/wiki): installatie, eerste start, rotors, grenzen en overlap, kaart, volgen, andere programma's, CALL3.TXT, gegevens en bestanden.

📄 [Raspberry-gids (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Arduino/ESP32-gids (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## Compileren

U hebt de [.NET 8 SDK](https://dotnet.microsoft.com/download) nodig.

- Windows 10/11: `compila.bat` (of `avvia.bat`, dat bij de eerste start compileert)
- Windows 7/8: `compila_win7.bat`
- Linux, Raspberry Pi, Mac: `./compila.sh`

Alle gegevens (instellingen, kaarten, CALL3.TXT, TLE's, horizon, log) staan in de map `Dati` naast het programma, nooit in AppData.

## Dankbetuigingen

- Rotorprotocollen: [Hamlib](https://github.com/Hamlib/Hamlib) (Prosistel-driver van IZ7CRX, gs232a, spid, easycomm, rotorez).
- Satellieten: [SGP.NET](https://github.com/parzivail/SGP.NET) (MIT), [CelesTrak](https://celestrak.org), [SatNOGS DB](https://db.satnogs.org).
- Kaarten: [Natural Earth](https://www.naturalearthdata.com) (publiek domein).
- Hoogtes: Copernicus DEM GLO-90 (© DLR en Airbus, geleverd onder Copernicus) via [Open-Meteo](https://open-meteo.com).
- Win-Test/AirScout-berichten: [AirScout](https://github.com/dl2alf/AirScout) van DL2ALF.
- Maan, Zon en radiobronnen: YAEC van IC8TEM.

## Dank

- IU6PPX Cristian en IC8FAX Giacobbe voor het idee en de vraag naar het programma.
- IK7FPV Giuseppe (Pino) en IK7IMK Nicola voor de allereerste tests en hun hulp.
- IU5HIU Simona voor het testen op Linux en haar hulp: dankzij haar heeft YA-ROT de zichzelf verversende lijst met seriële poorten, host en poort van rotctld in de eerste configuratie, de opdrachtregelopties (--help, --version, --view-cfg, --force-setup), de waarschuwing als instellingen niet kunnen worden opgeslagen en de automatische test met echte muisklikken.
