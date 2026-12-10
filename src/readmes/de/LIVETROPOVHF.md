<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**Troposphärische VHF/UHF-Ausbreitung live für Funkamateure — von IC8TEM**

LIVETROPOVHF bringt die Tropo-Vorhersage und das, was ab 144 MHz aufwärts wirklich auf den Bändern los ist, auf eine Karte.

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## Was es macht
- **Vorhersage** – Tropo-Karten von Hepburn und F5LEN, weltweit zusammengeführt; Isobaren, 850-hPa-Isothermen und Temperaturinversion (Open-Meteo).
- **Live** – Spots von DX-Clustern (ON0DXK, DXMAPS mit RBN-Skimmer, S50CLX), RBN und DM4X, PSKReporter (MQTT), deine eigenen WSJT-X-/JTDX-/MSHV-Dekodierungen (UDP), aus RR73/73 abgeleitete QSOs.
- **Saubere Daten** – nur 144 MHz und höher (GRAVES 143.050 bleibt); Meteor Scatter, EME, QO-100 und falsche Hörer werden herausgefiltert; Verbindungen über 1000 km werden bis zur Bestätigung zurückgehalten.
- **Locator** – immer 6 Zeichen: CALL3.TXT, manuelle Einträge, geschichtete Dateien, automatische Korrekturen aus DM4X/RBN, MMMonVHF-Updates und G7VRD als letzte Quelle.
- **Eigene Vorhersage (experimentell, 1.2.0)** – Gewinnkarte aus GFS-Vertikalprofilen berechnet (Bean & Dutton, Kerr), Signalvorhersage zwischen zwei Stationen über Copernicus-GLO-30-Gelände (SRTM1 vor 1.3.2) (Beugung, Troposcatter, Ducts, Rauschen nach ITU-R P.372), optionale Gewinn-Konturlinien, Isobaren und Inversionslinien. Ab 1.2.3 auch im Windows-7-Build.
- **Reiter (fünf Gruppen)** – Karte; Vorhersagen (eigene β, Hepburn, F5LEN); GRAVES; Daten & Quellen; Anleitungen. Ältere Liste: Karte, Hepburn, F5LEN, Vorhersage (experimentell), GRAVES, Verdächtige Meldungen (selbstlernend), Datenerfassung, drei technische Handbücher mit Quellen.
- **Portabel** – alles neben dem Programm (LIVETROPOVHF.ini, LIVETROPOVHF.db, Dati\\): keine Registry, kein AppData. Oberfläche in 36 Sprachen.

## Download
Hol dir die neueste Version unter **[Releases](../../releases/latest)**:
- **Windows 10/11**: `LIVETROPOVHF-…-windows-x64-setup.exe` (installiert nach `C:\LIVETROPOVHF`, ohne Administratorrechte) oder das portable Zip; auch Builds für x86 und ARM64.
- **Windows 7 SP1 / 8.1**: `LIVETROPOVHF-…-windows7-x64-setup.exe` (oder x86, oder das portable Zip): ein nativer Build für .NET Framework 4.8.
- **Linux**: `.deb`, `.rpm`, Arch `.pkg.tar.zst`, Slackware `.txz`, `AppImage`, `tar.gz`; **Raspberry Pi** 64/32 Bit; **Alpine**.
- **Mac**: `.dmg` für Apple Silicon oder Intel.

Zum Kompilieren aus dem Quellcode unter Windows: Doppelklick auf `build-win64.bat` (installiert das .NET 10 SDK lokal, falls es fehlt).

## Windows 7 SP1 / 8.1
Der Standard-Windows-Build verwendet .NET 10, das unter Windows 7 nicht startet (*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*); auch die .NET-6-Pakete von 1.0.1 starteten nicht auf jedem Windows 7.
- Ab **1.0.2** sind die Pakete **`-windows7-x64`** und **`-windows7-x86`** (Setup oder portables Zip) ein eigenes Programm, geschrieben für **.NET Framework 4.8** mit einem WinForms-Fenster (Ordner `Win7` in den Quellen). Engine, Karte und GRAVES-Ansicht sind derselbe Code wie im Standard-Build; Fenster und Zeichnung (GDI+) sind neu geschrieben. Dieselben Reiter, dieselben 36 Sprachen.
- Es braucht **Microsoft .NET Framework 4.8** (in Windows 10/11 enthalten, kostenloser Download für Windows 7 SP1 und 8.1): Das Setup prüft das und öffnet die Download-Seite von Microsoft, falls es fehlt.
- Unter Windows 7 fehlen: OCR-Lesen der Kartenachsen und der manuelle Kalibrierstand (die Regionen von Hepburn und F5LEN haben werkseitige Ausdehnungen, praktisch ändert sich also nichts).
- Wenn du 1.0.0 oder 1.0.1 unter Windows 7 installiert hast, lade das `windows7`-Setup von Hand herunter und installiere es über das alte. Einstellungen und Daten bleiben erhalten; danach sind die Updates automatisch. Details: [Wiki – Windows 7 und 8.1](../../wiki/Windows-7-e-8.1).

## Automatische Updates
Alle 30 Minuten prüft das Programm das neueste Release und lädt, falls neuer, das portable Paket für seine Plattform herunter und ersetzt still seine eigenen Dateien; die neue Version startet beim nächsten Aufruf. Einstellungen, Archiv, `Dati\` und `CALL3.TXT` werden nie angetastet.

## Dokumentation
- [Wiki](../../wiki) – Schnellstart, Verwerfungskriterien, Kartenfarben.
- [CHANGELOG.md](CHANGELOG.md) – Versionsgeschichte.
- Im Programm: Reiter *Funzionamento*, *Costruzione della mappa*, *Come si forma la tropo* (auf Italienisch, nach Word exportierbar).

## Danksagung
Tropo-Karten: W. R. Hepburn (DX Info Centre), F5LEN. Wetter: NOAA GFS (NOMADS) und Open-Meteo; Funkklima aus ECMWF ERA5 über Open-Meteo (Copernicus Climate Change Service, CC BY 4.0). Gelände: Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 und © Airbus Defence and Space GmbH 2014–2018, bereitgestellt im Rahmen von COPERNICUS durch die Europäische Union und die ESA). Ausbreitungsmodelle: NTIA/ITS Irregular Terrain Model (Werk der U.S.-Regierung), ITU-R P.452, P.617, P.453, NBS TN101. Küstenlinien: Natural Earth. Spots: DX-Cluster, Reverse Beacon Network, DM4X, PSKReporter. Rufzeichendatenbank: CALL3.TXT / MMMonVHF, G7VRD-Locator-API. GRAVES-Daten: PE1ITR und das Projekt YA-MS.

Danke an **I5MZY Massimo Zannoni** für die Tests unter Windows 7 und Windows 8.

## Lizenz
LIVETROPOVHF ist freie Software unter der **GNU General Public License v3.0** ([LICENSE](LICENSE)): Du darfst sie benutzen, studieren, weitergeben und verändern; veränderte Versionen, die du verbreitest, müssen unter GPL-3.0 und mit ihrem Quellcode bleiben. Keine Gewährleistung.

Fremdkomponenten (alle GPL-3.0-kompatibel): Avalonia (MIT), MQTTnet (MIT), Microsoft.Data.Sqlite und System.Text.Json (MIT), SQLite (gemeinfrei), ITM-Portierung aus NTIA/ITS-Code (Werk der U.S.-Regierung). Die Daten werden zur Laufzeit von ihren Anbietern heruntergeladen und hier nicht weiterverbreitet (ITU-R-Daten, Copernicus DEM, GFS, ERA5, Karten und Spot-Netzwerke behalten ihre eigenen Bedingungen).

---
*Software für den Amateurfunk. Vorhersagen sind Hinweise, keine Garantien.*
