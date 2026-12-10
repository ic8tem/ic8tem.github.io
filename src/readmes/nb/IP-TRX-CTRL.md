<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

Fjernstyring av en HF-radio over internett: toveis lyd med AES-256-kryptering (Opus fra 0.3.6, 8 kHz PCM med tidligere versjoner og nettleseren), CAT-styring med Hamlib eller TCI (også radioens lyd over TCI, uten lydkort eller kabler), PTT (CAT, RTS, DTR, VOX, TCI), keyer med WAV-meldinger i SSB og tekstmakroer i CW, CW-fossefall og -dekoder, VFO B med split, sendeeffekt, tilgang også fra nettleseren på en telefon, et nettbrett eller en PC uten å installere noe (fra 0.3.1), SWR-beskyttelse (varsel og sendesperre), maksimal sendetid, prioritet til den som sitter ved radioen, klienter som bare lytter, radiokontroller (NR, NB, Notch, ATT, forforsterker, AGC, kompressor, squelch, ALC), bånd, trinn og minner, radioens panadapter (Icom via CI-V, SDR via TCI), demping av serverens lydkort. På klienten: digitale programmer (WSJT-X, JTDX, fldigi…) med en lokal rigctld og virtuelle lydkabler, PTT-fotbryter og mekanisk CW-nøkkel på en seriellport, USB- og MIDI-CW-nøkler (VBand, Vail) med iambisk keyer, QSO-logg sendt over UDP til loggprogrammer (GridTracker, JTAlert, Log4OM) og ADIF-eksport. På serveren: flere lyttere samtidig mens én opererer, og nettverkstilkoblede Icom-radioer (IC-7610, IC-9700, IC-705…) uten USB-kabler, som wfview (fra 0.3.6). Fra 0.3.9: CW-dekoding med det nevrale nettverket DeepCW (også under støyen, med automatisk finjustering), CW-fossefall i SkyRoof-stil (VE3NEA) med kontrast og paletter, mindre RAM og ingen CPU sløst på å lete etter ruteren. Fra 0.3.8: kryptert (TLS) forbindelse til MQTT-meglerne, flyktige nøkler for hver økt og en global grense for kodeforsøk. Fra 0.3.7: nevral støyreduksjon (HamNoise) for tale og CW, VOX med knappen ved siden av PTT, talesquelch, notater mellom operatør og lyttere, QSO-opptak, direkte IPv6-forbindelse med PCP, server uten vindu (headless Raspberry Pi, systemd-tjeneste) og WinKeyer-emulering for loggprogrammer. Porter åpnes med UPnP og kontrolleres utenfra, omvendt tilkobling og lyd over UDP når det er mulig.

Ett enkelt program for begge PC-ene: **server** (radioen er koblet hit) og **klient** (operatøren). Rollene velges ved første oppstart og kan byttes.

Versjoner: Windows 10/11 64 og 32 bit og ARM, Windows 7 SP1, 8 og 8.1 (64 og 32 bit), Linux (Debian og avledede, Fedora, openSUSE, Arch, Slackware, Alpine, AppImage for alle), Raspberry Pi 64 og 32 bit, macOS Apple Silicon og Intel.

## Nedlasting

Filene ligger på siden **Releases**; øverst i hver utgivelse står tabellen «Last ned versjonen for ditt system» med en direkte lenke til hver pakke.

| Distribusjon | Fil som skal lastes ned | Oppdaterer seg selv | Merknader |
|---|---|---|---|
| **Windows 64 bit** | `IP-TRX-CTRL-…-win-x64-setup.exe` (portabel: `…-win-x64-portatile.zip`) | ja | Hamlib inkludert; installasjonen tilbyr også den virtuelle lydkabelen VB-CABLE for digitale programmer |
| **Windows 32 bit** | `IP-TRX-CTRL-…-win-x86-setup.exe` (portabel: `…-win-x86-portatile.zip`) | ja | Hamlib inkludert |
| **Windows 7 SP1, 8, 8.1** (64 og 32 bit) | `IP-TRX-CTRL-…-win7-x64-setup.exe` eller `…-win7-x86-setup.exe` (portabel: `…-win7-x64-portatile.zip`, `…-win7-x86-portatile.zip`) | ja | fra 0.3.5, med .NET 6 (den siste som kjører på disse Windows-versjonene); Hamlib inkludert. Pakkene `-win-` krever Windows 10 eller 11 |
| **Windows ARM** (Snapdragon) | `IP-TRX-CTRL-…-win-arm64-setup.exe` (portabel: `…-win-arm64-portatile.zip`) | ja | Hamlib inkludert (x64 rigctld, kjørt av emuleringen i Windows 11) |
| **Debian, Ubuntu, Mint** (x86_64) | `ip-trx-ctrl_…_amd64.deb` | nei, den varsler | `sudo apt install ./<file>.deb` installerer også Hamlib |
| **Fedora, openSUSE, RHEL** | `ip-trx-ctrl-….x86_64.rpm` (eller `.aarch64.rpm`, `.armv7hl.rpm`) | nei, den varsler | `sudo dnf install ./<file>.rpm` eller `sudo zypper install ./<file>.rpm`; Hamlib anbefales (`hamlib`) |
| **Arch, Manjaro, EndeavourOS, Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst` (eller `-aarch64`) | nei, den varsler | `sudo pacman -U ./<file>.pkg.tar.zst` installerer også Hamlib |
| **Slackware** (x86_64 og ARM64) | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz` (eller `-aarch64-`) | nei, den varsler | som root `installpkg <file>.txz` (senere versjoner: `upgradepkg`); Hamlib fra SlackBuilds |
| **Alle Linux** (x86_64 og ARM64) | `IP-TRX-CTRL-…-x86_64.AppImage` (eller `-aarch64`) | ja | én enkelt fil: gjør den kjørbar og start den; Hamlib og ALSA fra systemet |
| **Linux x86_64 portabel** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | ja | pakk ut og kjør; Hamlib fra pakkebehandleren |
| **Linux i686** (32 bit) | — | — | ikke tilgjengelig: .NET 8, som programmet er bygget på, finnes ikke for 32-bits Linux på PC |
| **Alpine Linux** (musl, x86_64 og ARM64) | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz` (eller `-linux-musl-arm64-`) | ja | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi (ARM)** | `ip-trx-ctrl_…_arm64.deb` (Raspberry Pi OS 64 bit) eller `…_armhf.deb` (32 bit) | nei, den varsler | `sudo apt install ./<file>.deb` installerer også Hamlib; for automatiske oppdateringer finnes den portable `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` eller `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | den portable gjør det | Hamlib fra SlackBuilds (`hamlib`) |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`, `ip-trx-ctrl-….armv7hl.rpm` eller `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | den portable gjør det | 32-bits ARM; Hamlib fra pakkebehandleren |
| **FreeBSD amd64** | — | — | ikke tilgjengelig: .NET 8 har ingen offisiell FreeBSD-versjon (bare community-bygg, ikke egnet for et program som styrer en sender) |
| **macOS** | `…-osx-arm64.dmg` (Apple Silicon) eller `…-osx-x64.dmg` (Intel); bare appen: `…-app.zip` | ja, hvis appen ligger i Programmer eller en annen skrivbar mappe | Hamlib med `brew install hamlib`; ved første oppstart høyreklikk på appen › Åpne |

### Installasjon med en pakkebehandler

**macOS — Homebrew** (Apple Silicon og Intel, [ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)):

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget**: `winget install ic8tem.IP-TRX-CTRL` (x64, x86 og ARM64), så snart Microsoft godtar pakken ([forespørsel](https://github.com/microsoft/winget-pkgs/pull/494933)).

## Automatiske oppdateringer

Fra **0.3.2** oppdaterer programmet seg selv. Ved oppstart og deretter hver 6. time sjekker det den siste versjonen publisert her på GitHub; er den nyere, laster det ned pakken for PC-en, kontrollerer størrelsen og SHA-256-fingeravtrykket og starter på nytt i den nye versjonen. Det skjer **bare når ingen økt pågår og ingenting sendes**: er en økt åpen, venter den nye versjonen og installeres så snart økten er ferdig. En server som står på, oppdaterer seg og starter på nytt av seg selv, med de samme innstillingene. Innstillinger, nøkler, paringer og logger røres ikke.

Disse oppdaterer seg selv: Windows-installasjonen og den portable zip-filen, de portable tar.gz-arkivene (Linux, Raspberry Pi, Alpine), AppImage, IP-TRX-CTRL.app på Mac (flyttet til Programmer eller en annen mappe brukeren kan skrive til).

Pakkene til systemets pakkebehandlere oppdaterer seg **ikke** selv: **.deb** (Debian, Ubuntu, Mint, Raspberry Pi OS), **.rpm** (Fedora, openSUSE), **Arch** og **Slackware**. De installeres av root i `/opt` og tilhører pakkebehandleren: programmet viser bare varselet om ny versjon, og du installerer den med samme kommando som første gang. Vil du ha automatiske oppdateringer, bruk AppImage eller den portable tar.gz.

De kan slås av i **Innstillinger › Hovedvindu** (boksen «Automatiske oppdateringer»): varselet blir stående, med knappen «Oppdater nå». 0.3.0 og 0.3.1 oppdaterer seg ikke selv: installer 0.3.2 manuelt én gang, så kommer senere versjoner av seg selv. Nye versjoner av samme protokoll snakker med tidligere versjoner; hvis protokollen en dag endres, tilpasser de to PC-ene seg ved første kontroll (ved oppstart eller innen 6 timer).

Du kan også bruke **nettleseren** uten å installere noe (fra 0.3.1): se [docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md).

## Feil og logger

Programmet skriver feil til `errori.log` og tilkoblingsloggen til `sessioni.log`, i datamappen:

- Windows: `%APPDATA%\IP-TRX-CTRL` (Win+R, skriv inn stien og trykk Enter)
- Linux og Raspberry Pi: `~/.config/IP-TRX-CTRL`
- macOS: `~/.config/IP-TRX-CTRL`

Fra programmet: **Innstillinger › Åpne datamappen**. For å rapportere et problem, åpne en **Issue** og legg ved `errori.log` (og `sessioni.log` ved tilkoblingsproblemer). Detaljer i `docs/Registri-e-risoluzione-problemi.md`.

Dokumentasjonen ligger i mappen `docs`. Lisensmerknadene for tredjepartskomponenter står i `THIRD-PARTY-NOTICES.txt` og i programmets vindu «Om og lisenser».

Erklært bruk: amatørradioaktivitet.

## Kompatible versjoner

Server og klient må ha versjoner av samme protokoll:

| Versjoner | Protokoll | Kompatibel med |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | bare 0.1.x |
| 0.2.0 – 0.2.8 | 2 | alle 0.2.x (noen funksjoner krever en minsteversjon på begge PC-ene) |
| 0.3.0 – 0.3.9 | 3 | bare 0.3.x (10-sifret nummer, fast serverkode, flere klienter på serveren, sendesikkerhet, panadapter; fra 0.3.1 nettlesertilgang; fra 0.3.2 automatiske oppdateringer) |

Detaljer og automatisk kontroll: [docs/Versioni-compatibili.md](docs/Versioni-compatibili.md).

## Støtt prosjektet

IP-TRX-CTRL er gratis. Hvis du synes det er nyttig og vil støtte utviklingen: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem).

## Lisens

IP-TRX-CTRL er fri programvare, Copyright (C) 2026 Costantino Cerrotta IC8TEM, distribuert under **GNU Affero General Public License versjon 3 eller senere** (AGPL-3.0-or-later, filen [`LICENSE`](LICENSE)), uten noen garanti. Det er GPL 3 med én ekstra klausul for programmer som brukes over et nettverk: den som endrer programmet og lar andre bruke sin versjon over nettverket (for eksempel siden «Nettlesertilgang»), må også tilby dem kildekoden. Fra 0.3.6; versjoner til og med 0.3.5 forblir under GPL 3.0 eller senere. GPL 3-kode fra andre prosjekter (for eksempel wfview) kan fortsatt brukes, fordi de to lisensene kan kombineres. Lisensene for tredjepartskomponenter står i `THIRD-PARTY-NOTICES.txt`.
