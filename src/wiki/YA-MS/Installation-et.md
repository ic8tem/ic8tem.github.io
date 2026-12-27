[English](Installation) · [Italiano](Installation-it) · [Deutsch](Installation-de) · [Nederlands](Installation-nl) · [Français](Installation-fr) · [Español](Installation-es) · [Português](Installation-pt) · [Português (Brasil)](Installation-pt-br) · [Dansk](Installation-da) · [Norsk](Installation-nb) · [Svenska](Installation-sv) · [Íslenska](Installation-is) · **Eesti** · [Lietuvių](Installation-lt) · [Latviešu](Installation-lv) · [Polski](Installation-pl) · [Čeština](Installation-cs) · [Magyar](Installation-hu) · [Română](Installation-ro) · [Ελληνικά](Installation-el) · [Русский](Installation-ru) · [Українська](Installation-uk) · [Türkçe](Installation-tr) · [Afrikaans](Installation-af) · [العربية](Installation-ar) · [עברית](Installation-he) · [اردو](Installation-ur) · [हिन्दी](Installation-hi) · [বাংলা](Installation-bn) · [ไทย](Installation-th) · [Bahasa Indonesia](Installation-id) · [Tagalog](Installation-tl) · [日本語](Installation-ja) · [한국어](Installation-ko) · [中文](Installation-zh) · [中文 (繁體)](Installation-zh-tw)

# Paigaldamine

Kõik paketid on lehel **[Releases](https://github.com/ic8tem/YA-MS/releases)** (allpool toodud failinimedes on `x.y.z` versioon, nt `1.2.0`). Midagi ei pea kompileerima ega lisaks paigaldama: iga pakett sisaldab .NET 8 käituskeskkonda.

| Süsteem | Fail | Paigaldatakse kausta |
|---|---|---|
| Windows (64-bitine) | `YA-MS-x.y.z-windows-x64-setup.exe` (paigaldaja) | `C:\YA-MS` |
| Windows (64-bitine), kaasaskantav | `YA-MS-x.y.z-windows-x64-portatile.zip` | mis tahes kaust, kuhu saad kirjutada |
| Windows (32-bitine, Windows 10/11) | `YA-MS-x.y.z-windows-x86-setup.exe` või `...-windows-x86-portatile.zip` | `C:\YA-MS` |
| Windows ARM-il (64-bitine, Snapdragoniga arvutid) | `YA-MS-x.y.z-windows-arm64-setup.exe` või `...-windows-arm64-portatile.zip` | `C:\YA-MS` |
| Windows 7 SP1 / 8 / 8.1 (x64, x86: `-windows7-x86-`) | `YA-MS-x.y.z-windows7-x64-setup.exe` või `...-windows7-x64-portatile.zip` | `C:\YA-MS` |
| Linux (64-bitine): Debian, Ubuntu, Mint | `ya-ms_x.y.z_amd64.deb` | `~/YA-MS` (kopeeritakse sinna esimesel käivitusel) |
| Linux (64-bitine), mis tahes distributsioon | `YA-MS-x.y.z-linux-x64.tar.gz` (kaasaskantav või `./installa.sh` abil) | `~/YA-MS` või mis tahes kaust |
| Linux (64-bitine): Fedora, openSUSE | `ya-ms-x.y.z.x86_64.rpm` (x86_64), `ya-ms-x.y.z.aarch64.rpm` (ARM64), `ya-ms-x.y.z.armv7hl.rpm` (ARM 32) | `~/YA-MS` (kopeeritakse sinna esimesel käivitusel) |
| Arch, Manjaro, EndeavourOS, Arch Linux ARM | `ya-ms-x.y.z-1-x86_64.pkg.tar.zst`, `ya-ms-x.y.z-1-aarch64.pkg.tar.zst` | `~/YA-MS` (kopeeritakse sinna esimesel käivitusel) |
| Slackware64, Slackware ARM64 | `ya-ms-x.y.z-x86_64-1_ic8tem.txz`, `ya-ms-x.y.z-aarch64-1_ic8tem.txz` | `~/YA-MS` (kopeeritakse sinna esimesel käivitusel) |
| AppImage (x86_64, aarch64) | `YA-MS-x.y.z-x86_64.AppImage`, `YA-MS-x.y.z-aarch64.AppImage` | `~/YA-MS` (kopeeritakse sinna esimesel käivitusel) |
| Alpine Linux (musl) | `YA-MS-x.y.z-alpine-x64.tar.gz`, `YA-MS-x.y.z-alpine-arm64.tar.gz` | `~/YA-MS` või mis tahes kaust |
| Raspberry Pi 3/4/5, 400/500 (Raspberry Pi OS 64-bitine) | `YA-MS-x.y.z-raspberry-pi-64bit.tar.gz` | `~/YA-MS` |
| Raspberry Pi 2/3/4 (Raspberry Pi OS 32-bitine) | `YA-MS-x.y.z-raspberry-pi-32bit.tar.gz` | `~/YA-MS` |
| Raspberry Pi, Debiani pakett | `ya-ms_x.y.z_arm64.deb` (64-bitine) või `ya-ms_x.y.z_armhf.deb` (32-bitine) | `~/YA-MS` (kopeeritakse sinna esimesel käivitusel) |
| Linux ARM 64-bitine, mis tahes distributsioon (nt Slackware ARM64) | `YA-MS-x.y.z-linux-arm64.tar.gz` (kaasaskantav või `./installa.sh` abil) | `~/YA-MS` või mis tahes kaust |
| Linux armv7l (ARM 32-bitine), mis tahes distributsioon | `YA-MS-x.y.z-linux-armv7l.tar.gz` (kaasaskantav või `./installa.sh` abil) | `~/YA-MS` või mis tahes kaust |
| macOS, Apple silicon (M1/M2/M3/M4) | `YA-MS-x.y.z-mac-apple-silicon.dmg` | `~/YA-MS` |
| macOS, Intel | `YA-MS-x.y.z-mac-intel.dmg` | `~/YA-MS` |
| macOS, ainult rakendus | `YA-MS-x.y.z-mac-apple-silicon-app.zip` või `...-mac-intel-app.zip` | kaust, kuhu `YA-MS.app` lahti pakid |

**Programm ja selle kaust `data` on alati koos** YA-MS-i kaustas: kõik andmed ja seaded on seal (ei AppData-t ega süsteemikaustu). Vt [Seaded ja andmekaust](Settings-and-Data-Folder-et).

## Windows

### Paigaldaja
1. Laadi alla `YA-MS-x.y.z-windows-x64-setup.exe` ja käivita see.
2. Kui **SmartScreen** näitab "Windows protected your PC": *More info* → *Run anyway* (programm ei ole allkirjastatud kommertssertifikaadiga).
3. YA-MS paigaldatakse kausta **`C:\YA-MS`**, **ilma administraatoriõigusteta**, koos Start-menüü ikooni ja soovi korral töölaua ikooniga.

### Kaasaskantav
Paki `YA-MS-x.y.z-windows-x64-portatile.zip` lahti kuhu soovid (kausta, kuhu saad kirjutada, mitte *Program Files*) ja käivita `YA-MS.exe`. Kogu kausta võid kopeerida USB-mälupulgale või teise arvutisse.

## Linux

1. Paki lahti `YA-MS-x.y.z-linux-x64.tar.gz`.
2. Käivita lahtipakitud kaustast:
   ```sh
   ./installa.sh
   ```
3. Skript kopeerib YA-MS-i kausta **`~/YA-MS`** (root-õigusi pole vaja) ja lisab **YA-MS-i** rakenduste menüüsse (kategooria *HamRadio*). Programmi saab käivitada ka käsuga `~/YA-MS/YA-MS`.

### Debiani pakett (.deb)
Debianis, Ubuntus, Mintis ja Raspberry Pi OS-is võid selle asemel paigaldada `ya-ms_x.y.z_amd64.deb` (Raspberry Pi puhul `_arm64.deb` / `_armhf.deb`):
```sh
sudo apt install ./ya-ms_x.y.z_amd64.deb
```
Pakett paigutab programmi kausta `/opt/ya-ms` ja lisab **YA-MS-i** menüüsse. Esimesel käivitusel (ja pärast iga uut versiooni) kopeerib programm end kausta **`~/YA-MS`** ja töötab sealt, nii et kaust `data` jääb programmi kõrvale ja sinu seaded säilivad.

### Kaasaskantav
`.tar.gz` töötab ka ilma paigaldamata: paki see lahti ükskõik kuhu, kuhu saad kirjutada, ja käivita samast kaustast `./YA-MS`.

Jaapani teksti jaoks võib olla vaja Noto CJK fonte: vt [Tõrkeotsing](Troubleshooting-FAQ-et#linux-jaapani-tekst-kuvatakse-kastikestena).

## Raspberry Pi

Sama toiming nagu Linuxis: paki lahti `YA-MS-x.y.z-raspberry-pi-64bit.tar.gz` (või 32-bitise Raspberry Pi OS-i korral `-32bit`) ja käivita lahtipakitud kaustast `./installa.sh`.

- Et teada saada, milline süsteem sul on, sisesta terminali `uname -m`: `aarch64` → 64-bitine pakett, `armv7l` → 32-bitine pakett.
- Toetatud: Raspberry Pi 2 (ainult 32-bitine), 3, 4, 5, 400 ja 500, Raspberry Pi OS-i töölauaversiooniga. **Ei ole toetatud:** Pi Zero / Zero W ja Pi 1 (ARMv6 protsessor, .NET seal ei tööta); Pi Zero 2 W töötab 64-bitise paketiga, kuid 512 MB RAM-i on napp.
- Soovitatav on Pi 4 või 5 vähemalt 2 GB RAM-iga; esimene käivitus võtab mõne sekundi kauem kui PC-l.

## macOS

1. Vali õige fail: `-mac-apple-silicon.dmg` protsessoritele M1/M2/M3/M4, `-mac-intel.dmg` Inteli Macidele.
2. Ava `.dmg`, **paremklõps failil "Installa YA-MS.command" → Open** ja kinnita.
3. Skript kopeerib `YA-MS.app` kausta **`~/YA-MS`** ja avab selle.

Teise võimalusena sisaldab `YA-MS-x.y.z-mac-apple-silicon-app.zip` / `-mac-intel-app.zip` ainult rakendust `YA-MS.app`: paki see lahti enda valitud kausta (kuhu saad kirjutada). Andmed asuvad kaustas `~/Library/Application Support/YA-MS`. Esimesel korral paremklõps → **Open**.

Programm ei ole Apple'i poolt allkirjastatud, seega küsib macOS esimesel korral kinnitust; vt [Tõrkeotsing](Troubleshooting-FAQ-et#macos-ei-saa-avada-sest-arendaja-on-tuvastamata).

## Esimene käivitus

- **Euroopa kaart** (Natural Earthi rannajooned ja piirid) laaditakse esimesel korral automaatselt alla kausta `data/mappa`: internetiühendust on vaja üks kord.
- **Radariandmed** (Collm, Sodankylä) laaditakse kohe alla ja seejärel kontrollitakse neid iga 5 minuti järel.
- Kasutajaliides käivitub sinu süsteemi keeles, kui see on üks 36-st saadaolevast, muidu itaalia keeles; keelt saab muuta paremal üleval (vt [Seaded](Settings-and-Data-Folder-et#keel)).

## Uuendamine

Paigalda uus versioon **vana peale** (sama paigaldaja, sama kaust). Seaded (`config.ini`), vooarhiivid ja kaart jäävad kausta `data`. Kausta `data/lingue` tõlkefailid asendatakse, kui uued on värskemad.

**Alates versioonist 1.8.0 uuendab YA-MS end ise.** Käivitamisel kontrollib see kord päevas GitHubis, kas on uus versioon, ja pakub seda; alumise riba nupp **Uuendused** kontrollib käsitsi. *Uuenda kohe* laadib alla sinu süsteemi kaasaskantava paketi, asendab programmi failid, jätab alles kausta `data` (muutuvad programmifailid kopeeritakse enne kausta `data/backup/v<vana versioon>`) ja taaskäivitub; programmi kaust peab olema kirjutatav. Kui käivitamisel puuduvad programmifailid (kaustas `data` või `doc`), loetleb aken need ja pakub nende uuesti allalaadimist GitHubist. Uute versioonide otsimise lõpetamiseks pane `config.ini` faili `controlla_aggiornamenti=0`.

Alates versioonist 1.8.6 on uuendused automaatsed ja vaiksed: käivitamisel ja seejärel iga 30 minuti järel kontrollib YA-MS GitHubi ning uue versiooni olemasolul laadib selle alla, paigaldab ja käivitub ise uuesti midagi küsimata (seda näitab ainult olekuriba). Ka puuduvad failid laaditakse uuesti alla küsimata. Allpool kirjeldatud aken ilmub ainult nupule "Uuendused" vajutades või kui kirjutad faili data/config.ini rea aggiornamenti_automatici=0.

## Lähtekoodist ehitamine (ainult arendajatele)

Paigaldajad toodab GitHub Actions (`.github/workflows/build.yml`) iga `release` haru uuendusega (versioon võetakse failist `VERSION`), mis loob ka väljalaske `vX.Y.Z`. Kohalikult:

```sh
dotnet publish YA-MS.csproj -c Release -r win-x64 --self-contained true     # või linux-x64, linux-arm64, linux-arm, osx-arm64
```

Dokumendid (kõik keeled) luuakse uuesti käsuga `tools/build_documenti.sh`.

Edasi: [Alustamine](Getting-Started-et).
