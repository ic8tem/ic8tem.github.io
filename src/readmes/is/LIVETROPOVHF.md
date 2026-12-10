<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**VHF/UHF troposfærísk útbreiðsla í rauntíma fyrir radíóamatöra — eftir IC8TEM**

LIVETROPOVHF setur á eitt kort tropo-spána og það sem raunverulega gerist í loftinu frá 144 MHz og upp.

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## Hvað það gerir
- **Spá** – tropo-kort Hepburn og F5LEN, sameinuð um allan heim; jafnþrýstilínur, 850 hPa jafnhitalínur og hitahvörf (Open-Meteo).
- **Rauntími** – spottar frá DX cluster (ON0DXK, DXMAPS með RBN skimmer, S50CLX), RBN og DM4X, PSKReporter (MQTT), þínar eigin WSJT-X / JTDX / MSHV afkóðanir (UDP), QSO ályktuð af RR73/73.
- **Hrein gögn** – aðeins 144 MHz og upp (GRAVES 143.050 haldið); meteor scatter, EME, QO-100 og falskir hlustendur síaðir burt; leiðir yfir 1000 km haldið eftir þar til þær eru staðfestar.
- **Locatorar** – alltaf 6 stafir: CALL3.TXT, handvirkar færslur, lagskiptar skrár, sjálfvirkar leiðréttingar frá DM4X/RBN, MMMonVHF-uppfærslur og G7VRD sem síðasta heimild.
- **Eigin spá (tilraunaútgáfa, 1.2.0)** – mögnunarkort reiknað út frá lóðréttum sniðum GFS (Bean & Dutton, Kerr), spá um merki milli tveggja stöðva yfir Copernicus GLO-30 landslagi (SRTM1 fyrir 1.3.2) (bognun, troposcatter, rásir (ducts), ITU-R P.372 suð), valfrjálsar mögnunarjafnlínur, jafnþrýstilínur og hitahvarfalínur. Einnig í Windows 7 smíðinni frá 1.2.3.
- **Flipar (fimm hópar)** – Kort; Spár (eigin β, Hepburn, F5LEN); GRAVES; Gögn og heimildir; Leiðbeiningar. Eldri listi: Kort, Hepburn, F5LEN, Spá (tilraunaútgáfa), GRAVES, Grunsamlegar tilkynningar (sjálflærandi), Gagnasöfnun, þrjár tæknihandbækur með heimildum.
- **Færanlegt** – allt við hlið forritsins (LIVETROPOVHF.ini, LIVETROPOVHF.db, Dati\\): engin registry, ekkert AppData. Viðmót á 36 tungumálum.

## Niðurhal
Sæktu nýjustu útgáfuna af **[Releases](../../releases/latest)**:
- **Windows 10/11**: `LIVETROPOVHF-…-windows-x64-setup.exe` (setur upp í `C:\LIVETROPOVHF`, án stjórnandaréttinda) eða færanlega zip-skráin; einnig x86 og ARM64 smíðar.
- **Windows 7 SP1 / 8.1**: `LIVETROPOVHF-…-windows7-x64-setup.exe` (eða x86, eða færanlega zip-skráin): innbyggð .NET Framework 4.8 smíð.
- **Linux**: `.deb`, `.rpm`, Arch `.pkg.tar.zst`, Slackware `.txz`, `AppImage`, `tar.gz`; **Raspberry Pi** 64/32 bita; **Alpine**.
- **Mac**: `.dmg` fyrir Apple Silicon eða Intel.

Til að smíða úr frumkóða á Windows: tvísmelltu á `build-win64.bat` (það setur .NET 10 SDK upp staðbundið ef það vantar).

## Windows 7 SP1 / 8.1
Venjulega Windows-smíðin notar .NET 10, sem ræsist ekki á Windows 7 (*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*); .NET 6 pakkar 1.0.1 ræstust heldur ekki á öllum Windows 7.
- Frá **1.0.2** eru pakkarnir **`-windows7-x64`** og **`-windows7-x86`** (uppsetning eða færanleg zip-skrá) sérstakt forrit skrifað fyrir **.NET Framework 4.8** með WinForms-glugga (mappan `Win7` í frumkóðanum). Vélin, kortið og GRAVES-sýnin eru sami kóði og í venjulegu smíðinni; glugginn og teikningin (GDI+) eru endurskrifuð. Sömu flipar, sömu 36 tungumál.
- Það þarf **Microsoft .NET Framework 4.8** (innifalið í Windows 10/11, ókeypis niðurhal fyrir Windows 7 SP1 og 8.1): uppsetningin athugar og opnar niðurhalssíðu Microsoft ef það vantar.
- Vantar á Windows 7: OCR-lestur kortaása og handvirka kvörðunarbekkinn (Hepburn- og F5LEN-svæðin hafa verksmiðjustillt umfang, svo í reynd breytist ekkert).
- Ef þú settir upp 1.0.0 eða 1.0.1 á Windows 7 skaltu sækja `windows7` uppsetninguna handvirkt og setja hana upp yfir þá gömlu. Stillingum og gögnum er haldið; eftir það eru uppfærslur sjálfvirkar. Nánar: [Wiki – Windows 7 og 8.1](../../wiki/Windows-7-e-8.1).

## Sjálfvirkar uppfærslur
Á 30 mínútna fresti athugar forritið nýjustu útgáfuna (Release) og, ef hún er nýrri, sækir færanlega pakkann fyrir sitt kerfi og skiptir hljóðlega út eigin skrám; nýja útgáfan fer í gang við næstu ræsingu. Stillingum, safninu, `Dati\` og `CALL3.TXT` er aldrei breytt.

## Skjölun
- [Wiki](../../wiki) – fljótleg byrjun, höfnunarviðmið, litir kortsins.
- [CHANGELOG.md](CHANGELOG.md) – útgáfusaga.
- Í forritinu: flipar *Funzionamento*, *Costruzione della mappa*, *Come si forma la tropo* (á ítölsku, hægt að flytja út í Word).

## Þakkir
Tropo-kort: W. R. Hepburn (DX Info Centre), F5LEN. Veður: NOAA GFS (NOMADS) og Open-Meteo; útvarpsloftslag frá ECMWF ERA5 um Open-Meteo (Copernicus Climate Change Service, CC BY 4.0). Landslag: Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 og © Airbus Defence and Space GmbH 2014–2018, veitt undir COPERNICUS af Evrópusambandinu og ESA). Útbreiðslulíkön: NTIA/ITS Irregular Terrain Model (U.S. Government work), ITU-R P.452, P.617, P.453, NBS TN101. Strandlínur: Natural Earth. Spottar: DX cluster, Reverse Beacon Network, DM4X, PSKReporter. Gagnagrunnur kallmerkja: CALL3.TXT / MMMonVHF, G7VRD locator API. GRAVES-gögn: PE1ITR og YA-MS verkefnið.

Þakkir til **I5MZY Massimo Zannoni** fyrir prófanir á Windows 7 og Windows 8.

## Leyfi
LIVETROPOVHF er frjáls hugbúnaður samkvæmt **GNU General Public License v3.0** ([LICENSE](LICENSE)): þú mátt nota hann, rannsaka, deila og breyta; breyttar útgáfur sem þú dreifir verða að vera áfram undir GPL-3.0 ásamt frumkóða sínum. Engin ábyrgð.

Íhlutir frá þriðja aðila (allir samrýmanlegir GPL-3.0): Avalonia (MIT), MQTTnet (MIT), Microsoft.Data.Sqlite og System.Text.Json (MIT), SQLite (almenningseign), ITM-port úr kóða NTIA/ITS (U.S. Government work). Gögn eru sótt við keyrslu frá veitendum sínum og er ekki endurdreift hér (ITU-R gögn, Copernicus DEM, GFS, ERA5, kort og spottanet halda eigin skilmálum).

---
*Hugbúnaður til notkunar radíóamatöra. Spár eru vísbendingar, ekki tryggingar.*
