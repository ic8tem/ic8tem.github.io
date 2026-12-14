<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT, žemyno žemėlapis](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

Antenos rotatoriaus valdymas su azimutiniu žemėlapiu, skirtas Windows (taip pat 7), Linux, Raspberry Pi ir Mac.
Autorius – Costantino Cerrotta IC8TEM, licencija GPL-3.0-or-later. Pirmoji vieša versija 0.1.0, **eksperimentinė**.

## Ką ji daro

- **Azimutinis vienodų atstumų žemėlapis** su centru jūsų lokatoriuje, dviem bendraisiais išdėstymais: **žemyno** (pasirenkamas spindulys, mastelis pelės ratuku, lokatorių kvadratai) ir **pasaulio**. Rodo sausumą, krantus ir sienas (Natural Earth), atstumo apskritimus, greyline, Saulę ir Mėnulį, antenos spinduliavimo lapą su jūsų pasirinktu spindulio pločiu ir nurodytą kryptį. Spustelėjus tašką, gaunamas jo lokatorius, atstumas ir azimutas; dvigubas spustelėjimas pasuka anteną.
- **Rotatoriai**: Prosistel (D ir Combi-Track), Yaesu GS-232A/B (taip pat k3ng, ERC ir panašūs), SPID Rot1Prog/Rot2Prog, EasyComm I/II, Hy-Gain DCU-1 / Rotor-EZ ir bet kuris Hamlib rotatorius per **rotctld**. Protokolai perrašyti pagal Hamlib tvarkykles.
- **Sukimosi diapazonas ir persidengimas (overlap)**: numatytasis diapazonas – tvarkyklės (0–360°, 0–450°, −180…540°); su rotctld jis nuskaitomas iš sukonfigūruoto rotatoriaus. Jį taip pat galima įvesti rankiniu būdu (450, 500, 540°…). Esant persidengimui, programa pasirenka trumpiausią pasukimą ir, kai rotatorius peržengia 360°, rodo įspėjimą **OVERLAP**.
- **Draudžiami sektoriai**: antena niekada į juos nenukreipiama ir per juos nepereina. Komanda, kuriai jų reikia, atmetama su įspėjimu.
- **Reljefo horizontas** (nebūtinas, tik informacijai). Naudojami Copernicus DEM GLO-90 aukščiai per Open-Meteo. Įspėja, kai nukreipiate ten, kur horizontas uždarytas, bet nesustabdo.
- **Sekimas**: Mėnulio (YAEC efemeridės), Saulės, palydovų ir radijo šaltinių (YAEC lentelė).
  - Palydovams naudojamas SGP4 (SGP.NET), su automatiškai atnaujinamais CelesTrak Keplerio elementais ir SatNOGS dažniais, pataisytais pagal Doplerio efektą.
  - Be elevacijos rotatoriaus sekama tik azimutu.
- **Komandos iš kitų programų**:
  - PstRotator UDP (prievadas 12000)
  - N1MM Logger+ (12040)
  - Win-Test (9871)
  - AirScout (9872): orlaivių sekimas veikia ir be elevacijos
  - WSJT-X/JTDX/MSHV per UDP (2237)
  - būsenos failai `wsjtx_status.txt` (WSJT-X, JTDX, NBMODES-IC8TEM) ir `mshv_status.txt` (MSHV): kai savo FT8 programoje pasirenkate stotį, antena pasisuka į ją, jei leidžia ribos.
- **CALL3.TXT**: šaukinio → lokatoriaus paieška, atnaujinama iš tų pačių šaltinių kaip LIVETROPOVHF. Rankiniu būdu įvesti įrašai lieka viršuje.

![YA-ROT, pasaulio žemėlapis su Mėnulio sekimu](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## Vadovas

Vadovas (italų kalba) yra [wiki](https://github.com/ic8tem/YA-ROT/wiki): diegimas, pirmasis paleidimas, rotatoriai, ribos ir persidengimas, žemėlapis, sekimas, kitos programos, CALL3.TXT, duomenys ir failai.

📄 [Raspberry vadovas (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Arduino/ESP32 vadovas (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## Kompiliavimas

Reikalingas [.NET 8 SDK](https://dotnet.microsoft.com/download).

- Windows 10/11: `compila.bat` (arba `avvia.bat`, kuris kompiliuoja pirmą kartą paleidus)
- Windows 7/8: `compila_win7.bat`
- Linux, Raspberry Pi, Mac: `./compila.sh`

Visi duomenys (nustatymai, žemėlapiai, CALL3.TXT, TLE, horizontas, žurnalas) yra aplanke `Dati` šalia programos, niekada AppData.

## Padėkos

- Rotatorių protokolai: [Hamlib](https://github.com/Hamlib/Hamlib) (IZ7CRX Prosistel tvarkyklė, gs232a, spid, easycomm, rotorez).
- Palydovai: [SGP.NET](https://github.com/parzivail/SGP.NET) (MIT), [CelesTrak](https://celestrak.org), [SatNOGS DB](https://db.satnogs.org).
- Žemėlapiai: [Natural Earth](https://www.naturalearthdata.com) (viešasis domenas).
- Aukščiai: Copernicus DEM GLO-90 (© DLR ir Airbus, teikiama pagal Copernicus) per [Open-Meteo](https://open-meteo.com).
- Win-Test/AirScout pranešimai: DL2ALF [AirScout](https://github.com/dl2alf/AirScout).
- Mėnulis, Saulė ir radijo šaltiniai: IC8TEM YAEC.

## Padėkos

- IU6PPX Cristian ir IC8FAX Giacobbe už idėją ir programos prašymą.
- IK7FPV Giuseppe (Pino) ir IK7IMK Nicola už pačius pirmuosius bandymus ir pagalbą.
- IU5HIU Simona už bandymus Linux sistemoje ir pagalbą: jos dėka YA-ROT turi savaime atsinaujinantį nuosekliųjų prievadų sąrašą, rotctld adresą ir prievadą pirmojoje sąrankoje, komandinės eilutės parinktis (--help, --version, --view-cfg, --force-setup), įspėjimą, kai nustatymų nepavyksta išsaugoti, ir automatinį bandymą su tikrais pelės paspaudimais.
