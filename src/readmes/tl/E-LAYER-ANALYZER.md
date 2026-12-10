<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – pagsusuri ng mga mode ng propagation sa VHF na may kinalaman sa E layer: sporadic-E (pati multi-hop at intercontinental), FAI, meteor scatter (kasama na sa loob ang programang YA-MS) at radio aurora.
Gawa ni Costantino Cerrotta IC8TEM. .NET 8 + Avalonia, kapareho ng itsura ng YA-MS.
Walang data sa AppData: lahat ay nananatili sa folder na `data` katabi ng programa.

## Mga distribusyon at update

| Sistema | Package (pahinang Releases) | Awtomatikong update |
|---|---|---|
| Windows 10 at 11: 64 bit, 32 bit, ARM64 (Snapdragon) | `-win-x64-setup.exe`, `-win-x86-`, `-win-arm64-` o ang mga portable na zip | oo |
| Windows 7 SP1, 8 at 8.1 (64 at 32 bit, .NET 6) | `-win7-x64-setup.exe`, `-win7-x86-` o ang mga portable na zip `-win7-...` | oo |
| Mac Apple Silicon at Intel | `-osx-arm64.dmg`, `-osx-x64.dmg` o `-app.zip` | oo |
| Anumang Linux x86_64 at aarch64 | `.AppImage` o `-linux-x64-portatile.tar.gz`, `-linux-arm64-portatile.tar.gz` | oo |
| Raspberry Pi OS 64 at 32 bit, Linux armv7l | `-linux-arm64-`, `-linux-arm-`, `-linux-armv7l-portatile.tar.gz` | oo |
| Alpine Linux (musl) x86_64 at aarch64 | `-alpine-x64-portatile.tar.gz`, `-alpine-arm64-portatile.tar.gz` | oo |
| Debian, Ubuntu, Mint, Raspberry Pi OS | `_amd64.deb`, `_arm64.deb`, `_armhf.deb` | **hindi**: i-install ang bagong `.deb` |
| Fedora, openSUSE | `.x86_64.rpm`, `.aarch64.rpm`, `.armv7hl.rpm` | **hindi**: i-install ang bagong `.rpm` |
| Arch, Manjaro, EndeavourOS, Arch Linux ARM | `-x86_64.pkg.tar.zst`, `-aarch64.pkg.tar.zst` | **hindi**: i-install ang bagong package |
| Slackware x86_64 at ARM64 | `-x86_64-1_ic8tem.txz`, `-aarch64-1_ic8tem.txz` | **hindi**: `upgradepkg` gamit ang bagong package |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**eksperimental, hindi pa nasusubukan**) | oo, kung tumatakbo ang programa |

Gumagana ang awtomatiko at tahimik na update sa bawat package **maliban sa mga package ng system package manager** (`.deb`, `.rpm`, Arch, Slackware): doon, inaanunsyo ng programa ang bagong bersyon, na ii-install ninyo gamit ang bagong package, gaya ng sa unang pagkakataon.
Walang bersyon para sa Linux i686 (mga 32-bit na PC) at OpenBSD, dahil walang .NET para sa mga sistemang iyon.

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| Tab | Nilalaman |
|---|---|
| SPORADIC-E | azimuthal na mapa (single hop o pinakamalayong distansya) o parihabang mapa, mga spot na may unang mga hop ng dalawang istasyon, mga Es cloud sa mga Maidenhead square, hop table ni IK3XTV, panuntunan sa 144 MHz |
| BENCHMARK Es | isang buong ADIF log (pati ng ibang istasyon): mga QSO ayon sa araw at oras, skip ayon sa sektor, foEs, pagsusuri ng multi-hop, galaw ng mga cloud |
| IONOSONDES | foEs, foF2 at MUF(D) nang live mula sa mga GIRO ionosonde (tuwing 15 minuto), 24-oras na chart, sporadic-E MUF sa 1000-2400 km kasama ang mga band na bumubukas, paghahambing sa foEs na hinango mula sa mga spot |
| Es CLOUDS OVER TIME | mga Es cloud hakbang-hakbang (5-15 minuto) sa mga cell na 1-4°, minimum na foEs at NmE gamit ang pamamaraang Chartier 2022, mula sa mga spot ng session, isang ADIF log o mga CSV spot |
| Mga multi-hop chain sa 50 MHz | sa loob ng SPORADIC-E, Multi-hop precursors: una at huling maikling hop na may MUF na mga 50 MHz at mga gitnang hop (mga kondisyon ni IC8TEM), mga chain mula sa inyong QTH, mga corridor sa buong mundo at «hanapin ang cloud» (kung saan lang may mga istasyon), projection ng sarili ninyong signal (mga pink na tuldok), babala sa itaas, pagsusuri sa 50 MHz BENCHMARK gamit ang mga CSV spot; pantay na double hop hanggang mga 4700 km (mga hop na «2 =», ITU-R P.534-6) |
| FAI | scatter trail ng mga scatter point para sa isang pares ng istasyon at mga iso-reflection curve (IGRF-14) |
| METEOR SCATTER | ang kumpletong YA-MS (pinakabagong bersyon) |
| AURORA | OVATION oval, Kp, solar wind (NOAA SWPC), auroral scatter trail at iso-reflection, mga spot na <AU>/<AUR> na may kalkulasyon |
| DATA COLLECTION | 3 telnet session (cluster na inyong pinili, RBN, DM4X cluster na may PSKReporter), PSKReporter MQTT, WSJT-X UDP, mga nakolektang spot, archive na CALL3 |
| SETTINGS | pangkalahatang opsyon (istasyon, wika, kulay, font, kontinente, oras, update) at pag-uuri ng mga spot sa pagitan ng mga tab, kasama ang mga filter at isang one-line na pagsubok |
| ADIF LOG | mga worked at confirmed na square, bawat band mula 28 MHz pataas |
| SOURCES | mga source na binanggit ng programa |
| SUMMARY OF CALCULATION CHOICES / USER MANUAL / TECHNICAL REPORT | mga formula at pagpili sa kalkulasyon, detalyadong manwal ng gumagamit, teknikal na ulat tungkol sa mga pagpili (maaaring i-export sa Word) |
| HOP TABLE | ilang hop ang kailangan sa 50 MHz mula 500 hanggang 12000 km (hakbang na 100 km), kasama ang foEs ng bawat hop at ang mga source (maaaring i-export sa Word) |

Mga pangunahing source: G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011);
https://qsl.net/ic8fax/page4.html; Es hop table ni F. Egano IK3XTV.

## Pag-build
Ang mga installer ay ginagawa ng GitHub Actions (`.github/workflows/build.yml`) sa bawat update ng branch na `release`
(bersyon mula sa file na `VERSION`). Sa bawat push sa `main`: check build sa Linux, log sa branch na `ci-log`
at mga screenshot ng mga tab sa branch na `ci-screenshots`.
Lokal: `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`; mga Linux package gamit ang `installer/make-deb.sh`, `make-rpm.sh`, `make-arch.sh`, `make-txz.sh`, `make-appimage.sh`.
Mga dokumentong Word: `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`.

## Pasasalamat
Para sa pagbuo ng 50 MHz sporadic-E: Johan IW2DNI at Fabio IZ7NLJ.

## Lisensya
Ang E-LAYER ANALYZER ay free software: maaari ninyo itong muling ipamahagi at baguhin sa ilalim ng mga termino ng GNU General Public License version 3 ([COPYING](COPYING)), kapareho ng YA-MS, na nasa loob ng programa. Ipinamamahagi ito nang walang anumang garantiya. Ang data ng mga panlabas na source ay nananatiling pag-aari ng kani-kanilang institusyon, sa ilalim ng sarili nilang mga termino (halimbawa ang data ng GIRO ionosonde, CC BY-NC-SA 4.0, para lamang sa hindi komersyal na paggamit); ang listahan ay nasa tab na SOURCES.

### Pagsusuri ng lisensya (23/11/2026)
- **Code**: GNU GPL-3.0; ang `COPYING` ay ang opisyal at hindi binagong teksto ng Free Software Foundation, at kinikilala ng GitHub ang lisensya.
- **Mga kasamang library**: Avalonia 11.2.3 (MIT), Inter font (SIL Open Font License 1.1), .NET runtime (MIT): lahat ay compatible sa GPL-3.0.
- **Data na kasama sa package**: mga coefficient ng IGRF-14 (IAGA, ipinamamahagi ng NOAA NCEI bilang materyal ng gobyerno na hindi sakop ng copyright); JTDX `call3.txt` (archive ng callsign → locator, source [21]).
- **Data na dina-download habang tumatakbo ang programa** (hindi kasama sa package): Natural Earth (public domain); NOAA SWPC (data ng gobyerno ng US, public domain); mga GIRO ionosonde (CC BY-NC-SA 4.0, para lamang sa hindi komersyal na paggamit); APRS-IS read-only, walang password at walang ipinapadalang packet; mga pampublikong spot ng DX cluster, RBN at PSKReporter. Ang archive ng mga spot ay nananatili sa computer ng gumagamit.

## Suportahan ang proyekto
Libre ang E-LAYER ANALYZER. Kung kapaki-pakinabang ito sa inyo, maaari ninyo akong ilibre ng kape sa **[Ko-fi](https://ko-fi.com/ic8tem)**.
