<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

HF rádió távvezérlése interneten keresztül: kétirányú hang AES-256 titkosítással (Opus a 0.3.6-tól, 8 kHz-es PCM a korábbi verziókkal és a böngészővel), CAT-vezérlés Hamlibbel vagy TCI-vel (a rádió hangja is TCI-n, hangkártyák és kábelek nélkül), PTT (CAT, RTS, DTR, VOX, TCI), keyer WAV üzenetekkel SSB-ben és szövegmakrókkal CW-ben, CW vízesés és dekóder, VFO B splittel, adóteljesítmény, hozzáférés telefon, tablet vagy PC böngészőjéből is, semmit sem kell telepíteni (a 0.3.1-től), SWR-védelem (figyelmeztetés és adásletiltás), maximális adásidő, elsőbbség annak, aki a rádiónál ül, csak hallgató kliensek, rádióvezérlők (NR, NB, Notch, ATT, előerősítő, AGC, kompresszor, zajzár, ALC), sávok, lépésköz és memóriák, a rádió panadaptere (Icom CI-V-n, SDR TCI-n), a szerver hangkártyáinak némítása. A kliensen: digitális programok (WSJT-X, JTDX, fldigi…) helyi rigctld-vel és virtuális hangkábelekkel, PTT lábkapcsoló és mechanikus CW billentyű soros porton, USB és MIDI CW billentyűk (VBand, Vail) jambikus keyerrel, QSO-log UDP-n a logprogramoknak (GridTracker, JTAlert, Log4OM) és ADIF export. A szerveren: egyszerre több hallgató, miközben egy operátor forgalmaz, és hálózatra kötött Icom rádiók (IC-7610, IC-9700, IC-705…) USB-kábel nélkül, mint a wfview (a 0.3.6-tól). A 0.3.9-től: CW dekódolás a DeepCW neurális hálózattal (a zaj alatt is, automatikus finomhangolással), SkyRoof-stílusú CW vízesés (VE3NEA) kontraszttal és palettákkal, kevesebb RAM, és nincs a router keresésére pazarolt CPU. A 0.3.8-tól: titkosított (TLS) kapcsolat az MQTT brókerekkel, minden munkamenethez ideiglenes kulcsok és globális korlát a kódpróbálkozásokra. A 0.3.7-től: neurális zajcsökkentés (HamNoise) beszédhez és CW-hez, VOX a PTT melletti gombbal, beszéd-zajzár, jegyzetek az operátor és a hallgatók között, QSO-felvétel, közvetlen IPv6 kapcsolat PCP-vel, ablak nélküli szerver (headless Raspberry Pi, systemd szolgáltatás) és WinKeyer-emuláció a logprogramokhoz. A portok UPnP-vel nyílnak és kívülről ellenőrizve vannak, fordított kapcsolat és hang UDP-n, amikor lehetséges.

Egyetlen program mindkét PC-re: **szerver** (ide van kötve a rádió) és **kliens** (az operátor). A szerepek az első indításkor választhatók ki, és felcserélhetők.

Verziók: Windows 10/11 64 és 32 bites és ARM, Windows 7 SP1, 8 és 8.1 (64 és 32 bites), Linux (Debian és származékai, Fedora, openSUSE, Arch, Slackware, Alpine, AppImage mindegyikhez), Raspberry Pi 64 és 32 bites, macOS Apple Silicon és Intel.

## Letöltés

A fájlok a **Releases** oldalon vannak; minden kiadás tetején ott a «Töltsd le a rendszerednek megfelelő verziót» táblázat, közvetlen hivatkozással minden csomaghoz.

| Disztribúció | Letöltendő fájl | Magától frissül | Megjegyzések |
|---|---|---|---|
| **Windows 64 bites** | `IP-TRX-CTRL-…-win-x64-setup.exe` (hordozható: `…-win-x64-portatile.zip`) | igen | Hamlib mellékelve; a telepítő felajánlja a VB-CABLE virtuális hangkábelt is a digitális programokhoz |
| **Windows 32 bites** | `IP-TRX-CTRL-…-win-x86-setup.exe` (hordozható: `…-win-x86-portatile.zip`) | igen | Hamlib mellékelve |
| **Windows 7 SP1, 8, 8.1** (64 és 32 bites) | `IP-TRX-CTRL-…-win7-x64-setup.exe` vagy `…-win7-x86-setup.exe` (hordozható: `…-win7-x64-portatile.zip`, `…-win7-x86-portatile.zip`) | igen | a 0.3.5-től, .NET 6-tal (az utolsó, amely ezeken a Windows-verziókon fut); Hamlib mellékelve. A `-win-` csomagokhoz Windows 10 vagy 11 kell |
| **Windows ARM** (Snapdragon) | `IP-TRX-CTRL-…-win-arm64-setup.exe` (hordozható: `…-win-arm64-portatile.zip`) | igen | Hamlib mellékelve (x64 rigctld, a Windows 11 emulációjával fut) |
| **Debian, Ubuntu, Mint** (x86_64) | `ip-trx-ctrl_…_amd64.deb` | nem, csak értesít | a `sudo apt install ./<file>.deb` a Hamlibet is telepíti |
| **Fedora, openSUSE, RHEL** | `ip-trx-ctrl-….x86_64.rpm` (vagy `.aarch64.rpm`, `.armv7hl.rpm`) | nem, csak értesít | `sudo dnf install ./<file>.rpm` vagy `sudo zypper install ./<file>.rpm`; Hamlib ajánlott (`hamlib`) |
| **Arch, Manjaro, EndeavourOS, Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst` (vagy `-aarch64`) | nem, csak értesít | a `sudo pacman -U ./<file>.pkg.tar.zst` a Hamlibet is telepíti |
| **Slackware** (x86_64 és ARM64) | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz` (vagy `-aarch64-`) | nem, csak értesít | rootként `installpkg <file>.txz` (későbbi verziók: `upgradepkg`); Hamlib a SlackBuildsből |
| **Bármely Linux** (x86_64 és ARM64) | `IP-TRX-CTRL-…-x86_64.AppImage` (vagy `-aarch64`) | igen | egyetlen fájl: tedd futtathatóvá és indítsd el; Hamlib és ALSA a rendszerből |
| **Linux x86_64 hordozható** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | igen | csomagold ki és indítsd el; Hamlib a csomagkezelőből |
| **Linux i686** (32 bites) | — | — | nem elérhető: a .NET 8, amelyre a program épül, nem létezik 32 bites PC-s Linuxra |
| **Alpine Linux** (musl, x86_64 és ARM64) | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz` (vagy `-linux-musl-arm64-`) | igen | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi (ARM)** | `ip-trx-ctrl_…_arm64.deb` (Raspberry Pi OS 64 bites) vagy `…_armhf.deb` (32 bites) | nem, csak értesít | a `sudo apt install ./<file>.deb` a Hamlibet is telepíti; az automatikus frissítéshez ott a hordozható `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` vagy `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | a hordozható igen | Hamlib a SlackBuildsből (`hamlib`) |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`, `ip-trx-ctrl-….armv7hl.rpm` vagy `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | a hordozható igen | 32 bites ARM; Hamlib a csomagkezelőből |
| **FreeBSD amd64** | — | — | nem elérhető: a .NET 8-nak nincs hivatalos FreeBSD-verziója (csak közösségi buildek, amelyek nem alkalmasak adót vezérlő programhoz) |
| **macOS** | `…-osx-arm64.dmg` (Apple Silicon) vagy `…-osx-x64.dmg` (Intel); csak az alkalmazás: `…-app.zip` | igen, ha az alkalmazás az Applications vagy más írható mappában van | Hamlib a `brew install hamlib` paranccsal; első indításkor jobb klikk az alkalmazáson › Megnyitás |

### Telepítés csomagkezelővel

**macOS — Homebrew** (Apple Silicon és Intel, [ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)):

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget**: `winget install ic8tem.IP-TRX-CTRL` (x64, x86 és ARM64), amint a Microsoft elfogadja a csomagot ([kérelem](https://github.com/microsoft/winget-pkgs/pull/494933)).

## Automatikus frissítések

A **0.3.2**-től a program magától frissül. Indításkor, majd 6 óránként ellenőrzi az itt, a GitHubon közzétett legújabb verziót; ha újabb, letölti a PC-hez való csomagot, ellenőrzi a méretét és az SHA-256 ujjlenyomatát, és az új verzióval újraindul. Ezt **csak akkor teszi, ha nincs folyamatban munkamenet és nincs adás**: ha egy munkamenet nyitva van, az új verzió vár, és annak végeztével azonnal települ. A bekapcsolva hagyott szerver magától frissül és újraindul, ugyanazokkal a beállításokkal. A beállításokhoz, kulcsokhoz, párosításokhoz és naplókhoz nem nyúl.

Magától frissülnek: a Windows-telepítő és a hordozható zip, a hordozható tar.gz archívumok (Linux, Raspberry Pi, Alpine), az AppImage, valamint a Macen az IP-TRX-CTRL.app (ha az Applications mappába vagy más, a felhasználó által írható mappába került).

A rendszer csomagkezelőinek csomagjai **nem** frissülnek maguktól: **.deb** (Debian, Ubuntu, Mint, Raspberry Pi OS), **.rpm** (Fedora, openSUSE), **Arch** és **Slackware**. Ezeket a root telepíti az `/opt` mappába, és a csomagkezelőhöz tartoznak: a program csak az új verzióról szóló értesítést mutatja, te pedig ugyanazzal a paranccsal telepíted, mint először. Ha automatikus frissítést szeretnél, használd az AppImage-et vagy a hordozható tar.gz-t.

Kikapcsolhatók a **Beállítások › Főablak** menüben («Automatikus frissítések» jelölőnégyzet): az értesítés megmarad, a «Frissítés most» gombbal. A 0.3.0 és a 0.3.1 nem frissül magától: egyszer kézzel telepítsd a 0.3.2-t, és a későbbi verziók már maguktól érkeznek. Ugyanazon protokoll új verziói kommunikálnak a korábbiakkal; ha egy nap a protokoll megváltozik, a két PC az első ellenőrzéskor (indításkor vagy 6 órán belül) igazodik egymáshoz.

A **böngészőt** is használhatod, semmit sem kell telepíteni (a 0.3.1-től): lásd [docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md).

## Hibák és naplók

A program a hibákat az `errori.log`, a kapcsolati naplót a `sessioni.log` fájlba írja, az adatmappában:

- Windows: `%APPDATA%\IP-TRX-CTRL` (Win+R, írd be az útvonalat, és nyomj Entert)
- Linux és Raspberry Pi: `~/.config/IP-TRX-CTRL`
- macOS: `~/.config/IP-TRX-CTRL`

A programból: **Beállítások › Adatmappa megnyitása**. Probléma jelzéséhez nyiss egy **Issue**-t, és csatold az `errori.log` fájlt (kapcsolati problémáknál a `sessioni.log`-ot is). Részletek a `docs/Registri-e-risoluzione-problemi.md` fájlban.

A dokumentáció a `docs` mappában található. A harmadik féltől származó összetevők licencmegjegyzései a `THIRD-PARTY-NOTICES.txt` fájlban és a program «Névjegy és licencek» ablakában vannak.

Deklarált felhasználás: rádióamatőr tevékenység.

## Kompatibilis verziók

A szervernek és a kliensnek azonos protokollú verzióval kell rendelkeznie:

| Verziók | Protokoll | Kompatibilis ezekkel |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | csak 0.1.x |
| 0.2.0 – 0.2.8 | 2 | minden 0.2.x (egyes funkciókhoz mindkét PC-n minimális verzió szükséges) |
| 0.3.0 – 0.3.9 | 3 | csak 0.3.x (10 jegyű szám, rögzített szerverkód, több kliens a szerveren, adásbiztonság, panadapter; a 0.3.1-től böngészős hozzáférés; a 0.3.2-től automatikus frissítések) |

Részletek és automatikus ellenőrzés: [docs/Versioni-compatibili.md](docs/Versioni-compatibili.md).

## A projekt támogatása

Az IP-TRX-CTRL ingyenes. Ha hasznosnak találod, és támogatni szeretnéd a fejlesztését: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem).

## Licenc

Az IP-TRX-CTRL szabad szoftver, Copyright (C) 2026 Costantino Cerrotta IC8TEM, a **GNU Affero General Public License 3. vagy későbbi verziója** alatt terjesztve (AGPL-3.0-or-later, [`LICENSE`](LICENSE) fájl), mindenféle garancia nélkül. Ez a GPL 3 egy további záradékkal a hálózaton keresztül használt programokra: aki módosítja a programot, és mások számára hálózaton keresztül elérhetővé teszi a saját változatát (például a «Böngészős hozzáférés» oldalt), annak a forráskódot is fel kell ajánlania nekik. A 0.3.6-tól; a 0.3.5-ig terjedő verziók a GPL 3.0 vagy későbbi alatt maradnak. Más projektek GPL 3 kódja (például a wfview-é) továbbra is felhasználható, mert a két licenc kombinálható. A harmadik féltől származó összetevők licencei a `THIRD-PARTY-NOTICES.txt` fájlban vannak.
