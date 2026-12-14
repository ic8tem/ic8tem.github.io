<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT, kontinentális térkép](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

Antennaforgató vezérlése azimutális térképpel, Windowsra (7-re is), Linuxra, Raspberry Pi-re és Macre.
Készítette: Costantino Cerrotta IC8TEM, licenc: GPL-3.0-or-later. Első nyilvános verzió: 0.1.0, **kísérleti**.

## Mit csinál

- **Azimutális ekvidisztáns térkép** a lokátorodra középre állítva, két általános elrendezésben: **kontinentális** (választható sugár, nagyítás egérgörgővel, lokátornégyzetek) és **világ**. Megjeleníti a szárazföldet, a partokat és a határokat (Natural Earth), a távolsági köröket, a szürkesávot (greyline), a Napot és a Holdat, az antennalebenyt a választott nyílásszöggel és a parancsolt irányt. Egy pontra kattintva megkapod annak lokátorát, távolságát és irányát; dupla kattintásra az antenna odafordul.
- **Forgatók**: Prosistel (D és Combi-Track), Yaesu GS-232A/B (k3ng, ERC és hasonlók is), SPID Rot1Prog/Rot2Prog, EasyComm I/II, Hy-Gain DCU-1 / Rotor-EZ, valamint bármely Hamlib-forgató a **rotctld**-n keresztül. A protokollok a Hamlib driverek alapján újraírva.
- **Forgási tartomány és átfedés (overlap)**: az alapértelmezett tartomány a driveré (0–360°, 0–450°, −180…540°); rotctld esetén a beállított forgatóból olvassa ki. Kézzel is megadható (450, 500, 540°…). Átfedés esetén a program a legrövidebb fordulatot választja, és amikor a forgató 360° fölött van, **OVERLAP** figyelmeztetést mutat.
- **Tiltott szektorok**: az antenna soha nem mutat beléjük, és nem halad át rajtuk. Az ezeket igénylő parancsot figyelmeztetéssel elutasítja.
- **Terephorizont** (opcionális, csak tájékoztató jellegű). A Copernicus DEM GLO-90 magassági adatait használja az Open-Meteón keresztül. Figyelmeztet, ha olyan irányba fordítasz, ahol a horizont zárt, de nem akadályoz meg benne.
- **Követés**: Hold (YAEC efemeridák), Nap, műholdak és rádióforrások (YAEC táblázat).
  - A műholdakhoz SGP4 (SGP.NET), automatikusan frissített CelesTrak Kepler-elemekkel és Doppler-korrigált SatNOGS frekvenciákkal.
  - Elevációs forgató nélkül a követés csak azimutban történik.
- **Parancsok más programokból**:
  - PstRotator UDP (12000-es port)
  - N1MM Logger+ (12040)
  - Win-Test (9871)
  - AirScout (9872): a repülőgép-követés eleváció nélkül is működik
  - WSJT-X/JTDX/MSHV UDP-n (2237)
  - a `wsjtx_status.txt` (WSJT-X, JTDX, NBMODES-IC8TEM) és `mshv_status.txt` (MSHV) állapotfájlok: amikor kiválasztasz egy állomást az FT8-programodban, az antenna odafordul, ha a korlátok megengedik.
- **CALL3.TXT**: hívójel → lokátor keresés, ugyanazokból a forrásokból frissítve, mint a LIVETROPOVHF. A kézzel felvett bejegyzések felül maradnak.

![YA-ROT, világtérkép Hold-követéssel](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## Kézikönyv

A kézikönyv (olaszul) a [wikiben](https://github.com/ic8tem/YA-ROT/wiki) található: telepítés, első indítás, forgatók, korlátok és átfedés, térkép, követés, más programok, CALL3.TXT, adatok és fájlok.

📄 [Raspberry-útmutató (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Arduino/ESP32-útmutató (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## Fordítás

A [.NET 8 SDK](https://dotnet.microsoft.com/download) szükséges.

- Windows 10/11: `compila.bat` (vagy `avvia.bat`, amely első indításkor lefordítja)
- Windows 7/8: `compila_win7.bat`
- Linux, Raspberry Pi, Mac: `./compila.sh`

Minden adat (beállítások, térképek, CALL3.TXT, TLE-k, horizont, napló) a program melletti `Dati` mappában van, soha nem az AppData-ban.

## Köszönetnyilvánítás

- Forgatóprotokollok: [Hamlib](https://github.com/Hamlib/Hamlib) (Prosistel driver IZ7CRX-tól, gs232a, spid, easycomm, rotorez).
- Műholdak: [SGP.NET](https://github.com/parzivail/SGP.NET) (MIT), [CelesTrak](https://celestrak.org), [SatNOGS DB](https://db.satnogs.org).
- Térképek: [Natural Earth](https://www.naturalearthdata.com) (közkincs).
- Magassági adatok: Copernicus DEM GLO-90 (© DLR és Airbus, a Copernicus keretében biztosítva) az [Open-Meteón](https://open-meteo.com) keresztül.
- Win-Test/AirScout üzenetek: [AirScout](https://github.com/dl2alf/AirScout), DL2ALF-tól.
- Hold, Nap és rádióforrások: YAEC, IC8TEM-től.

## Köszönet

- IU6PPX Cristian és IC8FAX Giacobbe az ötletért és a program kéréséért.
- IK7FPV Giuseppe (Pino) és IK7IMK Nicola a legelső tesztekért és a segítségért.
- IU5HIU Simona a linuxos tesztekért és a segítségért: neki köszönhetően a YA-ROT-ban magától frissülő soros port lista, rotctld gép és port az első beállításban, parancssori kapcsolók (--help, --version, --view-cfg, --force-setup), figyelmeztetés, ha a beállítások nem menthetők, és automatikus teszt valódi egérkattintásokkal van.
