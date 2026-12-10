<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

Controlul de la distanță al unui transceiver HF prin internet: audio bidirecțional cu criptare AES-256 (Opus de la 0.3.6, PCM 8 kHz cu versiunile anterioare și cu browserul), control CAT cu Hamlib sau TCI (inclusiv audio-ul stației prin TCI, fără plăci de sunet sau cabluri), PTT (CAT, RTS, DTR, VOX, TCI), keyer cu mesaje WAV în SSB și macro-uri text în CW, waterfall și decodor CW, VFO B cu split, puterea de emisie, acces și din browserul unui telefon, tabletă sau PC fără a instala nimic (de la 0.3.1), protecție SWR (avertizare și blocarea emisiei), timp maxim de emisie, prioritate pentru cine se află la stație, clienți doar pentru ascultare, comenzile stației (NR, NB, Notch, ATT, preamplificator, AGC, compresor, squelch, ALC), benzi, pas și memorii, panadapterul stației (Icom prin CI-V, SDR prin TCI), mute pentru plăcile de sunet ale serverului. Pe client: programe digitale (WSJT-X, JTDX, fldigi…) cu un rigctld local și cabluri audio virtuale, pedală PTT și manipulator CW mecanic pe port serial, manipulatoare CW USB și MIDI (VBand, Vail) cu keyer iambic, log de QSO trimis prin UDP către programele de log (GridTracker, JTAlert, Log4OM) și export ADIF. Pe server: mai mulți ascultători în același timp în timp ce unul operează, și stații Icom conectate în rețea (IC-7610, IC-9700, IC-705…) fără cabluri USB, ca wfview (de la 0.3.6). De la 0.3.9: decodare CW cu rețeaua neuronală DeepCW (chiar și sub zgomot, cu acord fin automat), waterfall CW în stilul SkyRoof (VE3NEA) cu contrast și palete, mai puțină RAM și fără CPU irosit căutând routerul. De la 0.3.8: legătură criptată (TLS) către brokerii MQTT, chei efemere pentru fiecare sesiune și o limită globală a încercărilor de cod. De la 0.3.7: reducere neuronală a zgomotului (HamNoise) pentru fonie și CW, VOX cu butonul de lângă PTT, squelch vocal, note între operator și ascultători, înregistrarea QSO-urilor, conexiune IPv6 directă cu PCP, server fără fereastră (Raspberry Pi headless, serviciu systemd) și emularea WinKeyer pentru programele de log. Porturi deschise cu UPnP și verificate din exterior, conexiune inversă și audio prin UDP când este posibil.

Un singur program pentru ambele PC-uri: **server** (aici este conectată stația) și **client** (operatorul). Rolurile se aleg la prima pornire și pot fi inversate.

Versiuni: Windows 10/11 pe 64 și 32 de biți și ARM, Windows 7 SP1, 8 și 8.1 (64 și 32 de biți), Linux (Debian și derivate, Fedora, openSUSE, Arch, Slackware, Alpine, AppImage pentru toate), Raspberry Pi pe 64 și 32 de biți, macOS Apple Silicon și Intel.

## Descărcare

Fișierele se află pe pagina **Releases**; în partea de sus a fiecărei versiuni există tabelul «Descărcați versiunea pentru sistemul vostru» cu un link direct către fiecare pachet.

| Distribuție | Fișier de descărcat | Se actualizează singur | Note |
|---|---|---|---|
| **Windows 64 de biți** | `IP-TRX-CTRL-…-win-x64-setup.exe` (portabil: `…-win-x64-portatile.zip`) | da | Hamlib inclus; programul de instalare oferă și cablul audio virtual VB-CABLE pentru programele digitale |
| **Windows 32 de biți** | `IP-TRX-CTRL-…-win-x86-setup.exe` (portabil: `…-win-x86-portatile.zip`) | da | Hamlib inclus |
| **Windows 7 SP1, 8, 8.1** (64 și 32 de biți) | `IP-TRX-CTRL-…-win7-x64-setup.exe` sau `…-win7-x86-setup.exe` (portabil: `…-win7-x64-portatile.zip`, `…-win7-x86-portatile.zip`) | da | de la 0.3.5, cu .NET 6 (ultimul care rulează pe aceste versiuni de Windows); Hamlib inclus. Pachetele `-win-` necesită Windows 10 sau 11 |
| **Windows ARM** (Snapdragon) | `IP-TRX-CTRL-…-win-arm64-setup.exe` (portabil: `…-win-arm64-portatile.zip`) | da | Hamlib inclus (rigctld x64, rulat prin emularea din Windows 11) |
| **Debian, Ubuntu, Mint** (x86_64) | `ip-trx-ctrl_…_amd64.deb` | nu, anunță | `sudo apt install ./<file>.deb` instalează și Hamlib |
| **Fedora, openSUSE, RHEL** | `ip-trx-ctrl-….x86_64.rpm` (sau `.aarch64.rpm`, `.armv7hl.rpm`) | nu, anunță | `sudo dnf install ./<file>.rpm` sau `sudo zypper install ./<file>.rpm`; Hamlib recomandat (`hamlib`) |
| **Arch, Manjaro, EndeavourOS, Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst` (sau `-aarch64`) | nu, anunță | `sudo pacman -U ./<file>.pkg.tar.zst` instalează și Hamlib |
| **Slackware** (x86_64 și ARM64) | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz` (sau `-aarch64-`) | nu, anunță | ca root `installpkg <file>.txz` (versiunile ulterioare: `upgradepkg`); Hamlib din SlackBuilds |
| **Orice Linux** (x86_64 și ARM64) | `IP-TRX-CTRL-…-x86_64.AppImage` (sau `-aarch64`) | da | un singur fișier: faceți-l executabil și rulați-l; Hamlib și ALSA din sistem |
| **Linux x86_64 portabil** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | da | dezarhivați și rulați; Hamlib din managerul de pachete |
| **Linux i686** (32 de biți) | — | — | indisponibil: .NET 8, pe care este construit programul, nu există pentru Linux pe 32 de biți pe PC |
| **Alpine Linux** (musl, x86_64 și ARM64) | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz` (sau `-linux-musl-arm64-`) | da | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi (ARM)** | `ip-trx-ctrl_…_arm64.deb` (Raspberry Pi OS pe 64 de biți) sau `…_armhf.deb` (32 de biți) | nu, anunță | `sudo apt install ./<file>.deb` instalează și Hamlib; pentru actualizări automate există versiunea portabilă `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` sau `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | cel portabil da | Hamlib din SlackBuilds (`hamlib`) |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`, `ip-trx-ctrl-….armv7hl.rpm` sau `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | cel portabil da | ARM pe 32 de biți; Hamlib din managerul de pachete |
| **FreeBSD amd64** | — | — | indisponibil: .NET 8 nu are o versiune oficială pentru FreeBSD (doar compilări ale comunității, nepotrivite pentru un program care controlează un emițător) |
| **macOS** | `…-osx-arm64.dmg` (Apple Silicon) sau `…-osx-x64.dmg` (Intel); doar aplicația: `…-app.zip` | da, dacă aplicația este în Applications sau în alt folder cu drept de scriere | Hamlib cu `brew install hamlib`; la prima pornire clic dreapta pe aplicație › Open |

### Instalare cu un manager de pachete

**macOS — Homebrew** (Apple Silicon și Intel, [ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)):

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget**: `winget install ic8tem.IP-TRX-CTRL` (x64, x86 și ARM64), de îndată ce Microsoft acceptă pachetul ([cerere](https://github.com/microsoft/winget-pkgs/pull/494933)).

## Actualizări automate

De la **0.3.2** programul se actualizează singur. La pornire și apoi la fiecare 6 ore verifică ultima versiune publicată aici pe GitHub; dacă este mai nouă, descarcă pachetul pentru PC, îi verifică dimensiunea și amprenta SHA-256 și repornește în noua versiune. Face acest lucru **doar când nu rulează nicio sesiune și nu se emite nimic**: dacă o sesiune este deschisă, noua versiune așteaptă și se instalează imediat ce aceasta se încheie. Un server lăsat pornit se actualizează și repornește singur, cu aceleași setări. Setările, cheile, asocierile și logurile nu sunt atinse.

Se actualizează singure: programul de instalare și zip-ul portabil pentru Windows, arhivele tar.gz portabile (Linux, Raspberry Pi, Alpine), AppImage, IP-TRX-CTRL.app pe Mac (mutat în Applications sau în alt folder în care utilizatorul poate scrie).

Pachetele managerilor de pachete de sistem **nu** se actualizează singure: **.deb** (Debian, Ubuntu, Mint, Raspberry Pi OS), **.rpm** (Fedora, openSUSE), **Arch** și **Slackware**. Sunt instalate de root în `/opt` și aparțin managerului de pachete: programul afișează doar anunțul de versiune nouă, iar voi o instalați cu aceeași comandă ca prima dată. Dacă doriți actualizări automate, folosiți AppImage sau tar.gz-ul portabil.

Pot fi dezactivate din **Setări › Fereastra principală** (caseta «Actualizări automate»): anunțul rămâne, cu butonul «Actualizează acum». 0.3.0 și 0.3.1 nu se actualizează singure: instalați 0.3.2 manual o dată, iar versiunile ulterioare sosesc singure. Versiunile noi ale aceluiași protocol comunică cu cele anterioare; dacă într-o zi protocolul se schimbă, cele două PC-uri se aliniază la prima verificare (la pornire sau în cel mult 6 ore).

Puteți folosi și **browserul** fără a instala nimic (de la 0.3.1): vedeți [docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md).

## Erori și loguri

Programul scrie erorile în `errori.log` și jurnalul conexiunilor în `sessioni.log`, în folderul de date:

- Windows: `%APPDATA%\IP-TRX-CTRL` (Win+R, tastați calea și apăsați Enter)
- Linux și Raspberry Pi: `~/.config/IP-TRX-CTRL`
- macOS: `~/.config/IP-TRX-CTRL`

Din program: **Setări › Deschide folderul de date**. Pentru a raporta o problemă deschideți un **Issue** și atașați `errori.log` (și `sessioni.log` pentru problemele de conexiune). Detalii în `docs/Registri-e-risoluzione-problemi.md`.

Documentația se află în folderul `docs`. Notele de licență ale componentelor terțe sunt în `THIRD-PARTY-NOTICES.txt` și în fereastra «Despre și licențe» a programului.

Utilizare declarată: activitate de radioamator.

## Versiuni compatibile

Serverul și clientul trebuie să aibă versiuni ale aceluiași protocol:

| Versiuni | Protocol | Compatibil cu |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | doar 0.1.x |
| 0.2.0 – 0.2.8 | 2 | toate 0.2.x (unele funcții necesită o versiune minimă pe ambele PC-uri) |
| 0.3.0 – 0.3.9 | 3 | doar 0.3.x (număr de 10 cifre, cod de server fix, mai mulți clienți pe server, siguranța emisiei, panadapter; de la 0.3.1 acces din browser; de la 0.3.2 actualizări automate) |

Detalii și verificare automată: [docs/Versioni-compatibili.md](docs/Versioni-compatibili.md).

## Susțineți proiectul

IP-TRX-CTRL este gratuit. Dacă vi se pare util și doriți să-i susțineți dezvoltarea: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem).

## Licență

IP-TRX-CTRL este software liber, Copyright (C) 2026 Costantino Cerrotta IC8TEM, distribuit sub **GNU Affero General Public License versiunea 3 sau ulterioară** (AGPL-3.0-or-later, fișierul [`LICENSE`](LICENSE)), fără nicio garanție. Este GPL 3 cu o clauză în plus pentru programele folosite prin rețea: cine modifică programul și permite altora să folosească versiunea sa prin rețea (de exemplu pagina «Acces din browser») trebuie să le ofere și codul sursă. De la 0.3.6; versiunile până la 0.3.5 rămân sub GPL 3.0 sau ulterioară. Codul GPL 3 din alte proiecte (de exemplu wfview) poate fi folosit în continuare, deoarece cele două licențe pot fi combinate. Licențele componentelor terțe sunt în `THIRD-PARTY-NOTICES.txt`.
