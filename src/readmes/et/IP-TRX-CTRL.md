<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

KL-raadiojaama kaugjuhtimine üle interneti: kahesuunaline heli AES-256 krüpteeringuga (Opus alates 0.3.6, 8 kHz PCM varasemate versioonide ja brauseriga), CAT-juhtimine Hamlibi või TCI kaudu (ka raadiojaama heli üle TCI, ilma helikaartide ja kaabliteta), PTT (CAT, RTS, DTR, VOX, TCI), keyer WAV-sõnumitega SSB-s ja tekstimakrodega CW-s, CW juga ja dekooder, VFO B koos split'iga, saatevõimsus, juurdepääs ka telefoni, tahvelarvuti või PC brauserist ilma midagi paigaldamata (alates 0.3.1), SWR-kaitse (hoiatus ja saate blokeerimine), maksimaalne saateaeg, eelisõigus sellel, kes on jaama juures, ainult kuulavad kliendid, raadiojaama juhtnupud (NR, NB, Notch, ATT, eelvõimendi, AGC, kompressor, squelch, ALC), alad, samm ja mälud, raadiojaama panadapter (Icom CI-V kaudu, SDR TCI kaudu), serveri helikaartide vaigistamine. Kliendil: digiprogrammid (WSJT-X, JTDX, fldigi…) kohaliku rigctld ja virtuaalsete helikaablitega, PTT jalglüliti ja mehaaniline CW-võti jadapordil, USB- ja MIDI-CW-võtmed (VBand, Vail) iambilise keyeriga, QSO-logi saadetakse UDP kaudu logiprogrammidele (GridTracker, JTAlert, Log4OM) ja ADIF-eksport. Serveris: mitu kuulajat korraga, samal ajal kui üks töötab, ning võrku ühendatud Icomi raadiojaamad (IC-7610, IC-9700, IC-705…) ilma USB-kaabliteta, nagu wfview (alates 0.3.6). Alates 0.3.9: CW dekodeerimine DeepCW närvivõrguga (ka müra all, automaatse täpishäälestusega), SkyRoof-stiilis CW juga (VE3NEA) kontrasti ja paletiga, vähem RAM-i ja ruuteri otsimisele ei raisata protsessorit. Alates 0.3.8: krüpteeritud (TLS) ühendus MQTT-maakleritega, efemeersed võtmed igaks seansiks ja globaalne piirang koodikatsetele. Alates 0.3.7: neuraalne mürasummutus (HamNoise) kõne ja CW jaoks, VOX nupuga PTT kõrval, kõne-squelch, märkmed operaatori ja kuulajate vahel, QSO salvestamine, otseühendus IPv6 kaudu PCP-ga, aknata server (ekraanita Raspberry Pi, systemd teenus) ja WinKeyeri emulatsioon logiprogrammidele. Pordid avatakse UPnP-ga ja kontrollitakse väljastpoolt, võimaluse korral pöördühendus ja heli üle UDP.

Üks programm mõlemale arvutile: **server** (raadiojaam on ühendatud siia) ja **klient** (operaator). Rollid valitakse esimesel käivitusel ja neid saab vahetada.

Versioonid: Windows 10/11 64- ja 32-bitine ning ARM, Windows 7 SP1, 8 ja 8.1 (64- ja 32-bitine), Linux (Debian ja tuletised, Fedora, openSUSE, Arch, Slackware, Alpine, AppImage kõigile), Raspberry Pi 64- ja 32-bitine, macOS Apple Silicon ja Intel.

## Allalaadimine

Failid on lehel **Releases**; iga väljalaske ülaosas on tabel «Laadi alla oma süsteemi versioon» otselingiga igale paketile.

| Distributsioon | Allalaaditav fail | Uueneb ise | Märkused |
|---|---|---|---|
| **Windows 64-bitine** | `IP-TRX-CTRL-…-win-x64-setup.exe` (portatiivne: `…-win-x64-portatile.zip`) | jah | Hamlib kaasas; paigaldaja pakub ka VB-CABLE virtuaalset helikaablit digiprogrammide jaoks |
| **Windows 32-bitine** | `IP-TRX-CTRL-…-win-x86-setup.exe` (portatiivne: `…-win-x86-portatile.zip`) | jah | Hamlib kaasas |
| **Windows 7 SP1, 8, 8.1** (64- ja 32-bitine) | `IP-TRX-CTRL-…-win7-x64-setup.exe` või `…-win7-x86-setup.exe` (portatiivne: `…-win7-x64-portatile.zip`, `…-win7-x86-portatile.zip`) | jah | alates 0.3.5, .NET 6-ga (viimane, mis neil Windowsi versioonidel töötab); Hamlib kaasas. Paketid `-win-` nõuavad Windows 10 või 11 |
| **Windows ARM** (Snapdragon) | `IP-TRX-CTRL-…-win-arm64-setup.exe` (portatiivne: `…-win-arm64-portatile.zip`) | jah | Hamlib kaasas (x64 rigctld, mida käitab Windows 11 emulatsioon) |
| **Debian, Ubuntu, Mint** (x86_64) | `ip-trx-ctrl_…_amd64.deb` | ei, teavitab | `sudo apt install ./<file>.deb` paigaldab ka Hamlibi |
| **Fedora, openSUSE, RHEL** | `ip-trx-ctrl-….x86_64.rpm` (või `.aarch64.rpm`, `.armv7hl.rpm`) | ei, teavitab | `sudo dnf install ./<file>.rpm` või `sudo zypper install ./<file>.rpm`; Hamlib soovitatav (`hamlib`) |
| **Arch, Manjaro, EndeavourOS, Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst` (või `-aarch64`) | ei, teavitab | `sudo pacman -U ./<file>.pkg.tar.zst` paigaldab ka Hamlibi |
| **Slackware** (x86_64 ja ARM64) | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz` (või `-aarch64-`) | ei, teavitab | root'ina `installpkg <file>.txz` (hilisemad versioonid: `upgradepkg`); Hamlib SlackBuildsist |
| **Mis tahes Linux** (x86_64 ja ARM64) | `IP-TRX-CTRL-…-x86_64.AppImage` (või `-aarch64`) | jah | üks fail: tehke see käivitatavaks ja käivitage; Hamlib ja ALSA süsteemist |
| **Linux x86_64 portatiivne** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | jah | pakkige lahti ja käivitage; Hamlib paketihaldurist |
| **Linux i686** (32-bitine) | — | — | pole saadaval: .NET 8, millel programm põhineb, ei ole olemas 32-bitise PC-Linuxi jaoks |
| **Alpine Linux** (musl, x86_64 ja ARM64) | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz` (või `-linux-musl-arm64-`) | jah | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi (ARM)** | `ip-trx-ctrl_…_arm64.deb` (Raspberry Pi OS 64-bitine) või `…_armhf.deb` (32-bitine) | ei, teavitab | `sudo apt install ./<file>.deb` paigaldab ka Hamlibi; automaatsete uuenduste jaoks on portatiivne `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` või `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | portatiivne uueneb | Hamlib SlackBuildsist (`hamlib`) |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`, `ip-trx-ctrl-….armv7hl.rpm` või `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | portatiivne uueneb | 32-bitine ARM; Hamlib paketihaldurist |
| **FreeBSD amd64** | — | — | pole saadaval: .NET 8-l pole ametlikku FreeBSD versiooni (ainult kogukonna kompileeringud, mis ei sobi saatjat juhtivale programmile) |
| **macOS** | `…-osx-arm64.dmg` (Apple Silicon) või `…-osx-x64.dmg` (Intel); ainult rakendus: `…-app.zip` | jah, kui rakendus on kaustas Applications või muus kirjutatavas kaustas | Hamlib käsuga `brew install hamlib`; esimesel käivitusel paremklõps rakendusel › Ava |

### Paigaldamine paketihalduriga

**macOS — Homebrew** (Apple Silicon ja Intel, [ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)):

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget**: `winget install ic8tem.IP-TRX-CTRL` (x64, x86 ja ARM64), niipea kui Microsoft paketi aktsepteerib ([taotlus](https://github.com/microsoft/winget-pkgs/pull/494933)).

## Automaatsed uuendused

Alates **0.3.2** uueneb programm ise. Käivitamisel ja seejärel iga 6 tunni järel kontrollib see siin GitHubis avaldatud viimast versiooni; kui see on uuem, laadib programm alla PC jaoks sobiva paketi, kontrollib selle suurust ja SHA-256 sõrmejälge ning taaskäivitub uues versioonis. Seda tehakse **ainult siis, kui ükski seanss ei käi ja midagi ei saadeta**: kui seanss on avatud, uus versioon ootab ja paigaldatakse kohe pärast selle lõppu. Sisse jäetud server uueneb ja taaskäivitub ise samade seadetega. Seadeid, võtmeid, sidumisi ja logisid ei puudutata.

Ise uuenevad: Windowsi paigaldaja ja portatiivne zip, portatiivsed tar.gz arhiivid (Linux, Raspberry Pi, Alpine), AppImage, IP-TRX-CTRL.app Macil (teisaldatud kausta Applications või muusse kausta, kuhu kasutaja saab kirjutada).

Süsteemsete paketihaldurite paketid **ei** uuene ise: **.deb** (Debian, Ubuntu, Mint, Raspberry Pi OS), **.rpm** (Fedora, openSUSE), **Arch** ja **Slackware**. Need paigaldab root kausta `/opt` ja need kuuluvad paketihaldurile: programm näitab ainult uue versiooni teadet ning te paigaldate selle sama käsuga nagu esimesel korral. Kui soovite automaatseid uuendusi, kasutage AppImage'it või portatiivset tar.gz-d.

Neid saab välja lülitada menüüs **Seaded › Peaaken** (kast «Automaatsed uuendused»): teade jääb alles koos nupuga «Uuenda kohe». 0.3.0 ja 0.3.1 ise ei uuene: paigaldage 0.3.2 üks kord käsitsi ja hilisemad versioonid saabuvad ise. Sama protokolli uued versioonid suhtlevad varasematega; kui protokoll ühel päeval muutub, joonduvad kaks PC-d esimesel kontrollil (käivitamisel või 6 tunni jooksul).

Võite kasutada ka **brauserit** ilma midagi paigaldamata (alates 0.3.1): vt [docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md).

## Vead ja logid

Programm kirjutab vead faili `errori.log` ja ühenduste logi faili `sessioni.log` andmekaustas:

- Windows: `%APPDATA%\IP-TRX-CTRL` (Win+R, tippige tee ja vajutage Enter)
- Linux ja Raspberry Pi: `~/.config/IP-TRX-CTRL`
- macOS: `~/.config/IP-TRX-CTRL`

Programmist: **Seaded › Ava andmekaust**. Probleemist teatamiseks avage **Issue** ja lisage `errori.log` (ning ühendusprobleemide korral `sessioni.log`). Üksikasjad failis `docs/Registri-e-risoluzione-problemi.md`.

Dokumentatsioon on kaustas `docs`. Kolmandate osapoolte komponentide litsentsimärkused on failis `THIRD-PARTY-NOTICES.txt` ja programmi aknas «Teave ja litsentsid».

Deklareeritud kasutus: raadioamatööride tegevus.

## Ühilduvad versioonid

Serveril ja kliendil peavad olema sama protokolli versioonid:

| Versioonid | Protokoll | Ühildub |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | ainult 0.1.x |
| 0.2.0 – 0.2.8 | 2 | kõik 0.2.x (mõned funktsioonid nõuavad mõlemal PC-l minimaalset versiooni) |
| 0.3.0 – 0.3.9 | 3 | ainult 0.3.x (10-kohaline number, fikseeritud serverikood, mitu klienti serveris, saateturvalisus, panadapter; alates 0.3.1 brauseri juurdepääs; alates 0.3.2 automaatsed uuendused) |

Üksikasjad ja automaatne kontroll: [docs/Versioni-compatibili.md](docs/Versioni-compatibili.md).

## Toeta projekti

IP-TRX-CTRL on tasuta. Kui see on sulle kasulik ja soovid selle arendust toetada: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem).

## Litsents

IP-TRX-CTRL on vaba tarkvara, Copyright (C) 2026 Costantino Cerrotta IC8TEM, levitatakse **GNU Affero General Public License versiooni 3 või hilisema** alusel (AGPL-3.0-or-later, fail [`LICENSE`](LICENSE)), ilma igasuguse garantiita. See on GPL 3 ühe lisaklausliga võrgu kaudu kasutatavatele programmidele: kes programmi muudab ja laseb teistel oma versiooni võrgu kaudu kasutada (näiteks leht «Juurdepääs brauserist»), peab pakkuma neile ka lähtekoodi. Alates 0.3.6; versioonid kuni 0.3.5 jäävad GPL 3.0 või hilisema alla. Teiste projektide GPL 3 koodi (näiteks wfview) saab endiselt kasutada, sest neid kahte litsentsi saab kombineerida. Kolmandate osapoolte komponentide litsentsid on failis `THIRD-PARTY-NOTICES.txt`.
