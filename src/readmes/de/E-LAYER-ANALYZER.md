<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – Analyse der VHF-Ausbreitungsarten, an denen die E-Schicht beteiligt ist: Sporadic-E (auch Multi-Hop und interkontinental), FAI, Meteor Scatter (mit dem integrierten Programm YA-MS) und Radio-Aurora.
Von Costantino Cerrotta IC8TEM. .NET 8 + Avalonia, gleiches Aussehen wie YA-MS.
Keine Daten in AppData: Alles bleibt im Ordner `data` neben dem Programm.

## Distributionen und Updates

| System | Paket (Seite Releases) | Automatisches Update |
|---|---|---|
| Windows 10 und 11: 64 Bit, 32 Bit, ARM64 (Snapdragon) | `-win-x64-setup.exe`, `-win-x86-`, `-win-arm64-` oder die portablen Zips | ja |
| Windows 7 SP1, 8 und 8.1 (64 und 32 Bit, .NET 6) | `-win7-x64-setup.exe`, `-win7-x86-` oder die portablen Zips `-win7-...` | ja |
| Mac Apple Silicon und Intel | `-osx-arm64.dmg`, `-osx-x64.dmg` oder `-app.zip` | ja |
| Jedes Linux x86_64 und aarch64 | `.AppImage` oder `-linux-x64-portatile.tar.gz`, `-linux-arm64-portatile.tar.gz` | ja |
| Raspberry Pi OS 64 und 32 Bit, Linux armv7l | `-linux-arm64-`, `-linux-arm-`, `-linux-armv7l-portatile.tar.gz` | ja |
| Alpine Linux (musl) x86_64 und aarch64 | `-alpine-x64-portatile.tar.gz`, `-alpine-arm64-portatile.tar.gz` | ja |
| Debian, Ubuntu, Mint, Raspberry Pi OS | `_amd64.deb`, `_arm64.deb`, `_armhf.deb` | **nein**: das neue `.deb` installieren |
| Fedora, openSUSE | `.x86_64.rpm`, `.aarch64.rpm`, `.armv7hl.rpm` | **nein**: das neue `.rpm` installieren |
| Arch, Manjaro, EndeavourOS, Arch Linux ARM | `-x86_64.pkg.tar.zst`, `-aarch64.pkg.tar.zst` | **nein**: das neue Paket installieren |
| Slackware x86_64 und ARM64 | `-x86_64-1_ic8tem.txz`, `-aarch64-1_ic8tem.txz` | **nein**: `upgradepkg` mit dem neuen Paket |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**experimentell, nicht getestet**) | ja, falls das Programm startet |

Automatische, stille Updates funktionieren mit jedem Paket **außer denen der System-Paketmanager** (`.deb`, `.rpm`, Arch, Slackware): Dort meldet das Programm die neue Version, die du wie beim ersten Mal mit dem neuen Paket installierst.
Es gibt keine Versionen für Linux i686 (32-Bit-PCs) und OpenBSD, weil es .NET für diese Systeme nicht gibt.

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| Reiter | Inhalt |
|---|---|
| SPORADIC-E | Azimutalkarte (Single-Hop oder maximale Entfernung) oder rechteckige Karte, Spots mit den ersten Hops beider Stationen, Es-Wolken auf den Maidenhead-Feldern, Hop-Tabelle von IK3XTV, 144-MHz-Regel |
| BENCHMARK Es | ein ganzes ADIF-Log (auch anderer Stationen): QSOs nach Tag und Stunde, Skip nach Sektor, foEs, Multi-Hop-Prüfung, Bewegung der Wolken |
| IONOSONDEN | foEs, foF2 und MUF(D) live von den GIRO-Ionosonden (alle 15 Minuten), 24-Stunden-Diagramm, Sporadic-E-MUF auf 1000-2400 km mit den Bändern, die öffnen, Vergleich mit der aus den Spots abgeleiteten foEs |
| Es-WOLKEN IM ZEITVERLAUF | Es-Wolken Schritt für Schritt (5-15 Minuten) auf Zellen von 1-4°, minimale foEs und NmE nach der Methode Chartier 2022, aus Spots der Sitzung, einem ADIF-Log oder CSV-Spots |
| 50-MHz-Multi-Hop-Ketten | innerhalb von SPORADIC-E, Multi-Hop-Vorläufer: erster und letzter kurzer Hop mit einer MUF um 50 MHz und mittlere Hops (Bedingungen von IC8TEM), Ketten von deinem QTH, Korridore weltweit und «Wolke finden» (nur wo es Stationen gibt), Projektion deines eigenen Signals (rosa Punkte), Warnung oben, Prüfung im 50-MHz-BENCHMARK mit CSV-Spots; gleicher Doppel-Hop bis etwa 4700 km («2 =»-Hops, ITU-R P.534-6) |
| FAI | Scatter-Spur der Streupunkte für ein Stationspaar und Iso-Reflexionskurven (IGRF-14) |
| METEOR SCATTER | das komplette YA-MS (neueste Version) |
| AURORA | OVATION-Oval, Kp, Sonnenwind (NOAA SWPC), Aurora-Scatter-Spur und Iso-Reflexion, <AU>/<AUR>-Spots mit der Berechnung |
| DATENERFASSUNG | 3 Telnet-Sitzungen (Cluster deiner Wahl, RBN, DM4X-Cluster mit PSKReporter), PSKReporter MQTT, WSJT-X UDP, gesammelte Spots, CALL3-Archiv |
| EINSTELLUNGEN | allgemeine Optionen (Station, Sprache, Farben, Schrift, Kontinent, Zeit, Updates) und Verteilung der Spots auf die Reiter, mit den Filtern und einem einzeiligen Test |
| ADIF-LOG | gearbeitete und bestätigte Felder, Band für Band ab 28 MHz aufwärts |
| QUELLEN | vom Programm zitierte Quellen |
| ÜBERSICHT DER BERECHNUNGSENTSCHEIDUNGEN / BENUTZERHANDBUCH / TECHNISCHER BERICHT | Formeln und Berechnungsentscheidungen, ausführliches Benutzerhandbuch, technischer Bericht über die Entscheidungen (nach Word exportierbar) |
| HOP-TABELLE | wie viele Hops auf 50 MHz von 500 bis 12000 km nötig sind (Schritte von 100 km), mit der foEs jedes Hops und den Quellen (nach Word exportierbar) |

Hauptquellen: G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011);
https://qsl.net/ic8fax/page4.html; Es-Hop-Tabelle von F. Egano IK3XTV.

## Kompilieren
Die Installer werden von GitHub Actions (`.github/workflows/build.yml`) bei jeder Aktualisierung des Branches `release` erzeugt
(Version aus der Datei `VERSION`). Bei jedem Push auf `main`: Test-Build unter Linux, Log im Branch `ci-log`
und Screenshots der Reiter im Branch `ci-screenshots`.
Lokal: `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`; Linux-Pakete mit `installer/make-deb.sh`, `make-rpm.sh`, `make-arch.sh`, `make-txz.sh`, `make-appimage.sh`.
Word-Dokumente: `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`.

## Danksagung
Für die Entwicklung von Sporadic-E auf 50 MHz: Johan IW2DNI und Fabio IZ7NLJ.

## Lizenz
E-LAYER ANALYZER ist freie Software: Du kannst sie unter den Bedingungen der GNU General Public License Version 3 ([COPYING](COPYING)) weitergeben und verändern, wie YA-MS, das im Programm enthalten ist. Sie wird ohne jede Gewährleistung verbreitet. Die Daten externer Quellen bleiben Eigentum der jeweiligen Stellen und unterliegen deren eigenen Bedingungen (zum Beispiel die GIRO-Ionosondendaten, CC BY-NC-SA 4.0, nur nichtkommerzielle Nutzung); die Liste steht im Reiter QUELLEN.

### Lizenzprüfung (23/11/2026)
- **Code**: GNU GPL-3.0; `COPYING` ist der offizielle, unveränderte Text der Free Software Foundation, und GitHub erkennt die Lizenz.
- **Enthaltene Bibliotheken**: Avalonia 11.2.3 (MIT), Schrift Inter (SIL Open Font License 1.1), .NET-Runtime (MIT): alle mit GPL-3.0 kompatibel.
- **Im Paket enthaltene Daten**: IGRF-14-Koeffizienten (IAGA, von NOAA NCEI als nicht urheberrechtlich geschütztes Regierungsmaterial verbreitet); JTDX `call3.txt` (Archiv Rufzeichen → Locator, Quelle [21]).
- **Während der Laufzeit heruntergeladene Daten** (nicht im Paket enthalten): Natural Earth (gemeinfrei); NOAA SWPC (Daten der US-Regierung, gemeinfrei); GIRO-Ionosonden (CC BY-NC-SA 4.0, nur nichtkommerzielle Nutzung); APRS-IS nur lesend, ohne Passwort und ohne Pakete zu senden; öffentliche Spots von DX-Clustern, RBN und PSKReporter. Das Spot-Archiv bleibt auf dem Computer des Benutzers.

## Unterstütze das Projekt
E-LAYER ANALYZER ist kostenlos. Wenn du es nützlich findest, kannst du mir auf **[Ko-fi](https://ko-fi.com/ic8tem)** einen Kaffee spendieren.
