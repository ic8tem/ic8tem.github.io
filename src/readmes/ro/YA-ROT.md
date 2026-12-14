<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT, hartă continentală](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

Controlul rotorului de antenă cu hartă azimutală, pentru Windows (inclusiv 7), Linux, Raspberry Pi și Mac.
De Costantino Cerrotta IC8TEM, licență GPL-3.0-or-later. Prima versiune publică 0.1.0, **experimentală**.

## Ce face

- **Hartă azimutală echidistantă** centrată pe locatorul vostru, în două aranjamente generale: **continentală** (rază la alegere, zoom cu rotița mouse-ului, pătrate de locator) și **mondială**. Afișează uscatul, coastele și granițele (Natural Earth), cercuri de distanță, greyline-ul, Soarele și Luna, lobul antenei cu deschiderea fasciculului aleasă și direcția comandată. Un clic pe un punct dă locatorul, distanța și azimutul acestuia; un dublu clic rotește antena.
- **Rotoare**: Prosistel (D și Combi-Track), Yaesu GS-232A/B (și k3ng, ERC și similare), SPID Rot1Prog/Rot2Prog, EasyComm I/II, Hy-Gain DCU-1 / Rotor-EZ și orice rotor Hamlib prin **rotctld**. Protocoalele sunt rescrise după driverele Hamlib.
- **Cursă și suprapunere (overlap)**: cursa implicită este cea a driverului (0–360°, 0–450°, −180…540°); cu rotctld este citită din rotorul configurat. Poate fi introdusă și manual (450, 500, 540°…). Cu overlap, programul alege rotirea cea mai scurtă și, când rotorul a depășit 360°, afișează avertizarea **OVERLAP**.
- **Sectoare interzise**: antena nu este niciodată îndreptată în ele și nu trece prin ele. O comandă care le-ar necesita este refuzată cu o avertizare.
- **Orizontul terenului** (opțional, doar informativ). Folosește înălțimile Copernicus DEM GLO-90 prin Open-Meteo. Vă avertizează când îndreptați antena spre unde orizontul este închis, dar nu vă oprește.
- **Urmărirea** Lunii (efemeride YAEC), a Soarelui, a sateliților și a radiosurselor (tabelul YAEC).
  - Sateliții folosesc SGP4 (SGP.NET), cu elemente kepleriene CelesTrak actualizate automat și frecvențe SatNOGS corectate pentru Doppler.
  - Fără rotor de elevație, urmărirea se face doar în azimut.
- **Comenzi de la alte programe**:
  - PstRotator UDP (portul 12000)
  - N1MM Logger+ (12040)
  - Win-Test (9871)
  - AirScout (9872): urmărirea avioanelor funcționează și fără elevație
  - WSJT-X/JTDX/MSHV prin UDP (2237)
  - fișierele de stare `wsjtx_status.txt` (WSJT-X, JTDX, NBMODES-IC8TEM) și `mshv_status.txt` (MSHV): când alegeți o stație în programul FT8, antena se rotește spre ea, dacă limitele o permit.
- **CALL3.TXT**: căutare indicativ → locator, actualizată din aceleași surse ca LIVETROPOVHF. Intrările introduse manual rămân în frunte.

![YA-ROT, hartă mondială cu urmărirea Lunii](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## Manual

Manualul (în italiană) se află în [wiki](https://github.com/ic8tem/YA-ROT/wiki): instalare, prima pornire, rotoare, limite și overlap, hartă, urmărire, alte programe, CALL3.TXT, date și fișiere.

📄 [Ghid Raspberry (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Ghid Arduino/ESP32 (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## Compilare

Aveți nevoie de [.NET 8 SDK](https://dotnet.microsoft.com/download).

- Windows 10/11: `compila.bat` (sau `avvia.bat`, care compilează la prima pornire)
- Windows 7/8: `compila_win7.bat`
- Linux, Raspberry Pi, Mac: `./compila.sh`

Toate datele (setări, hărți, CALL3.TXT, TLE-uri, orizont, log) se află în folderul `Dati` de lângă program, niciodată în AppData.

## Mulțumiri

- Protocoalele rotoarelor: [Hamlib](https://github.com/Hamlib/Hamlib) (driverul Prosistel de IZ7CRX, gs232a, spid, easycomm, rotorez).
- Sateliți: [SGP.NET](https://github.com/parzivail/SGP.NET) (MIT), [CelesTrak](https://celestrak.org), [SatNOGS DB](https://db.satnogs.org).
- Hărți: [Natural Earth](https://www.naturalearthdata.com) (domeniu public).
- Înălțimi: Copernicus DEM GLO-90 (© DLR și Airbus, furnizat în cadrul Copernicus) prin [Open-Meteo](https://open-meteo.com).
- Mesaje Win-Test/AirScout: [AirScout](https://github.com/dl2alf/AirScout) de DL2ALF.
- Luna, Soarele și radiosursele: YAEC de IC8TEM.

## Mulțumiri

- IU6PPX Cristian și IC8FAX Giacobbe pentru idee și cererea programului.
- IK7FPV Giuseppe (Pino) și IK7IMK Nicola pentru primele teste și pentru ajutor.
- IU5HIU Simona pentru testele pe Linux și pentru ajutor: datorită ei, YA-ROT are lista porturilor seriale care se actualizează singură, gazda și portul rotctld în prima configurare, opțiunile din linia de comandă (--help, --version, --view-cfg, --force-setup), avertismentul când setările nu pot fi salvate și testul automat cu clicuri reale de mouse.
