<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

Fjarstýring HF-stöðvar yfir internetið: tvíátta hljóð með AES-256 dulkóðun (Opus frá 0.3.6, 8 kHz PCM með eldri útgáfum og vafranum), CAT-stýring með Hamlib eða TCI (einnig hljóð stöðvarinnar yfir TCI, án hljóðkorta eða kapla), PTT (CAT, RTS, DTR, VOX, TCI), keyer með WAV-skilaboðum í SSB og textamakróum í CW, CW-foss (waterfall) og afkóðari, VFO B með split, sendiafl, aðgangur einnig úr vafra síma, spjaldtölvu eða tölvu án þess að setja neitt upp (frá 0.3.1), SWR-vörn (viðvörun og sendilás), hámarkssendingartími, forgangur þess sem er við stöðina, hlustunarbiðlar (listen-only), stjórntæki stöðvarinnar (NR, NB, Notch, ATT, formagnari, AGC, þjöppun, squelch, ALC), bönd, skref og minni, panadapter stöðvarinnar (Icom um CI-V, SDR um TCI), þöggun hljóðkorta þjónsins. Á biðlinum: stafræn forrit (WSJT-X, JTDX, fldigi…) með staðbundnu rigctld og sýndarhljóðköplum, PTT-fótrofi og vélrænn CW-lykill á raðtengi, USB- og MIDI-CW-lyklar (VBand, Vail) með iambic keyer, QSO-dagbók send um UDP til dagbókarforrita (GridTracker, JTAlert, Log4OM) og ADIF-útflutningur. Á þjóninum: margir hlustendur samtímis meðan einn stýrir, og nettengdar Icom-stöðvar (IC-7610, IC-9700, IC-705…) án USB-kapla, eins og wfview (frá 0.3.6). Frá 0.3.9: CW-afkóðun með DeepCW tauganetinu (einnig undir suðinu, með sjálfvirkri fínstillingu), CW-foss í stíl SkyRoof (VE3NEA) með birtuskilum og litaspjöldum, minna vinnsluminni og enginn CPU sóaður í að leita að beininum. Frá 0.3.8: dulkóðuð (TLS) tenging við MQTT-miðlarana, skammlífir lyklar fyrir hverja lotu og heildartakmörk á tilraunum með kóða. Frá 0.3.7: suðdeyfing með tauganeti (HamNoise) fyrir tal og CW, VOX með hnappinum við hlið PTT, squelch fyrir tal, athugasemdir milli stjórnanda og hlustenda, upptaka QSO, bein IPv6-tenging með PCP, gluggalaus þjónn (headless Raspberry Pi, systemd-þjónusta) og WinKeyer-hermun fyrir dagbókarforrit. Gáttir opnaðar með UPnP og athugaðar utan frá, öfug tenging og hljóð um UDP þegar hægt er.

Eitt forrit fyrir báðar tölvurnar: **þjónn** (stöðin er tengd hér) og **biðill** (stjórnandinn). Hlutverkin eru valin við fyrstu ræsingu og hægt er að skipta á þeim.

Útgáfur: Windows 10/11 64 og 32 bita og ARM, Windows 7 SP1, 8 og 8.1 (64 og 32 bita), Linux (Debian og afleiður, Fedora, openSUSE, Arch, Slackware, Alpine, AppImage fyrir öll), Raspberry Pi 64 og 32 bita, macOS Apple Silicon og Intel.

## Niðurhal

Skrárnar eru á síðunni **Releases**; efst í hverri útgáfu er taflan «Download the version for your system» með beinum tengli á hvern pakka.

| Dreifing | Skrá til að sækja | Uppfærir sig sjálft | Athugasemdir |
|---|---|---|---|
| **Windows 64 bita** | `IP-TRX-CTRL-…-win-x64-setup.exe` (færanleg: `…-win-x64-portatile.zip`) | já | Hamlib fylgir; uppsetningin býður einnig VB-CABLE sýndarhljóðkapalinn fyrir stafræn forrit |
| **Windows 32 bita** | `IP-TRX-CTRL-…-win-x86-setup.exe` (færanleg: `…-win-x86-portatile.zip`) | já | Hamlib fylgir |
| **Windows 7 SP1, 8, 8.1** (64 og 32 bita) | `IP-TRX-CTRL-…-win7-x64-setup.exe` eða `…-win7-x86-setup.exe` (færanleg: `…-win7-x64-portatile.zip`, `…-win7-x86-portatile.zip`) | já | frá 0.3.5, með .NET 6 (það síðasta sem keyrir á þessum Windows-útgáfum); Hamlib fylgir. `-win-` pakkarnir krefjast Windows 10 eða 11 |
| **Windows ARM** (Snapdragon) | `IP-TRX-CTRL-…-win-arm64-setup.exe` (færanleg: `…-win-arm64-portatile.zip`) | já | Hamlib fylgir (x64 rigctld, keyrt með hermun Windows 11) |
| **Debian, Ubuntu, Mint** (x86_64) | `ip-trx-ctrl_…_amd64.deb` | nei, það tilkynnir | `sudo apt install ./<file>.deb` setur einnig upp Hamlib |
| **Fedora, openSUSE, RHEL** | `ip-trx-ctrl-….x86_64.rpm` (eða `.aarch64.rpm`, `.armv7hl.rpm`) | nei, það tilkynnir | `sudo dnf install ./<file>.rpm` eða `sudo zypper install ./<file>.rpm`; Hamlib mælt með (`hamlib`) |
| **Arch, Manjaro, EndeavourOS, Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst` (eða `-aarch64`) | nei, það tilkynnir | `sudo pacman -U ./<file>.pkg.tar.zst` setur einnig upp Hamlib |
| **Slackware** (x86_64 og ARM64) | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz` (eða `-aarch64-`) | nei, það tilkynnir | sem root `installpkg <file>.txz` (síðari útgáfur: `upgradepkg`); Hamlib frá SlackBuilds |
| **Hvaða Linux sem er** (x86_64 og ARM64) | `IP-TRX-CTRL-…-x86_64.AppImage` (eða `-aarch64`) | já | ein skrá: gerðu hana keyrsluhæfa og keyrðu hana; Hamlib og ALSA frá kerfinu |
| **Linux x86_64 færanleg** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | já | afþjappaðu og keyrðu; Hamlib frá pakkastjóranum |
| **Linux i686** (32 bita) | — | — | ekki fáanlegt: .NET 8, sem forritið er byggt á, er ekki til fyrir 32-bita Linux á tölvum |
| **Alpine Linux** (musl, x86_64 og ARM64) | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz` (eða `-linux-musl-arm64-`) | já | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi (ARM)** | `ip-trx-ctrl_…_arm64.deb` (Raspberry Pi OS 64 bita) eða `…_armhf.deb` (32 bita) | nei, það tilkynnir | `sudo apt install ./<file>.deb` setur einnig upp Hamlib; fyrir sjálfvirkar uppfærslur er færanlega útgáfan `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` eða `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | færanlega útgáfan gerir það | Hamlib frá SlackBuilds (`hamlib`) |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`, `ip-trx-ctrl-….armv7hl.rpm` eða `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | færanlega útgáfan gerir það | 32-bita ARM; Hamlib frá pakkastjóranum |
| **FreeBSD amd64** | — | — | ekki fáanlegt: .NET 8 hefur enga opinbera FreeBSD-útgáfu (aðeins samfélagssmíðar, sem henta ekki forriti sem stýrir sendi) |
| **macOS** | `…-osx-arm64.dmg` (Apple Silicon) eða `…-osx-x64.dmg` (Intel); aðeins appið: `…-app.zip` | já, ef appið er í Applications eða annarri möppu með skrifaðgangi | Hamlib með `brew install hamlib`; við fyrstu ræsingu hægrismelltu á appið › Open |

### Uppsetning með pakkastjóra

**macOS — Homebrew** (Apple Silicon og Intel, [ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)):

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget**: `winget install ic8tem.IP-TRX-CTRL` (x64, x86 og ARM64), um leið og Microsoft samþykkir pakkann ([beiðni](https://github.com/microsoft/winget-pkgs/pull/494933)).

## Sjálfvirkar uppfærslur

Frá **0.3.2** uppfærir forritið sig sjálft. Við ræsingu og síðan á 6 klukkustunda fresti athugar það nýjustu útgáfuna sem birt er hér á GitHub; ef hún er nýrri sækir það pakkann fyrir tölvuna, athugar stærð hans og SHA-256 fingrafar og endurræsir sig í nýju útgáfunni. Það gerir það **aðeins þegar engin lota er í gangi og ekkert er sent**: ef lota er opin bíður nýja útgáfan og er sett upp um leið og henni lýkur. Þjónn sem er látinn vera í gangi uppfærir sig og endurræsir sjálfur, með sömu stillingum. Stillingum, lyklum, pörunum og annálum er ekki breytt.

Þessir uppfæra sig sjálfir: Windows-uppsetningarforritið og færanlega zip-skráin, færanlegu tar.gz-söfnin (Linux, Raspberry Pi, Alpine), AppImage, IP-TRX-CTRL.app á Mac (flutt í Applications eða aðra möppu sem notandinn getur skrifað í).

Pakkar kerfispakkastjóranna uppfæra sig **ekki** sjálfir: **.deb** (Debian, Ubuntu, Mint, Raspberry Pi OS), **.rpm** (Fedora, openSUSE), **Arch** og **Slackware**. Þeir eru settir upp af root í `/opt` og tilheyra pakkastjóranum: forritið sýnir aðeins tilkynningu um nýja útgáfu og þú setur hana upp með sömu skipun og í fyrsta sinn. Ef þú vilt sjálfvirkar uppfærslur skaltu nota AppImage eða færanlega tar.gz.

Hægt er að slökkva á þeim í **Stillingar › Aðalgluggi** (reiturinn «Sjálfvirkar uppfærslur»): tilkynningin helst, með hnappinum «Uppfæra núna». 0.3.0 og 0.3.1 uppfæra sig ekki sjálfar: settu 0.3.2 upp handvirkt einu sinni og síðari útgáfur koma sjálfkrafa. Nýjar útgáfur sömu samskiptareglu tala við eldri; ef samskiptareglan breytist einn daginn samstilla tölvurnar tvær sig við fyrstu athugun (við ræsingu eða innan 6 klukkustunda).

Þú getur líka notað **vafrann** án þess að setja neitt upp (frá 0.3.1): sjá [docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md).

## Villur og annálar

Forritið skrifar villur í `errori.log` og tengingaannálinn í `sessioni.log`, í gagnamöppunni:

- Windows: `%APPDATA%\IP-TRX-CTRL` (Win+R, sláðu inn slóðina og ýttu á Enter)
- Linux og Raspberry Pi: `~/.config/IP-TRX-CTRL`
- macOS: `~/.config/IP-TRX-CTRL`

Úr forritinu: **Stillingar › Opna gagnamöppu**. Til að tilkynna vandamál skaltu opna **Issue** og hengja við `errori.log` (og `sessioni.log` fyrir tengingarvandamál). Nánar í `docs/Registri-e-risoluzione-problemi.md`.

Skjölunin er í möppunni `docs`. Leyfisskýringar íhluta frá þriðja aðila eru í `THIRD-PARTY-NOTICES.txt` og í glugga forritsins «Um forritið og leyfi».

Yfirlýst notkun: radíóamatörstarfsemi.

## Samrýmanlegar útgáfur

Þjónn og biðill verða að hafa útgáfur af sömu samskiptareglu:

| Útgáfur | Samskiptaregla | Samrýmanlegt við |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | aðeins 0.1.x |
| 0.2.0 – 0.2.8 | 2 | allar 0.2.x (sumar aðgerðir krefjast lágmarksútgáfu á báðum tölvum) |
| 0.3.0 – 0.3.9 | 3 | aðeins 0.3.x (10 stafa númer, fastur þjónskóði, margir biðlar á þjóninum, sendiöryggi, panadapter; frá 0.3.1 aðgangur úr vafra; frá 0.3.2 sjálfvirkar uppfærslur) |

Nánar og sjálfvirk athugun: [docs/Versioni-compatibili.md](docs/Versioni-compatibili.md).

## Styðja verkefnið

IP-TRX-CTRL er ókeypis. Ef þér finnst það gagnlegt og vilt styðja þróun þess: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem).

## Leyfi

IP-TRX-CTRL er frjáls hugbúnaður, Copyright (C) 2026 Costantino Cerrotta IC8TEM, dreift samkvæmt **GNU Affero General Public License útgáfu 3 eða síðari** (AGPL-3.0-or-later, skráin [`LICENSE`](LICENSE)), án nokkurrar ábyrgðar. Þetta er GPL 3 með einu ákvæði í viðbót fyrir forrit sem notuð eru yfir net: hver sá sem breytir forritinu og leyfir öðrum að nota sína útgáfu yfir netið (til dæmis síðuna «Aðgangur úr vafra») verður einnig að bjóða þeim frumkóðann. Frá 0.3.6; útgáfur til og með 0.3.5 eru áfram undir GPL 3.0 eða síðari. GPL 3 kóða úr öðrum verkefnum (til dæmis wfview) má áfram nota, því leyfin tvö má sameina. Leyfi íhluta frá þriðja aðila eru í `THIRD-PARTY-NOTICES.txt`.
