<!-- src: 48edb74d944c -->
# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

**YA-MS** reiknar, í rauntíma og sem spá, skilvirkni loftsteinadrífa fyrir **meteor scatter** sambönd radíóamatöra (50–432 MHz): hvar geislapunktarnir (radíantar) eru, hvaða heitu reiti (hot spots) á að nota, hvenær leiðin virkar best og hversu mikið merki berst.
Eftir Costantino Cerrotta IC8TEM. Ókeypis, fyrir Windows, Linux, Raspberry Pi og Mac. Viðmót á 37 tungumálum (slóvakísku bætt við 27/11/2026), wiki og handbækur á 36.

![Spáreikningur: himinsýn, leiðarkort og heitir reitir](docs/screenshots/readme/en-1.png)

## Hvað það gerir
- **Spáreikningur**: himinsýn með radíöntunum, leiðarkort með Hot A / Hot B, geisla loftnetsins, PREV-svæðum og bestu stefnum; yfirlitsræma með skilvirkninni á völdu augnabliki (dagsetning og klukkustundir frá −12 til +36 klst.).
- **Skilvirknireikningur** klukkustund fyrir klukkustund fyrir hverja drífu, borinn saman við DH9GCD-formúluna, með tilbúnu stillingunum *Varkár* (sjálfgefið) og *Eins og DJ5HG*.
- **Rúmfræði og leiðardeyfing**: leiðardeyfing (McKinley, ITU-R P.843) og tengingarfjárhagur (link budget) með varkárum gildum.
- **Rauntímagögn**: flæði SKiYMET loftsteinaratsjánna (Collm, Sodankylä) með mati á 50/144/432 MHz, GRAVES-ratsjáin, söfnun MS-spotta frá DX cluster, Reverse Beacon Network og PSKReporter (einnig MQTT), umferð í rauntíma á korti.
- **Tæknileg skjöl**: heimildir með samanburði, reiknihandbók og útskýring á skilvirkni með öllum jöfnunum.

![Skilvirknireikningur klukkustund fyrir klukkustund](docs/screenshots/readme/en-2.png)

![Flæði loftsteinaratsjár](docs/screenshots/readme/en-3.png)

## Uppsetning
Af síðunni **[Releases](https://github.com/ic8tem/YA-MS/releases/latest)**:
- **Windows**: `...-windows-x64-setup.exe` (32-bita: `...-windows-x86-setup.exe`, ARM/Snapdragon: `...-windows-arm64-setup.exe`) eða færanlega zip-skráin;
- **Linux**: `ya-ms_..._amd64.deb` eða `...-linux-x64.tar.gz`;
- **Fedora, openSUSE**: `ya-ms-....x86_64.rpm` eða `.aarch64.rpm` / `.armv7hl.rpm` (`sudo dnf install` / `sudo zypper install`);
- **Arch, Manjaro, Arch Linux ARM**: `ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst` (`sudo pacman -U`);
- **Slackware64, Slackware ARM64**: `ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz` (`installpkg`);
- **AppImage**: `YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`;
- **Flatpak** (Linux x86_64): `YA-MS-...-linux-x86_64.flatpak` (`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`; uppfært með því að setja upp nýja pakkann);
- **FreeBSD amd64** (tilraunaútgáfa, óprófuð): `YA-MS-...-freebsd-amd64-sperimentale.tar.gz` (sjá `LEGGIMI-FREEBSD.txt`);
- **Alpine Linux** (musl): `YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`;
- **Raspberry Pi**: `ya-ms_..._arm64.deb` / `_armhf.deb` eða 64- og 32-bita tar.gz;
- **Linux ARM** (t.d. Slackware ARM64, armv7l-borð): `...-linux-arm64.tar.gz` eða `...-linux-armv7l.tar.gz`;
- **Mac**: `...-mac-apple-silicon.dmg` eða `...-mac-intel.dmg` (eða app.zip). Ef macOS lokar á fyrstu ræsingu: System Settings > Privacy & Security > **Open Anyway**. Á macOS 11-13: `...-mac-legacy-...` pakkarnir (.NET 8).
- **Mac með Homebrew**: `brew tap ic8tem/tap`, `brew trust --cask ic8tem/tap/ya-ms`, `brew install --cask ic8tem/tap/ya-ms` (setur upp í Applications/YA-MS);

Gögnin eru geymd í möppunni `data` við hlið forritsins. Fullar leiðbeiningar í **[wiki](https://github.com/ic8tem/YA-MS/wiki)** og í `LEGGIMI.txt`.

Frá 1.8.0 athugar YA-MS sjálft á GitHub hvort ný útgáfa sé komin og uppfærir með einum smelli (hnappurinn **Uppfærslur** neðst), og heldur möppunni `data`; ef forritsskrár vantar býðst það til að sækja þær aftur.

## Aðalheimild
C. Cerrotta IC8TEM, G. Sartori IV3GTH, «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026 (Meteor scatter: hvernig ná má til allrar Evrópu á VHF allt árið án mikils búnaðar). Aðrar heimildir eru taldar upp í forritinu og í wiki.

## Smíði
Uppsetningarforritin eru framleidd af GitHub Actions (`.github/workflows/build.yml`) í hvert sinn sem `release`-greinin er uppfærð (útgáfunúmer úr skránni `VERSION`). Staðbundið: `dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`. Skjölin á öllum tungumálum eru endursmíðuð með `tools/build_documenti.sh`.

Ratsjárgögnin tilheyra eigendum sínum (University of Leipzig / IAP Kühlungsborn, Sodankylä Geophysical Observatory).

## Leyfi
YA-MS er ókeypis til allrar notkunar sem ekki er í atvinnuskyni (persónuleg notkun, radíóamatörar, nám og rannsóknir, einnig af skólum, félögum og opinberum aðilum) samkvæmt PolyForm Noncommercial License 1.0.0 (skráin [LICENSE.md](LICENSE.md); enski textinn gildir). Notkun í atvinnuskyni er ekki leyfð án leyfis höfundar. Því er dreift án nokkurrar ábyrgðar. Útgáfur til og með 1.8.27 eru áfram undir GNU GPL-3.0. Tilkynning og hlutar frá þriðja aðila: [NOTICE.md](NOTICE.md).

## Styðja verkefnið
YA-MS er ókeypis. Ef þér finnst það gagnlegt getur þú keypt handa mér kaffi á **[Ko-fi](https://ko-fi.com/ic8tem)**.
