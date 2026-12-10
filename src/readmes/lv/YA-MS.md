<!-- src: 48edb74d944c -->
# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

**YA-MS** reāllaikā un kā prognozi aprēķina meteoru plūsmu efektivitāti radioamatieru **meteor scatter** sakariem (50–432 MHz): kur atrodas radianti, kurus hot spot izmantot, kad trase darbojas vislabāk un cik liels signāls pienāk.
Autors: Costantino Cerrotta IC8TEM. Bezmaksas, operētājsistēmām Windows, Linux, Raspberry Pi un Mac. Saskarne 37 valodās (slovāku valoda pievienota 27/11/2026), wiki un rokasgrāmatas 36 valodās.

![Prognozes aprēķins: debess skats, trases karte un hot spot](docs/screenshots/readme/en-1.png)

## Ko tā dara
- **Prognozes aprēķins**: debess skats ar radiantiem, trases karte ar Hot A / Hot B, antenas starojuma lapa, PREV zonas un labākie virzieni; kopsavilkuma josla ar efektivitāti izvēlētajā brīdī (datums un stundas no −12 līdz +36 h).
- **Efektivitātes aprēķins** pa stundām katrai plūsmai, salīdzinot ar DH9GCD formulu, ar gataviem iestatījumiem *Piesardzīgi* (noklusējums) un *Kā DJ5HG*.
- **Ģeometrija un trases zudumi**: trases zudumi (McKinley, ITU-R P.843) un sakaru bilance (link budget) ar piesardzīgām vērtībām.
- **Reāllaika dati**: SKiYMET meteoru radaru (Collm, Sodankylä) plūsma ar novērtējumu 50/144/432 MHz, GRAVES radars, MS spotu vākšana no DX cluster, Reverse Beacon Network un PSKReporter (arī MQTT), reāllaika trafiks kartē.
- **Tehniskie dokumenti**: avoti ar salīdzinājumiem, aprēķinu rokasgrāmata un efektivitātes skaidrojums ar visiem vienādojumiem.

![Efektivitātes aprēķins pa stundām](docs/screenshots/readme/en-2.png)

![Meteoru radaru plūsma](docs/screenshots/readme/en-3.png)

## Instalēšana
Lapā **[Releases](https://github.com/ic8tem/YA-MS/releases/latest)**:
- **Windows**: `...-windows-x64-setup.exe` (32 bitu: `...-windows-x86-setup.exe`, ARM/Snapdragon: `...-windows-arm64-setup.exe`) vai portatīvais zip;
- **Linux**: `ya-ms_..._amd64.deb` vai `...-linux-x64.tar.gz`;
- **Fedora, openSUSE**: `ya-ms-....x86_64.rpm` vai `.aarch64.rpm` / `.armv7hl.rpm` (`sudo dnf install` / `sudo zypper install`);
- **Arch, Manjaro, Arch Linux ARM**: `ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst` (`sudo pacman -U`);
- **Slackware64, Slackware ARM64**: `ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz` (`installpkg`);
- **AppImage**: `YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`;
- **Flatpak** (Linux x86_64): `YA-MS-...-linux-x86_64.flatpak` (`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`; atjaunina, instalējot jauno pakotni);
- **FreeBSD amd64** (eksperimentāls, nav testēts): `YA-MS-...-freebsd-amd64-sperimentale.tar.gz` (skatīt `LEGGIMI-FREEBSD.txt`);
- **Alpine Linux** (musl): `YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`;
- **Raspberry Pi**: `ya-ms_..._arm64.deb` / `_armhf.deb` vai 64 un 32 bitu tar.gz;
- **Linux ARM** (piem., Slackware ARM64, armv7l plates): `...-linux-arm64.tar.gz` vai `...-linux-armv7l.tar.gz`;
- **Mac**: `...-mac-apple-silicon.dmg` vai `...-mac-intel.dmg` (vai app.zip). Ja macOS bloķē pirmo palaišanu: System Settings > Privacy & Security > **Open Anyway**. macOS 11-13: pakotnes `...-mac-legacy-...` (.NET 8).
- **Mac ar Homebrew**: `brew tap ic8tem/tap`, `brew trust --cask ic8tem/tap/ya-ms`, `brew install --cask ic8tem/tap/ya-ms` (instalē mapē Applications/YA-MS);

Dati paliek mapē `data` blakus programmai. Pilnas instrukcijas **[wiki](https://github.com/ic8tem/YA-MS/wiki)** un failā `LEGGIMI.txt`.

Sākot no 1.8.0, YA-MS pati pārbauda GitHub, vai ir jauna versija, un atjauninās ar vienu klikšķi (poga **Updates** apakšā), saglabājot mapi `data`; ja trūkst programmas failu, tā piedāvā tos lejupielādēt atkārtoti.

## Galvenais avots
C. Cerrotta IC8TEM, G. Sartori IV3GTH, «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026 (Meteor scatter: kā visu gadu sasniegt visu Eiropu VHF diapazonā bez lieliem līdzekļiem). Pārējie avoti ir uzskaitīti programmā un wiki.

## Kompilēšana
Instalētājus veido GitHub Actions (`.github/workflows/build.yml`) ikreiz, kad tiek atjaunināts zars `release` (versija no faila `VERSION`). Lokāli: `dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`. Dokumentus visās valodās pārbūvē ar `tools/build_documenti.sh`.

Radaru dati pieder to īpašniekiem (University of Leipzig / IAP Kühlungsborn, Sodankylä Geophysical Observatory).

## Licence
YA-MS ir bezmaksas jebkurai nekomerciālai izmantošanai (personīgai, radioamatieru, mācībām un pētniecībai, arī skolām, biedrībām un valsts iestādēm) saskaņā ar PolyForm Noncommercial License 1.0.0 (fails [LICENSE.md](LICENSE.md); noteicošais ir angļu teksts). Komerciāla izmantošana nav atļauta bez autora atļaujas. Tā tiek izplatīta bez jebkādām garantijām. Versijas līdz 1.8.27 paliek GNU GPL-3.0 licencē. Paziņojums un trešo pušu daļas: [NOTICE.md](NOTICE.md).

## Atbalstiet projektu
YA-MS ir bezmaksas. Ja tā jums noder, varat man nopirkt kafiju vietnē **[Ko-fi](https://ko-fi.com/ic8tem)**.
