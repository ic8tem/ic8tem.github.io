<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**VHF/UHF troposferinis sklidimas realiuoju laiku radijo mėgėjams — IC8TEM**

LIVETROPOVHF viename žemėlapyje sujungia tropo prognozę ir tai, kas iš tikrųjų vyksta eteryje nuo 144 MHz ir aukščiau.

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## Ką ji daro
- **Prognozė** – Hepburn ir F5LEN tropo žemėlapiai, sujungti visam pasauliui; izobaros, 850 hPa izotermos ir temperatūros inversija (Open-Meteo).
- **Realiuoju laiku** – pranešimai (spots) iš DX cluster (ON0DXK, DXMAPS su RBN skimeriu, S50CLX), RBN ir DM4X, PSKReporter (MQTT), jūsų pačių WSJT-X / JTDX / MSHV dekodavimai (UDP), QSO, nustatyti iš RR73/73.
- **Švarūs duomenys** – tik 144 MHz ir aukščiau (GRAVES 143.050 paliekamas); meteor scatter, EME, QO-100 ir netikri klausytojai išfiltruojami; trasos ilgesnės nei 1000 km sulaikomos, kol bus patvirtintos.
- **Lokatoriai** – visada 6 simbolių: CALL3.TXT, rankiniai įrašai, sluoksniniai failai, automatinės pataisos iš DM4X/RBN, MMMonVHF atnaujinimai ir G7VRD kaip paskutinis šaltinis.
- **Nuosava prognozė (eksperimentinė, 1.2.0)** – stiprinimo žemėlapis, apskaičiuotas iš GFS vertikaliųjų profilių (Bean & Dutton, Kerr), signalo prognozė tarp dviejų stočių virš Copernicus GLO-30 reljefo (iki 1.3.2 – SRTM1) (difrakcija, troposferinė sklaida, kanalai (ducts), ITU-R P.372 triukšmas), pasirenkami stiprinimo kontūrai, izobaros ir inversijos linijos. Taip pat Windows 7 versijoje nuo 1.2.3.
- **Skirtukai (penkios grupės)** – Žemėlapis; Prognozės (nuosava β, Hepburn, F5LEN); GRAVES; Duomenys ir šaltiniai; Vadovai. Senesnis sąrašas: Žemėlapis, Hepburn, F5LEN, Prognozė (eksperimentinė), GRAVES, Įtartini pranešimai (savaime besimokantis), Duomenų rinkimas, trys techniniai vadovai su šaltiniais.
- **Nešiojamoji** – viskas šalia programos (LIVETROPOVHF.ini, LIVETROPOVHF.db, Dati\\): jokio registro, jokio AppData. Sąsaja 36 kalbomis.

## Atsisiuntimas
Naujausią versiją rasite **[Releases](../../releases/latest)**:
- **Windows 10/11**: `LIVETROPOVHF-…-windows-x64-setup.exe` (diegiama į `C:\LIVETROPOVHF`, be administratoriaus teisių) arba nešiojamasis zip; taip pat x86 ir ARM64 versijos.
- **Windows 7 SP1 / 8.1**: `LIVETROPOVHF-…-windows7-x64-setup.exe` (arba x86, arba nešiojamasis zip): natyvi .NET Framework 4.8 versija.
- **Linux**: `.deb`, `.rpm`, Arch `.pkg.tar.zst`, Slackware `.txz`, `AppImage`, `tar.gz`; **Raspberry Pi** 64/32 bitų; **Alpine**.
- **Mac**: `.dmg` Apple Silicon arba Intel.

Norėdami kompiliuoti iš šaltinio kodo Windows sistemoje: dukart spustelėkite `build-win64.bat` (jei trūksta, lokaliai įdiegia .NET 10 SDK).

## Windows 7 SP1 / 8.1
Standartinė Windows versija naudoja .NET 10, kuri nepasileidžia Windows 7 (*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*); 1.0.1 versijos .NET 6 paketai taip pat pasileisdavo ne visose Windows 7.
- Nuo **1.0.2** paketai **`-windows7-x64`** ir **`-windows7-x86`** (setup arba nešiojamasis zip) yra atskira programa, parašyta **.NET Framework 4.8** su WinForms langu (aplankas `Win7` šaltinio kode). Variklis, žemėlapis ir GRAVES vaizdas – tas pats kodas kaip standartinėje versijoje; langas ir piešimas (GDI+) perrašyti. Tie patys skirtukai, tos pačios 36 kalbos.
- Reikalinga **Microsoft .NET Framework 4.8** (įtraukta į Windows 10/11, nemokamai atsisiunčiama Windows 7 SP1 ir 8.1): diegimo programa patikrina ir, jei trūksta, atveria Microsoft atsisiuntimo puslapį.
- Windows 7 trūksta: žemėlapių ašių OCR nuskaitymo ir rankinio kalibravimo stendo (Hepburn ir F5LEN regionai turi gamyklines ribas, todėl praktiškai niekas nesikeičia).
- Jei Windows 7 sistemoje įdiegėte 1.0.0 ar 1.0.1, rankiniu būdu atsisiųskite `windows7` setup ir įdiekite jį ant senosios versijos. Nustatymai ir duomenys išsaugomi; nuo tada atnaujinimai automatiniai. Išsamiau: [Wiki – Windows 7 e 8.1](../../wiki/Windows-7-e-8.1).

## Automatiniai atnaujinimai
Kas 30 minučių programa tikrina naujausią laidą (Release) ir, jei ji naujesnė, atsisiunčia savo platformai skirtą nešiojamąjį paketą ir tyliai pakeičia savo failus; nauja versija pasileidžia kito paleidimo metu. Nustatymai, archyvas, `Dati\` ir `CALL3.TXT` niekada neliečiami.

## Dokumentacija
- [Wiki](../../wiki) – greita pradžia, atmetimo kriterijai, žemėlapio spalvos.
- [CHANGELOG.md](CHANGELOG.md) – versijų istorija.
- Programoje: skirtukai *Funzionamento*, *Costruzione della mappa*, *Come si forma la tropo* (italų kalba, eksportuojami į Word).

## Padėkos
Tropo žemėlapiai: W. R. Hepburn (DX Info Centre), F5LEN. Orai: NOAA GFS (NOMADS) ir Open-Meteo; radijo klimatas iš ECMWF ERA5 per Open-Meteo (Copernicus Climate Change Service, CC BY 4.0). Reljefas: Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 ir © Airbus Defence and Space GmbH 2014–2018, teikiama pagal COPERNICUS Europos Sąjungos ir ESA). Sklidimo modeliai: NTIA/ITS Irregular Terrain Model (JAV vyriausybės darbas), ITU-R P.452, P.617, P.453, NBS TN101. Kranto linijos: Natural Earth. Pranešimai: DX cluster, Reverse Beacon Network, DM4X, PSKReporter. Šaukinių duomenų bazė: CALL3.TXT / MMMonVHF, G7VRD lokatorių API. GRAVES duomenys: PE1ITR ir projektas YA-MS.

Dėkoju **I5MZY Massimo Zannoni** už testavimą Windows 7 ir Windows 8.

## Licencija
LIVETROPOVHF yra laisvoji programinė įranga pagal **GNU General Public License v3.0** ([LICENSE](LICENSE)): galite ją naudoti, studijuoti, dalytis ir keisti; jūsų platinamos modifikuotos versijos turi likti pagal GPL-3.0 kartu su šaltinio kodu. Jokių garantijų.

Trečiųjų šalių komponentai (visi suderinami su GPL-3.0): Avalonia (MIT), MQTTnet (MIT), Microsoft.Data.Sqlite ir System.Text.Json (MIT), SQLite (viešasis domenas), ITM perkėlimas iš NTIA/ITS kodo (JAV vyriausybės darbas). Duomenys atsisiunčiami veikimo metu iš jų teikėjų ir čia neperplatinami (ITU-R duomenys, Copernicus DEM, GFS, ERA5, žemėlapiai ir pranešimų tinklai išlaiko savo sąlygas).

---
*Programinė įranga radijo mėgėjų naudojimui. Prognozės yra orientacinės, ne garantijos.*
