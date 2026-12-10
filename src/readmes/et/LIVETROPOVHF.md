<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**VHF/UHF troposfääriline levi reaalajas raadioamatööridele — autor IC8TEM**

LIVETROPOVHF paneb ühele kaardile tropo-prognoosi ja selle, mis eetris alates 144 MHz-st tegelikult toimub.

![väljalase](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platvormid](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## Mida see teeb
- **Prognoos** – Hepburni ja F5LEN-i tropokaardid, ühendatud üle maailma; isobaarid, 850 hPa isotermid ja temperatuuri inversioon (Open-Meteo).
- **Reaalajas** – spotid DX-klastritest (ON0DXK, DXMAPS RBN skimmeriga, S50CLX), RBN ja DM4X, PSKReporter (MQTT), sinu enda WSJT-X / JTDX / MSHV dekodeeringud (UDP), RR73/73 põhjal tuletatud QSO-d.
- **Puhtad andmed** – ainult 144 MHz ja üles (GRAVES 143.050 jäetakse alles); meteor scatter, EME, QO-100 ja võltskuulajad filtreeritakse välja; üle 1000 km trassid hoitakse kinni kuni kinnituseni.
- **Lokaatorid** – alati 6 tähemärki: CALL3.TXT, käsitsi kirjed, kihilised failid, automaatsed parandused DM4X/RBN-ist, MMMonVHF-i uuendused ja G7VRD viimase allikana.
- **Oma prognoos (eksperimentaalne, 1.2.0)** – GFS-i vertikaalprofiilidest arvutatud võimenduskaart (Bean & Dutton, Kerr), signaali ennustus kahe jaama vahel Copernicus GLO-30 maastikul (enne 1.3.2 SRTM1) (difraktsioon, troposcatter, juhtkanalid, ITU-R P.372 müra), valikulised võimenduse kontuurid, isobaarid ja inversioonijooned. Alates 1.2.3 ka Windows 7 versioonis.
- **Vahekaardid (viis rühma)** – Kaart; Prognoosid (oma β, Hepburn, F5LEN); GRAVES; Andmed ja allikad; Juhendid. Vanem loend: Kaart, Hepburn, F5LEN, Prognoos (eksperimentaalne), GRAVES, Kahtlased raportid (iseõppiv), Andmete kogumine, kolm tehnilist käsiraamatut allikatega.
- **Portatiivne** – kõik programmi kõrval (LIVETROPOVHF.ini, LIVETROPOVHF.db, Dati\\): ei registrit ega AppData-t. Kasutajaliides 36 keeles.

## Allalaadimine
Hankige viimane versioon lehelt **[Releases](../../releases/latest)**:
- **Windows 10/11**: `LIVETROPOVHF-…-windows-x64-setup.exe` (paigaldub kausta `C:\LIVETROPOVHF`, administraatoriõigusi pole vaja) või portatiivne zip; ka x86 ja ARM64 versioonid.
- **Windows 7 SP1 / 8.1**: `LIVETROPOVHF-…-windows7-x64-setup.exe` (või x86, või portatiivne zip): natiivne .NET Framework 4.8 versioon.
- **Linux**: `.deb`, `.rpm`, Arch `.pkg.tar.zst`, Slackware `.txz`, `AppImage`, `tar.gz`; **Raspberry Pi** 64/32-bitine; **Alpine**.
- **Mac**: `.dmg` Apple Siliconile või Intelile.

Lähtekoodist kompileerimiseks Windowsil: topeltklõpsake `build-win64.bat` (see paigaldab vajadusel .NET 10 SDK kohalikult).

## Windows 7 SP1 / 8.1
Tavaline Windowsi versioon kasutab .NET 10, mis Windows 7-l ei käivitu (*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*); ka 1.0.1 .NET 6 paketid ei käivitunud igal Windows 7-l.
- Alates **1.0.2** on paketid **`-windows7-x64`** ja **`-windows7-x86`** (paigaldaja või portatiivne zip) eraldi programm, mis on kirjutatud **.NET Framework 4.8** jaoks WinFormsi aknaga (lähtekoodis kaust `Win7`). Mootor, kaart ja GRAVES-vaade on sama kood mis tavaversioonis; aken ja joonistamine (GDI+) on ümber kirjutatud. Samad vahekaardid, samad 36 keelt.
- Vajalik on **Microsoft .NET Framework 4.8** (sisaldub Windows 10/11-s, tasuta allalaadimine Windows 7 SP1 ja 8.1 jaoks): paigaldaja kontrollib ja avab puudumisel Microsofti allalaadimislehe.
- Windows 7-l puudub: kaarditelgede OCR-lugemine ja käsitsi kalibreerimise töölaud (Hepburni ja F5LEN-i piirkondadel on tehaseulatused, nii et praktikas ei muutu midagi).
- Kui paigaldasite Windows 7-le 1.0.0 või 1.0.1, laadige `windows7` paigaldaja käsitsi alla ja paigaldage see vana peale. Seaded ja andmed säilivad; edaspidi on uuendused automaatsed. Üksikasjad: [Wiki – Windows 7 ja 8.1](../../wiki/Windows-7-e-8.1).

## Automaatsed uuendused
Iga 30 minuti järel kontrollib programm viimast Release'i ja, kui see on uuem, laadib alla oma platvormi portatiivse paketi ning asendab vaikselt oma failid; uus versioon käivitub järgmisel käivitamisel. Seadeid, arhiivi, `Dati\` ja `CALL3.TXT` ei puudutata kunagi.

## Dokumentatsioon
- [Wiki](../../wiki) – kiirstart, kõrvaldamiskriteeriumid, kaardi värvid.
- [CHANGELOG.md](CHANGELOG.md) – versioonide ajalugu.
- Programmis: vahekaardid *Funzionamento*, *Costruzione della mappa*, *Come si forma la tropo* (itaalia keeles, eksporditavad Wordi).

## Tänuavaldused
Tropokaardid: W. R. Hepburn (DX Info Centre), F5LEN. Ilm: NOAA GFS (NOMADS) ja Open-Meteo; raadiokliima ECMWF ERA5-st Open-Meteo kaudu (Copernicus Climate Change Service, CC BY 4.0). Maastik: Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 ja © Airbus Defence and Space GmbH 2014–2018, pakutud COPERNICUSe raames Euroopa Liidu ja ESA poolt). Levimudelid: NTIA/ITS Irregular Terrain Model (U.S. Government work), ITU-R P.452, P.617, P.453, NBS TN101. Rannajooned: Natural Earth. Spotid: DX-klastrid, Reverse Beacon Network, DM4X, PSKReporter. Kutsungite andmebaas: CALL3.TXT / MMMonVHF, G7VRD lokaatori API. GRAVES-i andmed: PE1ITR ja YA-MS projekt.

Täname **I5MZY Massimo Zannonit** testimise eest Windows 7 ja Windows 8 peal.

## Litsents
LIVETROPOVHF on vaba tarkvara **GNU General Public License v3.0** alusel ([LICENSE](LICENSE)): võite seda kasutada, uurida, jagada ja muuta; teie levitatavad muudetud versioonid peavad jääma GPL-3.0 alla koos lähtekoodiga. Garantiid pole.

Kolmandate osapoolte komponendid (kõik GPL-3.0-ga ühilduvad): Avalonia (MIT), MQTTnet (MIT), Microsoft.Data.Sqlite ja System.Text.Json (MIT), SQLite (avalik omand), ITM-i port NTIA/ITS koodist (U.S. Government work). Andmed laaditakse tööajal alla nende pakkujatelt ja neid siin ei levitata (ITU-R andmed, Copernicus DEM, GFS, ERA5, kaardid ja spotivõrgud säilitavad oma tingimused).

---
*Tarkvara raadioamatööride kasutuseks. Prognoosid on suunised, mitte garantiid.*
