<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

Afstandsbediening van een HF-transceiver via internet: audio in twee richtingen met AES-256-versleuteling (Opus vanaf 0.3.6, 8 kHz PCM bij eerdere versies en in de browser), CAT-besturing met Hamlib of TCI (ook de audio van de transceiver via TCI, zonder geluidskaarten of kabels), PTT (CAT, RTS, DTR, VOX, TCI), keyer met WAV-berichten in SSB en tekstmacro's in CW, CW-waterval en -decoder, VFO B met split, zendvermogen, toegang ook via de browser van een telefoon, tablet of pc zonder iets te installeren (vanaf 0.3.1), SWR-beveiliging (waarschuwing en zendblokkering), maximale zendtijd, voorrang voor wie bij de transceiver zit, clients die alleen luisteren, transceiverbediening (NR, NB, Notch, ATT, voorversterker, AGC, compressor, squelch, ALC), banden, stapgrootte en geheugens, de panadapter van de transceiver (Icom via CI-V, SDR via TCI), dempen van de geluidskaarten van de server. Op de client: digitale programma's (WSJT-X, JTDX, fldigi…) met een lokale rigctld en virtuele audiokabels, PTT-voetschakelaar en mechanische CW-seinsleutel op een seriële poort, USB- en MIDI-CW-sleutels (VBand, Vail) met een iambische keyer, QSO-log via UDP naar logprogramma's (GridTracker, JTAlert, Log4OM) en ADIF-export. Op de server: meerdere luisteraars tegelijk terwijl één operator werkt, en Icom-transceivers met netwerkaansluiting (IC-7610, IC-9700, IC-705…) zonder USB-kabels, zoals wfview (vanaf 0.3.6). Vanaf 0.3.9: CW-decodering met het neurale netwerk DeepCW (ook onder de ruis, met automatische fijnafstemming), CW-waterval in SkyRoof-stijl (VE3NEA) met contrast en paletten, minder RAM en geen CPU verspild aan het zoeken naar de router. Vanaf 0.3.8: versleutelde (TLS) verbinding met de MQTT-brokers, tijdelijke sleutels voor elke sessie en een globale limiet op codepogingen. Vanaf 0.3.7: neurale ruisonderdrukking (HamNoise) voor spraak en CW, VOX met de knop naast PTT, spraaksquelch, notities tussen operator en luisteraars, QSO-opname, directe IPv6-verbinding met PCP, server zonder venster (headless Raspberry Pi, systemd-service) en WinKeyer-emulatie voor logprogramma's. Poorten geopend met UPnP en van buitenaf gecontroleerd, omgekeerde verbinding en audio via UDP waar mogelijk.

Eén programma voor beide pc's: **server** (hier is de transceiver aangesloten) en **client** (de operator). De rollen worden bij de eerste start gekozen en kunnen worden omgewisseld.

Versies: Windows 10/11 64 en 32 bit en ARM, Windows 7 SP1, 8 en 8.1 (64 en 32 bit), Linux (Debian en afgeleiden, Fedora, openSUSE, Arch, Slackware, Alpine, AppImage voor alle), Raspberry Pi 64 en 32 bit, macOS Apple Silicon en Intel.

## Download

De bestanden staan op de pagina **Releases**; bovenaan elke release staat de tabel «Download de versie voor uw systeem» met een directe link naar elk pakket.

| Distributie | Te downloaden bestand | Werkt zichzelf bij | Opmerkingen |
|---|---|---|---|
| **Windows 64 bit** | `IP-TRX-CTRL-…-win-x64-setup.exe` (draagbaar: `…-win-x64-portatile.zip`) | ja | Hamlib inbegrepen; de setup biedt ook de virtuele audiokabel VB-CABLE aan voor digitale programma's |
| **Windows 32 bit** | `IP-TRX-CTRL-…-win-x86-setup.exe` (draagbaar: `…-win-x86-portatile.zip`) | ja | Hamlib inbegrepen |
| **Windows 7 SP1, 8, 8.1** (64 en 32 bit) | `IP-TRX-CTRL-…-win7-x64-setup.exe` of `…-win7-x86-setup.exe` (draagbaar: `…-win7-x64-portatile.zip`, `…-win7-x86-portatile.zip`) | ja | vanaf 0.3.5, met .NET 6 (de laatste die op deze Windows-versies draait); Hamlib inbegrepen. De `-win-`-pakketten vereisen Windows 10 of 11 |
| **Windows ARM** (Snapdragon) | `IP-TRX-CTRL-…-win-arm64-setup.exe` (draagbaar: `…-win-arm64-portatile.zip`) | ja | Hamlib inbegrepen (x64-rigctld, uitgevoerd via de emulatie van Windows 11) |
| **Debian, Ubuntu, Mint** (x86_64) | `ip-trx-ctrl_…_amd64.deb` | nee, geeft een melding | `sudo apt install ./<file>.deb` installeert ook Hamlib |
| **Fedora, openSUSE, RHEL** | `ip-trx-ctrl-….x86_64.rpm` (of `.aarch64.rpm`, `.armv7hl.rpm`) | nee, geeft een melding | `sudo dnf install ./<file>.rpm` of `sudo zypper install ./<file>.rpm`; Hamlib aanbevolen (`hamlib`) |
| **Arch, Manjaro, EndeavourOS, Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst` (of `-aarch64`) | nee, geeft een melding | `sudo pacman -U ./<file>.pkg.tar.zst` installeert ook Hamlib |
| **Slackware** (x86_64 en ARM64) | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz` (of `-aarch64-`) | nee, geeft een melding | als root `installpkg <file>.txz` (latere versies: `upgradepkg`); Hamlib uit SlackBuilds |
| **Elke Linux** (x86_64 en ARM64) | `IP-TRX-CTRL-…-x86_64.AppImage` (of `-aarch64`) | ja | één enkel bestand: maak het uitvoerbaar en start het; Hamlib en ALSA van het systeem |
| **Linux x86_64 draagbaar** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | ja | uitpakken en starten; Hamlib via de pakketbeheerder |
| **Linux i686** (32 bit) | — | — | niet beschikbaar: .NET 8, waarop het programma is gebouwd, bestaat niet voor 32-bit Linux op pc's |
| **Alpine Linux** (musl, x86_64 en ARM64) | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz` (of `-linux-musl-arm64-`) | ja | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi (ARM)** | `ip-trx-ctrl_…_arm64.deb` (Raspberry Pi OS 64 bit) of `…_armhf.deb` (32 bit) | nee, geeft een melding | `sudo apt install ./<file>.deb` installeert ook Hamlib; voor automatische updates is er de draagbare `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` of `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | de draagbare wel | Hamlib uit SlackBuilds (`hamlib`) |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`, `ip-trx-ctrl-….armv7hl.rpm` of `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | de draagbare wel | 32-bit ARM; Hamlib via de pakketbeheerder |
| **FreeBSD amd64** | — | — | niet beschikbaar: .NET 8 heeft geen officiële FreeBSD-versie (alleen community-builds, niet geschikt voor een programma dat een zender bestuurt) |
| **macOS** | `…-osx-arm64.dmg` (Apple Silicon) of `…-osx-x64.dmg` (Intel); alleen de app: `…-app.zip` | ja, als de app in Programma's of een andere map met schrijfrechten staat | Hamlib met `brew install hamlib`; bij de eerste start rechtsklik op de app › Open |

### Installeren met een pakketbeheerder

**macOS — Homebrew** (Apple Silicon en Intel, [ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)):

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget**: `winget install ic8tem.IP-TRX-CTRL` (x64, x86 en ARM64), zodra Microsoft het pakket accepteert ([aanvraag](https://github.com/microsoft/winget-pkgs/pull/494933)).

## Automatische updates

Vanaf **0.3.2** werkt het programma zichzelf bij. Bij het opstarten en daarna elke 6 uur controleert het de nieuwste versie die hier op GitHub is gepubliceerd; is die nieuwer, dan downloadt het het pakket voor de pc, controleert het de grootte en de SHA-256-vingerafdruk en herstart het in de nieuwe versie. Dat gebeurt **alleen als er geen sessie loopt en er niet wordt uitgezonden**: als er een sessie open is, wacht de nieuwe versie en wordt ze geïnstalleerd zodra de sessie eindigt. Een server die aan blijft staan, werkt zichzelf bij en herstart vanzelf, met dezelfde instellingen. Instellingen, sleutels, koppelingen en logbestanden blijven onaangeroerd.

Deze werken zichzelf bij: het Windows-installatieprogramma en de draagbare zip, de draagbare tar.gz-archieven (Linux, Raspberry Pi, Alpine), de AppImage, IP-TRX-CTRL.app op de Mac (verplaatst naar Programma's of een andere map waarin de gebruiker kan schrijven).

De pakketten van de systeempakketbeheerders werken zichzelf **niet** bij: **.deb** (Debian, Ubuntu, Mint, Raspberry Pi OS), **.rpm** (Fedora, openSUSE), **Arch** en **Slackware**. Ze worden door root in `/opt` geïnstalleerd en horen bij de pakketbeheerder: het programma toont alleen de melding van de nieuwe versie, en u installeert die met hetzelfde commando als de eerste keer. Wilt u automatische updates, gebruik dan de AppImage of de draagbare tar.gz.

Ze kunnen worden uitgeschakeld in **Instellingen › Hoofdvenster** (vakje «Automatische updates»): de melding blijft, met de knop «Nu bijwerken». 0.3.0 en 0.3.1 werken zichzelf niet bij: installeer eenmalig 0.3.2 met de hand, daarna komen latere versies vanzelf. Nieuwe versies van hetzelfde protocol communiceren met eerdere; als het protocol ooit verandert, stemmen de twee pc's zich bij de eerste controle op elkaar af (bij het opstarten of binnen 6 uur).

U kunt ook de **browser** gebruiken zonder iets te installeren (vanaf 0.3.1): zie [docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md).

## Fouten en logbestanden

Het programma schrijft fouten naar `errori.log` en het verbindingslog naar `sessioni.log`, in de gegevensmap:

- Windows: `%APPDATA%\IP-TRX-CTRL` (Win+R, typ het pad en druk op Enter)
- Linux en Raspberry Pi: `~/.config/IP-TRX-CTRL`
- macOS: `~/.config/IP-TRX-CTRL`

Vanuit het programma: **Instellingen › Gegevensmap openen**. Om een probleem te melden, opent u een **Issue** en voegt u `errori.log` toe (en `sessioni.log` bij verbindingsproblemen). Details in `docs/Registri-e-risoluzione-problemi.md`.

De documentatie staat in de map `docs`. De licentie-informatie van componenten van derden staat in `THIRD-PARTY-NOTICES.txt` en in het venster «Over en licenties» van het programma.

Opgegeven gebruik: amateurradioactiviteit.

## Compatibele versies

Server en client moeten versies van hetzelfde protocol hebben:

| Versies | Protocol | Compatibel met |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | alleen 0.1.x |
| 0.2.0 – 0.2.8 | 2 | alle 0.2.x (sommige functies vereisen een minimale versie op beide pc's) |
| 0.3.0 – 0.3.9 | 3 | alleen 0.3.x (getal van 10 cijfers, vaste servercode, meerdere clients op de server, zendbeveiliging, panadapter; vanaf 0.3.1 toegang via de browser; vanaf 0.3.2 automatische updates) |

Details en automatische controle: [docs/Versioni-compatibili.md](docs/Versioni-compatibili.md).

## Steun het project

IP-TRX-CTRL is gratis. Als u het nuttig vindt en de ontwikkeling wilt steunen: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem).

## Licentie

IP-TRX-CTRL is vrije software, Copyright (C) 2026 Costantino Cerrotta IC8TEM, verspreid onder de **GNU Affero General Public License versie 3 of later** (AGPL-3.0-or-later, bestand [`LICENSE`](LICENSE)), zonder enige garantie. Het is de GPL 3 met een extra clausule voor programma's die via een netwerk worden gebruikt: wie het programma wijzigt en anderen zijn versie via het netwerk laat gebruiken (bijvoorbeeld de pagina «Toegang via de browser»), moet hun ook de broncode aanbieden. Vanaf 0.3.6; versies tot en met 0.3.5 blijven onder GPL 3.0 of later. GPL 3-code uit andere projecten (bijvoorbeeld wfview) kan nog steeds worden gebruikt, omdat de twee licenties gecombineerd kunnen worden. De licenties van componenten van derden staan in `THIRD-PARTY-NOTICES.txt`.
