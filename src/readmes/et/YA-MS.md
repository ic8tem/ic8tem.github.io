<!-- src: 48edb74d944c -->
# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

**YA-MS** arvutab reaalajas ja prognoosina meteoorivoolude tõhusust raadioamatööride **meteor scatter** sidede jaoks (50–432 MHz): kus on radiandid, milliseid hot spot'e kasutada, millal trass töötab kõige paremini ja kui palju signaali kohale jõuab.
Autor Costantino Cerrotta IC8TEM. Tasuta, Windowsile, Linuxile, Raspberry Pi-le ja Macile. Kasutajaliides 37 keeles (slovaki keel lisatud 27/11/2026), wiki ja käsiraamatud 36 keeles.

![Prognoosi arvutus: taevavaade, trassi kaart ja hot spot'id](docs/screenshots/readme/en-1.png)

## Mida see teeb
- **Prognoosi arvutus**: taevavaade radiantidega, trassi kaart Hot A / Hot B-ga, antenni keegel, PREV-tsoonid ja parimad suunad; kokkuvõtteriba tõhususega valitud hetkel (kuupäev ja tunnid −12 kuni +36 h).
- **Tõhususe arvutus** tund-tunnilt iga voolu jaoks, võrdluses DH9GCD valemiga, valmisseadetega *Ettevaatlik* (vaikimisi) ja *Nagu DJ5HG*.
- **Geomeetria ja trassikadu**: trassikadu (McKinley, ITU-R P.843) ja sidebilanss ettevaatlike väärtustega.
- **Reaalajas andmed**: SKiYMET meteoorradarite (Collm, Sodankylä) voog koos hinnanguga 50/144/432 MHz jaoks, GRAVES radar, MS-spottide kogumine DX-klastrist, Reverse Beacon Networkist ja PSKReporterist (ka MQTT), reaalajas liiklus kaardil.
- **Tehnilised dokumendid**: allikad koos võrdlustega, arvutuskäsiraamat ja tõhususe selgitus kõigi võrranditega.

![Tunnipõhine tõhususe arvutus](docs/screenshots/readme/en-2.png)

![Meteoorradari voog](docs/screenshots/readme/en-3.png)

## Paigaldamine
Lehelt **[Releases](https://github.com/ic8tem/YA-MS/releases/latest)**:
- **Windows**: `...-windows-x64-setup.exe` (32-bitine: `...-windows-x86-setup.exe`, ARM/Snapdragon: `...-windows-arm64-setup.exe`) või portatiivne zip;
- **Linux**: `ya-ms_..._amd64.deb` või `...-linux-x64.tar.gz`;
- **Fedora, openSUSE**: `ya-ms-....x86_64.rpm` või `.aarch64.rpm` / `.armv7hl.rpm` (`sudo dnf install` / `sudo zypper install`);
- **Arch, Manjaro, Arch Linux ARM**: `ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst` (`sudo pacman -U`);
- **Slackware64, Slackware ARM64**: `ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz` (`installpkg`);
- **AppImage**: `YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`;
- **Flatpak** (Linux x86_64): `YA-MS-...-linux-x86_64.flatpak` (`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`; uuendamiseks paigaldage uus pakett);
- **FreeBSD amd64** (eksperimentaalne, testimata): `YA-MS-...-freebsd-amd64-sperimentale.tar.gz` (vt `LEGGIMI-FREEBSD.txt`);
- **Alpine Linux** (musl): `YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`;
- **Raspberry Pi**: `ya-ms_..._arm64.deb` / `_armhf.deb` või 64- ja 32-bitine tar.gz;
- **Linux ARM** (nt Slackware ARM64, armv7l plaadid): `...-linux-arm64.tar.gz` või `...-linux-armv7l.tar.gz`;
- **Mac**: `...-mac-apple-silicon.dmg` või `...-mac-intel.dmg` (või app.zip). Kui macOS blokeerib esimese käivituse: Süsteemi seaded > Privaatsus ja turvalisus > **Ava ikkagi**. macOS 11-13 puhul: paketid `...-mac-legacy-...` (.NET 8).
- **Mac koos Homebrew'ga**: `brew tap ic8tem/tap`, `brew trust --cask ic8tem/tap/ya-ms`, `brew install --cask ic8tem/tap/ya-ms` (paigaldab kausta Applications/YA-MS);

Andmed jäävad programmi kõrval olevasse kausta `data`. Täielikud juhised on **[wikis](https://github.com/ic8tem/YA-MS/wiki)** ja failis `LEGGIMI.txt`.

Alates 1.8.0 kontrollib YA-MS ise GitHubist uut versiooni ja uueneb ühe klõpsuga (nupp **Uuendused** all), säilitades kausta `data`; kui programmifailid puuduvad, pakub see nende uuesti allalaadimist.

## Peamine allikas
C. Cerrotta IC8TEM, G. Sartori IV3GTH, «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026 (Meteor scatter: kuidas jõuda VHF-il aasta läbi kogu Euroopasse ilma suurte vahenditeta). Teised allikad on loetletud programmis ja wikis.

## Kompileerimine
Paigaldajad toodab GitHub Actions (`.github/workflows/build.yml`) iga kord, kui haru `release` uuendatakse (versioon failist `VERSION`). Kohalikult: `dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`. Kõigi keelte dokumendid ehitatakse uuesti käsuga `tools/build_documenti.sh`.

Radariandmed kuuluvad nende omanikele (Leipzigi Ülikool / IAP Kühlungsborn, Sodankylä Geofüüsika Observatoorium).

## Litsents
YA-MS on tasuta igasuguseks mitteäriliseks kasutuseks (isiklik, raadioamatöörlus, õpe ja teadustöö, ka koolide, ühingute ja avalike asutuste poolt) PolyForm Noncommercial License 1.0.0 alusel (fail [LICENSE.md](LICENSE.md); ingliskeelne tekst on määrav). Äriline kasutamine ei ole ilma autori loata lubatud. Seda levitatakse ilma igasuguse garantiita. Versioonid kuni 1.8.27 jäävad GNU GPL-3.0 alla. Teade ja kolmandate osapoolte osad: [NOTICE.md](NOTICE.md).

## Toeta projekti
YA-MS on tasuta. Kui see on sulle kasulik, võid mulle välja teha kohvi **[Ko-fi](https://ko-fi.com/ic8tem)** kaudu.
