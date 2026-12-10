<!-- src: 48edb74d944c -->
# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

**YA-MS** beregner, i sanntid og som prognose, effektiviteten til meteorsvermer for **meteor scatter**-forbindelser for radioamatører (50–432 MHz): hvor radiantene er, hvilke hot spots som skal brukes, når forbindelsen fungerer best og hvor mye signal som kommer fram.
Av Costantino Cerrotta IC8TEM. Gratis, for Windows, Linux, Raspberry Pi og Mac. Grensesnitt på 37 språk (slovakisk lagt til 27/11/2026), wiki og manualer på 36.

![Prognoseberegning: himmelvisning, forbindelseskart og hot spots](docs/screenshots/readme/en-1.png)

## Hva det gjør
- **Prognoseberegning**: himmelvisning med radiantene, forbindelseskart med Hot A / Hot B, antennelobe, PREV-soner og beste retninger; en oppsummeringslinje med effektiviteten i valgt øyeblikk (dato og timer fra −12 til +36 t).
- **Effektivitetsberegning** time for time for hver sverm, sammenlignet med DH9GCD-formelen, med de ferdige innstillingene *Forsiktig* (standard) og *Som DJ5HG*.
- **Geometri og banetap**: banetap (McKinley, ITU-R P.843) og link budget med forsiktige verdier.
- **Sanntidsdata**: fluks fra SKiYMET-meteorradarene (Collm, Sodankylä) med et estimat for 50/144/432 MHz, GRAVES-radaren, innsamling av MS-spotter fra DX-cluster, Reverse Beacon Network og PSKReporter (også MQTT), sanntidstrafikk på et kart.
- **Tekniske dokumenter**: kilder med sammenligninger, beregningsmanual og forklaring av effektiviteten med alle ligningene.

![Effektivitetsberegning time for time](docs/screenshots/readme/en-2.png)

![Fluks fra meteorradarene](docs/screenshots/readme/en-3.png)

## Installasjon
Fra siden **[Releases](https://github.com/ic8tem/YA-MS/releases/latest)**:
- **Windows**: `...-windows-x64-setup.exe` (32-bit: `...-windows-x86-setup.exe`, ARM/Snapdragon: `...-windows-arm64-setup.exe`) eller den portable zip-filen;
- **Linux**: `ya-ms_..._amd64.deb` eller `...-linux-x64.tar.gz`;
- **Fedora, openSUSE**: `ya-ms-....x86_64.rpm` eller `.aarch64.rpm` / `.armv7hl.rpm` (`sudo dnf install` / `sudo zypper install`);
- **Arch, Manjaro, Arch Linux ARM**: `ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst` (`sudo pacman -U`);
- **Slackware64, Slackware ARM64**: `ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz` (`installpkg`);
- **AppImage**: `YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`;
- **Flatpak** (Linux x86_64): `YA-MS-...-linux-x86_64.flatpak` (`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`; oppdater ved å installere den nye pakken);
- **FreeBSD amd64** (eksperimentell, ikke testet): `YA-MS-...-freebsd-amd64-sperimentale.tar.gz` (se `LEGGIMI-FREEBSD.txt`);
- **Alpine Linux** (musl): `YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`;
- **Raspberry Pi**: `ya-ms_..._arm64.deb` / `_armhf.deb` eller tar.gz for 64 og 32 bit;
- **Linux ARM** (f.eks. Slackware ARM64, armv7l-kort): `...-linux-arm64.tar.gz` eller `...-linux-armv7l.tar.gz`;
- **Mac**: `...-mac-apple-silicon.dmg` eller `...-mac-intel.dmg` (eller app.zip). Hvis macOS blokkerer første oppstart: Systeminnstillinger > Personvern og sikkerhet > **Åpne likevel**. På macOS 11-13: pakkene `...-mac-legacy-...` (.NET 8).
- **Mac med Homebrew**: `brew tap ic8tem/tap`, `brew trust --cask ic8tem/tap/ya-ms`, `brew install --cask ic8tem/tap/ya-ms` (installeres i Programmer/YA-MS);

Data blir liggende i mappen `data` ved siden av programmet. Fullstendige instruksjoner i **[wikien](https://github.com/ic8tem/YA-MS/wiki)** og i `LEGGIMI.txt`.

Fra 1.8.0 sjekker YA-MS selv GitHub etter en ny versjon og oppdateres med ett klikk (knappen **Oppdateringer** nederst), og beholder mappen `data`; mangler programfiler, tilbyr den å laste dem ned på nytt.

## Hovedkilde
C. Cerrotta IC8TEM, G. Sartori IV3GTH, «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026 (Meteor scatter: slik når du hele Europa på VHF hele året uten store midler). De andre kildene er oppført i programmet og i wikien.

## Bygging
Installasjonspakkene lages av GitHub Actions (`.github/workflows/build.yml`) hver gang grenen `release` oppdateres (versjon fra filen `VERSION`). Lokalt: `dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`. Dokumentene på alle språk bygges på nytt med `tools/build_documenti.sh`.

Radardataene tilhører eierne sine (Universitetet i Leipzig / IAP Kühlungsborn, Sodankylä Geophysical Observatory).

## Lisens
YA-MS er gratis for all ikke-kommersiell bruk (personlig, amatørradio, studier og forskning, også av skoler, foreninger og offentlige organer) under PolyForm Noncommercial License 1.0.0 (filen [LICENSE.md](LICENSE.md); den engelske teksten er gjeldende). Kommersiell bruk er ikke tillatt uten forfatterens tillatelse. Programmet distribueres uten noen garanti. Versjoner til og med 1.8.27 forblir under GNU GPL-3.0. Merknad og tredjepartsdeler: [NOTICE.md](NOTICE.md).

## Støtt prosjektet
YA-MS er gratis. Hvis du synes det er nyttig, kan du spandere en kaffe på meg via **[Ko-fi](https://ko-fi.com/ic8tem)**.
