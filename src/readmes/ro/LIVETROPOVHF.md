<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**Propagare troposferică VHF/UHF în timp real pentru radioamatori — de IC8TEM**

LIVETROPOVHF reunește pe o singură hartă prognoza tropo și ceea ce se întâmplă cu adevărat în eter de la 144 MHz în sus.

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## Ce face
- **Prognoză** – hărțile tropo Hepburn și F5LEN, îmbinate la nivel mondial; izobare, izoterme la 850 hPa și inversiune termică (Open-Meteo).
- **În timp real** – spoturi din DX clustere (ON0DXK, DXMAPS cu skimmer RBN, S50CLX), RBN și DM4X, PSKReporter (MQTT), propriile decodări WSJT-X / JTDX / MSHV (UDP), QSO-uri deduse din RR73/73.
- **Date curate** – doar 144 MHz și mai sus (GRAVES 143.050 păstrat); meteor scatter, EME, QO-100 și ascultătorii falși sunt filtrați; traseele de peste 1000 km sunt reținute până la confirmare.
- **Locatoare** – întotdeauna 6 caractere: CALL3.TXT, introduceri manuale, fișiere pe niveluri, corecții automate din DM4X/RBN, actualizări MMMonVHF și G7VRD ca ultimă sursă.
- **Prognoză proprie (experimentală, 1.2.0)** – hartă a câștigului calculată din profilurile verticale GFS (Bean & Dutton, Kerr), predicția semnalului între două stații pe terenul Copernicus GLO-30 (SRTM1 înainte de 1.3.2) (difracție, troposcatter, ducte, zgomot ITU-R P.372), contururi de câștig opționale, izobare și linii de inversiune. Și în versiunea pentru Windows 7 de la 1.2.3.
- **File (cinci grupuri)** – Hartă; Prognoze (proprie β, Hepburn, F5LEN); GRAVES; Date și surse; Ghiduri. Lista mai veche: Hartă, Hepburn, F5LEN, Prognoză (experimentală), GRAVES, Rapoarte suspecte (auto-învățare), Colectare date, trei manuale tehnice cu surse.
- **Portabil** – totul lângă program (LIVETROPOVHF.ini, LIVETROPOVHF.db, Dati\\): fără registry, fără AppData. Interfață în 36 de limbi.

## Descărcare
Luați ultima versiune din **[Releases](../../releases/latest)**:
- **Windows 10/11**: `LIVETROPOVHF-…-windows-x64-setup.exe` (se instalează în `C:\LIVETROPOVHF`, fără drepturi de administrator) sau zip-ul portabil; există și versiuni x86 și ARM64.
- **Windows 7 SP1 / 8.1**: `LIVETROPOVHF-…-windows7-x64-setup.exe` (sau x86, sau zip-ul portabil): o versiune nativă .NET Framework 4.8.
- **Linux**: `.deb`, `.rpm`, Arch `.pkg.tar.zst`, Slackware `.txz`, `AppImage`, `tar.gz`; **Raspberry Pi** 64/32 de biți; **Alpine**.
- **Mac**: `.dmg` pentru Apple Silicon sau Intel.

Pentru a compila din sursă pe Windows: dublu clic pe `build-win64.bat` (instalează local .NET 10 SDK dacă lipsește).

## Windows 7 SP1 / 8.1
Versiunea standard pentru Windows folosește .NET 10, care nu pornește pe Windows 7 (*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*); nici pachetele .NET 6 ale versiunii 1.0.1 nu porneau pe toate sistemele Windows 7.
- Începând cu **1.0.2**, pachetele **`-windows7-x64`** și **`-windows7-x86`** (setup sau zip portabil) sunt un program separat scris pentru **.NET Framework 4.8** cu o fereastră WinForms (folderul `Win7` din surse). Motorul, harta și vizualizarea GRAVES sunt același cod ca în versiunea standard; fereastra și desenarea (GDI+) sunt rescrise. Aceleași file, aceleași 36 de limbi.
- Necesită **Microsoft .NET Framework 4.8** (inclus în Windows 10/11, descărcare gratuită pentru Windows 7 SP1 și 8.1): programul de instalare verifică și deschide pagina de descărcare Microsoft dacă lipsește.
- Lipsesc pe Windows 7: citirea OCR a axelor hărților și bancul de calibrare manuală (regiunile Hepburn și F5LEN au extinderi prestabilite din fabrică, deci în practică nu se schimbă nimic).
- Dacă ați instalat 1.0.0 sau 1.0.1 pe Windows 7, descărcați manual setup-ul `windows7` și instalați-l peste cel vechi. Setările și datele sunt păstrate; de atunci înainte actualizările sunt automate. Detalii: [Wiki – Windows 7 e 8.1](../../wiki/Windows-7-e-8.1).

## Actualizări automate
La fiecare 30 de minute programul verifică ultima versiune (Release) și, dacă este mai nouă, descarcă pachetul portabil pentru platforma sa și își înlocuiește propriile fișiere în mod silențios; noua versiune pornește la următoarea lansare. Setările, arhiva, `Dati\` și `CALL3.TXT` nu sunt atinse niciodată.

## Documentație
- [Wiki](../../wiki) – pornire rapidă, criterii de eliminare, culorile hărții.
- [CHANGELOG.md](CHANGELOG.md) – istoricul versiunilor.
- În program: filele *Funzionamento*, *Costruzione della mappa*, *Come si forma la tropo* (în italiană, exportabile în Word).

## Mulțumiri
Hărți tropo: W. R. Hepburn (DX Info Centre), F5LEN. Meteo: NOAA GFS (NOMADS) și Open-Meteo; climatul radio din ECMWF ERA5 prin Open-Meteo (Copernicus Climate Change Service, CC BY 4.0). Teren: Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 și © Airbus Defence and Space GmbH 2014–2018, furnizat în cadrul COPERNICUS de Uniunea Europeană și ESA). Modele de propagare: NTIA/ITS Irregular Terrain Model (operă a guvernului SUA), ITU-R P.452, P.617, P.453, NBS TN101. Linii de coastă: Natural Earth. Spoturi: DX clustere, Reverse Beacon Network, DM4X, PSKReporter. Baza de date a indicativelor: CALL3.TXT / MMMonVHF, API-ul de locatoare G7VRD. Date GRAVES: PE1ITR și proiectul YA-MS.

Mulțumiri lui **I5MZY Massimo Zannoni** pentru testele pe Windows 7 și Windows 8.

## Licență
LIVETROPOVHF este software liber sub **GNU General Public License v3.0** ([LICENSE](LICENSE)): îl puteți folosi, studia, distribui și modifica; versiunile modificate pe care le distribuiți trebuie să rămână sub GPL-3.0, împreună cu codul lor sursă. Fără nicio garanție.

Componente terțe (toate compatibile GPL-3.0): Avalonia (MIT), MQTTnet (MIT), Microsoft.Data.Sqlite și System.Text.Json (MIT), SQLite (domeniu public), portarea ITM din codul NTIA/ITS (operă a guvernului SUA). Datele sunt descărcate în timpul rulării de la furnizorii lor și nu sunt redistribuite aici (datele ITU-R, Copernicus DEM, GFS, ERA5, hărțile și rețelele de spoturi își păstrează propriile condiții).

---
*Software pentru uz radioamatoricesc. Prognozele sunt indicații, nu garanții.*
