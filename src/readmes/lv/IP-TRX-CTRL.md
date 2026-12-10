<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

HF radiostacijas tālvadība caur internetu: divvirzienu audio ar AES-256 šifrēšanu (Opus no 0.3.6, 8 kHz PCM vecākās versijās un pārlūkā), CAT vadība ar Hamlib vai TCI (arī radiostacijas audio caur TCI, bez skaņas kartēm un kabeļiem), PTT (CAT, RTS, DTR, VOX, TCI), keyer ar WAV ziņojumiem SSB režīmā un teksta makro CW režīmā, CW ūdenskritums (waterfall) un dekoderis, VFO B ar split, raidīšanas jauda, piekļuve arī no tālruņa, planšetdatora vai datora pārlūka, neko neinstalējot (no 0.3.1), SWR aizsardzība (brīdinājums un raidīšanas bloķēšana), maksimālais raidīšanas laiks, prioritāte tam, kurš atrodas pie radiostacijas, klienti tikai klausīšanai, radiostacijas vadības elementi (NR, NB, Notch, ATT, preamp, AGC, kompresors, squelch, ALC), joslas, solis un atmiņas, radiostacijas panadapters (Icom caur CI-V, SDR caur TCI), servera skaņas karšu izslēgšana. Klientā: digitālās programmas (WSJT-X, JTDX, fldigi…) ar lokālu rigctld un virtuāliem audio kabeļiem, PTT kājas slēdzis un mehāniskā CW atslēga uz seriālā porta, USB un MIDI CW atslēgas (VBand, Vail) ar iambic keyer, QSO žurnāls, ko caur UDP sūta žurnālu programmām (GridTracker, JTAlert, Log4OM), un ADIF eksports. Serverī: vairāki klausītāji vienlaikus, kamēr viens strādā ēterā, un tīklam pieslēgtas Icom radiostacijas (IC-7610, IC-9700, IC-705…) bez USB kabeļiem, kā wfview (no 0.3.6). No 0.3.9: CW dekodēšana ar neironu tīklu DeepCW (arī zem trokšņu līmeņa, ar automātisku precīzo noskaņošanu), SkyRoof stila (VE3NEA) CW ūdenskritums ar kontrastu un paletēm, mazāk RAM un CPU vairs netiek tērēts maršrutētāja meklēšanai. No 0.3.8: šifrēts (TLS) savienojums ar MQTT brokeriem, īslaicīgas atslēgas katrai sesijai un globāls koda mēģinājumu ierobežojums. No 0.3.7: neironu trokšņu slāpēšana (HamNoise) balsij un CW, VOX ar pogu blakus PTT, balss squelch, piezīmes starp operatoru un klausītājiem, QSO ierakstīšana, tiešs IPv6 savienojums ar PCP, serveris bez loga (headless Raspberry Pi, systemd serviss) un WinKeyer emulācija žurnālu programmām. Porti tiek atvērti ar UPnP un pārbaudīti no ārpuses, apgrieztais savienojums un audio caur UDP, kad iespējams.

Viena programma abiem datoriem: **serveris** (šeit pieslēgta radiostacija) un **klients** (operators). Lomas izvēlas pirmajā palaišanā, un tās var samainīt.

Versijas: Windows 10/11 64 un 32 bitu un ARM, Windows 7 SP1, 8 un 8.1 (64 un 32 bitu), Linux (Debian un atvasinājumi, Fedora, openSUSE, Arch, Slackware, Alpine, AppImage visiem), Raspberry Pi 64 un 32 bitu, macOS Apple Silicon un Intel.

## Lejupielāde

Faili atrodas lapā **Releases**; katra laidiena augšpusē ir tabula «Lejupielādējiet versiju savai sistēmai» ar tiešu saiti uz katru pakotni.

| Distribūcija | Lejupielādējamais fails | Atjauninās pati | Piezīmes |
|---|---|---|---|
| **Windows 64 bitu** | `IP-TRX-CTRL-…-win-x64-setup.exe` (portatīvā: `…-win-x64-portatile.zip`) | jā | Hamlib iekļauts; setup piedāvā arī virtuālo audio kabeli VB-CABLE digitālajām programmām |
| **Windows 32 bitu** | `IP-TRX-CTRL-…-win-x86-setup.exe` (portatīvā: `…-win-x86-portatile.zip`) | jā | Hamlib iekļauts |
| **Windows 7 SP1, 8, 8.1** (64 un 32 bitu) | `IP-TRX-CTRL-…-win7-x64-setup.exe` vai `…-win7-x86-setup.exe` (portatīvā: `…-win7-x64-portatile.zip`, `…-win7-x86-portatile.zip`) | jā | no 0.3.5, ar .NET 6 (pēdējo, kas darbojas šajās Windows versijās); Hamlib iekļauts. Pakotnēm `-win-` nepieciešama Windows 10 vai 11 |
| **Windows ARM** (Snapdragon) | `IP-TRX-CTRL-…-win-arm64-setup.exe` (portatīvā: `…-win-arm64-portatile.zip`) | jā | Hamlib iekļauts (x64 rigctld, ko darbina Windows 11 emulācija) |
| **Debian, Ubuntu, Mint** (x86_64) | `ip-trx-ctrl_…_amd64.deb` | nē, paziņo | `sudo apt install ./<file>.deb` instalē arī Hamlib |
| **Fedora, openSUSE, RHEL** | `ip-trx-ctrl-….x86_64.rpm` (vai `.aarch64.rpm`, `.armv7hl.rpm`) | nē, paziņo | `sudo dnf install ./<file>.rpm` vai `sudo zypper install ./<file>.rpm`; ieteicams Hamlib (`hamlib`) |
| **Arch, Manjaro, EndeavourOS, Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst` (vai `-aarch64`) | nē, paziņo | `sudo pacman -U ./<file>.pkg.tar.zst` instalē arī Hamlib |
| **Slackware** (x86_64 un ARM64) | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz` (vai `-aarch64-`) | nē, paziņo | kā root `installpkg <file>.txz` (vēlākām versijām: `upgradepkg`); Hamlib no SlackBuilds |
| **Jebkurš Linux** (x86_64 un ARM64) | `IP-TRX-CTRL-…-x86_64.AppImage` (vai `-aarch64`) | jā | viens fails: padariet to izpildāmu un palaidiet; Hamlib un ALSA no sistēmas |
| **Linux x86_64 portatīvā** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | jā | izpakojiet un palaidiet; Hamlib no pakotņu pārvaldnieka |
| **Linux i686** (32 bitu) | — | — | nav pieejama: .NET 8, uz kura programma ir veidota, 32 bitu Linux datoriem nepastāv |
| **Alpine Linux** (musl, x86_64 un ARM64) | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz` (vai `-linux-musl-arm64-`) | jā | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi (ARM)** | `ip-trx-ctrl_…_arm64.deb` (Raspberry Pi OS 64 bitu) vai `…_armhf.deb` (32 bitu) | nē, paziņo | `sudo apt install ./<file>.deb` instalē arī Hamlib; automātiskai atjaunināšanai ir portatīvā `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` vai `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | portatīvā atjauninās | Hamlib no SlackBuilds (`hamlib`) |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`, `ip-trx-ctrl-….armv7hl.rpm` vai `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | portatīvā atjauninās | 32 bitu ARM; Hamlib no pakotņu pārvaldnieka |
| **FreeBSD amd64** | — | — | nav pieejama: .NET 8 nav oficiālas FreeBSD versijas (tikai kopienas būvējumi, kas nav piemēroti programmai, kura vada raidītāju) |
| **macOS** | `…-osx-arm64.dmg` (Apple Silicon) vai `…-osx-x64.dmg` (Intel); tikai lietotne: `…-app.zip` | jā, ja lietotne atrodas mapē Applications vai citā mapē ar rakstīšanas tiesībām | Hamlib ar `brew install hamlib`; pirmajā palaišanā ar labo peles pogu uz lietotnes › Open |

### Instalēšana ar pakotņu pārvaldnieku

**macOS — Homebrew** (Apple Silicon un Intel, [ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)):

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget**: `winget install ic8tem.IP-TRX-CTRL` (x64, x86 un ARM64), tiklīdz Microsoft pieņems pakotni ([pieprasījums](https://github.com/microsoft/winget-pkgs/pull/494933)).

## Automātiskā atjaunināšana

Sākot no **0.3.2**, programma atjaunina sevi pati. Palaišanas brīdī un pēc tam ik pēc 6 stundām tā pārbauda jaunāko šeit GitHub publicēto versiju; ja tā ir jaunāka, tā lejupielādē datoram atbilstošo pakotni, pārbauda tās izmēru un SHA-256 nospiedumu un restartējas jaunajā versijā. Tā to dara **tikai tad, kad nenotiek neviena sesija un nekas netiek raidīts**: ja sesija ir atvērta, jaunā versija gaida un tiek instalēta, tiklīdz sesija beidzas. Ieslēgts atstāts serveris atjauninās un restartējas pats, ar tiem pašiem iestatījumiem. Iestatījumi, atslēgas, sapārošanas un žurnāli netiek skarti.

Pašas atjauninās: Windows instalētājs un portatīvais zip, portatīvie tar.gz arhīvi (Linux, Raspberry Pi, Alpine), AppImage, IP-TRX-CTRL.app uz Mac (pārvietota uz Applications vai citu mapi, kurā lietotājs var rakstīt).

Sistēmas pakotņu pārvaldnieku pakotnes pašas **neatjauninās**: **.deb** (Debian, Ubuntu, Mint, Raspberry Pi OS), **.rpm** (Fedora, openSUSE), **Arch** un **Slackware**. Tās instalē root mapē `/opt`, un tās pieder pakotņu pārvaldniekam: programma tikai parāda paziņojumu par jauno versiju, un jūs to instalējat ar to pašu komandu kā pirmo reizi. Ja vēlaties automātisku atjaunināšanu, izmantojiet AppImage vai portatīvo tar.gz.

To var izslēgt sadaļā **Settings › Main window** (rūtiņa «Automatic updates»): paziņojums paliek, ar pogu «Update now». 0.3.0 un 0.3.1 pašas neatjauninās: vienreiz instalējiet 0.3.2 manuāli, un vēlākās versijas pienāks pašas. Jaunas tā paša protokola versijas sazinās ar vecākām; ja kādu dienu protokols mainīsies, abi datori saskaņosies pirmajā pārbaudē (palaišanas brīdī vai 6 stundu laikā).

Varat izmantot arī **pārlūku**, neko neinstalējot (no 0.3.1): skatīt [docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md).

## Kļūdas un žurnāli

Programma raksta kļūdas failā `errori.log` un savienojumu žurnālu failā `sessioni.log`, datu mapē:

- Windows: `%APPDATA%\IP-TRX-CTRL` (Win+R, ierakstiet ceļu un nospiediet Enter)
- Linux un Raspberry Pi: `~/.config/IP-TRX-CTRL`
- macOS: `~/.config/IP-TRX-CTRL`

No programmas: **Settings › Open data folder**. Lai ziņotu par problēmu, atveriet **Issue** un pievienojiet `errori.log` (un `sessioni.log` savienojuma problēmu gadījumā). Sīkāka informācija failā `docs/Registri-e-risoluzione-problemi.md`.

Dokumentācija atrodas mapē `docs`. Trešo pušu komponentu licenču piezīmes ir failā `THIRD-PARTY-NOTICES.txt` un programmas logā «About and licenses».

Deklarētā izmantošana: radioamatieru darbība.

## Savietojamās versijas

Serverim un klientam jābūt viena protokola versijām:

| Versijas | Protokols | Savietojams ar |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | tikai 0.1.x |
| 0.2.0 – 0.2.8 | 2 | visām 0.2.x (dažām funkcijām nepieciešama minimālā versija abos datoros) |
| 0.3.0 – 0.3.9 | 3 | tikai 0.3.x (10 ciparu numurs, fiksēts servera kods, vairāki klienti serverī, raidīšanas drošība, panadapters; no 0.3.1 piekļuve no pārlūka; no 0.3.2 automātiskā atjaunināšana) |

Sīkāka informācija un automātiska pārbaude: [docs/Versioni-compatibili.md](docs/Versioni-compatibili.md).

## Atbalstiet projektu

IP-TRX-CTRL ir bezmaksas. Ja tā jums noder un vēlaties atbalstīt tās izstrādi: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem).

## Licence

IP-TRX-CTRL ir brīva programmatūra, Copyright (C) 2026 Costantino Cerrotta IC8TEM, izplatīta saskaņā ar **GNU Affero General Public License 3. vai jaunāku versiju** (AGPL-3.0-or-later, fails [`LICENSE`](LICENSE)), bez jebkādām garantijām. Tā ir GPL 3 ar vienu papildu klauzulu programmām, kuras izmanto tīklā: kas modificē programmu un ļauj citiem izmantot savu versiju tīklā (piemēram, lapu «Browser access»), tam jāpiedāvā viņiem arī pirmkods. No 0.3.6; versijas līdz 0.3.5 paliek GPL 3.0 vai jaunākas versijas licencē. Citu projektu GPL 3 kodu (piemēram, wfview) joprojām var izmantot, jo abas licences var apvienot. Trešo pušu komponentu licences ir failā `THIRD-PARTY-NOTICES.txt`.
