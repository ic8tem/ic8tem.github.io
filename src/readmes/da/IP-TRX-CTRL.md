<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

Fjernstyring af en HF-radio over internettet: tovejs-lyd med AES-256-kryptering (Opus fra 0.3.6, 8 kHz PCM med tidligere versioner og browseren), CAT-styring med Hamlib eller TCI (også radioens lyd over TCI, uden lydkort eller kabler), PTT (CAT, RTS, DTR, VOX, TCI), keyer med WAV-meddelelser i SSB og tekstmakroer i CW, CW-vandfald og -dekoder, VFO B med split, sendeeffekt, adgang også fra browseren på en telefon, tablet eller pc uden at installere noget (fra 0.3.1), SWR-beskyttelse (advarsel og sendespærre), maksimal sendetid, prioritet til den, der sidder ved radioen, klienter der kun lytter, radiokontroller (NR, NB, Notch, ATT, forforstærker, AGC, kompressor, squelch, ALC), bånd, trin og hukommelser, radioens panadapter (Icom via CI-V, SDR via TCI), lydløs for serverens lydkort. På klienten: digitale programmer (WSJT-X, JTDX, fldigi…) med en lokal rigctld og virtuelle lydkabler, PTT-fodkontakt og mekanisk CW-nøgle på en seriel port, USB- og MIDI-CW-nøgler (VBand, Vail) med en iambisk keyer, QSO-log sendt over UDP til logprogrammer (GridTracker, JTAlert, Log4OM) og ADIF-eksport. På serveren: flere lyttere samtidig, mens én betjener, og netværkstilsluttede Icom-radioer (IC-7610, IC-9700, IC-705…) uden USB-kabler, ligesom wfview (fra 0.3.6). Fra 0.3.9: CW-dekodning med det neurale netværk DeepCW (også under støjen, med automatisk finindstilling), CW-vandfald i SkyRoof-stil (VE3NEA) med kontrast og paletter, mindre RAM og ingen CPU spildt på at lede efter routeren. Fra 0.3.8: krypteret (TLS) forbindelse til MQTT-brokerne, flygtige nøgler for hver session og en global grænse for kodeforsøg. Fra 0.3.7: neural støjreduktion (HamNoise) for tale og CW, VOX med knappen ved siden af PTT, tale-squelch, noter mellem operatør og lyttere, QSO-optagelse, direkte IPv6-forbindelse med PCP, server uden vindue (headless Raspberry Pi, systemd-tjeneste) og WinKeyer-emulering til logprogrammer. Porte åbnet med UPnP og kontrolleret udefra, omvendt forbindelse og lyd over UDP når muligt.

Ét enkelt program til begge pc'er: **server** (radioen er tilsluttet her) og **klient** (operatøren). Rollerne vælges ved første start og kan byttes om.

Versioner: Windows 10/11 64 og 32 bit og ARM, Windows 7 SP1, 8 og 8.1 (64 og 32 bit), Linux (Debian og afledte, Fedora, openSUSE, Arch, Slackware, Alpine, AppImage til alle), Raspberry Pi 64 og 32 bit, macOS Apple Silicon og Intel.

## Download

Filerne ligger på siden **Releases**; øverst i hver udgivelse er der tabellen «Download versionen til dit system» med et direkte link til hver pakke.

| Distribution | Fil der skal downloades | Opdaterer sig selv | Bemærkninger |
|---|---|---|---|
| **Windows 64 bit** | `IP-TRX-CTRL-…-win-x64-setup.exe` (portabel: `…-win-x64-portatile.zip`) | ja | Hamlib inkluderet; installationen tilbyder også det virtuelle lydkabel VB-CABLE til digitale programmer |
| **Windows 32 bit** | `IP-TRX-CTRL-…-win-x86-setup.exe` (portabel: `…-win-x86-portatile.zip`) | ja | Hamlib inkluderet |
| **Windows 7 SP1, 8, 8.1** (64 og 32 bit) | `IP-TRX-CTRL-…-win7-x64-setup.exe` eller `…-win7-x86-setup.exe` (portabel: `…-win7-x64-portatile.zip`, `…-win7-x86-portatile.zip`) | ja | fra 0.3.5, med .NET 6 (den sidste, der kører på disse Windows-versioner); Hamlib inkluderet. Pakkerne `-win-` kræver Windows 10 eller 11 |
| **Windows ARM** (Snapdragon) | `IP-TRX-CTRL-…-win-arm64-setup.exe` (portabel: `…-win-arm64-portatile.zip`) | ja | Hamlib inkluderet (x64 rigctld, køres af Windows 11-emulering) |
| **Debian, Ubuntu, Mint** (x86_64) | `ip-trx-ctrl_…_amd64.deb` | nej, den giver besked | `sudo apt install ./<file>.deb` installerer også Hamlib |
| **Fedora, openSUSE, RHEL** | `ip-trx-ctrl-….x86_64.rpm` (eller `.aarch64.rpm`, `.armv7hl.rpm`) | nej, den giver besked | `sudo dnf install ./<file>.rpm` eller `sudo zypper install ./<file>.rpm`; Hamlib anbefales (`hamlib`) |
| **Arch, Manjaro, EndeavourOS, Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst` (eller `-aarch64`) | nej, den giver besked | `sudo pacman -U ./<file>.pkg.tar.zst` installerer også Hamlib |
| **Slackware** (x86_64 og ARM64) | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz` (eller `-aarch64-`) | nej, den giver besked | som root `installpkg <file>.txz` (senere versioner: `upgradepkg`); Hamlib fra SlackBuilds |
| **Enhver Linux** (x86_64 og ARM64) | `IP-TRX-CTRL-…-x86_64.AppImage` (eller `-aarch64`) | ja | én enkelt fil: gør den eksekverbar og kør den; Hamlib og ALSA fra systemet |
| **Linux x86_64 portabel** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | ja | pak ud og kør; Hamlib fra pakkehåndteringen |
| **Linux i686** (32 bit) | — | — | ikke tilgængelig: .NET 8, som programmet er bygget på, findes ikke til 32-bit Linux på pc'er |
| **Alpine Linux** (musl, x86_64 og ARM64) | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz` (eller `-linux-musl-arm64-`) | ja | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi (ARM)** | `ip-trx-ctrl_…_arm64.deb` (Raspberry Pi OS 64 bit) eller `…_armhf.deb` (32 bit) | nej, den giver besked | `sudo apt install ./<file>.deb` installerer også Hamlib; til automatiske opdateringer findes den portable `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` eller `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | den portable gør | Hamlib fra SlackBuilds (`hamlib`) |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`, `ip-trx-ctrl-….armv7hl.rpm` eller `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | den portable gør | 32-bit ARM; Hamlib fra pakkehåndteringen |
| **FreeBSD amd64** | — | — | ikke tilgængelig: .NET 8 har ingen officiel FreeBSD-version (kun community-builds, ikke egnede til et program, der styrer en sender) |
| **macOS** | `…-osx-arm64.dmg` (Apple Silicon) eller `…-osx-x64.dmg` (Intel); kun app: `…-app.zip` | ja, hvis appen ligger i Programmer eller en anden mappe med skriveadgang | Hamlib med `brew install hamlib`; ved første start højreklik på appen › Åbn |

### Installation med en pakkehåndtering

**macOS — Homebrew** (Apple Silicon og Intel, [ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)):

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget**: `winget install ic8tem.IP-TRX-CTRL` (x64, x86 og ARM64), så snart Microsoft accepterer pakken ([anmodning](https://github.com/microsoft/winget-pkgs/pull/494933)).

## Automatiske opdateringer

Fra **0.3.2** opdaterer programmet sig selv. Ved opstart og derefter hver 6. time kontrollerer det den seneste version, der er udgivet her på GitHub; hvis den er nyere, downloader det pakken til pc'en, kontrollerer dens størrelse og SHA-256-fingeraftryk og genstarter i den nye version. Det sker **kun når ingen session kører, og intet sendes**: hvis en session er åben, venter den nye version og installeres, så snart den slutter. En server, der står tændt, opdaterer og genstarter af sig selv med de samme indstillinger. Indstillinger, nøgler, parringer og logfiler røres ikke.

Disse opdaterer sig selv: Windows-installationsprogrammet og den portable zip, de portable tar.gz-arkiver (Linux, Raspberry Pi, Alpine), AppImage, IP-TRX-CTRL.app på Mac (flyttet til Programmer eller en anden mappe, som brugeren kan skrive i).

Systemets pakkehåndteringers pakker opdaterer **ikke** sig selv: **.deb** (Debian, Ubuntu, Mint, Raspberry Pi OS), **.rpm** (Fedora, openSUSE), **Arch** og **Slackware**. De installeres af root i `/opt` og tilhører pakkehåndteringen: programmet viser kun meddelelsen om ny version, og du installerer den med samme kommando som første gang. Hvis du ønsker automatiske opdateringer, så brug AppImage eller den portable tar.gz.

De kan slås fra under **Indstillinger › Hovedvindue** (feltet «Automatiske opdateringer»): meddelelsen bliver, med knappen «Opdatér nu». 0.3.0 og 0.3.1 opdaterer ikke sig selv: installér 0.3.2 manuelt én gang, så kommer senere versioner af sig selv. Nye versioner af samme protokol taler med tidligere; hvis protokollen en dag ændres, tilpasser de to pc'er sig ved første kontrol (ved opstart eller inden for 6 timer).

Du kan også bruge **browseren** uden at installere noget (fra 0.3.1): se [docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md).

## Fejl og logfiler

Programmet skriver fejl til `errori.log` og forbindelsesloggen til `sessioni.log`, i datamappen:

- Windows: `%APPDATA%\IP-TRX-CTRL` (Win+R, skriv stien og tryk Enter)
- Linux og Raspberry Pi: `~/.config/IP-TRX-CTRL`
- macOS: `~/.config/IP-TRX-CTRL`

Fra programmet: **Indstillinger › Åbn datamappe**. For at rapportere et problem skal du åbne et **Issue** og vedhæfte `errori.log` (og `sessioni.log` ved forbindelsesproblemer). Detaljer i `docs/Registri-e-risoluzione-problemi.md`.

Dokumentationen ligger i mappen `docs`. Licensnoterne for tredjepartskomponenter findes i `THIRD-PARTY-NOTICES.txt` og i programmets vindue «Om og licenser».

Erklæret anvendelse: radioamatøraktivitet.

## Kompatible versioner

Server og klient skal have versioner af samme protokol:

| Versioner | Protokol | Kompatibel med |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | kun 0.1.x |
| 0.2.0 – 0.2.8 | 2 | alle 0.2.x (nogle funktioner kræver en minimumsversion på begge pc'er) |
| 0.3.0 – 0.3.9 | 3 | kun 0.3.x (10-cifret nummer, fast serverkode, flere klienter på serveren, sendesikkerhed, panadapter; fra 0.3.1 browseradgang; fra 0.3.2 automatiske opdateringer) |

Detaljer og automatisk kontrol: [docs/Versioni-compatibili.md](docs/Versioni-compatibili.md).

## Støt projektet

IP-TRX-CTRL er gratis. Hvis du finder det nyttigt og vil støtte udviklingen: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem).

## Licens

IP-TRX-CTRL er fri software, Copyright (C) 2026 Costantino Cerrotta IC8TEM, distribueret under **GNU Affero General Public License version 3 eller senere** (AGPL-3.0-or-later, filen [`LICENSE`](LICENSE)), uden nogen form for garanti. Det er GPL 3 med en ekstra klausul for programmer, der bruges over et netværk: den, der ændrer programmet og lader andre bruge sin version over netværket (for eksempel siden «Browseradgang»), skal også tilbyde dem kildekoden. Fra 0.3.6; versioner til og med 0.3.5 forbliver under GPL 3.0 eller senere. GPL 3-kode fra andre projekter (for eksempel wfview) kan stadig bruges, fordi de to licenser kan kombineres. Licenserne for tredjepartskomponenter findes i `THIRD-PARTY-NOTICES.txt`.
