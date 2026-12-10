<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – greining á VHF-útbreiðsluháttum sem tengjast E-laginu: sporadic-E (einnig margstökk og milli heimsálfa), FAI, meteor scatter (með YA-MS forritinu innbyggðu) og radíónorðurljós (aurora).
Eftir Costantino Cerrotta IC8TEM. .NET 8 + Avalonia, sama útlit og YA-MS.
Engin gögn í AppData: allt er geymt í möppunni `data` við hlið forritsins.

## Dreifingar og uppfærslur

| Kerfi | Pakki (Releases-síðan) | Sjálfvirk uppfærsla |
|---|---|---|
| Windows 10 og 11: 64 bita, 32 bita, ARM64 (Snapdragon) | `-win-x64-setup.exe`, `-win-x86-`, `-win-arm64-` eða færanlegu zip-skrárnar | já |
| Windows 7 SP1, 8 og 8.1 (64 og 32 bita, .NET 6) | `-win7-x64-setup.exe`, `-win7-x86-` eða færanlegu zip-skrárnar `-win7-...` | já |
| Mac Apple Silicon og Intel | `-osx-arm64.dmg`, `-osx-x64.dmg` eða `-app.zip` | já |
| Hvaða Linux x86_64 og aarch64 sem er | `.AppImage` eða `-linux-x64-portatile.tar.gz`, `-linux-arm64-portatile.tar.gz` | já |
| Raspberry Pi OS 64 og 32 bita, Linux armv7l | `-linux-arm64-`, `-linux-arm-`, `-linux-armv7l-portatile.tar.gz` | já |
| Alpine Linux (musl) x86_64 og aarch64 | `-alpine-x64-portatile.tar.gz`, `-alpine-arm64-portatile.tar.gz` | já |
| Debian, Ubuntu, Mint, Raspberry Pi OS | `_amd64.deb`, `_arm64.deb`, `_armhf.deb` | **nei**: settu upp nýja `.deb` |
| Fedora, openSUSE | `.x86_64.rpm`, `.aarch64.rpm`, `.armv7hl.rpm` | **nei**: settu upp nýja `.rpm` |
| Arch, Manjaro, EndeavourOS, Arch Linux ARM | `-x86_64.pkg.tar.zst`, `-aarch64.pkg.tar.zst` | **nei**: settu upp nýja pakkann |
| Slackware x86_64 og ARM64 | `-x86_64-1_ic8tem.txz`, `-aarch64-1_ic8tem.txz` | **nei**: `upgradepkg` með nýja pakkanum |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**tilraunaútgáfa, óprófuð**) | já, ef forritið ræsist |

Sjálfvirkar, hljóðlátar uppfærslur virka með öllum pökkum **nema pökkum kerfispakkastjóranna** (`.deb`, `.rpm`, Arch, Slackware): þar tilkynnir forritið nýju útgáfuna, sem þú setur upp með nýja pakkanum, eins og í fyrsta sinn.
Engar útgáfur eru fyrir Linux i686 (32-bita tölvur) og OpenBSD, því .NET er ekki til fyrir þau kerfi.

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| Flipi | Efni |
|---|---|
| SPORADIC-E | jafnfjarlægðarkort (azimuthal; eitt stökk eða hámarksfjarlægð) eða rétthyrnt kort, spottar með fyrstu stökkum beggja stöðva, Es-ský á Maidenhead-reitunum, stökktafla IK3XTV, 144 MHz-reglan |
| BENCHMARK Es | heil ADIF-dagbók (einnig annarra stöðva): QSO eftir degi og klukkustund, skip eftir geira, foEs, athugun á margstökkum, hreyfing skýjanna |
| JÓNÓSÖNDUR | foEs, foF2 og MUF(D) í rauntíma frá GIRO-jónósöndunum (á 15 mínútna fresti), 24 klukkustunda graf, sporadic-E MUF á 1000-2400 km með böndunum sem opnast, samanburður við foEs sem leidd er af spottunum |
| Es-SKÝ YFIR TÍMA | Es-ský skref fyrir skref (5-15 mínútur) á 1-4° reitum, lágmarks foEs og NmE með Chartier 2022 aðferðinni, úr spottum lotunnar, ADIF-dagbók eða CSV-spottum |
| 50 MHz margstökkakeðjur | inni í SPORADIC-E, Forverar margstökka: fyrsta og síðasta stutta stökk með MUF um 50 MHz og miðstökk (skilyrði IC8TEM), keðjur frá þínu QTH, gangar um allan heim og «finna skýið» (aðeins þar sem stöðvar eru), vörpun eigin merkis (bleikir punktar), viðvörun efst, athugun í 50 MHz BENCHMARK með CSV-spottum; jafnt tvöfalt stökk upp að um 4700 km («2 =» stökk, ITU-R P.534-6) |
| FAI | dreifislóð dreifipunktanna fyrir stöðvapar og jafnendurkastsferlar (IGRF-14) |
| METEOR SCATTER | allt YA-MS (nýjasta útgáfa) |
| AURORA | OVATION-sporöskjan, Kp, sólvindur (NOAA SWPC), norðurljósadreifislóð og jafnendurkast, <AU>/<AUR> spottar með útreikningnum |
| GAGNASÖFNUN | 3 telnet-lotur (cluster að eigin vali, RBN, DM4X cluster með PSKReporter), PSKReporter MQTT, WSJT-X UDP, safnaðir spottar, CALL3-safn |
| STILLINGAR | almennir valkostir (stöð, tungumál, litir, letur, heimsálfa, tími, uppfærslur) og flokkun spottanna milli flipanna, með síunum og prófun á einni línu |
| ADIF-DAGBÓK | unnir og staðfestir reitir, band fyrir band frá 28 MHz og upp |
| HEIMILDIR | heimildir sem forritið vitnar í |
| YFIRLIT YFIR VAL Í ÚTREIKNINGUM / NOTENDAHANDBÓK / TÆKNISKÝRSLA | formúlur og val í útreikningum, ítarleg notendahandbók, tækniskýrsla um valið (hægt að flytja út í Word) |
| STÖKKTAFLA | hve mörg stökk þarf á 50 MHz frá 500 til 12000 km (í 100 km skrefum), með foEs hvers stökks og heimildunum (hægt að flytja út í Word) |

Aðalheimildir: G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011);
https://qsl.net/ic8fax/page4.html; Es-stökktafla eftir F. Egano IK3XTV.

## Smíði
Uppsetningarforritin eru framleidd af GitHub Actions (`.github/workflows/build.yml`) við hverja uppfærslu á `release`-greininni
(útgáfunúmer úr skránni `VERSION`). Við hvert push á `main`: prófunarsmíði á Linux, annáll á `ci-log`-greininni
og skjámyndir af flipunum á `ci-screenshots`-greininni.
Staðbundið: `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`; Linux-pakkar með `installer/make-deb.sh`, `make-rpm.sh`, `make-arch.sh`, `make-txz.sh`, `make-appimage.sh`.
Word-skjöl: `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`.

## Þakkir
Fyrir þróun 50 MHz sporadic-E: Johan IW2DNI og Fabio IZ7NLJ.

## Leyfi
E-LAYER ANALYZER er frjáls hugbúnaður: þú mátt dreifa honum og breyta samkvæmt skilmálum GNU General Public License útgáfu 3 ([COPYING](COPYING)), þeim sama og YA-MS, sem forritið inniheldur. Honum er dreift án nokkurrar ábyrgðar. Gögn frá utanaðkomandi heimildum eru áfram eign viðkomandi stofnana, samkvæmt þeirra eigin skilmálum (til dæmis GIRO-jónósöndugögnin, CC BY-NC-SA 4.0, aðeins notkun sem ekki er í atvinnuskyni); listinn er í flipanum HEIMILDIR.

### Athugun leyfa (23/11/2026)
- **Kóði**: GNU GPL-3.0; `COPYING` er opinber, óbreyttur texti Free Software Foundation, og GitHub þekkir leyfið.
- **Meðfylgjandi söfn**: Avalonia 11.2.3 (MIT), Inter-letrið (SIL Open Font License 1.1), .NET runtime (MIT): öll samrýmanleg GPL-3.0.
- **Gögn sem fylgja pakkanum**: IGRF-14 stuðlar (IAGA, dreift af NOAA NCEI sem opinbert efni sem ekki er háð höfundarrétti); JTDX `call3.txt` (safn kallmerki → locator, heimild [21]).
- **Gögn sem eru sótt meðan forritið keyrir** (fylgja ekki pakkanum): Natural Earth (almenningseign); NOAA SWPC (gögn bandarískra stjórnvalda, almenningseign); GIRO-jónósöndur (CC BY-NC-SA 4.0, aðeins notkun sem ekki er í atvinnuskyni); APRS-IS aðeins lestur, án lykilorðs og án þess að senda pakka; opinberir DX cluster, RBN og PSKReporter spottar. Spottasafnið er geymt á tölvu notandans.

## Styðja verkefnið
E-LAYER ANALYZER er ókeypis. Ef þér finnst það gagnlegt getur þú keypt handa mér kaffi á **[Ko-fi](https://ko-fi.com/ic8tem)**.
