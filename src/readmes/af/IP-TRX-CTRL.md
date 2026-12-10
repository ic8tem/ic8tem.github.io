<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

Afstandbeheer van 'n HF-radio oor die internet: tweerigting-oudio met AES-256-enkripsie (Opus vanaf 0.3.6, 8 kHz PCM met vroeër weergawes en die blaaier), CAT-beheer met Hamlib of TCI (ook die radio se oudio oor TCI, sonder klankkaarte of kabels), PTT (CAT, RTS, DTR, VOX, TCI), keyer met WAV-boodskappe in SSB en teksmakro's in CW, CW-waterval en -dekodeerder, VFO B met split, TX-drywing, toegang ook vanaf die blaaier van 'n foon, tablet of rekenaar sonder om iets te installeer (vanaf 0.3.1), SWR-beskerming (waarskuwing en uitsaaislot), maksimum uitsaaityd, voorrang aan wie ook al by die radio is, slegs-luister-kliënte, radiokontroles (NR, NB, Notch, ATT, voorversterker, AGC, kompressor, squelch, ALC), bande, stap en geheues, die radio se panadapter (Icom via CI-V, SDR via TCI), demping van die bediener se klankkaarte. Op die kliënt: digitale programme (WSJT-X, JTDX, fldigi…) met 'n plaaslike rigctld en virtuele oudiokabels, PTT-voetskakelaar en meganiese CW-sleutel op 'n seriële poort, USB- en MIDI-CW-sleutels (VBand, Vail) met 'n iambiese keyer, QSO-log oor UDP na logprogramme gestuur (GridTracker, JTAlert, Log4OM) en ADIF-uitvoer. Op die bediener: verskeie luisteraars gelyktydig terwyl een werk, en netwerkgekoppelde Icom-radio's (IC-7610, IC-9700, IC-705…) sonder USB-kabels, soos wfview (vanaf 0.3.6). Vanaf 0.3.9: CW-dekodering met die DeepCW-neurale netwerk (ook onder die ruis, met outomatiese fynafstemming), CW-waterval in SkyRoof-styl (VE3NEA) met kontras en palette, minder RAM en geen CPU vermors om die router te soek nie. Vanaf 0.3.8: geënkripteerde (TLS) skakel na die MQTT-makelaars, kortstondige sleutels vir elke sessie en 'n globale limiet op kodepogings. Vanaf 0.3.7: neurale ruisonderdrukking (HamNoise) vir stem en CW, VOX met die knoppie langs PTT, stem-squelch, notas tussen operateur en luisteraars, QSO-opname, direkte IPv6-verbinding met PCP, vensterlose bediener (headless Raspberry Pi, systemd-diens) en WinKeyer-emulasie vir logprogramme. Poorte wat met UPnP oopgemaak en van buite af nagegaan word, omgekeerde verbinding en oudio oor UDP waar moontlik.

'n Enkele program vir albei rekenaars: **bediener** (die radio is hier gekoppel) en **kliënt** (die operateur). Die rolle word by die eerste begin gekies en kan omgeruil word.

Weergawes: Windows 10/11 64 en 32 bis en ARM, Windows 7 SP1, 8 en 8.1 (64 en 32 bis), Linux (Debian en afgeleides, Fedora, openSUSE, Arch, Slackware, Alpine, AppImage vir almal), Raspberry Pi 64 en 32 bis, macOS Apple Silicon en Intel.

## Aflaai

Die lêers is op die **Releases**-bladsy; bo-aan elke vrystelling is daar die tabel «Laai die weergawe vir jou stelsel af» met 'n direkte skakel na elke pakket.

| Distribusie | Lêer om af te laai | Dateer homself op | Notas |
|---|---|---|---|
| **Windows 64 bis** | `IP-TRX-CTRL-…-win-x64-setup.exe` (draagbaar: `…-win-x64-portatile.zip`) | ja | Hamlib ingesluit; die setup bied ook die VB-CABLE virtuele oudiokabel vir digitale programme aan |
| **Windows 32 bis** | `IP-TRX-CTRL-…-win-x86-setup.exe` (draagbaar: `…-win-x86-portatile.zip`) | ja | Hamlib ingesluit |
| **Windows 7 SP1, 8, 8.1** (64 en 32 bis) | `IP-TRX-CTRL-…-win7-x64-setup.exe` of `…-win7-x86-setup.exe` (draagbaar: `…-win7-x64-portatile.zip`, `…-win7-x86-portatile.zip`) | ja | vanaf 0.3.5, met .NET 6 (die laaste een wat op hierdie Windows-weergawes loop); Hamlib ingesluit. Die `-win-`-pakkette vereis Windows 10 of 11 |
| **Windows ARM** (Snapdragon) | `IP-TRX-CTRL-…-win-arm64-setup.exe` (draagbaar: `…-win-arm64-portatile.zip`) | ja | Hamlib ingesluit (x64 rigctld, deur Windows 11-emulasie uitgevoer) |
| **Debian, Ubuntu, Mint** (x86_64) | `ip-trx-ctrl_…_amd64.deb` | nee, dit stel in kennis | `sudo apt install ./<file>.deb` installeer ook Hamlib |
| **Fedora, openSUSE, RHEL** | `ip-trx-ctrl-….x86_64.rpm` (of `.aarch64.rpm`, `.armv7hl.rpm`) | nee, dit stel in kennis | `sudo dnf install ./<file>.rpm` of `sudo zypper install ./<file>.rpm`; Hamlib aanbeveel (`hamlib`) |
| **Arch, Manjaro, EndeavourOS, Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst` (of `-aarch64`) | nee, dit stel in kennis | `sudo pacman -U ./<file>.pkg.tar.zst` installeer ook Hamlib |
| **Slackware** (x86_64 en ARM64) | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz` (of `-aarch64-`) | nee, dit stel in kennis | as root `installpkg <file>.txz` (latere weergawes: `upgradepkg`); Hamlib van SlackBuilds |
| **Enige Linux** (x86_64 en ARM64) | `IP-TRX-CTRL-…-x86_64.AppImage` (of `-aarch64`) | ja | 'n enkele lêer: maak dit uitvoerbaar en begin dit; Hamlib en ALSA van die stelsel |
| **Linux x86_64 draagbaar** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | ja | pak uit en begin; Hamlib van die pakketbestuurder |
| **Linux i686** (32 bis) | — | — | nie beskikbaar nie: .NET 8, waarop die program gebou is, bestaan nie vir 32-bis-Linux op rekenaars nie |
| **Alpine Linux** (musl, x86_64 en ARM64) | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz` (of `-linux-musl-arm64-`) | ja | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi (ARM)** | `ip-trx-ctrl_…_arm64.deb` (Raspberry Pi OS 64 bis) of `…_armhf.deb` (32 bis) | nee, dit stel in kennis | `sudo apt install ./<file>.deb` installeer ook Hamlib; vir outomatiese opdaterings is daar die draagbare `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` of `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | die draagbare een wel | Hamlib van SlackBuilds (`hamlib`) |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`, `ip-trx-ctrl-….armv7hl.rpm` of `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | die draagbare een wel | 32-bis ARM; Hamlib van die pakketbestuurder |
| **FreeBSD amd64** | — | — | nie beskikbaar nie: .NET 8 het geen amptelike FreeBSD-weergawe nie (slegs gemeenskapsbouwerk, nie geskik vir 'n program wat 'n sender beheer nie) |
| **macOS** | `…-osx-arm64.dmg` (Apple Silicon) of `…-osx-x64.dmg` (Intel); slegs die app: `…-app.zip` | ja, as die app in Applications of 'n ander skryfbare gids is | Hamlib met `brew install hamlib`; by die eerste begin regsklik op die app › Open |

### Installeer met 'n pakketbestuurder

**macOS — Homebrew** (Apple Silicon en Intel, [ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)):

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget**: `winget install ic8tem.IP-TRX-CTRL` (x64, x86 en ARM64), sodra Microsoft die pakket aanvaar ([versoek](https://github.com/microsoft/winget-pkgs/pull/494933)).

## Outomatiese opdaterings

Vanaf **0.3.2** dateer die program homself op. By opstart en daarna elke 6 uur kyk dit na die nuutste weergawe wat hier op GitHub gepubliseer is; as dit nuwer is, laai dit die pakket vir die rekenaar af, kontroleer die grootte en SHA-256-vingerafdruk en herbegin in die nuwe weergawe. Dit doen dit **slegs wanneer geen sessie loop nie en niks uitgesaai word nie**: as 'n sessie oop is, wag die nuwe weergawe en word dit geïnstalleer sodra dit eindig. 'n Bediener wat aangelaat word, dateer op en herbegin vanself, met dieselfde instellings. Instellings, sleutels, koppelings en logs word nie aangeraak nie.

Hierdie dateer hulself op: die Windows-installeerder en draagbare zip, die draagbare tar.gz-argiewe (Linux, Raspberry Pi, Alpine), die AppImage, IP-TRX-CTRL.app op die Mac (geskuif na Applications of 'n ander gids waarin die gebruiker kan skryf).

Die pakkette van die stelsel se pakketbestuurders dateer hulself **nie** op nie: **.deb** (Debian, Ubuntu, Mint, Raspberry Pi OS), **.rpm** (Fedora, openSUSE), **Arch** en **Slackware**. Hulle word deur root in `/opt` geïnstalleer en behoort aan die pakketbestuurder: die program wys slegs die kennisgewing van die nuwe weergawe, en jy installeer dit met dieselfde opdrag as die eerste keer. As jy outomatiese opdaterings wil hê, gebruik die AppImage of die draagbare tar.gz.

Hulle kan afgeskakel word in **Instellings › Hoofvenster** («Outomatiese opdaterings»-blokkie): die kennisgewing bly, met die «Dateer nou op»-knoppie. 0.3.0 en 0.3.1 dateer hulself nie op nie: installeer 0.3.2 een keer met die hand, en latere weergawes kom vanself. Nuwe weergawes van dieselfde protokol praat met vroeëres; as die protokol eendag verander, pas die twee rekenaars hulself by die eerste kontrole aan (by opstart of binne 6 uur).

Jy kan ook die **blaaier** gebruik sonder om iets te installeer (vanaf 0.3.1): sien [docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md).

## Foute en logs

Die program skryf foute na `errori.log` en die verbindingslog na `sessioni.log`, in die datagids:

- Windows: `%APPDATA%\IP-TRX-CTRL` (Win+R, tik die pad en druk Enter)
- Linux en Raspberry Pi: `~/.config/IP-TRX-CTRL`
- macOS: `~/.config/IP-TRX-CTRL`

Vanuit die program: **Instellings › Maak datagids oop**. Om 'n probleem te rapporteer, open 'n **Issue** en heg `errori.log` aan (en `sessioni.log` vir verbindingsprobleme). Besonderhede in `docs/Registri-e-risoluzione-problemi.md`.

Die dokumentasie is in die `docs`-gids. Die lisensienotas van komponente van derde partye is in `THIRD-PARTY-NOTICES.txt` en in die program se «Oor en lisensies»-venster.

Verklaarde gebruik: radioamateuraktiwiteit.

## Versoenbare weergawes

Bediener en kliënt moet weergawes van dieselfde protokol hê:

| Weergawes | Protokol | Versoenbaar met |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | slegs 0.1.x |
| 0.2.0 – 0.2.8 | 2 | alle 0.2.x (sommige funksies vereis 'n minimum weergawe op albei rekenaars) |
| 0.3.0 – 0.3.9 | 3 | slegs 0.3.x (10-syfergetal, vaste bedienerkode, verskeie kliënte op die bediener, uitsaaiveiligheid, panadapter; vanaf 0.3.1 blaaiertoegang; vanaf 0.3.2 outomatiese opdaterings) |

Besonderhede en outomatiese kontrole: [docs/Versioni-compatibili.md](docs/Versioni-compatibili.md).

## Ondersteun die projek

IP-TRX-CTRL is gratis. As jy dit nuttig vind en die ontwikkeling daarvan wil ondersteun: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem).

## Lisensie

IP-TRX-CTRL is vrye sagteware, Copyright (C) 2026 Costantino Cerrotta IC8TEM, versprei onder die **GNU Affero General Public License weergawe 3 of later** (AGPL-3.0-or-later, lêer [`LICENSE`](LICENSE)), sonder enige waarborg. Dit is die GPL 3 met een ekstra klousule vir programme wat oor 'n netwerk gebruik word: wie ook al die program wysig en ander hul weergawe oor die netwerk laat gebruik (byvoorbeeld die «Blaaiertoegang»-bladsy) moet hulle ook die bronkode aanbied. Vanaf 0.3.6; weergawes tot 0.3.5 bly onder GPL 3.0 of later. GPL 3-kode van ander projekte (byvoorbeeld wfview) kan steeds gebruik word, omdat die twee lisensies gekombineer kan word. Die lisensies van komponente van derde partye is in `THIRD-PARTY-NOTICES.txt`.
