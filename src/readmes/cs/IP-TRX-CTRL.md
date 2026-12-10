<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

Dálkové ovládání KV transceiveru přes internet: obousměrný zvuk se šifrováním AES-256 (Opus od 0.3.6, 8 kHz PCM u dřívějších verzí a v prohlížeči), ovládání CAT přes Hamlib nebo TCI (také zvuk rádia přes TCI, bez zvukových karet a kabelů), PTT (CAT, RTS, DTR, VOX, TCI), klíčovač se zprávami WAV v SSB a textovými makry v CW, CW vodopád a dekodér, VFO B se split provozem, výkon TX, přístup i z prohlížeče telefonu, tabletu nebo PC bez instalace čehokoli (od 0.3.1), ochrana PSV (varování a blokování vysílání), maximální doba vysílání, přednost pro toho, kdo sedí u rádia, klienti pouze pro poslech, ovládací prvky rádia (NR, NB, Notch, ATT, předzesilovač, AGC, kompresor, squelch, ALC), pásma, krok a paměti, panadaptér rádia (Icom přes CI-V, SDR přes TCI), ztlumení zvukových karet serveru. Na klientu: digitální programy (WSJT-X, JTDX, fldigi…) s lokálním rigctld a virtuálními audio kabely, nožní spínač PTT a mechanický telegrafní klíč na sériovém portu, USB a MIDI CW klíče (VBand, Vail) s jambickým klíčovačem, log spojení posílaný přes UDP do deníkových programů (GridTracker, JTAlert, Log4OM) a export ADIF. Na serveru: několik posluchačů současně, zatímco jeden operuje, a síťově připojená rádia Icom (IC-7610, IC-9700, IC-705…) bez USB kabelů, jako wfview (od 0.3.6). Od 0.3.9: dekódování CW neuronovou sítí DeepCW (i pod šumem, s automatickým jemným doladěním), CW vodopád ve stylu SkyRoof (VE3NEA) s kontrastem a paletami, méně RAM a žádný zbytečný výkon CPU na hledání routeru. Od 0.3.8: šifrované (TLS) spojení s brokery MQTT, dočasné klíče pro každou relaci a globální limit pokusů o zadání kódu. Od 0.3.7: neuronové potlačení šumu (HamNoise) pro hlas i CW, VOX s tlačítkem vedle PTT, hlasový squelch, poznámky mezi operátorem a posluchači, nahrávání spojení, přímé spojení IPv6 s PCP, server bez okna (headless Raspberry Pi, služba systemd) a emulace WinKeyer pro deníkové programy. Porty otevírané přes UPnP a kontrolované zvenčí, reverzní spojení a zvuk přes UDP, kde je to možné.

Jediný program pro oba počítače: **server** (zde je připojeno rádio) a **klient** (operátor). Role se volí při prvním spuštění a lze je prohodit.

Verze: Windows 10/11 64 a 32 bit a ARM, Windows 7 SP1, 8 a 8.1 (64 a 32 bit), Linux (Debian a odvozené, Fedora, openSUSE, Arch, Slackware, Alpine, AppImage pro všechny), Raspberry Pi 64 a 32 bit, macOS Apple Silicon a Intel.

## Stažení

Soubory jsou na stránce **Releases**; v horní části každého vydání je tabulka «Download the version for your system» s přímým odkazem na každý balíček.

| Distribuce | Soubor ke stažení | Aktualizuje se sám | Poznámky |
|---|---|---|---|
| **Windows 64 bit** | `IP-TRX-CTRL-…-win-x64-setup.exe` (přenosná verze: `…-win-x64-portatile.zip`) | ano | Hamlib přiložen; instalátor nabízí i virtuální audio kabel VB-CABLE pro digitální programy |
| **Windows 32 bit** | `IP-TRX-CTRL-…-win-x86-setup.exe` (přenosná verze: `…-win-x86-portatile.zip`) | ano | Hamlib přiložen |
| **Windows 7 SP1, 8, 8.1** (64 a 32 bit) | `IP-TRX-CTRL-…-win7-x64-setup.exe` nebo `…-win7-x86-setup.exe` (přenosná verze: `…-win7-x64-portatile.zip`, `…-win7-x86-portatile.zip`) | ano | od 0.3.5, s .NET 6 (poslední, který na těchto verzích Windows běží); Hamlib přiložen. Balíčky `-win-` vyžadují Windows 10 nebo 11 |
| **Windows ARM** (Snapdragon) | `IP-TRX-CTRL-…-win-arm64-setup.exe` (přenosná verze: `…-win-arm64-portatile.zip`) | ano | Hamlib přiložen (x64 rigctld, spouštěný emulací Windows 11) |
| **Debian, Ubuntu, Mint** (x86_64) | `ip-trx-ctrl_…_amd64.deb` | ne, upozorní | `sudo apt install ./<file>.deb` nainstaluje i Hamlib |
| **Fedora, openSUSE, RHEL** | `ip-trx-ctrl-….x86_64.rpm` (nebo `.aarch64.rpm`, `.armv7hl.rpm`) | ne, upozorní | `sudo dnf install ./<file>.rpm` nebo `sudo zypper install ./<file>.rpm`; doporučen Hamlib (`hamlib`) |
| **Arch, Manjaro, EndeavourOS, Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst` (nebo `-aarch64`) | ne, upozorní | `sudo pacman -U ./<file>.pkg.tar.zst` nainstaluje i Hamlib |
| **Slackware** (x86_64 a ARM64) | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz` (nebo `-aarch64-`) | ne, upozorní | jako root `installpkg <file>.txz` (pozdější verze: `upgradepkg`); Hamlib ze SlackBuilds |
| **Jakýkoli Linux** (x86_64 a ARM64) | `IP-TRX-CTRL-…-x86_64.AppImage` (nebo `-aarch64`) | ano | jediný soubor: nastavte jej jako spustitelný a spusťte; Hamlib a ALSA ze systému |
| **Linux x86_64 přenosná verze** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | ano | rozbalte a spusťte; Hamlib ze správce balíčků |
| **Linux i686** (32 bit) | — | — | není k dispozici: .NET 8, na kterém je program postaven, pro 32bitový Linux na PC neexistuje |
| **Alpine Linux** (musl, x86_64 a ARM64) | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz` (nebo `-linux-musl-arm64-`) | ano | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi (ARM)** | `ip-trx-ctrl_…_arm64.deb` (Raspberry Pi OS 64 bit) nebo `…_armhf.deb` (32 bit) | ne, upozorní | `sudo apt install ./<file>.deb` nainstaluje i Hamlib; pro automatické aktualizace je k dispozici přenosná verze `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` nebo `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | přenosná verze ano | Hamlib ze SlackBuilds (`hamlib`) |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`, `ip-trx-ctrl-….armv7hl.rpm` nebo `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | přenosná verze ano | 32bitový ARM; Hamlib ze správce balíčků |
| **FreeBSD amd64** | — | — | není k dispozici: .NET 8 nemá oficiální verzi pro FreeBSD (jen komunitní sestavení, nevhodná pro program, který ovládá vysílač) |
| **macOS** | `…-osx-arm64.dmg` (Apple Silicon) nebo `…-osx-x64.dmg` (Intel); jen aplikace: `…-app.zip` | ano, pokud je aplikace ve složce Aplikace nebo jiné zapisovatelné složce | Hamlib pomocí `brew install hamlib`; při prvním spuštění pravým tlačítkem na aplikaci › Otevřít |

### Instalace správcem balíčků

**macOS — Homebrew** (Apple Silicon a Intel, [ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)):

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget**: `winget install ic8tem.IP-TRX-CTRL` (x64, x86 a ARM64), jakmile Microsoft balíček přijme ([žádost](https://github.com/microsoft/winget-pkgs/pull/494933)).

## Automatické aktualizace

Od **0.3.2** se program aktualizuje sám. Při spuštění a poté každých 6 hodin kontroluje nejnovější verzi zveřejněnou zde na GitHubu; pokud je novější, stáhne balíček pro daný počítač, zkontroluje jeho velikost a otisk SHA-256 a restartuje se do nové verze. Dělá to **jen tehdy, když neběží žádná relace a nic se nevysílá**: je-li relace otevřená, nová verze čeká a nainstaluje se hned, jak relace skončí. Ponechaný zapnutý server se sám aktualizuje a restartuje se stejným nastavením. Nastavení, klíče, párování a logy zůstávají nedotčeny.

Samy se aktualizují: instalátor a přenosný zip pro Windows, přenosné archivy tar.gz (Linux, Raspberry Pi, Alpine), AppImage, IP-TRX-CTRL.app na Macu (přesunutá do složky Aplikace nebo jiné složky, do které může uživatel zapisovat).

Balíčky systémových správců balíčků se samy **neaktualizují**: **.deb** (Debian, Ubuntu, Mint, Raspberry Pi OS), **.rpm** (Fedora, openSUSE), **Arch** a **Slackware**. Instaluje je root do `/opt` a patří správci balíčků: program jen zobrazí upozornění na novou verzi a vy ji nainstalujete stejným příkazem jako poprvé. Chcete-li automatické aktualizace, použijte AppImage nebo přenosný tar.gz.

Lze je vypnout v **Nastavení › Hlavní okno** (políčko «Automatické aktualizace»): upozornění zůstává, s tlačítkem «Aktualizovat nyní». Verze 0.3.0 a 0.3.1 se samy neaktualizují: jednou nainstalujte 0.3.2 ručně a pozdější verze už přijdou samy. Nové verze stejného protokolu komunikují s dřívějšími; pokud se jednou protokol změní, oba počítače se srovnají při první kontrole (při spuštění nebo do 6 hodin).

Můžete také použít **prohlížeč** bez instalace čehokoli (od 0.3.1): viz [docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md).

## Chyby a logy

Program zapisuje chyby do `errori.log` a log spojení do `sessioni.log`, ve složce s daty:

- Windows: `%APPDATA%\IP-TRX-CTRL` (Win+R, napište cestu a stiskněte Enter)
- Linux a Raspberry Pi: `~/.config/IP-TRX-CTRL`
- macOS: `~/.config/IP-TRX-CTRL`

Z programu: **Nastavení › Otevřít složku s daty**. Chcete-li nahlásit problém, otevřete **Issue** a přiložte `errori.log` (a `sessioni.log` u problémů se spojením). Podrobnosti v `docs/Registri-e-risoluzione-problemi.md`.

Dokumentace je ve složce `docs`. Licenční poznámky ke komponentám třetích stran jsou v `THIRD-PARTY-NOTICES.txt` a v okně programu «O programu a licence».

Deklarované použití: radioamatérská činnost.

## Kompatibilní verze

Server a klient musí mít verze stejného protokolu:

| Verze | Protokol | Kompatibilní s |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | jen 0.1.x |
| 0.2.0 – 0.2.8 | 2 | všechny 0.2.x (některé funkce vyžadují minimální verzi na obou počítačích) |
| 0.3.0 – 0.3.9 | 3 | jen 0.3.x (10místné číslo, pevný kód serveru, více klientů na serveru, bezpečnost vysílání, panadaptér; od 0.3.1 přístup z prohlížeče; od 0.3.2 automatické aktualizace) |

Podrobnosti a automatická kontrola: [docs/Versioni-compatibili.md](docs/Versioni-compatibili.md).

## Podpořte projekt

IP-TRX-CTRL je zdarma. Pokud je pro vás užitečný a chcete podpořit jeho vývoj: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem).

## Licence

IP-TRX-CTRL je svobodný software, Copyright (C) 2026 Costantino Cerrotta IC8TEM, šířený pod licencí **GNU Affero General Public License verze 3 nebo novější** (AGPL-3.0-or-later, soubor [`LICENSE`](LICENSE)), bez jakékoli záruky. Je to GPL 3 s jednou další klauzulí pro programy používané po síti: kdo program upraví a nechá ostatní používat svou verzi po síti (například stránku «Přístup z prohlížeče»), musí jim nabídnout i zdrojový kód. Od 0.3.6; verze do 0.3.5 zůstávají pod GPL 3.0 nebo novější. Kód pod GPL 3 z jiných projektů (například wfview) lze nadále používat, protože obě licence lze kombinovat. Licence komponent třetích stran jsou v `THIRD-PARTY-NOTICES.txt`.
