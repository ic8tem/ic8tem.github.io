<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

Remote control ng isang HF radio sa internet: two-way na audio na may AES-256 encryption (Opus mula 0.3.6, 8 kHz PCM sa mga naunang bersyon at sa browser), CAT control gamit ang Hamlib o TCI (pati ang audio ng radyo sa TCI, walang sound card o kable), PTT (CAT, RTS, DTR, VOX, TCI), keyer na may mga WAV message sa SSB at text macro sa CW, CW waterfall at decoder, VFO B na may split, TX power, access din mula sa browser ng telepono, tablet o PC nang walang ini-install (mula 0.3.1), proteksyon sa SWR (babala at transmit lock), maximum na oras ng pag-transmit, prayoridad sa sinumang nasa radyo, mga client na pakikinig lamang, mga kontrol ng radyo (NR, NB, Notch, ATT, preamp, AGC, compressor, squelch, ALC), mga band, step at memory, ang panadapter ng radyo (Icom sa pamamagitan ng CI-V, SDR sa pamamagitan ng TCI), mute ng mga sound card ng server. Sa client: mga digital na programa (WSJT-X, JTDX, fldigi…) na may lokal na rigctld at mga virtual audio cable, PTT foot switch at mekanikal na CW key sa serial port, mga USB at MIDI CW key (VBand, Vail) na may iambic keyer, QSO log na ipinapadala sa UDP sa mga logging program (GridTracker, JTAlert, Log4OM) at ADIF export. Sa server: ilang tagapakinig nang sabay habang may isang nag-o-operate, at mga Icom radio na nakakonekta sa network (IC-7610, IC-9700, IC-705…) nang walang USB cable, gaya ng wfview (mula 0.3.6). Mula 0.3.9: CW decoding gamit ang neural network na DeepCW (pati sa ilalim ng noise, may awtomatikong fine tuning), CW waterfall na istilong SkyRoof (VE3NEA) na may contrast at mga palette, mas kaunting RAM at walang CPU na nasasayang sa paghahanap ng router. Mula 0.3.8: naka-encrypt (TLS) na link sa mga MQTT broker, ephemeral na key para sa bawat session at pandaigdigang limitasyon sa mga pagsubok ng code. Mula 0.3.7: neural noise reduction (HamNoise) para sa boses at CW, VOX na may button sa tabi ng PTT, voice squelch, mga tala sa pagitan ng operator at mga tagapakinig, pag-record ng QSO, direktang IPv6 na koneksyon gamit ang PCP, server na walang window (headless na Raspberry Pi, systemd service) at WinKeyer emulation para sa mga logging program. Mga port na binubuksan gamit ang UPnP at sinusuri mula sa labas, reverse connection at audio sa UDP kung posible.

Iisang programa para sa dalawang PC: **server** (dito nakakonekta ang radyo) at **client** (ang operator). Ang mga tungkulin ay pinipili sa unang pagbukas at maaaring pagpalitin.

Mga bersyon: Windows 10/11 64 at 32 bit at ARM, Windows 7 SP1, 8 at 8.1 (64 at 32 bit), Linux (Debian at mga derivative, Fedora, openSUSE, Arch, Slackware, Alpine, AppImage para sa lahat), Raspberry Pi 64 at 32 bit, macOS Apple Silicon at Intel.

## Download

Ang mga file ay nasa pahinang **Releases**; sa itaas ng bawat release ay may talahanayang «I-download ang bersyon para sa inyong sistema» na may direktang link sa bawat package.

| Distribusyon | File na ida-download | Kusang nag-a-update | Mga tala |
|---|---|---|---|
| **Windows 64 bit** | `IP-TRX-CTRL-…-win-x64-setup.exe` (portable: `…-win-x64-portatile.zip`) | oo | kasama ang Hamlib; iniaalok din ng setup ang virtual audio cable na VB-CABLE para sa mga digital na programa |
| **Windows 32 bit** | `IP-TRX-CTRL-…-win-x86-setup.exe` (portable: `…-win-x86-portatile.zip`) | oo | kasama ang Hamlib |
| **Windows 7 SP1, 8, 8.1** (64 at 32 bit) | `IP-TRX-CTRL-…-win7-x64-setup.exe` o `…-win7-x86-setup.exe` (portable: `…-win7-x64-portatile.zip`, `…-win7-x86-portatile.zip`) | oo | mula 0.3.5, gamit ang .NET 6 (ang huling tumatakbo sa mga bersyong ito ng Windows); kasama ang Hamlib. Ang mga package na `-win-` ay nangangailangan ng Windows 10 o 11 |
| **Windows ARM** (Snapdragon) | `IP-TRX-CTRL-…-win-arm64-setup.exe` (portable: `…-win-arm64-portatile.zip`) | oo | kasama ang Hamlib (x64 rigctld, pinapatakbo ng emulation ng Windows 11) |
| **Debian, Ubuntu, Mint** (x86_64) | `ip-trx-ctrl_…_amd64.deb` | hindi, nag-aabiso | ini-install din ng `sudo apt install ./<file>.deb` ang Hamlib |
| **Fedora, openSUSE, RHEL** | `ip-trx-ctrl-….x86_64.rpm` (o `.aarch64.rpm`, `.armv7hl.rpm`) | hindi, nag-aabiso | `sudo dnf install ./<file>.rpm` o `sudo zypper install ./<file>.rpm`; inirerekomenda ang Hamlib (`hamlib`) |
| **Arch, Manjaro, EndeavourOS, Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst` (o `-aarch64`) | hindi, nag-aabiso | ini-install din ng `sudo pacman -U ./<file>.pkg.tar.zst` ang Hamlib |
| **Slackware** (x86_64 at ARM64) | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz` (o `-aarch64-`) | hindi, nag-aabiso | bilang root `installpkg <file>.txz` (mga susunod na bersyon: `upgradepkg`); Hamlib mula sa SlackBuilds |
| **Anumang Linux** (x86_64 at ARM64) | `IP-TRX-CTRL-…-x86_64.AppImage` (o `-aarch64`) | oo | iisang file: gawin itong executable at patakbuhin; Hamlib at ALSA mula sa sistema |
| **Linux x86_64 portable** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | oo | i-unpack at patakbuhin; Hamlib mula sa package manager |
| **Linux i686** (32 bit) | — | — | hindi available: ang .NET 8, kung saan binuo ang programa, ay wala para sa 32-bit na Linux sa mga PC |
| **Alpine Linux** (musl, x86_64 at ARM64) | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz` (o `-linux-musl-arm64-`) | oo | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi (ARM)** | `ip-trx-ctrl_…_arm64.deb` (Raspberry Pi OS 64 bit) o `…_armhf.deb` (32 bit) | hindi, nag-aabiso | ini-install din ng `sudo apt install ./<file>.deb` ang Hamlib; para sa awtomatikong update may portable na `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` o `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | ang portable, oo | Hamlib mula sa SlackBuilds (`hamlib`) |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`, `ip-trx-ctrl-….armv7hl.rpm` o `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | ang portable, oo | 32-bit ARM; Hamlib mula sa package manager |
| **FreeBSD amd64** | — | — | hindi available: walang opisyal na bersyon ng .NET 8 para sa FreeBSD (mga community build lamang, hindi angkop para sa programang kumokontrol ng transmitter) |
| **macOS** | `…-osx-arm64.dmg` (Apple Silicon) o `…-osx-x64.dmg` (Intel); app lamang: `…-app.zip` | oo, kung ang app ay nasa Applications o ibang folder na maaaring sulatan | Hamlib gamit ang `brew install hamlib`; sa unang pagbukas, right-click sa app › Open |

### Pag-install gamit ang package manager

**macOS — Homebrew** (Apple Silicon at Intel, [ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)):

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget**: `winget install ic8tem.IP-TRX-CTRL` (x64, x86 at ARM64), sa sandaling tanggapin ng Microsoft ang package ([kahilingan](https://github.com/microsoft/winget-pkgs/pull/494933)).

## Mga awtomatikong update

Mula **0.3.2**, kusang nag-a-update ang programa. Sa pagsisimula at pagkatapos ay tuwing 6 na oras, sinusuri nito ang pinakabagong bersyong inilathala rito sa GitHub; kung mas bago, dina-download nito ang package para sa PC, sinusuri ang laki at SHA-256 fingerprint nito at nagre-restart sa bagong bersyon. Ginagawa lamang nito ito **kapag walang tumatakbong session at walang tina-transmit**: kung may bukas na session, naghihintay ang bagong bersyon at ini-install sa sandaling matapos ito. Ang server na iniwang bukas ay kusang nag-a-update at nagre-restart, na may parehong mga setting. Hindi ginagalaw ang mga setting, key, pairing at log.

Kusang nag-a-update ang mga ito: ang Windows installer at portable na zip, ang mga portable na tar.gz archive (Linux, Raspberry Pi, Alpine), ang AppImage, ang IP-TRX-CTRL.app sa Mac (inilipat sa Applications o ibang folder na maaaring sulatan ng gumagamit).

Ang mga package ng system package manager ay **hindi** kusang nag-a-update: **.deb** (Debian, Ubuntu, Mint, Raspberry Pi OS), **.rpm** (Fedora, openSUSE), **Arch** at **Slackware**. Ini-install ang mga ito ng root sa `/opt` at pag-aari ng package manager: ipinapakita lamang ng programa ang abiso ng bagong bersyon, at ii-install ninyo ito gamit ang parehong command gaya ng sa unang pagkakataon. Kung gusto ninyo ng awtomatikong update, gamitin ang AppImage o ang portable na tar.gz.

Maaaring patayin ang mga ito sa **Settings › Main window** (kahon na «Automatic updates»): nananatili ang abiso, kasama ang button na «Update now». Ang 0.3.0 at 0.3.1 ay hindi kusang nag-a-update: i-install nang manu-mano ang 0.3.2 nang isang beses, at kusa nang darating ang mga susunod na bersyon. Ang mga bagong bersyon ng parehong protocol ay nakikipag-usap sa mga nauna; kung balang araw magbago ang protocol, kusang magkakatugma ang dalawang PC sa unang pagsusuri (sa pagsisimula o sa loob ng 6 na oras).

Maaari ring gamitin ang **browser** nang walang ini-install (mula 0.3.1): tingnan ang [docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md).

## Mga error at log

Isinusulat ng programa ang mga error sa `errori.log` at ang log ng koneksyon sa `sessioni.log`, sa data folder:

- Windows: `%APPDATA%\IP-TRX-CTRL` (Win+R, i-type ang path at pindutin ang Enter)
- Linux at Raspberry Pi: `~/.config/IP-TRX-CTRL`
- macOS: `~/.config/IP-TRX-CTRL`

Mula sa programa: **Settings › Open data folder**. Para mag-ulat ng problema, magbukas ng **Issue** at ilakip ang `errori.log` (at `sessioni.log` para sa mga problema sa koneksyon). Mga detalye sa `docs/Registri-e-risoluzione-problemi.md`.

Ang dokumentasyon ay nasa folder na `docs`. Ang mga tala sa lisensya ng mga third-party na bahagi ay nasa `THIRD-PARTY-NOTICES.txt` at sa window na «About and licenses» ng programa.

Idineklarang gamit: aktibidad sa amateur radio.

## Mga compatible na bersyon

Ang server at client ay dapat may mga bersyon ng parehong protocol:

| Mga bersyon | Protocol | Compatible sa |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | 0.1.x lamang |
| 0.2.0 – 0.2.8 | 2 | lahat ng 0.2.x (may ilang function na nangangailangan ng minimum na bersyon sa dalawang PC) |
| 0.3.0 – 0.3.9 | 3 | 0.3.x lamang (10-digit na numero, nakapirming server code, ilang client sa server, kaligtasan sa pag-transmit, panadapter; mula 0.3.1 access sa browser; mula 0.3.2 awtomatikong update) |

Mga detalye at awtomatikong pagsusuri: [docs/Versioni-compatibili.md](docs/Versioni-compatibili.md).

## Suportahan ang proyekto

Libre ang IP-TRX-CTRL. Kung kapaki-pakinabang ito sa inyo at gusto ninyong suportahan ang pagbuo nito: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem).

## Lisensya

Ang IP-TRX-CTRL ay free software, Copyright (C) 2026 Costantino Cerrotta IC8TEM, ipinamamahagi sa ilalim ng **GNU Affero General Public License version 3 or later** (AGPL-3.0-or-later, file na [`LICENSE`](LICENSE)), nang walang anumang garantiya. Ito ay ang GPL 3 na may isa pang probisyon para sa mga programang ginagamit sa network: sinumang magbago sa programa at hayaang gamitin ng iba ang kanilang bersyon sa network (halimbawa ang pahinang «Browser access») ay dapat ding mag-alok sa kanila ng source code. Mula 0.3.6; ang mga bersyon hanggang 0.3.5 ay nananatili sa ilalim ng GPL 3.0 or later. Maaari pa ring gamitin ang GPL 3 code mula sa ibang proyekto (halimbawa wfview), dahil maaaring pagsamahin ang dalawang lisensya. Ang mga lisensya ng mga third-party na bahagi ay nasa `THIRD-PARTY-NOTICES.txt`.
