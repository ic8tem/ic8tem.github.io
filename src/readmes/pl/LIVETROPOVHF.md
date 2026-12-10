<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**Propagacja troposferyczna VHF/UHF na żywo dla krótkofalowców — autor IC8TEM**

LIVETROPOVHF łączy na jednej mapie prognozę tropo i to, co naprawdę dzieje się w eterze od 144 MHz w górę.

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## Co robi
- **Prognoza** – mapy tropo Hepburna i F5LEN, połączone dla całego świata; izobary, izotermy 850 hPa i inwersja temperatury (Open-Meteo).
- **Na żywo** – spoty z DX clusterów (ON0DXK, DXMAPS ze skimmerem RBN, S50CLX), RBN i DM4X, PSKReporter (MQTT), Twoje własne dekodowania WSJT-X / JTDX / MSHV (UDP), QSO wywnioskowane z RR73/73.
- **Czyste dane** – tylko 144 MHz i wyżej (GRAVES 143.050 zachowany); meteor scatter, EME, QO-100 i fałszywi słuchacze odfiltrowani; trasy powyżej 1000 km wstrzymywane do potwierdzenia.
- **Lokatory** – zawsze 6 znaków: CALL3.TXT, wpisy ręczne, pliki warstwowe, automatyczne poprawki z DM4X/RBN, aktualizacje MMMonVHF i G7VRD jako ostatnie źródło.
- **Własna prognoza (eksperymentalna, 1.2.0)** – mapa zysku obliczana z pionowych profili GFS (Bean & Dutton, Kerr), przewidywanie sygnału między dwiema stacjami nad terenem Copernicus GLO-30 (SRTM1 przed 1.3.2) (dyfrakcja, troposcatter, dukty, szumy ITU-R P.372), opcjonalne kontury zysku, izobary i linie inwersji. Także w kompilacji dla Windows 7 od 1.2.3.
- **Zakładki (pięć grup)** – Mapa; Prognozy (własna β, Hepburn, F5LEN); GRAVES; Dane i źródła; Poradniki. Dawna lista: Mapa, Hepburn, F5LEN, Prognoza (eksperymentalna), GRAVES, Podejrzane raporty (samouczące się), Zbieranie danych, trzy instrukcje techniczne ze źródłami.
- **Przenośny** – wszystko obok programu (LIVETROPOVHF.ini, LIVETROPOVHF.db, Dati\\): bez rejestru, bez AppData. Interfejs w 36 językach.

## Pobieranie
Pobierz najnowszą wersję z **[Releases](../../releases/latest)**:
- **Windows 10/11**: `LIVETROPOVHF-…-windows-x64-setup.exe` (instaluje w `C:\LIVETROPOVHF`, bez uprawnień administratora) lub przenośny zip; są też kompilacje x86 i ARM64.
- **Windows 7 SP1 / 8.1**: `LIVETROPOVHF-…-windows7-x64-setup.exe` (lub x86, lub przenośny zip): natywna kompilacja dla .NET Framework 4.8.
- **Linux**: `.deb`, `.rpm`, Arch `.pkg.tar.zst`, Slackware `.txz`, `AppImage`, `tar.gz`; **Raspberry Pi** 64/32 bit; **Alpine**.
- **Mac**: `.dmg` dla Apple Silicon lub Intel.

Aby skompilować ze źródeł w Windows: kliknij dwukrotnie `build-win64.bat` (instaluje lokalnie .NET 10 SDK, jeśli go brakuje).

## Windows 7 SP1 / 8.1
Standardowa kompilacja dla Windows używa .NET 10, który nie uruchamia się w Windows 7 (*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*); pakiety .NET 6 z wersji 1.0.1 również nie uruchamiały się na każdym Windows 7.
- Od **1.0.2** pakiety **`-windows7-x64`** i **`-windows7-x86`** (instalator lub przenośny zip) to osobny program napisany dla **.NET Framework 4.8** z oknem WinForms (folder `Win7` w źródłach). Silnik, mapa i widok GRAVES to ten sam kod co w standardowej kompilacji; okno i rysowanie (GDI+) zostały napisane od nowa. Te same zakładki, te same 36 języków.
- Wymaga **Microsoft .NET Framework 4.8** (zawartego w Windows 10/11, do bezpłatnego pobrania dla Windows 7 SP1 i 8.1): instalator sprawdza to i, jeśli go brakuje, otwiera stronę pobierania Microsoftu.
- Brakuje w Windows 7: odczytu OCR osi map i ręcznego stanowiska kalibracji (regiony Hepburna i F5LEN mają fabryczne zakresy, więc w praktyce nic się nie zmienia).
- Jeśli zainstalowałeś 1.0.0 lub 1.0.1 w Windows 7, pobierz ręcznie instalator `windows7` i zainstaluj go na starej wersji. Ustawienia i dane zostaną zachowane; od tej pory aktualizacje są automatyczne. Szczegóły: [Wiki – Windows 7 i 8.1](../../wiki/Windows-7-e-8.1).

## Automatyczne aktualizacje
Co 30 minut program sprawdza najnowsze wydanie (Release) i, jeśli jest nowsze, pobiera przenośny pakiet dla swojej platformy i po cichu zastępuje własne pliki; nowa wersja startuje przy następnym uruchomieniu. Ustawienia, archiwum, `Dati\` i `CALL3.TXT` nigdy nie są zmieniane.

## Dokumentacja
- [Wiki](../../wiki) – szybki start, kryteria odrzucania, kolory mapy.
- [CHANGELOG.md](CHANGELOG.md) – historia wersji.
- W programie: zakładki *Funzionamento*, *Costruzione della mappa*, *Come si forma la tropo* (po włosku, eksport do Worda).

## Podziękowania
Mapy tropo: W. R. Hepburn (DX Info Centre), F5LEN. Pogoda: NOAA GFS (NOMADS) i Open-Meteo; klimat radiowy z ECMWF ERA5 przez Open-Meteo (Copernicus Climate Change Service, CC BY 4.0). Teren: Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 i © Airbus Defence and Space GmbH 2014–2018, udostępnione w ramach programu COPERNICUS przez Unię Europejską i ESA). Modele propagacji: NTIA/ITS Irregular Terrain Model (U.S. Government work), ITU-R P.452, P.617, P.453, NBS TN101. Linie brzegowe: Natural Earth. Spoty: DX clustery, Reverse Beacon Network, DM4X, PSKReporter. Baza znaków: CALL3.TXT / MMMonVHF, API lokatorów G7VRD. Dane GRAVES: PE1ITR i projekt YA-MS.

Podziękowania dla **I5MZY Massimo Zannoni** za testy w Windows 7 i Windows 8.

## Licencja
LIVETROPOVHF jest wolnym oprogramowaniem na licencji **GNU General Public License v3.0** ([LICENSE](LICENSE)): możesz go używać, studiować, udostępniać i modyfikować; rozpowszechniane przez Ciebie zmodyfikowane wersje muszą pozostać na licencji GPL-3.0 wraz z kodem źródłowym. Bez gwarancji.

Komponenty stron trzecich (wszystkie zgodne z GPL-3.0): Avalonia (MIT), MQTTnet (MIT), Microsoft.Data.Sqlite i System.Text.Json (MIT), SQLite (domena publiczna), port ITM z kodu NTIA/ITS (U.S. Government work). Dane są pobierane w trakcie działania od ich dostawców i nie są tu redystrybuowane (dane ITU-R, Copernicus DEM, GFS, ERA5, mapy i sieci spotów zachowują własne warunki).

---
*Oprogramowanie do użytku krótkofalarskiego. Prognozy są wskazówkami, a nie gwarancjami.*
