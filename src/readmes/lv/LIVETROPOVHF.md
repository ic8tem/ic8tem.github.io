<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**VHF/UHF troposfēriskā izplatīšanās reāllaikā radioamatieriem — no IC8TEM**

LIVETROPOVHF vienā kartē apvieno tropo prognozi un to, kas ēterā patiešām notiek no 144 MHz uz augšu.

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## Ko tā dara
- **Prognoze** – Hepburn un F5LEN tropo kartes, apvienotas visai pasaulei; izobāras, 850 hPa izotermas un temperatūras inversija (Open-Meteo).
- **Reāllaikā** – spoti no DX cluster (ON0DXK, DXMAPS ar RBN skimmer, S50CLX), RBN un DM4X, PSKReporter (MQTT), jūsu pašu WSJT-X / JTDX / MSHV dekodējumi (UDP), QSO, kas secināti no RR73/73.
- **Tīri dati** – tikai 144 MHz un augstāk (GRAVES 143.050 saglabāts); meteor scatter, EME, QO-100 un viltus klausītāji tiek atfiltrēti; trases virs 1000 km tiek aizturētas līdz apstiprināšanai.
- **Lokatori** – vienmēr 6 rakstzīmes: CALL3.TXT, manuāli ieraksti, slāņoti faili, automātiski labojumi no DM4X/RBN, MMMonVHF atjauninājumi un G7VRD kā pēdējais avots.
- **Sava prognoze (eksperimentāla, 1.2.0)** – pastiprinājuma karte, aprēķināta no GFS vertikālajiem profiliem (Bean & Dutton, Kerr), signāla prognoze starp divām stacijām pār Copernicus GLO-30 reljefu (pirms 1.3.2 SRTM1) (difrakcija, troposcatter, kanāli (ducts), ITU-R P.372 troksnis), pēc izvēles pastiprinājuma izolīnijas, izobāras un inversijas līnijas. Arī Windows 7 būvējumā, sākot no 1.2.3.
- **Cilnes (piecas grupas)** – Karte; Prognozes (sava β, Hepburn, F5LEN); GRAVES; Dati un avoti; Ceļveži. Vecākais saraksts: Karte, Hepburn, F5LEN, Prognoze (eksperimentāla), GRAVES, Aizdomīgi ziņojumi (pašmācība), Datu vākšana, trīs tehniskās rokasgrāmatas ar avotiem.
- **Portatīva** – viss blakus programmai (LIVETROPOVHF.ini, LIVETROPOVHF.db, Dati\\): nekāda reģistra, nekāda AppData. Saskarne 36 valodās.

## Lejupielāde
Lejupielādējiet jaunāko versiju no **[Releases](../../releases/latest)**:
- **Windows 10/11**: `LIVETROPOVHF-…-windows-x64-setup.exe` (instalē mapē `C:\LIVETROPOVHF`, bez administratora tiesībām) vai portatīvais zip; ir arī x86 un ARM64 būvējumi.
- **Windows 7 SP1 / 8.1**: `LIVETROPOVHF-…-windows7-x64-setup.exe` (vai x86, vai portatīvais zip): vietējs .NET Framework 4.8 būvējums.
- **Linux**: `.deb`, `.rpm`, Arch `.pkg.tar.zst`, Slackware `.txz`, `AppImage`, `tar.gz`; **Raspberry Pi** 64/32 bitu; **Alpine**.
- **Mac**: `.dmg` Apple Silicon vai Intel.

Lai kompilētu no pirmkoda uz Windows: veiciet dubultklikšķi uz `build-win64.bat` (tas lokāli instalē .NET 10 SDK, ja tā trūkst).

## Windows 7 SP1 / 8.1
Standarta Windows būvējums izmanto .NET 10, kas nestartē uz Windows 7 (*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*); arī 1.0.1 .NET 6 pakotnes nestartēja uz visām Windows 7.
- Sākot no **1.0.2**, pakotnes **`-windows7-x64`** un **`-windows7-x86`** (setup vai portatīvais zip) ir atsevišķa programma, uzrakstīta **.NET Framework 4.8** ar WinForms logu (mape `Win7` pirmkodā). Dzinējs, karte un GRAVES skats ir tas pats kods, kas standarta būvējumā; logs un zīmēšana (GDI+) ir pārrakstīti. Tās pašas cilnes, tās pašas 36 valodas.
- Nepieciešams **Microsoft .NET Framework 4.8** (iekļauts Windows 10/11, bezmaksas lejupielāde Windows 7 SP1 un 8.1): setup to pārbauda un, ja tā trūkst, atver Microsoft lejupielādes lapu.
- Windows 7 versijā trūkst: karšu asu OCR nolasīšanas un manuālā kalibrēšanas stenda (Hepburn un F5LEN reģioniem ir rūpnīcas robežas, tāpēc praktiski nekas nemainās).
- Ja uz Windows 7 instalējāt 1.0.0 vai 1.0.1, manuāli lejupielādējiet `windows7` setup un instalējiet to pāri vecajai versijai. Iestatījumi un dati tiek saglabāti; turpmāk atjauninājumi ir automātiski. Sīkāka informācija: [Wiki – Windows 7 un 8.1](../../wiki/Windows-7-e-8.1).

## Automātiskā atjaunināšana
Ik pēc 30 minūtēm programma pārbauda jaunāko Release un, ja tas ir jaunāks, lejupielādē savai platformai paredzēto portatīvo pakotni un klusi aizstāj savus failus; jaunā versija sāk darboties nākamajā palaišanā. Iestatījumi, arhīvs, `Dati\` un `CALL3.TXT` nekad netiek skarti.

## Dokumentācija
- [Wiki](../../wiki) – ātrais sākums, atmešanas kritēriji, kartes krāsas.
- [CHANGELOG.md](CHANGELOG.md) – versiju vēsture.
- Programmā: cilnes *Funzionamento*, *Costruzione della mappa*, *Come si forma la tropo* (itāļu valodā, eksportējamas uz Word).

## Pateicības
Tropo kartes: W. R. Hepburn (DX Info Centre), F5LEN. Laikapstākļi: NOAA GFS (NOMADS) un Open-Meteo; radioklimats no ECMWF ERA5 caur Open-Meteo (Copernicus Climate Change Service, CC BY 4.0). Reljefs: Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 un © Airbus Defence and Space GmbH 2014–2018, nodrošina COPERNICUS ietvaros Eiropas Savienība un ESA). Izplatīšanās modeļi: NTIA/ITS Irregular Terrain Model (U.S. Government work), ITU-R P.452, P.617, P.453, NBS TN101. Krasta līnijas: Natural Earth. Spoti: DX cluster, Reverse Beacon Network, DM4X, PSKReporter. Izsaukuma signālu datubāze: CALL3.TXT / MMMonVHF, G7VRD lokatoru API. GRAVES dati: PE1ITR un projekts YA-MS.

Paldies **I5MZY Massimo Zannoni** par testēšanu uz Windows 7 un Windows 8.

## Licence
LIVETROPOVHF ir brīva programmatūra ar **GNU General Public License v3.0** licenci ([LICENSE](LICENSE)): to drīkst izmantot, pētīt, kopīgot un modificēt; jūsu izplatītajām modificētajām versijām jāpaliek GPL-3.0 licencē kopā ar to pirmkodu. Bez garantijām.

Trešo pušu komponenti (visi savietojami ar GPL-3.0): Avalonia (MIT), MQTTnet (MIT), Microsoft.Data.Sqlite un System.Text.Json (MIT), SQLite (publiskais domēns), ITM ports no NTIA/ITS koda (U.S. Government work). Dati tiek lejupielādēti darbības laikā no to nodrošinātājiem un šeit netiek izplatīti tālāk (ITU-R dati, Copernicus DEM, GFS, ERA5, kartes un spotu tīkli saglabā savus noteikumus).

---
*Programmatūra radioamatieru lietošanai. Prognozes ir norādes, nevis garantijas.*
