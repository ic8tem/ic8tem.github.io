<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

Fjärrstyrning av en HF-radio över internet: ljud i båda riktningarna med AES-256-kryptering (Opus från 0.3.6, 8 kHz PCM med tidigare versioner och webbläsaren), CAT-styrning med Hamlib eller TCI (även radions ljud via TCI, utan ljudkort eller kablar), PTT (CAT, RTS, DTR, VOX, TCI), keyer med WAV-meddelanden i SSB och textmakron i CW, CW-vattenfall och avkodare, VFO B med split, sändareffekt, åtkomst även från webbläsaren i en telefon, surfplatta eller PC utan att installera något (från 0.3.1), SWR-skydd (varning och sändspärr), maximal sändningstid, företräde för den som sitter vid radion, klienter som bara lyssnar, radioreglage (NR, NB, Notch, ATT, förförstärkare, AGC, kompressor, squelch, ALC), band, steg och minnen, radions panadapter (Icom via CI-V, SDR via TCI), tystning av serverns ljudkort. På klienten: digitala program (WSJT-X, JTDX, fldigi…) med en lokal rigctld och virtuella ljudkablar, fotpedal för PTT och mekanisk CW-nyckel på en serieport, USB- och MIDI-CW-nycklar (VBand, Vail) med en jambisk keyer, QSO-logg skickad via UDP till loggprogram (GridTracker, JTAlert, Log4OM) och ADIF-export. På servern: flera lyssnare samtidigt medan en kör, och nätverksanslutna Icom-radioapparater (IC-7610, IC-9700, IC-705…) utan USB-kablar, som wfview (från 0.3.6). Från 0.3.9: CW-avkodning med det neurala nätverket DeepCW (även under brusnivån, med automatisk finavstämning), CW-vattenfall i SkyRoof-stil (VE3NEA) med kontrast och paletter, mindre RAM och ingen CPU slösad på att leta efter routern. Från 0.3.8: krypterad (TLS) förbindelse till MQTT-mäklarna, tillfälliga nycklar för varje session och en global gräns för kodförsök. Från 0.3.7: neural brusreducering (HamNoise) för tal och CW, VOX med knappen bredvid PTT, talsquelch, anteckningar mellan operatör och lyssnare, QSO-inspelning, direkt IPv6-anslutning med PCP, server utan fönster (headless Raspberry Pi, systemd-tjänst) och WinKeyer-emulering för loggprogram. Portar öppnas med UPnP och kontrolleras utifrån, omvänd anslutning och ljud via UDP när det är möjligt.

Ett enda program för båda datorerna: **server** (radion är ansluten här) och **klient** (operatören). Rollerna väljs vid första starten och kan bytas.

Versioner: Windows 10/11 64 och 32 bit och ARM, Windows 7 SP1, 8 och 8.1 (64 och 32 bit), Linux (Debian och derivat, Fedora, openSUSE, Arch, Slackware, Alpine, AppImage för alla), Raspberry Pi 64 och 32 bit, macOS Apple Silicon och Intel.

## Nedladdning

Filerna finns på sidan **Releases**; högst upp i varje release finns tabellen «Ladda ner versionen för ditt system» med en direktlänk till varje paket.

| Distribution | Fil att ladda ner | Uppdaterar sig själv | Anteckningar |
|---|---|---|---|
| **Windows 64 bit** | `IP-TRX-CTRL-…-win-x64-setup.exe` (portabel: `…-win-x64-portatile.zip`) | ja | Hamlib ingår; installationen erbjuder också den virtuella ljudkabeln VB-CABLE för digitala program |
| **Windows 32 bit** | `IP-TRX-CTRL-…-win-x86-setup.exe` (portabel: `…-win-x86-portatile.zip`) | ja | Hamlib ingår |
| **Windows 7 SP1, 8, 8.1** (64 och 32 bit) | `IP-TRX-CTRL-…-win7-x64-setup.exe` eller `…-win7-x86-setup.exe` (portabel: `…-win7-x64-portatile.zip`, `…-win7-x86-portatile.zip`) | ja | från 0.3.5, med .NET 6 (den sista som körs på dessa Windows-versioner); Hamlib ingår. Paketen `-win-` kräver Windows 10 eller 11 |
| **Windows ARM** (Snapdragon) | `IP-TRX-CTRL-…-win-arm64-setup.exe` (portabel: `…-win-arm64-portatile.zip`) | ja | Hamlib ingår (x64 rigctld, körs via emuleringen i Windows 11) |
| **Debian, Ubuntu, Mint** (x86_64) | `ip-trx-ctrl_…_amd64.deb` | nej, den meddelar | `sudo apt install ./<file>.deb` installerar även Hamlib |
| **Fedora, openSUSE, RHEL** | `ip-trx-ctrl-….x86_64.rpm` (eller `.aarch64.rpm`, `.armv7hl.rpm`) | nej, den meddelar | `sudo dnf install ./<file>.rpm` eller `sudo zypper install ./<file>.rpm`; Hamlib rekommenderas (`hamlib`) |
| **Arch, Manjaro, EndeavourOS, Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst` (eller `-aarch64`) | nej, den meddelar | `sudo pacman -U ./<file>.pkg.tar.zst` installerar även Hamlib |
| **Slackware** (x86_64 och ARM64) | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz` (eller `-aarch64-`) | nej, den meddelar | som root `installpkg <file>.txz` (senare versioner: `upgradepkg`); Hamlib från SlackBuilds |
| **Valfri Linux** (x86_64 och ARM64) | `IP-TRX-CTRL-…-x86_64.AppImage` (eller `-aarch64`) | ja | en enda fil: gör den körbar och kör den; Hamlib och ALSA från systemet |
| **Linux x86_64 portabel** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | ja | packa upp och kör; Hamlib från pakethanteraren |
| **Linux i686** (32 bit) | — | — | inte tillgänglig: .NET 8, som programmet bygger på, finns inte för 32-bitars Linux på PC |
| **Alpine Linux** (musl, x86_64 och ARM64) | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz` (eller `-linux-musl-arm64-`) | ja | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi (ARM)** | `ip-trx-ctrl_…_arm64.deb` (Raspberry Pi OS 64 bit) eller `…_armhf.deb` (32 bit) | nej, den meddelar | `sudo apt install ./<file>.deb` installerar även Hamlib; för automatiska uppdateringar finns den portabla `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` eller `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | den portabla gör det | Hamlib från SlackBuilds (`hamlib`) |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`, `ip-trx-ctrl-….armv7hl.rpm` eller `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | den portabla gör det | 32-bitars ARM; Hamlib från pakethanteraren |
| **FreeBSD amd64** | — | — | inte tillgänglig: .NET 8 har ingen officiell FreeBSD-version (bara community-byggen, inte lämpliga för ett program som styr en sändare) |
| **macOS** | `…-osx-arm64.dmg` (Apple Silicon) eller `…-osx-x64.dmg` (Intel); bara appen: `…-app.zip` | ja, om appen ligger i Program eller en annan skrivbar mapp | Hamlib med `brew install hamlib`; vid första starten högerklicka på appen › Öppna |

### Installera med en pakethanterare

**macOS — Homebrew** (Apple Silicon och Intel, [ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)):

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget**: `winget install ic8tem.IP-TRX-CTRL` (x64, x86 och ARM64), så snart Microsoft godkänner paketet ([begäran](https://github.com/microsoft/winget-pkgs/pull/494933)).

## Automatiska uppdateringar

Från **0.3.2** uppdaterar programmet sig självt. Vid start och därefter var 6:e timme kontrollerar det den senaste versionen som publicerats här på GitHub; om den är nyare laddar det ner paketet för datorn, kontrollerar dess storlek och SHA-256-fingeravtryck och startar om i den nya versionen. Det gör så **bara när ingen session pågår och ingenting sänds**: om en session är öppen väntar den nya versionen och installeras så snart sessionen avslutas. En server som lämnas påslagen uppdaterar och startar om av sig själv, med samma inställningar. Inställningar, nycklar, parkopplingar och loggar rörs inte.

Dessa uppdaterar sig själva: Windows-installationen och den portabla zip-filen, de portabla tar.gz-arkiven (Linux, Raspberry Pi, Alpine), AppImage, IP-TRX-CTRL.app på Mac (flyttad till Program eller en annan mapp som användaren kan skriva i).

Systempakethanterarnas paket uppdaterar sig **inte** själva: **.deb** (Debian, Ubuntu, Mint, Raspberry Pi OS), **.rpm** (Fedora, openSUSE), **Arch** och **Slackware**. De installeras av root i `/opt` och tillhör pakethanteraren: programmet visar bara meddelandet om ny version, och du installerar den med samma kommando som första gången. Om du vill ha automatiska uppdateringar, använd AppImage eller den portabla tar.gz.

De kan stängas av under **Inställningar › Huvudfönster** (rutan «Automatiska uppdateringar»): meddelandet finns kvar, med knappen «Uppdatera nu». 0.3.0 och 0.3.1 uppdaterar sig inte själva: installera 0.3.2 för hand en gång, så kommer senare versioner av sig själva. Nya versioner av samma protokoll kommunicerar med tidigare; om protokollet en dag ändras synkroniserar sig de två datorerna vid första kontrollen (vid start eller inom 6 timmar).

Du kan också använda **webbläsaren** utan att installera något (från 0.3.1): se [docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md).

## Fel och loggar

Programmet skriver fel till `errori.log` och anslutningsloggen till `sessioni.log`, i datamappen:

- Windows: `%APPDATA%\IP-TRX-CTRL` (Win+R, skriv sökvägen och tryck Enter)
- Linux och Raspberry Pi: `~/.config/IP-TRX-CTRL`
- macOS: `~/.config/IP-TRX-CTRL`

Från programmet: **Inställningar › Öppna datamappen**. För att rapportera ett problem, öppna ett **Issue** och bifoga `errori.log` (och `sessioni.log` vid anslutningsproblem). Detaljer i `docs/Registri-e-risoluzione-problemi.md`.

Dokumentationen finns i mappen `docs`. Licensanteckningarna för tredjepartskomponenter finns i `THIRD-PARTY-NOTICES.txt` och i programmets fönster «Om och licenser».

Deklarerad användning: amatörradioverksamhet.

## Kompatibla versioner

Server och klient måste ha versioner av samma protokoll:

| Versioner | Protokoll | Kompatibel med |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | bara 0.1.x |
| 0.2.0 – 0.2.8 | 2 | alla 0.2.x (vissa funktioner kräver en lägsta version på båda datorerna) |
| 0.3.0 – 0.3.9 | 3 | bara 0.3.x (10-siffrigt nummer, fast serverkod, flera klienter på servern, sändsäkerhet, panadapter; från 0.3.1 webbläsaråtkomst; från 0.3.2 automatiska uppdateringar) |

Detaljer och automatisk kontroll: [docs/Versioni-compatibili.md](docs/Versioni-compatibili.md).

## Stöd projektet

IP-TRX-CTRL är gratis. Om du tycker att det är användbart och vill stödja utvecklingen: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem).

## Licens

IP-TRX-CTRL är fri programvara, Copyright (C) 2026 Costantino Cerrotta IC8TEM, distribuerad under **GNU Affero General Public License version 3 eller senare** (AGPL-3.0-or-later, filen [`LICENSE`](LICENSE)), utan någon garanti. Det är GPL 3 med en extra klausul för program som används över ett nätverk: den som ändrar programmet och låter andra använda sin version över nätverket (till exempel sidan «Webbläsaråtkomst») måste också erbjuda dem källkoden. Från 0.3.6; versioner till och med 0.3.5 förblir under GPL 3.0 eller senare. GPL 3-kod från andra projekt (till exempel wfview) kan fortfarande användas, eftersom de två licenserna kan kombineras. Licenserna för tredjepartskomponenter finns i `THIRD-PARTY-NOTICES.txt`.
