<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

Fernsteuerung eines KW-Transceivers über das Internet: Audio in beide Richtungen mit AES-256-Verschlüsselung (Opus ab 0.3.6, 8-kHz-PCM bei früheren Versionen und im Browser), CAT-Steuerung mit Hamlib oder TCI (auch das Audio des Transceivers über TCI, ohne Soundkarten oder Kabel), PTT (CAT, RTS, DTR, VOX, TCI), Keyer mit WAV-Nachrichten in SSB und Textmakros in CW, CW-Wasserfall und -Decoder, VFO B mit Split, Sendeleistung, Zugriff auch über den Browser von Handy, Tablet oder PC ohne Installation (ab 0.3.1), SWR-Schutz (Warnung und Sendesperre), maximale Sendezeit, Vorrang für den, der am Gerät sitzt, Nur-Hör-Clients, Bedienelemente des Transceivers (NR, NB, Notch, ATT, Vorverstärker, AGC, Kompressor, Squelch, ALC), Bänder, Schrittweite und Speicher, das Panadapter-Bild des Transceivers (Icom über CI-V, SDR über TCI), Stummschaltung der Soundkarten des Servers. Auf dem Client: Digitalprogramme (WSJT-X, JTDX, fldigi…) mit einem lokalen rigctld und virtuellen Audiokabeln, PTT-Fußschalter und mechanische CW-Taste an einer seriellen Schnittstelle, USB- und MIDI-CW-Tasten (VBand, Vail) mit Iambic-Keyer, QSO-Log per UDP an Logprogramme (GridTracker, JTAlert, Log4OM) und ADIF-Export. Auf dem Server: mehrere Zuhörer gleichzeitig, während einer funkt, und netzwerkfähige Icom-Transceiver (IC-7610, IC-9700, IC-705…) ohne USB-Kabel, wie wfview (ab 0.3.6). Ab 0.3.9: CW-Dekodierung mit dem neuronalen Netz DeepCW (auch unter dem Rauschen, mit automatischer Feinabstimmung), CW-Wasserfall im Stil von SkyRoof (VE3NEA) mit Kontrast und Farbpaletten, weniger RAM und keine verschwendete CPU-Zeit bei der Suche nach dem Router. Ab 0.3.8: verschlüsselte (TLS) Verbindung zu den MQTT-Brokern, kurzlebige Schlüssel für jede Sitzung und eine globale Begrenzung der Code-Versuche. Ab 0.3.7: neuronale Rauschunterdrückung (HamNoise) für Sprache und CW, VOX mit der Taste neben PTT, Sprach-Squelch, Notizen zwischen Operator und Zuhörern, QSO-Aufnahme, direkte IPv6-Verbindung mit PCP, Server ohne Fenster (Raspberry Pi ohne Bildschirm, systemd-Dienst) und WinKeyer-Emulation für Logprogramme. Ports werden per UPnP geöffnet und von außen geprüft, Rückwärtsverbindung und Audio über UDP, wenn möglich.

Ein einziges Programm für beide PCs: **Server** (hier ist der Transceiver angeschlossen) und **Client** (der Operator). Die Rollen werden beim ersten Start gewählt und können getauscht werden.

Versionen: Windows 10/11 64 und 32 Bit und ARM, Windows 7 SP1, 8 und 8.1 (64 und 32 Bit), Linux (Debian und Derivate, Fedora, openSUSE, Arch, Slackware, Alpine, AppImage für alle), Raspberry Pi 64 und 32 Bit, macOS Apple Silicon und Intel.

## Download

Die Dateien liegen auf der Seite **Releases**; oben in jedem Release steht die Tabelle «Lade die Version für dein System herunter» mit einem direkten Link zu jedem Paket.

| Distribution | Herunterzuladende Datei | Aktualisiert sich selbst | Hinweise |
|---|---|---|---|
| **Windows 64 Bit** | `IP-TRX-CTRL-…-win-x64-setup.exe` (portabel: `…-win-x64-portatile.zip`) | ja | Hamlib enthalten; das Setup bietet auch das virtuelle Audiokabel VB-CABLE für Digitalprogramme an |
| **Windows 32 Bit** | `IP-TRX-CTRL-…-win-x86-setup.exe` (portabel: `…-win-x86-portatile.zip`) | ja | Hamlib enthalten |
| **Windows 7 SP1, 8, 8.1** (64 und 32 Bit) | `IP-TRX-CTRL-…-win7-x64-setup.exe` oder `…-win7-x86-setup.exe` (portabel: `…-win7-x64-portatile.zip`, `…-win7-x86-portatile.zip`) | ja | ab 0.3.5, mit .NET 6 (dem letzten, das auf diesen Windows-Versionen läuft); Hamlib enthalten. Die `-win-`-Pakete erfordern Windows 10 oder 11 |
| **Windows ARM** (Snapdragon) | `IP-TRX-CTRL-…-win-arm64-setup.exe` (portabel: `…-win-arm64-portatile.zip`) | ja | Hamlib enthalten (x64-rigctld, läuft über die Emulation von Windows 11) |
| **Debian, Ubuntu, Mint** (x86_64) | `ip-trx-ctrl_…_amd64.deb` | nein, meldet es | `sudo apt install ./<file>.deb` installiert auch Hamlib |
| **Fedora, openSUSE, RHEL** | `ip-trx-ctrl-….x86_64.rpm` (oder `.aarch64.rpm`, `.armv7hl.rpm`) | nein, meldet es | `sudo dnf install ./<file>.rpm` oder `sudo zypper install ./<file>.rpm`; Hamlib empfohlen (`hamlib`) |
| **Arch, Manjaro, EndeavourOS, Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst` (oder `-aarch64`) | nein, meldet es | `sudo pacman -U ./<file>.pkg.tar.zst` installiert auch Hamlib |
| **Slackware** (x86_64 und ARM64) | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz` (oder `-aarch64-`) | nein, meldet es | als root `installpkg <file>.txz` (spätere Versionen: `upgradepkg`); Hamlib von SlackBuilds |
| **Jedes Linux** (x86_64 und ARM64) | `IP-TRX-CTRL-…-x86_64.AppImage` (oder `-aarch64`) | ja | eine einzige Datei: ausführbar machen und starten; Hamlib und ALSA vom System |
| **Linux x86_64 portabel** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | ja | entpacken und starten; Hamlib vom Paketmanager |
| **Linux i686** (32 Bit) | — | — | nicht verfügbar: .NET 8, auf dem das Programm aufbaut, gibt es für 32-Bit-Linux auf PCs nicht |
| **Alpine Linux** (musl, x86_64 und ARM64) | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz` (oder `-linux-musl-arm64-`) | ja | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi (ARM)** | `ip-trx-ctrl_…_arm64.deb` (Raspberry Pi OS 64 Bit) oder `…_armhf.deb` (32 Bit) | nein, meldet es | `sudo apt install ./<file>.deb` installiert auch Hamlib; für automatische Updates gibt es das portable `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` oder `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | das portable ja | Hamlib von SlackBuilds (`hamlib`) |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`, `ip-trx-ctrl-….armv7hl.rpm` oder `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | das portable ja | 32-Bit-ARM; Hamlib vom Paketmanager |
| **FreeBSD amd64** | — | — | nicht verfügbar: .NET 8 hat keine offizielle FreeBSD-Version (nur Community-Builds, ungeeignet für ein Programm, das einen Sender steuert) |
| **macOS** | `…-osx-arm64.dmg` (Apple Silicon) oder `…-osx-x64.dmg` (Intel); nur die App: `…-app.zip` | ja, wenn die App in Programme oder einem anderen beschreibbaren Ordner liegt | Hamlib mit `brew install hamlib`; beim ersten Start Rechtsklick auf die App › Öffnen |

### Installation mit einem Paketmanager

**macOS — Homebrew** (Apple Silicon und Intel, [ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)):

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget**: `winget install ic8tem.IP-TRX-CTRL` (x64, x86 und ARM64), sobald Microsoft das Paket annimmt ([Antrag](https://github.com/microsoft/winget-pkgs/pull/494933)).

## Automatische Updates

Ab **0.3.2** aktualisiert sich das Programm selbst. Beim Start und danach alle 6 Stunden prüft es die neueste hier auf GitHub veröffentlichte Version; ist sie neuer, lädt es das Paket für den PC herunter, prüft Größe und SHA-256-Fingerabdruck und startet in der neuen Version neu. Das geschieht **nur, wenn keine Sitzung läuft und nichts gesendet wird**: Ist eine Sitzung offen, wartet die neue Version und wird installiert, sobald sie endet. Ein eingeschaltet gelassener Server aktualisiert sich und startet von selbst neu, mit denselben Einstellungen. Einstellungen, Schlüssel, Kopplungen und Logs werden nicht angetastet.

Selbst aktualisieren sich: der Windows-Installer und das portable Zip, die portablen tar.gz-Archive (Linux, Raspberry Pi, Alpine), das AppImage, IP-TRX-CTRL.app auf dem Mac (verschoben nach Programme oder in einen anderen Ordner, in den der Benutzer schreiben kann).

Die Pakete der System-Paketmanager aktualisieren sich **nicht** selbst: **.deb** (Debian, Ubuntu, Mint, Raspberry Pi OS), **.rpm** (Fedora, openSUSE), **Arch** und **Slackware**. Sie werden von root in `/opt` installiert und gehören dem Paketmanager: Das Programm zeigt nur den Hinweis auf die neue Version, und du installierst sie mit demselben Befehl wie beim ersten Mal. Wenn du automatische Updates willst, nimm das AppImage oder das portable tar.gz.

Sie lassen sich unter **Einstellungen › Hauptfenster** abschalten (Kästchen «Automatische Updates»): Der Hinweis bleibt, mit der Schaltfläche «Jetzt aktualisieren». 0.3.0 und 0.3.1 aktualisieren sich nicht selbst: Installiere 0.3.2 einmal von Hand, spätere Versionen kommen dann von selbst. Neue Versionen desselben Protokolls verstehen sich mit früheren; sollte sich eines Tages das Protokoll ändern, gleichen sich die beiden PCs bei der ersten Prüfung an (beim Start oder innerhalb von 6 Stunden).

Du kannst auch den **Browser** ohne Installation benutzen (ab 0.3.1): siehe [docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md).

## Fehler und Logs

Das Programm schreibt Fehler in `errori.log` und das Verbindungsprotokoll in `sessioni.log`, im Datenordner:

- Windows: `%APPDATA%\IP-TRX-CTRL` (Win+R, Pfad eingeben und Enter drücken)
- Linux und Raspberry Pi: `~/.config/IP-TRX-CTRL`
- macOS: `~/.config/IP-TRX-CTRL`

Aus dem Programm: **Einstellungen › Datenordner öffnen**. Um ein Problem zu melden, öffne ein **Issue** und hänge `errori.log` an (und `sessioni.log` bei Verbindungsproblemen). Details in `docs/Registri-e-risoluzione-problemi.md`.

Die Dokumentation liegt im Ordner `docs`. Die Lizenzhinweise der Fremdkomponenten stehen in `THIRD-PARTY-NOTICES.txt` und im Fenster «Info und Lizenzen» des Programms.

Erklärter Verwendungszweck: Amateurfunkbetrieb.

## Kompatible Versionen

Server und Client müssen Versionen desselben Protokolls haben:

| Versionen | Protokoll | Kompatibel mit |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | nur 0.1.x |
| 0.2.0 – 0.2.8 | 2 | allen 0.2.x (einige Funktionen erfordern eine Mindestversion auf beiden PCs) |
| 0.3.0 – 0.3.9 | 3 | nur 0.3.x (10-stellige Nummer, fester Server-Code, mehrere Clients am Server, Sendesicherheit, Panadapter; ab 0.3.1 Browserzugriff; ab 0.3.2 automatische Updates) |

Details und automatische Prüfung: [docs/Versioni-compatibili.md](docs/Versioni-compatibili.md).

## Unterstütze das Projekt

IP-TRX-CTRL ist kostenlos. Wenn du es nützlich findest und die Entwicklung unterstützen willst: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem).

## Lizenz

IP-TRX-CTRL ist freie Software, Copyright (C) 2026 Costantino Cerrotta IC8TEM, verbreitet unter der **GNU Affero General Public License Version 3 oder später** (AGPL-3.0-or-later, Datei [`LICENSE`](LICENSE)), ohne jede Gewährleistung. Es ist die GPL 3 mit einer zusätzlichen Klausel für Programme, die über ein Netzwerk genutzt werden: Wer das Programm verändert und andere seine Version über das Netzwerk nutzen lässt (zum Beispiel die Seite «Browserzugriff»), muss ihnen auch den Quellcode anbieten. Ab 0.3.6; Versionen bis 0.3.5 bleiben unter GPL 3.0 oder später. GPL-3-Code aus anderen Projekten (zum Beispiel wfview) kann weiterhin verwendet werden, weil sich die beiden Lizenzen kombinieren lassen. Die Lizenzen der Fremdkomponenten stehen in `THIRD-PARTY-NOTICES.txt`.
