<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT, mapa kontynentalna](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

Sterowanie obrotnicą antenową z mapą azymutalną, dla Windows (także 7), Linux, Raspberry Pi i Mac.
Autor: Costantino Cerrotta IC8TEM, licencja GPL-3.0-or-later. Pierwsza publiczna wersja 0.1.0, **eksperymentalna**.

## Co robi

- **Mapa azymutalna równoodległościowa** wyśrodkowana na Twoim lokatorze, w dwóch układach ogólnych: **kontynentalnym** (promień do wyboru, powiększanie kółkiem myszy, kwadraty lokatora) i **światowym**. Pokazuje lądy, wybrzeża i granice (Natural Earth), okręgi odległości, greyline, Słońce i Księżyc, listek anteny z wybraną szerokością wiązki i zadany kierunek. Kliknięcie w punkt podaje jego lokator, odległość i azymut; dwuklik obraca antenę.
- **Obrotnice**: Prosistel (D i Combi-Track), Yaesu GS-232A/B (także k3ng, ERC i podobne), SPID Rot1Prog/Rot2Prog, EasyComm I/II, Hy-Gain DCU-1 / Rotor-EZ oraz dowolna obrotnica Hamlib przez **rotctld**. Protokoły zostały przepisane ze sterowników Hamlib.
- **Zakres obrotu i overlap**: domyślny zakres to zakres sterownika (0–360°, 0–450°, −180…540°); z rotctld jest odczytywany ze skonfigurowanej obrotnicy. Można go też wpisać ręcznie (450, 500, 540°…). Przy overlapie program wybiera najkrótszy obrót i, gdy obrotnica jest za 360°, pokazuje ostrzeżenie **OVERLAP**.
- **Sektory zabronione**: antena nigdy w nie nie celuje ani przez nie nie przechodzi. Polecenie, które ich wymaga, jest odrzucane z ostrzeżeniem.
- **Horyzont terenowy** (opcjonalny, wyłącznie informacyjny). Wykorzystuje wysokości Copernicus DEM GLO-90 przez Open-Meteo. Ostrzega, gdy celujesz tam, gdzie horyzont jest zasłonięty, ale nie zatrzymuje Cię.
- **Śledzenie** Księżyca (efemerydy YAEC), Słońca, satelitów i radioźródeł (tabela YAEC).
  - Satelity korzystają z SGP4 (SGP.NET), z elementami keplerowskimi CelesTrak aktualizowanymi automatycznie i częstotliwościami SatNOGS korygowanymi o Dopplera.
  - Bez obrotnicy elewacji śledzenie odbywa się tylko w azymucie.
- **Polecenia z innych programów**:
  - PstRotator UDP (port 12000)
  - N1MM Logger+ (12040)
  - Win-Test (9871)
  - AirScout (9872): śledzenie samolotów działa także bez elewacji
  - WSJT-X/JTDX/MSHV przez UDP (2237)
  - pliki stanu `wsjtx_status.txt` (WSJT-X, JTDX, NBMODES-IC8TEM) i `mshv_status.txt` (MSHV): gdy wybierzesz stację w swoim programie FT8, antena obraca się w jej stronę, jeśli pozwalają na to ograniczenia.
- **CALL3.TXT**: wyszukiwanie znak → lokator, aktualizowane z tych samych źródeł co LIVETROPOVHF. Wpisy ręczne pozostają na górze.

![YA-ROT, mapa światowa ze śledzeniem Księżyca](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## Instrukcja

Instrukcja (po włosku) jest w [wiki](https://github.com/ic8tem/YA-ROT/wiki): instalacja, pierwsze uruchomienie, obrotnice, ograniczenia i overlap, mapa, śledzenie, inne programy, CALL3.TXT, dane i pliki.

📄 [Przewodnik Raspberry (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Przewodnik Arduino/ESP32 (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## Kompilacja

Potrzebny jest [.NET 8 SDK](https://dotnet.microsoft.com/download).

- Windows 10/11: `compila.bat` (lub `avvia.bat`, który kompiluje przy pierwszym uruchomieniu)
- Windows 7/8: `compila_win7.bat`
- Linux, Raspberry Pi, Mac: `./compila.sh`

Wszystkie dane (ustawienia, mapy, CALL3.TXT, TLE, horyzont, log) znajdują się w folderze `Dati` obok programu, nigdy w AppData.

## Podziękowania

- Protokoły obrotnic: [Hamlib](https://github.com/Hamlib/Hamlib) (sterownik Prosistel autorstwa IZ7CRX, gs232a, spid, easycomm, rotorez).
- Satelity: [SGP.NET](https://github.com/parzivail/SGP.NET) (MIT), [CelesTrak](https://celestrak.org), [SatNOGS DB](https://db.satnogs.org).
- Mapy: [Natural Earth](https://www.naturalearthdata.com) (domena publiczna).
- Wysokości: Copernicus DEM GLO-90 (© DLR i Airbus, udostępnione w ramach Copernicus) przez [Open-Meteo](https://open-meteo.com).
- Komunikaty Win-Test/AirScout: [AirScout](https://github.com/dl2alf/AirScout) autorstwa DL2ALF.
- Księżyc, Słońce i radioźródła: YAEC autorstwa IC8TEM.

## Podziękowania

- IU6PPX Cristian i IC8FAX Giacobbe za pomysł i prośbę o program.
- IK7FPV Giuseppe (Pino) i IK7IMK Nicola za pierwsze testy i pomoc.
- IU5HIU Simona za testy na Linuksie i pomoc: dzięki niej YA-ROT ma samoodświeżającą się listę portów szeregowych, host i port rotctld w pierwszej konfiguracji, opcje wiersza poleceń (--help, --version, --view-cfg, --force-setup), ostrzeżenie, gdy nie można zapisać ustawień, oraz automatyczny test z prawdziwymi kliknięciami myszy.
