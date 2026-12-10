<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**Troposfärisk VHF/UHF-utbredning i realtid för radioamatörer — av IC8TEM**

LIVETROPOVHF samlar på en enda karta troposprognosen och det som verkligen händer på banden från 144 MHz och uppåt.

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## Vad det gör
- **Prognos** – troposkartor från Hepburn och F5LEN, sammanfogade över hela världen; isobarer, isotermer vid 850 hPa och temperaturinversion (Open-Meteo).
- **Realtid** – spots från DX-kluster (ON0DXK, DXMAPS med RBN-skimmer, S50CLX), RBN och DM4X, PSKReporter (MQTT), dina egna WSJT-X / JTDX / MSHV-avkodningar (UDP), QSO härledda från RR73/73.
- **Rena data** – bara 144 MHz och uppåt (GRAVES 143.050 behålls); meteor scatter, EME, QO-100 och falska lyssnare filtreras bort; förbindelser över 1000 km hålls kvar tills de bekräftats.
- **Lokatorer** – alltid 6 tecken: CALL3.TXT, manuella poster, filer i lager, automatiska korrigeringar från DM4X/RBN, MMMonVHF-uppdateringar och G7VRD som sista källa.
- **Egen prognos (experimentell, 1.2.0)** – förstärkningskarta beräknad från vertikala GFS-profiler (Bean & Dutton, Kerr), signalprediktion mellan två stationer över Copernicus GLO-30-terräng (SRTM1 före 1.3.2) (diffraktion, troposcatter, dukter, ITU-R P.372-brus), valfria förstärkningskonturer, isobarer och inversionslinjer. Även i Windows 7-bygget från 1.2.3.
- **Flikar (fem grupper)** – Karta; Prognoser (egen β, Hepburn, F5LEN); GRAVES; Data och källor; Guider. Äldre lista: Karta, Hepburn, F5LEN, Prognos (experimentell), GRAVES, Misstänkta rapporter (självlärande), Datainsamling, tre tekniska manualer med källor.
- **Portabelt** – allt bredvid programmet (LIVETROPOVHF.ini, LIVETROPOVHF.db, Dati\\): inget register, ingen AppData. Gränssnitt på 36 språk.

## Nedladdning
Hämta den senaste versionen från **[Releases](../../releases/latest)**:
- **Windows 10/11**: `LIVETROPOVHF-…-windows-x64-setup.exe` (installeras i `C:\LIVETROPOVHF`, utan administratörsrättigheter) eller den portabla zip-filen; även byggen för x86 och ARM64.
- **Windows 7 SP1 / 8.1**: `LIVETROPOVHF-…-windows7-x64-setup.exe` (eller x86, eller den portabla zip-filen): ett inbyggt .NET Framework 4.8-bygge.
- **Linux**: `.deb`, `.rpm`, Arch `.pkg.tar.zst`, Slackware `.txz`, `AppImage`, `tar.gz`; **Raspberry Pi** 64/32 bit; **Alpine**.
- **Mac**: `.dmg` för Apple Silicon eller Intel.

För att bygga från källkod på Windows: dubbelklicka på `build-win64.bat` (den installerar .NET 10 SDK lokalt om den saknas).

## Windows 7 SP1 / 8.1
Det vanliga Windows-bygget använder .NET 10, som inte startar på Windows 7 (*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*); .NET 6-paketen i 1.0.1 startade inte heller på alla Windows 7.
- Från **1.0.2** är paketen **`-windows7-x64`** och **`-windows7-x86`** (setup eller portabel zip) ett separat program skrivet för **.NET Framework 4.8** med ett WinForms-fönster (mappen `Win7` i källkoden). Motor, karta och GRAVES-vy är samma kod som i det vanliga bygget; fönstret och ritningen (GDI+) är omskrivna. Samma flikar, samma 36 språk.
- Det kräver **Microsoft .NET Framework 4.8** (ingår i Windows 10/11, gratis nedladdning för Windows 7 SP1 och 8.1): installationen kontrollerar detta och öppnar Microsofts nedladdningssida om det saknas.
- Saknas på Windows 7: OCR-läsning av kartaxlar och den manuella kalibreringsbänken (Hepburn- och F5LEN-regionerna har fabriksinställda gränser, så i praktiken ändras ingenting).
- Om du installerade 1.0.0 eller 1.0.1 på Windows 7, ladda ner `windows7`-installationen manuellt och installera den över den gamla. Inställningar och data behålls; därefter sker uppdateringarna automatiskt. Detaljer: [Wiki – Windows 7 och 8.1](../../wiki/Windows-7-e-8.1).

## Automatiska uppdateringar
Var 30:e minut kontrollerar programmet den senaste Release och, om den är nyare, laddar det ner det portabla paketet för sin plattform och ersätter sina egna filer i tysthet; den nya versionen startar vid nästa uppstart. Inställningar, arkiv, `Dati\` och `CALL3.TXT` rörs aldrig.

## Dokumentation
- [Wiki](../../wiki) – snabbstart, kriterier för bortsortering, kartfärger.
- [CHANGELOG.md](CHANGELOG.md) – versionshistorik.
- I programmet: flikarna *Funzionamento*, *Costruzione della mappa*, *Come si forma la tropo* (på italienska, kan exporteras till Word).

## Tack
Troposkartor: W. R. Hepburn (DX Info Centre), F5LEN. Väder: NOAA GFS (NOMADS) och Open-Meteo; radioklimat från ECMWF ERA5 via Open-Meteo (Copernicus Climate Change Service, CC BY 4.0). Terräng: Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 och © Airbus Defence and Space GmbH 2014–2018, tillhandahållen under COPERNICUS av Europeiska unionen och ESA). Utbredningsmodeller: NTIA/ITS Irregular Terrain Model (U.S. Government work), ITU-R P.452, P.617, P.453, NBS TN101. Kustlinjer: Natural Earth. Spots: DX-kluster, Reverse Beacon Network, DM4X, PSKReporter. Anropssignalsdatabas: CALL3.TXT / MMMonVHF, G7VRD:s lokator-API. GRAVES-data: PE1ITR och projektet YA-MS.

Tack till **I5MZY Massimo Zannoni** för tester på Windows 7 och Windows 8.

## Licens
LIVETROPOVHF är fri programvara under **GNU General Public License v3.0** ([LICENSE](LICENSE)): du får använda, studera, dela och ändra den; ändrade versioner som du distribuerar måste förbli under GPL-3.0 tillsammans med sin källkod. Ingen garanti.

Tredjepartskomponenter (alla kompatibla med GPL-3.0): Avalonia (MIT), MQTTnet (MIT), Microsoft.Data.Sqlite och System.Text.Json (MIT), SQLite (public domain), ITM-port från NTIA/ITS-kod (U.S. Government work). Data laddas ner vid körning från sina leverantörer och distribueras inte vidare här (ITU-R-data, Copernicus DEM, GFS, ERA5, kartor och spotnätverk behåller sina egna villkor).

---
*Programvara för amatörradiobruk. Prognoser är indikationer, inte garantier.*
