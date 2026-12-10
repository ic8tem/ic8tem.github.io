<!-- src: 48edb74d944c -->
# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

**YA-MS** beregner, live og som prognose, meteorsværmenes effektivitet for radioamatørernes **meteor scatter**-forbindelser (50–432 MHz): hvor radianterne er, hvilke hot spots der skal bruges, hvornår forbindelsen fungerer bedst, og hvor meget signal der når frem.
Af Costantino Cerrotta IC8TEM. Gratis, til Windows, Linux, Raspberry Pi og Mac. Brugerflade på 37 sprog (slovakisk tilføjet den 27/11/2026), wiki og manualer på 36.

![Prognoseberegning: himmelvisning, forbindelseskort og hot spots](docs/screenshots/readme/en-1.png)

## Hvad det gør
- **Prognoseberegning**: himmelvisning med radianterne, forbindelseskort med Hot A / Hot B, antennens strålingslap, PREV-zoner og bedste retninger; en oversigtsstrimmel med effektiviteten på det valgte tidspunkt (dato og timer fra −12 til +36 h).
- **Effektivitetsberegning** time for time for hver sværm, sammenlignet med DH9GCD-formlen, med de færdige indstillinger *Forsigtig* (standard) og *Som DJ5HG*.
- **Geometri og strækningsdæmpning**: strækningsdæmpning (McKinley, ITU-R P.843) og link budget med forsigtige værdier.
- **Live data**: flux fra SKiYMET-meteorradarerne (Collm, Sodankylä) med et estimat ved 50/144/432 MHz, GRAVES-radaren, indsamling af MS-spots fra DX cluster, Reverse Beacon Network og PSKReporter (også MQTT), live trafik på et kort.
- **Tekniske dokumenter**: kilder med sammenligninger, beregningsmanual og forklaring af effektiviteten med alle ligningerne.

![Effektivitetsberegning time for time](docs/screenshots/readme/en-2.png)

![Flux fra meteorradar](docs/screenshots/readme/en-3.png)

## Installation
Fra siden **[Releases](https://github.com/ic8tem/YA-MS/releases/latest)**:
- **Windows**: `...-windows-x64-setup.exe` (32-bit: `...-windows-x86-setup.exe`, ARM/Snapdragon: `...-windows-arm64-setup.exe`) eller den portable zip;
- **Linux**: `ya-ms_..._amd64.deb` eller `...-linux-x64.tar.gz`;
- **Fedora, openSUSE**: `ya-ms-....x86_64.rpm` eller `.aarch64.rpm` / `.armv7hl.rpm` (`sudo dnf install` / `sudo zypper install`);
- **Arch, Manjaro, Arch Linux ARM**: `ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst` (`sudo pacman -U`);
- **Slackware64, Slackware ARM64**: `ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz` (`installpkg`);
- **AppImage**: `YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`;
- **Flatpak** (Linux x86_64): `YA-MS-...-linux-x86_64.flatpak` (`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`; opdatér ved at installere den nye pakke);
- **FreeBSD amd64** (eksperimentel, ikke testet): `YA-MS-...-freebsd-amd64-sperimentale.tar.gz` (se `LEGGIMI-FREEBSD.txt`);
- **Alpine Linux** (musl): `YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`;
- **Raspberry Pi**: `ya-ms_..._arm64.deb` / `_armhf.deb` eller tar.gz til 64 og 32 bit;
- **Linux ARM** (f.eks. Slackware ARM64, armv7l-boards): `...-linux-arm64.tar.gz` eller `...-linux-armv7l.tar.gz`;
- **Mac**: `...-mac-apple-silicon.dmg` eller `...-mac-intel.dmg` (eller app.zip). Hvis macOS blokerer første opstart: Systemindstillinger > Anonymitet & sikkerhed > **Åbn alligevel**. På macOS 11-13: pakkerne `...-mac-legacy-...` (.NET 8).
- **Mac med Homebrew**: `brew tap ic8tem/tap`, `brew trust --cask ic8tem/tap/ya-ms`, `brew install --cask ic8tem/tap/ya-ms` (installerer i Programmer/YA-MS);

Data bliver i mappen `data` ved siden af programmet. Fuld vejledning i **[wiki](https://github.com/ic8tem/YA-MS/wiki)** og i `LEGGIMI.txt`.

Fra 1.8.0 søger YA-MS selv på GitHub efter en ny version og opdaterer med ét klik (knappen **Opdateringer** nederst), mens mappen `data` bevares; hvis programfiler mangler, tilbyder den at downloade dem igen.

## Hovedkilde
C. Cerrotta IC8TEM, G. Sartori IV3GTH, «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026 (Meteor scatter: sådan når man hele Europa på VHF året rundt uden store midler). De øvrige kilder er angivet i programmet og i wiki.

## Kompilering
Installationsfilerne produceres af GitHub Actions (`.github/workflows/build.yml`), hver gang grenen `release` opdateres (version fra filen `VERSION`). Lokalt: `dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`. Dokumenterne på alle sprog genopbygges med `tools/build_documenti.sh`.

Radardata tilhører deres ejere (University of Leipzig / IAP Kühlungsborn, Sodankylä Geophysical Observatory).

## Licens
YA-MS er gratis til enhver ikke-kommerciel brug (personlig, radioamatør, studier og forskning, også af skoler, foreninger og offentlige organer) under PolyForm Noncommercial License 1.0.0 (filen [LICENSE.md](LICENSE.md); den engelske tekst er gældende). Kommerciel brug er ikke tilladt uden forfatterens tilladelse. Det distribueres uden nogen form for garanti. Versioner til og med 1.8.27 forbliver under GNU GPL-3.0. Meddelelse og tredjepartsdele: [NOTICE.md](NOTICE.md).

## Støt projektet
YA-MS er gratis. Hvis du finder det nyttigt, kan du give mig en kop kaffe på **[Ko-fi](https://ko-fi.com/ic8tem)**.
