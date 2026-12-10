<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

HF radijo stoties nuotolinis valdymas internetu: dvikryptis garsas su AES-256 šifravimu (Opus nuo 0.3.6, 8 kHz PCM ankstesnėse versijose ir naršyklėje), CAT valdymas su Hamlib arba TCI (taip pat stoties garsas per TCI, be garso plokščių ir kabelių), PTT (CAT, RTS, DTR, VOX, TCI), manipuliatorius su WAV pranešimais SSB režimu ir tekstiniais makrokomandomis CW režimu, CW krioklys (waterfall) ir dekoderis, VFO B su split, siųstuvo galia, prieiga taip pat iš telefono, planšetės ar PC naršyklės nieko nediegiant (nuo 0.3.1), SWR apsauga (įspėjimas ir siuntimo blokavimas), didžiausias siuntimo laikas, pirmenybė tam, kas yra prie stoties, tik klausantys klientai, stoties valdikliai (NR, NB, Notch, ATT, preamp, AGC, kompresorius, squelch, ALC), juostos, žingsnis ir atmintys, stoties panadapteris (Icom per CI-V, SDR per TCI), serverio garso plokščių nutildymas. Kliente: skaitmeninių režimų programos (WSJT-X, JTDX, fldigi…) su vietiniu rigctld ir virtualiais garso kabeliais, kojinis PTT jungiklis ir mechaninis CW raktas per nuoseklųjį prievadą, USB ir MIDI CW raktai (VBand, Vail) su jambiniu manipuliatoriumi, QSO žurnalas, siunčiamas per UDP į žurnalo programas (GridTracker, JTAlert, Log4OM), ir ADIF eksportas. Serveryje: keli klausytojai vienu metu, kol vienas operuoja, ir tinklu prijungtos Icom stotys (IC-7610, IC-9700, IC-705…) be USB kabelių, kaip wfview (nuo 0.3.6). Nuo 0.3.9: CW dekodavimas DeepCW neuroniniu tinklu (taip pat žemiau triukšmo lygio, su automatiniu tiksliuoju derinimu), SkyRoof stiliaus CW krioklys (VE3NEA) su kontrastu ir paletėmis, mažiau RAM ir jokio CPU švaistymo ieškant maršrutizatoriaus. Nuo 0.3.8: šifruotas (TLS) ryšys su MQTT brokeriais, kiekvienam seansui vienkartiniai raktai ir bendras kodo bandymų limitas. Nuo 0.3.7: neuroninis triukšmo mažinimas (HamNoise) balsui ir CW, VOX su mygtuku šalia PTT, balso squelch, pastabos tarp operatoriaus ir klausytojų, QSO įrašymas, tiesioginis IPv6 ryšys su PCP, serveris be lango (Raspberry Pi be ekrano, systemd paslauga) ir WinKeyer emuliacija žurnalo programoms. Prievadai atidaromi per UPnP ir tikrinami iš išorės, atvirkštinis ryšys ir garsas per UDP, kai įmanoma.

Viena programa abiem PC: **serveris** (čia prijungta stotis) ir **klientas** (operatorius). Vaidmenys pasirenkami pirmą kartą paleidus ir gali būti sukeisti.

Versijos: Windows 10/11 64 ir 32 bitų bei ARM, Windows 7 SP1, 8 ir 8.1 (64 ir 32 bitų), Linux (Debian ir išvestinės, Fedora, openSUSE, Arch, Slackware, Alpine, AppImage visoms), Raspberry Pi 64 ir 32 bitų, macOS Apple Silicon ir Intel.

## Atsisiuntimas

Failai yra puslapyje **Releases**; kiekvienos laidos viršuje yra lentelė «Atsisiųskite versiją savo sistemai» su tiesiogine nuoroda į kiekvieną paketą.

| Distribucija | Atsisiunčiamas failas | Atsinaujina pati | Pastabos |
|---|---|---|---|
| **Windows 64 bitų** | `IP-TRX-CTRL-…-win-x64-setup.exe` (nešiojamoji: `…-win-x64-portatile.zip`) | taip | Hamlib įtraukta; diegimo programa taip pat siūlo VB-CABLE virtualų garso kabelį skaitmeninių režimų programoms |
| **Windows 32 bitų** | `IP-TRX-CTRL-…-win-x86-setup.exe` (nešiojamoji: `…-win-x86-portatile.zip`) | taip | Hamlib įtraukta |
| **Windows 7 SP1, 8, 8.1** (64 ir 32 bitų) | `IP-TRX-CTRL-…-win7-x64-setup.exe` arba `…-win7-x86-setup.exe` (nešiojamoji: `…-win7-x64-portatile.zip`, `…-win7-x86-portatile.zip`) | taip | nuo 0.3.5, su .NET 6 (paskutinė, veikianti šiose Windows versijose); Hamlib įtraukta. Paketams `-win-` reikia Windows 10 arba 11 |
| **Windows ARM** (Snapdragon) | `IP-TRX-CTRL-…-win-arm64-setup.exe` (nešiojamoji: `…-win-arm64-portatile.zip`) | taip | Hamlib įtraukta (x64 rigctld, vykdomas Windows 11 emuliacija) |
| **Debian, Ubuntu, Mint** (x86_64) | `ip-trx-ctrl_…_amd64.deb` | ne, praneša | `sudo apt install ./<file>.deb` įdiegia ir Hamlib |
| **Fedora, openSUSE, RHEL** | `ip-trx-ctrl-….x86_64.rpm` (arba `.aarch64.rpm`, `.armv7hl.rpm`) | ne, praneša | `sudo dnf install ./<file>.rpm` arba `sudo zypper install ./<file>.rpm`; rekomenduojama Hamlib (`hamlib`) |
| **Arch, Manjaro, EndeavourOS, Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst` (arba `-aarch64`) | ne, praneša | `sudo pacman -U ./<file>.pkg.tar.zst` įdiegia ir Hamlib |
| **Slackware** (x86_64 ir ARM64) | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz` (arba `-aarch64-`) | ne, praneša | kaip root `installpkg <file>.txz` (vėlesnės versijos: `upgradepkg`); Hamlib iš SlackBuilds |
| **Bet kuri Linux** (x86_64 ir ARM64) | `IP-TRX-CTRL-…-x86_64.AppImage` (arba `-aarch64`) | taip | vienas failas: padarykite jį vykdomąjį ir paleiskite; Hamlib ir ALSA iš sistemos |
| **Linux x86_64 nešiojamoji** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | taip | išskleiskite ir paleiskite; Hamlib iš paketų tvarkyklės |
| **Linux i686** (32 bitų) | — | — | neprieinama: .NET 8, kuriuo sukurta programa, neegzistuoja 32 bitų Linux PC sistemoms |
| **Alpine Linux** (musl, x86_64 ir ARM64) | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz` (arba `-linux-musl-arm64-`) | taip | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi (ARM)** | `ip-trx-ctrl_…_arm64.deb` (Raspberry Pi OS 64 bitų) arba `…_armhf.deb` (32 bitų) | ne, praneša | `sudo apt install ./<file>.deb` įdiegia ir Hamlib; automatiniams atnaujinimams yra nešiojamoji `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` arba `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | nešiojamoji – taip | Hamlib iš SlackBuilds (`hamlib`) |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`, `ip-trx-ctrl-….armv7hl.rpm` arba `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | nešiojamoji – taip | 32 bitų ARM; Hamlib iš paketų tvarkyklės |
| **FreeBSD amd64** | — | — | neprieinama: .NET 8 neturi oficialios FreeBSD versijos (tik bendruomenės kompiliacijos, netinkamos programai, valdančiai siųstuvą) |
| **macOS** | `…-osx-arm64.dmg` (Apple Silicon) arba `…-osx-x64.dmg` (Intel); tik programa: `…-app.zip` | taip, jei programa yra Applications ar kitame aplanke su rašymo teisėmis | Hamlib su `brew install hamlib`; pirmą kartą paleidžiant dešiniuoju pelės mygtuku ant programos › Open |

### Diegimas su paketų tvarkykle

**macOS — Homebrew** (Apple Silicon ir Intel, [ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)):

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget**: `winget install ic8tem.IP-TRX-CTRL` (x64, x86 ir ARM64), kai tik Microsoft priims paketą ([prašymas](https://github.com/microsoft/winget-pkgs/pull/494933)).

## Automatiniai atnaujinimai

Nuo **0.3.2** programa atsinaujina pati. Paleidimo metu, o vėliau kas 6 valandas ji tikrina naujausią čia, GitHub, paskelbtą versiją; jei ji naujesnė, atsisiunčia paketą šiam PC, patikrina jo dydį ir SHA-256 kontrolinę sumą ir persikrauna į naują versiją. Tai daroma **tik kai nevyksta joks seansas ir niekas nesiunčiama**: jei seansas atviras, nauja versija laukia ir įdiegiama vos jam pasibaigus. Įjungtas paliktas serveris atsinaujina ir persikrauna pats, su tais pačiais nustatymais. Nustatymai, raktai, susiejimai ir žurnalai neliečiami.

Pačios atsinaujina: Windows diegimo programa ir nešiojamasis zip, nešiojamieji tar.gz archyvai (Linux, Raspberry Pi, Alpine), AppImage, IP-TRX-CTRL.app Mac kompiuteryje (perkelta į Applications ar kitą aplanką, kuriame naudotojas gali rašyti).

Sistemos paketų tvarkyklių paketai pačios **ne**atsinaujina: **.deb** (Debian, Ubuntu, Mint, Raspberry Pi OS), **.rpm** (Fedora, openSUSE), **Arch** ir **Slackware**. Juos root naudotojas įdiegia į `/opt`, ir jie priklauso paketų tvarkyklei: programa tik parodo pranešimą apie naują versiją, o jūs ją įdiegiate ta pačia komanda kaip ir pirmą kartą. Jei norite automatinių atnaujinimų, naudokite AppImage arba nešiojamąjį tar.gz.

Juos galima išjungti **Nustatymai › Pagrindinis langas** (langelis «Automatiniai atnaujinimai»): pranešimas lieka, su mygtuku «Atnaujinti dabar». 0.3.0 ir 0.3.1 pačios neatsinaujina: vieną kartą rankiniu būdu įdiekite 0.3.2, ir vėlesnės versijos ateis pačios. Naujos to paties protokolo versijos susikalba su ankstesnėmis; jei kada nors protokolas pasikeis, abu PC susiderins per pirmąją patikrą (paleidžiant arba per 6 valandas).

Taip pat galite naudoti **naršyklę** nieko nediegdami (nuo 0.3.1): žr. [docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md).

## Klaidos ir žurnalai

Programa klaidas rašo į `errori.log`, o ryšių žurnalą – į `sessioni.log`, duomenų aplanke:

- Windows: `%APPDATA%\IP-TRX-CTRL` (Win+R, įveskite kelią ir paspauskite Enter)
- Linux ir Raspberry Pi: `~/.config/IP-TRX-CTRL`
- macOS: `~/.config/IP-TRX-CTRL`

Iš programos: **Nustatymai › Atverti duomenų aplanką**. Norėdami pranešti apie problemą, atidarykite **Issue** ir pridėkite `errori.log` (ir `sessioni.log`, jei problemos susijusios su ryšiu). Išsamiau – `docs/Registri-e-risoluzione-problemi.md`.

Dokumentacija yra aplanke `docs`. Trečiųjų šalių komponentų licencijų pastabos yra `THIRD-PARTY-NOTICES.txt` ir programos lange «Apie ir licencijos».

Deklaruojamas naudojimas: radijo mėgėjų veikla.

## Suderinamos versijos

Serverio ir kliento versijos turi būti to paties protokolo:

| Versijos | Protokolas | Suderinama su |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | tik 0.1.x |
| 0.2.0 – 0.2.8 | 2 | visos 0.2.x (kai kurioms funkcijoms reikia minimalios versijos abiejuose PC) |
| 0.3.0 – 0.3.9 | 3 | tik 0.3.x (10 skaitmenų numeris, fiksuotas serverio kodas, keli klientai serveryje, siuntimo sauga, panadapteris; nuo 0.3.1 prieiga per naršyklę; nuo 0.3.2 automatiniai atnaujinimai) |

Išsamiau ir automatinė patikra: [docs/Versioni-compatibili.md](docs/Versioni-compatibili.md).

## Paremkite projektą

IP-TRX-CTRL yra nemokama. Jei ji jums naudinga ir norite paremti jos kūrimą: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem).

## Licencija

IP-TRX-CTRL yra laisvoji programinė įranga, Copyright (C) 2026 Costantino Cerrotta IC8TEM, platinama pagal **GNU Affero General Public License 3 ar vėlesnę versiją** (AGPL-3.0-or-later, failas [`LICENSE`](LICENSE)), be jokių garantijų. Tai GPL 3 su viena papildoma sąlyga programoms, naudojamoms per tinklą: kas pakeičia programą ir leidžia kitiems naudotis savo versija per tinklą (pavyzdžiui, puslapiu «Prieiga per naršyklę»), turi jiems pasiūlyti ir šaltinio kodą. Nuo 0.3.6; versijoms iki 0.3.5 lieka GPL 3.0 ar vėlesnė. Kitų projektų GPL 3 kodą (pavyzdžiui, wfview) vis tiek galima naudoti, nes šias dvi licencijas galima derinti. Trečiųjų šalių komponentų licencijos yra `THIRD-PARTY-NOTICES.txt`.
