<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**Regstreekse VHF/UHF-troposferiese voortplanting vir radioamateurs — deur IC8TEM**

LIVETROPOVHF plaas die tropo-voorspelling en wat werklik in die lug gebeur vanaf 144 MHz en hoër op een kaart.

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## Wat dit doen
- **Voorspelling** – Hepburn- en F5LEN-tropokaarte, wêreldwyd saamgevoeg; isobare, 850 hPa-isoterme en termiese inversie (Open-Meteo).
- **Regstreeks** – spots van DX clusters (ON0DXK, DXMAPS met RBN-skimmer, S50CLX), RBN en DM4X, PSKReporter (MQTT), jou eie WSJT-X / JTDX / MSHV-dekoderings (UDP), QSO's afgelei uit RR73/73.
- **Skoon data** – slegs 144 MHz en hoër (GRAVES 143.050 behou); meteor scatter, EME, QO-100 en vals luisteraars uitgefiltreer; paaie van meer as 1000 km teruggehou tot hulle bevestig word.
- **Lokators** – altyd 6 karakters: CALL3.TXT, handinskrywings, gelaagde lêers, outomatiese korreksies van DM4X/RBN, MMMonVHF-opdaterings en G7VRD as laaste bron.
- **Eie voorspelling (eksperimenteel, 1.2.0)** – winskaart bereken uit GFS-vertikale profiele (Bean & Dutton, Kerr), seinvoorspelling tussen twee stasies oor Copernicus GLO-30-terrein (SRTM1 voor 1.3.2) (diffraksie, troposcatter, ducts, ITU-R P.372-ruis), opsionele winskontoere, isobare en inversielyne. Ook in die Windows 7-bou vanaf 1.2.3.
- **Oortjies (vyf groepe)** – Kaart; Voorspellings (eie β, Hepburn, F5LEN); GRAVES; Data en bronne; Gidse. Ouer lys: Kaart, Hepburn, F5LEN, Voorspelling (eksperimenteel), GRAVES, Verdagte verslae (selflerend), Data-insameling, drie tegniese handleidings met bronne.
- **Draagbaar** – alles langs die program (LIVETROPOVHF.ini, LIVETROPOVHF.db, Dati\\): geen register, geen AppData. Koppelvlak in 36 tale.

## Aflaai
Kry die nuutste weergawe van **[Releases](../../releases/latest)**:
- **Windows 10/11**: `LIVETROPOVHF-…-windows-x64-setup.exe` (installeer in `C:\LIVETROPOVHF`, geen administrateurregte nie) of die draagbare zip; ook x86- en ARM64-boue.
- **Windows 7 SP1 / 8.1**: `LIVETROPOVHF-…-windows7-x64-setup.exe` (of x86, of die draagbare zip): 'n inheemse .NET Framework 4.8-bou.
- **Linux**: `.deb`, `.rpm`, Arch `.pkg.tar.zst`, Slackware `.txz`, `AppImage`, `tar.gz`; **Raspberry Pi** 64/32 bis; **Alpine**.
- **Mac**: `.dmg` vir Apple Silicon of Intel.

Om vanaf bronkode op Windows te bou: dubbelklik op `build-win64.bat` (dit installeer die .NET 10 SDK plaaslik as dit ontbreek).

## Windows 7 SP1 / 8.1
Die standaard Windows-bou gebruik .NET 10, wat nie op Windows 7 begin nie (*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*); die .NET 6-pakkette van 1.0.1 het ook nie op elke Windows 7 begin nie.
- Vanaf **1.0.2** is die **`-windows7-x64`**- en **`-windows7-x86`**-pakkette (setup of draagbare zip) 'n aparte program geskryf vir **.NET Framework 4.8** met 'n WinForms-venster (gids `Win7` in die bronkode). Enjin, kaart en GRAVES-aansig is dieselfde kode as die standaard bou; die venster en die tekenwerk (GDI+) is herskryf. Dieselfde oortjies, dieselfde 36 tale.
- Dit benodig **Microsoft .NET Framework 4.8** (ingesluit in Windows 10/11, gratis aflaai vir Windows 7 SP1 en 8.1): die setup kontroleer en maak die Microsoft-aflaaibladsy oop as dit ontbreek.
- Ontbreek op Windows 7: OCR-lees van kaartasse en die handkalibrasiebank (Hepburn- en F5LEN-streke het fabrieksgrense, so in die praktyk verander niks).
- As jy 1.0.0 of 1.0.1 op Windows 7 geïnstalleer het, laai die `windows7`-setup met die hand af en installeer dit oor die ou een. Instellings en data word behou; van dan af is opdaterings outomaties. Besonderhede: [Wiki – Windows 7 e 8.1](../../wiki/Windows-7-e-8.1).

## Outomatiese opdaterings
Elke 30 minute kyk die program na die nuutste Release en, as dit nuwer is, laai dit die draagbare pakket vir sy platform af en vervang sy eie lêers stil; die nuwe weergawe begin by die volgende begin. Instellings, argief, `Dati\` en `CALL3.TXT` word nooit aangeraak nie.

## Dokumentasie
- [Wiki](../../wiki) – vinnige begin, weggooikriteria, kaartkleure.
- [CHANGELOG.md](CHANGELOG.md) – weergawegeskiedenis.
- In die program: oortjies *Funzionamento*, *Costruzione della mappa*, *Come si forma la tropo* (Italiaans, uitvoerbaar na Word).

## Erkennings
Tropokaarte: W. R. Hepburn (DX Info Centre), F5LEN. Weer: NOAA GFS (NOMADS) en Open-Meteo; radioklimaat van ECMWF ERA5 via Open-Meteo (Copernicus Climate Change Service, CC BY 4.0). Terrein: Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 en © Airbus Defence and Space GmbH 2014–2018, voorsien onder COPERNICUS deur die Europese Unie en ESA). Voortplantingsmodelle: NTIA/ITS Irregular Terrain Model (werk van die Amerikaanse regering), ITU-R P.452, P.617, P.453, NBS TN101. Kuslyne: Natural Earth. Spots: DX clusters, Reverse Beacon Network, DM4X, PSKReporter. Roepnaamdatabasis: CALL3.TXT / MMMonVHF, G7VRD-lokator-API. GRAVES-data: PE1ITR en die YA-MS-projek.

Dank aan **I5MZY Massimo Zannoni** vir toetse op Windows 7 en Windows 8.

## Lisensie
LIVETROPOVHF is vrye sagteware onder die **GNU General Public License v3.0** ([LICENSE](LICENSE)): jy mag dit gebruik, bestudeer, deel en wysig; gewysigde weergawes wat jy versprei, moet onder GPL-3.0 bly, met hul bronkode. Geen waarborg nie.

Komponente van derde partye (almal versoenbaar met GPL-3.0): Avalonia (MIT), MQTTnet (MIT), Microsoft.Data.Sqlite en System.Text.Json (MIT), SQLite (publieke domein), ITM-port van NTIA/ITS-kode (werk van die Amerikaanse regering). Data word tydens uitvoering van hul verskaffers afgelaai en word nie hier herversprei nie (ITU-R-data, Copernicus DEM, GFS, ERA5, kaarte en spot-netwerke behou hul eie bepalings).

---
*Sagteware vir radioamateurgebruik. Voorspellings is aanduidings, nie waarborge nie.*
