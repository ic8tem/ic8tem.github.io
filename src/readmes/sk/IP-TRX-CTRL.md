<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

Diaľkové ovládanie KV rádiostanice cez internet: obojsmerný zvuk so šifrovaním AES-256 (Opus od 0.3.6, 8 kHz PCM v starších verziách a v prehliadači), ovládanie CAT cez Hamlib alebo TCI (aj zvuk rádiostanice cez TCI, bez zvukových kariet a káblov), PTT (CAT, RTS, DTR, VOX, TCI), kľúčovač so správami WAV v SSB a textovými makrami v CW, CW vodopád a dekodér, VFO B so splitom, vysielací výkon, prístup aj z prehliadača telefónu, tabletu alebo PC bez inštalácie čohokoľvek (od 0.3.1), ochrana PSV (varovanie a blokovanie vysielania), maximálny čas vysielania, prednosť pre toho, kto je pri rádiostanici, klienti iba na počúvanie, ovládacie prvky rádiostanice (NR, NB, Notch, ATT, predzosilňovač, AGC, kompresor, squelch, ALC), pásma, krok a pamäte, panadapter rádiostanice (Icom cez CI-V, SDR cez TCI), stlmenie zvukových kariet servera. Na klientovi: digitálne programy (WSJT-X, JTDX, fldigi…) s lokálnym rigctld a virtuálnymi zvukovými káblami, nožný spínač PTT a mechanický telegrafný kľúč na sériovom porte, USB a MIDI CW kľúče (VBand, Vail) s jambickým kľúčovačom, QSO denník posielaný cez UDP do logovacích programov (GridTracker, JTAlert, Log4OM) a export ADIF. Na serveri: viacero poslucháčov naraz, kým jeden operátor vysiela, a sieťovo pripojené rádiostanice Icom (IC-7610, IC-9700, IC-705…) bez USB káblov, ako wfview (od 0.3.6). Od 0.3.9: dekódovanie CW neurónovou sieťou DeepCW (aj pod úrovňou šumu, s automatickým jemným dolaďovaním), CW vodopád v štýle SkyRoof (VE3NEA) s kontrastom a paletami, menej RAM a žiadny procesorový čas zbytočne strávený hľadaním routera. Od 0.3.8: šifrované (TLS) spojenie s MQTT brokermi, efemérne kľúče pre každú reláciu a globálny limit pokusov o zadanie kódu. Od 0.3.7: neurónová redukcia šumu (HamNoise) pre hlas a CW, VOX s tlačidlom vedľa PTT, hlasový squelch, poznámky medzi operátorom a poslucháčmi, nahrávanie QSO, priame pripojenie IPv6 s PCP, server bez okna (Raspberry Pi bez monitora, služba systemd) a emulácia WinKeyer pre logovacie programy. Porty otvárané cez UPnP a kontrolované zvonku, reverzné pripojenie a zvuk cez UDP, keď je to možné.

Jediný program pre oba počítače: **server** (tu je pripojená rádiostanica) a **klient** (operátor). Úlohy sa volia pri prvom spustení a dajú sa zameniť.

Verzie: Windows 10/11 64 a 32 bit a ARM, Windows 7 SP1, 8 a 8.1 (64 a 32 bit), Linux (Debian a odvodené, Fedora, openSUSE, Arch, Slackware, Alpine, AppImage pre všetky), Raspberry Pi 64 a 32 bit, macOS Apple Silicon a Intel.

## Stiahnutie

Súbory sú na stránke **Releases**; v hornej časti každého vydania je tabuľka «Stiahnite si verziu pre svoj systém» s priamym odkazom na každý balík.

| Distribúcia | Súbor na stiahnutie | Aktualizuje sa sám | Poznámky |
|---|---|---|---|
| **Windows 64 bit** | `IP-TRX-CTRL-…-win-x64-setup.exe` (prenosná verzia: `…-win-x64-portatile.zip`) | áno | Hamlib je súčasťou; inštalátor ponúka aj virtuálny zvukový kábel VB-CABLE pre digitálne programy |
| **Windows 32 bit** | `IP-TRX-CTRL-…-win-x86-setup.exe` (prenosná verzia: `…-win-x86-portatile.zip`) | áno | Hamlib je súčasťou |
| **Windows 7 SP1, 8, 8.1** (64 a 32 bit) | `IP-TRX-CTRL-…-win7-x64-setup.exe` alebo `…-win7-x86-setup.exe` (prenosná verzia: `…-win7-x64-portatile.zip`, `…-win7-x86-portatile.zip`) | áno | od 0.3.5, s .NET 6 (posledným, ktorý beží na týchto verziách Windows); Hamlib je súčasťou. Balíky `-win-` vyžadujú Windows 10 alebo 11 |
| **Windows ARM** (Snapdragon) | `IP-TRX-CTRL-…-win-arm64-setup.exe` (prenosná verzia: `…-win-arm64-portatile.zip`) | áno | Hamlib je súčasťou (x64 rigctld, spúšťaný emuláciou Windows 11) |
| **Debian, Ubuntu, Mint** (x86_64) | `ip-trx-ctrl_…_amd64.deb` | nie, upozorní | `sudo apt install ./<file>.deb` nainštaluje aj Hamlib |
| **Fedora, openSUSE, RHEL** | `ip-trx-ctrl-….x86_64.rpm` (alebo `.aarch64.rpm`, `.armv7hl.rpm`) | nie, upozorní | `sudo dnf install ./<file>.rpm` alebo `sudo zypper install ./<file>.rpm`; odporúča sa Hamlib (`hamlib`) |
| **Arch, Manjaro, EndeavourOS, Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst` (alebo `-aarch64`) | nie, upozorní | `sudo pacman -U ./<file>.pkg.tar.zst` nainštaluje aj Hamlib |
| **Slackware** (x86_64 a ARM64) | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz` (alebo `-aarch64-`) | nie, upozorní | ako root `installpkg <file>.txz` (neskoršie verzie: `upgradepkg`); Hamlib zo SlackBuilds |
| **Akýkoľvek Linux** (x86_64 a ARM64) | `IP-TRX-CTRL-…-x86_64.AppImage` (alebo `-aarch64`) | áno | jediný súbor: nastavte ho ako spustiteľný a spustite; Hamlib a ALSA zo systému |
| **Linux x86_64 prenosná verzia** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | áno | rozbaľte a spustite; Hamlib zo správcu balíkov |
| **Linux i686** (32 bit) | — | — | nedostupné: .NET 8, na ktorom je program postavený, pre 32-bitový Linux na PC neexistuje |
| **Alpine Linux** (musl, x86_64 a ARM64) | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz` (alebo `-linux-musl-arm64-`) | áno | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi (ARM)** | `ip-trx-ctrl_…_arm64.deb` (Raspberry Pi OS 64 bit) alebo `…_armhf.deb` (32 bit) | nie, upozorní | `sudo apt install ./<file>.deb` nainštaluje aj Hamlib; pre automatické aktualizácie je tu prenosná verzia `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` alebo `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | prenosná verzia áno | Hamlib zo SlackBuilds (`hamlib`) |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`, `ip-trx-ctrl-….armv7hl.rpm` alebo `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | prenosná verzia áno | 32-bitový ARM; Hamlib zo správcu balíkov |
| **FreeBSD amd64** | — | — | nedostupné: .NET 8 nemá oficiálnu verziu pre FreeBSD (iba komunitné zostavenia, nevhodné pre program, ktorý ovláda vysielač) |
| **macOS** | `…-osx-arm64.dmg` (Apple Silicon) alebo `…-osx-x64.dmg` (Intel); iba aplikácia: `…-app.zip` | áno, ak je aplikácia v Applications alebo inom priečinku s právom zápisu | Hamlib cez `brew install hamlib`; pri prvom spustení kliknite pravým tlačidlom na aplikáciu › Otvoriť |

### Inštalácia pomocou správcu balíkov

**macOS — Homebrew** (Apple Silicon a Intel, [ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)):

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget**: `winget install ic8tem.IP-TRX-CTRL` (x64, x86 a ARM64), hneď ako Microsoft balík prijme ([žiadosť](https://github.com/microsoft/winget-pkgs/pull/494933)).

## Automatické aktualizácie

Od verzie **0.3.2** sa program aktualizuje sám. Pri spustení a potom každých 6 hodín kontroluje najnovšiu verziu zverejnenú tu na GitHube; ak je novšia, stiahne balík pre daný počítač, skontroluje jeho veľkosť a odtlačok SHA-256 a reštartuje sa v novej verzii. Robí to **iba vtedy, keď neprebieha žiadna relácia a nič sa nevysiela**: ak je relácia otvorená, nová verzia počká a nainštaluje sa hneď, ako relácia skončí. Server ponechaný zapnutý sa aktualizuje a reštartuje sám, s rovnakými nastaveniami. Nastavení, kľúčov, spárovaní a záznamov sa to nedotkne.

Samy sa aktualizujú: inštalátor a prenosný zip pre Windows, prenosné archívy tar.gz (Linux, Raspberry Pi, Alpine), AppImage, IP-TRX-CTRL.app na Macu (presunutá do Applications alebo iného priečinka, do ktorého môže používateľ zapisovať).

Balíky systémových správcov balíkov sa samy **neaktualizujú**: **.deb** (Debian, Ubuntu, Mint, Raspberry Pi OS), **.rpm** (Fedora, openSUSE), **Arch** a **Slackware**. Inštaluje ich root do `/opt` a patria správcovi balíkov: program iba zobrazí oznámenie o novej verzii a vy ju nainštalujete rovnakým príkazom ako prvýkrát. Ak chcete automatické aktualizácie, použite AppImage alebo prenosný tar.gz.

Dajú sa vypnúť v **Nastavenia › Hlavné okno** (políčko «Automatické aktualizácie»): oznámenie zostane, s tlačidlom «Aktualizovať teraz». Verzie 0.3.0 a 0.3.1 sa samy neaktualizujú: raz ručne nainštalujte 0.3.2 a ďalšie verzie prídu samy. Nové verzie toho istého protokolu komunikujú so staršími; ak sa jedného dňa protokol zmení, oba počítače sa zosúladia pri prvej kontrole (pri spustení alebo do 6 hodín).

Môžete použiť aj **prehliadač** bez inštalácie čohokoľvek (od 0.3.1): pozri [docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md).

## Chyby a záznamy

Program zapisuje chyby do `errori.log` a záznam pripojení do `sessioni.log`, v priečinku s údajmi:

- Windows: `%APPDATA%\IP-TRX-CTRL` (Win+R, zadajte cestu a stlačte Enter)
- Linux a Raspberry Pi: `~/.config/IP-TRX-CTRL`
- macOS: `~/.config/IP-TRX-CTRL`

Z programu: **Nastavenia › Otvoriť priečinok s údajmi**. Ak chcete nahlásiť problém, otvorte **Issue** a priložte `errori.log` (a pri problémoch s pripojením `sessioni.log`). Podrobnosti v `docs/Registri-e-risoluzione-problemi.md`.

Dokumentácia je v priečinku `docs`. Licenčné poznámky komponentov tretích strán sú v `THIRD-PARTY-NOTICES.txt` a v okne programu «O programe a licencie».

Deklarované použitie: rádioamatérska činnosť.

## Kompatibilné verzie

Server a klient musia mať verzie s rovnakým protokolom:

| Verzie | Protokol | Kompatibilné s |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | iba 0.1.x |
| 0.2.0 – 0.2.8 | 2 | všetky 0.2.x (niektoré funkcie vyžadujú minimálnu verziu na oboch počítačoch) |
| 0.3.0 – 0.3.9 | 3 | iba 0.3.x (10-miestne číslo, pevný kód servera, viacero klientov na serveri, bezpečnosť vysielania, panadapter; od 0.3.1 prístup z prehliadača; od 0.3.2 automatické aktualizácie) |

Podrobnosti a automatická kontrola: [docs/Versioni-compatibili.md](docs/Versioni-compatibili.md).

## Podporte projekt

IP-TRX-CTRL je zadarmo. Ak vám je užitočný a chcete podporiť jeho vývoj: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem).

## Licencia

IP-TRX-CTRL je slobodný softvér, Copyright (C) 2026 Costantino Cerrotta IC8TEM, šírený pod licenciou **GNU Affero General Public License verzie 3 alebo novšej** (AGPL-3.0-or-later, súbor [`LICENSE`](LICENSE)), bez akejkoľvek záruky. Je to GPL 3 s jednou doložkou navyše pre programy používané cez sieť: kto program upraví a umožní iným používať svoju verziu cez sieť (napríklad stránku «Prístup z prehliadača»), musí im ponúknuť aj zdrojový kód. Od 0.3.6; verzie do 0.3.5 zostávajú pod GPL 3.0 alebo novšou. Kód GPL 3 z iných projektov (napríklad wfview) sa môže naďalej používať, pretože obe licencie sa dajú kombinovať. Licencie komponentov tretích strán sú v `THIRD-PARTY-NOTICES.txt`.
