<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT, kort af heimsálfu](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

Stýring loftnetssnúnings (rotor) með jafnfjarlægðarkorti, fyrir Windows (einnig 7), Linux, Raspberry Pi og Mac.
Eftir Costantino Cerrotta IC8TEM, leyfi GPL-3.0-or-later. Fyrsta opinbera útgáfa 0.1.0, **tilraunaútgáfa**.

## Hvað það gerir

- **Jafnfjarlægðarkort (azimuthal equidistant)** með miðju á locatornum þínum, í tveimur almennum útlitum: **heimsálfa** (radíus að eigin vali, aðdráttur með músarhjóli, locator-reitir) og **allur heimurinn**. Það sýnir land, strendur og landamæri (Natural Earth), fjarlægðarhringi, greyline, sól og tungl, geisla loftnetsins með þeirri geislabreidd sem þú velur og skipaða stefnu. Smellur á punkt gefur locator hans, fjarlægð og stefnu; tvísmellur snýr loftnetinu.
- **Rotorar**: Prosistel (D og Combi-Track), Yaesu GS-232A/B (einnig k3ng, ERC og svipaðir), SPID Rot1Prog/Rot2Prog, EasyComm I/II, Hy-Gain DCU-1 / Rotor-EZ, og hvaða Hamlib-rotor sem er í gegnum **rotctld**. Samskiptareglurnar eru endurskrifaðar úr Hamlib-reklunum.
- **Snúningssvið og skörun (overlap)**: sjálfgefið snúningssvið er rekilsins (0–360°, 0–450°, −180…540°); með rotctld er það lesið af stilltum rotornum. Einnig má slá það inn handvirkt (450, 500, 540°…). Með skörun velur forritið stysta snúninginn og, þegar rotorinn er kominn yfir 360°, sýnir það viðvörunina **OVERLAP**.
- **Bannsvæði**: loftnetinu er aldrei beint inn í þau né fer það í gegnum þau. Skipun sem krefst þeirra er hafnað með viðvörun.
- **Sjóndeildarhringur landslags** (valfrjálst, aðeins til upplýsingar). Það notar hæðir Copernicus DEM GLO-90 í gegnum Open-Meteo. Það varar þig við þegar þú beinir þangað sem sjóndeildarhringurinn er lokaður, en stöðvar þig ekki.
- **Rakning (tracking)** tunglsins (YAEC stjörnualmanak), sólarinnar, gervitungla og útvarpsuppspretta (YAEC tafla).
  - Gervitungl nota SGP4 (SGP.NET), með Kepler-stikum frá CelesTrak sem uppfærast sjálfkrafa og SatNOGS-tíðnum leiðréttum fyrir Doppler.
  - Án hæðarrotors fer rakningin aðeins fram í stefnu (azimuth).
- **Skipanir frá öðrum forritum**:
  - PstRotator UDP (gátt 12000)
  - N1MM Logger+ (12040)
  - Win-Test (9871)
  - AirScout (9872): rakning flugvéla virkar líka án hæðar
  - WSJT-X/JTDX/MSHV um UDP (2237)
  - stöðuskrárnar `wsjtx_status.txt` (WSJT-X, JTDX, NBMODES-IC8TEM) og `mshv_status.txt` (MSHV): þegar þú velur stöð í FT8-forritinu þínu snýst loftnetið að henni, ef mörkin leyfa.
- **CALL3.TXT**: uppfletting kallmerki → locator, uppfærð frá sömu heimildum og LIVETROPOVHF. Handvirkar færslur haldast efst.

![YA-ROT, heimskort með rakningu tunglsins](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## Handbók

Handbókin (á ítölsku) er í [wiki](https://github.com/ic8tem/YA-ROT/wiki): uppsetning, fyrsta ræsing, rotorar, mörk og skörun, kort, rakning, önnur forrit, CALL3.TXT, gögn og skrár.

📄 [Raspberry-leiðbeiningar (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Arduino/ESP32-leiðbeiningar (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## Smíði

Þú þarft [.NET 8 SDK](https://dotnet.microsoft.com/download).

- Windows 10/11: `compila.bat` (eða `avvia.bat`, sem smíðar við fyrstu ræsingu)
- Windows 7/8: `compila_win7.bat`
- Linux, Raspberry Pi, Mac: `./compila.sh`

Öll gögn (stillingar, kort, CALL3.TXT, TLE, sjóndeildarhringur, annáll) eru geymd í möppunni `Dati` við hlið forritsins, aldrei í AppData.

## Þakkir

- Samskiptareglur rotora: [Hamlib](https://github.com/Hamlib/Hamlib) (Prosistel-rekill eftir IZ7CRX, gs232a, spid, easycomm, rotorez).
- Gervitungl: [SGP.NET](https://github.com/parzivail/SGP.NET) (MIT), [CelesTrak](https://celestrak.org), [SatNOGS DB](https://db.satnogs.org).
- Kort: [Natural Earth](https://www.naturalearthdata.com) (almenningseign).
- Hæðir: Copernicus DEM GLO-90 (© DLR og Airbus, veitt undir Copernicus) í gegnum [Open-Meteo](https://open-meteo.com).
- Win-Test/AirScout skilaboð: [AirScout](https://github.com/dl2alf/AirScout) eftir DL2ALF.
- Tungl, sól og útvarpsuppsprettur: YAEC eftir IC8TEM.

## Þakkir

- IU6PPX Cristian og IC8FAX Giacobbe fyrir hugmyndina og beiðnina um forritið.
- IK7FPV Giuseppe (Pino) og IK7IMK Nicola fyrir allra fyrstu prófanirnar og hjálpina.
- IU5HIU Simona fyrir prófanir á Linux og hjálpina: henni að þakka hefur YA-ROT lista yfir raðtengi sem uppfærist sjálfur, vél og gátt rotctld í fyrstu uppsetningu, skipanalínuvalkostina (--help, --version, --view-cfg, --force-setup), viðvörun þegar ekki er hægt að vista stillingar og sjálfvirka prófun með raunverulegum músarsmellum.
