<!-- src: 48edb74d944c -->
# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

**YA-MS** realiuoju laiku ir prognozuodama apskaičiuoja meteorų srautų efektyvumą radijo mėgėjų **meteor scatter** ryšiams (50–432 MHz): kur yra radiantai, kokius karštuosius taškus (hot spots) naudoti, kada trasa veikia geriausiai ir koks signalas ateina.
Autorius – Costantino Cerrotta IC8TEM. Nemokama, skirta Windows, Linux, Raspberry Pi ir Mac. Sąsaja 37 kalbomis (slovakų pridėta 27/11/2026), wiki ir vadovai – 36.

![Prognozės skaičiavimas: dangaus vaizdas, trasos žemėlapis ir karštieji taškai](docs/screenshots/readme/en-1.png)

## Ką ji daro
- **Prognozės skaičiavimas**: dangaus vaizdas su radiantais, trasos žemėlapis su Hot A / Hot B, antenos spinduliavimo lapas, PREV zonos ir geriausios kryptys; suvestinės juosta su efektyvumu pasirinktu momentu (data ir valandos nuo −12 iki +36 h).
- **Efektyvumo skaičiavimas** kas valandą kiekvienam srautui, palyginus su DH9GCD formule, su paruoštais nustatymais *Atsargus* (numatytasis) ir *Kaip DJ5HG*.
- **Geometrija ir trasos nuostoliai**: trasos nuostoliai (McKinley, ITU-R P.843) ir ryšio biudžetas su atsargiomis reikšmėmis.
- **Tiesioginiai duomenys**: SKiYMET meteorų radarų (Collm, Sodankylä) srautas su įverčiu 50/144/432 MHz, GRAVES radaras, MS pranešimų (spots) rinkimas iš DX cluster, Reverse Beacon Network ir PSKReporter (taip pat MQTT), tiesioginis eismas žemėlapyje.
- **Techniniai dokumentai**: šaltiniai su palyginimais, skaičiavimų vadovas ir efektyvumo paaiškinimas su visomis lygtimis.

![Valandinis efektyvumo skaičiavimas](docs/screenshots/readme/en-2.png)

![Meteorų radarų srautas](docs/screenshots/readme/en-3.png)

## Diegimas
Iš puslapio **[Releases](https://github.com/ic8tem/YA-MS/releases/latest)**:
- **Windows**: `...-windows-x64-setup.exe` (32 bitų: `...-windows-x86-setup.exe`, ARM/Snapdragon: `...-windows-arm64-setup.exe`) arba nešiojamasis zip;
- **Linux**: `ya-ms_..._amd64.deb` arba `...-linux-x64.tar.gz`;
- **Fedora, openSUSE**: `ya-ms-....x86_64.rpm` arba `.aarch64.rpm` / `.armv7hl.rpm` (`sudo dnf install` / `sudo zypper install`);
- **Arch, Manjaro, Arch Linux ARM**: `ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst` (`sudo pacman -U`);
- **Slackware64, Slackware ARM64**: `ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz` (`installpkg`);
- **AppImage**: `YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`;
- **Flatpak** (Linux x86_64): `YA-MS-...-linux-x86_64.flatpak` (`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`; atnaujinama įdiegus naują paketą);
- **FreeBSD amd64** (eksperimentinė, neišbandyta): `YA-MS-...-freebsd-amd64-sperimentale.tar.gz` (žr. `LEGGIMI-FREEBSD.txt`);
- **Alpine Linux** (musl): `YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`;
- **Raspberry Pi**: `ya-ms_..._arm64.deb` / `_armhf.deb` arba 64 ir 32 bitų tar.gz;
- **Linux ARM** (pvz., Slackware ARM64, armv7l plokštės): `...-linux-arm64.tar.gz` arba `...-linux-armv7l.tar.gz`;
- **Mac**: `...-mac-apple-silicon.dmg` arba `...-mac-intel.dmg` (arba app.zip). Jei macOS užblokuoja pirmąjį paleidimą: System Settings > Privacy & Security > **Open Anyway**. macOS 11-13: paketai `...-mac-legacy-...` (.NET 8).
- **Mac su Homebrew**: `brew tap ic8tem/tap`, `brew trust --cask ic8tem/tap/ya-ms`, `brew install --cask ic8tem/tap/ya-ms` (diegiama į Applications/YA-MS);

Duomenys lieka aplanke `data` šalia programos. Išsamios instrukcijos – **[wiki](https://github.com/ic8tem/YA-MS/wiki)** ir `LEGGIMI.txt`.

Nuo 1.8.0 YA-MS pati tikrina GitHub, ar yra nauja versija, ir atsinaujina vienu paspaudimu (mygtukas **Atnaujinimai** apačioje), išsaugodama aplanką `data`; jei trūksta programos failų, pasiūlo juos atsisiųsti iš naujo.

## Pagrindinis šaltinis
C. Cerrotta IC8TEM, G. Sartori IV3GTH, «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026 (Meteor scatter: kaip VHF juostoje visus metus pasiekti visą Europą be didelių priemonių). Kiti šaltiniai išvardyti programoje ir wiki.

## Kompiliavimas
Diegimo paketus kuria GitHub Actions (`.github/workflows/build.yml`) kiekvieną kartą atnaujinus šaką `release` (versija iš failo `VERSION`). Lokaliai: `dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`. Dokumentai visomis kalbomis perkuriami su `tools/build_documenti.sh`.

Radarų duomenys priklauso jų savininkams (University of Leipzig / IAP Kühlungsborn, Sodankylä Geophysical Observatory).

## Licencija
YA-MS nemokama bet kokiam nekomerciniam naudojimui (asmeniniam, radijo mėgėjų, mokymosi ir mokslinių tyrimų, taip pat mokyklose, asociacijose ir viešosiose įstaigose) pagal PolyForm Noncommercial License 1.0.0 (failas [LICENSE.md](LICENSE.md); autentiškas yra tekstas anglų kalba). Komercinis naudojimas be autoriaus leidimo neleidžiamas. Platinama be jokių garantijų. Versijoms iki 1.8.27 lieka GNU GPL-3.0. Pranešimas ir trečiųjų šalių dalys: [NOTICE.md](NOTICE.md).

## Paremkite projektą
YA-MS yra nemokama. Jei ji jums naudinga, galite nupirkti man kavos per **[Ko-fi](https://ko-fi.com/ic8tem)**.
