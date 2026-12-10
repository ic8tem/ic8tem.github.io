<!-- src: 48edb74d944c -->
# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

**YA-MS** berekent, live en als voorspelling, het rendement van meteorenzwermen voor **meteor scatter**-verbindingen door zendamateurs (50–432 MHz): waar de radianten staan, welke hot spots te gebruiken, wanneer het pad het best werkt en hoeveel signaal er aankomt.
Door Costantino Cerrotta IC8TEM. Gratis, voor Windows, Linux, Raspberry Pi en Mac. Interface in 37 talen (Slowaaks toegevoegd op 27/11/2026), wiki en handleidingen in 36.

![Voorspellingsberekening: hemelweergave, padkaart en hot spots](docs/screenshots/readme/en-1.png)

## Wat het doet
- **Voorspellingsberekening**: hemelweergave met de radianten, padkaart met Hot A / Hot B, antennelob, PREV-zones en beste richtingen; een overzichtsbalk met het rendement op het gekozen moment (datum en uren van −12 tot +36 h).
- **Rendementsberekening** uur per uur voor elke zwerm, vergeleken met de formule van DH9GCD, met de kant-en-klare instellingen *Voorzichtig* (standaard) en *Zoals DJ5HG*.
- **Geometrie en padverlies**: padverlies (McKinley, ITU-R P.843) en linkbudget met voorzichtige waarden.
- **Live gegevens**: flux van de SKiYMET-meteorradars (Collm, Sodankylä) met een schatting op 50/144/432 MHz, de GRAVES-radar, verzameling van MS-spots uit DX-cluster, Reverse Beacon Network en PSKReporter (ook MQTT), live verkeer op een kaart.
- **Technische documenten**: bronnen met vergelijkingen, rekenhandleiding en uitleg van het rendement met alle vergelijkingen.

![Rendementsberekening per uur](docs/screenshots/readme/en-2.png)

![Flux van de meteorradars](docs/screenshots/readme/en-3.png)

## Installatie
Vanaf de pagina **[Releases](https://github.com/ic8tem/YA-MS/releases/latest)**:
- **Windows**: `...-windows-x64-setup.exe` (32-bit: `...-windows-x86-setup.exe`, ARM/Snapdragon: `...-windows-arm64-setup.exe`) of de draagbare zip;
- **Linux**: `ya-ms_..._amd64.deb` of `...-linux-x64.tar.gz`;
- **Fedora, openSUSE**: `ya-ms-....x86_64.rpm` of `.aarch64.rpm` / `.armv7hl.rpm` (`sudo dnf install` / `sudo zypper install`);
- **Arch, Manjaro, Arch Linux ARM**: `ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst` (`sudo pacman -U`);
- **Slackware64, Slackware ARM64**: `ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz` (`installpkg`);
- **AppImage**: `YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`;
- **Flatpak** (Linux x86_64): `YA-MS-...-linux-x86_64.flatpak` (`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`; bijwerken door het nieuwe pakket te installeren);
- **FreeBSD amd64** (experimenteel, niet getest): `YA-MS-...-freebsd-amd64-sperimentale.tar.gz` (zie `LEGGIMI-FREEBSD.txt`);
- **Alpine Linux** (musl): `YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`;
- **Raspberry Pi**: `ya-ms_..._arm64.deb` / `_armhf.deb` of de tar.gz voor 64 en 32 bit;
- **Linux ARM** (bijv. Slackware ARM64, armv7l-borden): `...-linux-arm64.tar.gz` of `...-linux-armv7l.tar.gz`;
- **Mac**: `...-mac-apple-silicon.dmg` of `...-mac-intel.dmg` (of de app.zip). Als macOS de eerste start blokkeert: Systeeminstellingen > Privacy en beveiliging > **Toch openen**. Op macOS 11-13: de pakketten `...-mac-legacy-...` (.NET 8).
- **Mac met Homebrew**: `brew tap ic8tem/tap`, `brew trust --cask ic8tem/tap/ya-ms`, `brew install --cask ic8tem/tap/ya-ms` (installeert in Programma's/YA-MS);

De gegevens blijven in de map `data` naast het programma. Volledige instructies in de **[wiki](https://github.com/ic8tem/YA-MS/wiki)** en in `LEGGIMI.txt`.

Vanaf 1.8.0 controleert YA-MS zelf op GitHub of er een nieuwe versie is en werkt het met één klik bij (knop **Updates** onderaan), waarbij de map `data` behouden blijft; als er programmabestanden ontbreken, biedt het aan ze opnieuw te downloaden.

## Belangrijkste bron
C. Cerrotta IC8TEM, G. Sartori IV3GTH, «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026 (Meteor scatter: heel Europa het hele jaar door op VHF werken zonder grote middelen). De overige bronnen staan in het programma en in de wiki.

## Compileren
De installatieprogramma's worden door GitHub Actions (`.github/workflows/build.yml`) gemaakt telkens wanneer de branch `release` wordt bijgewerkt (versie uit het bestand `VERSION`). Lokaal: `dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`. De documenten in alle talen worden opnieuw opgebouwd met `tools/build_documenti.sh`.

De radargegevens zijn eigendom van hun eigenaars (Universiteit Leipzig / IAP Kühlungsborn, Sodankylä Geophysical Observatory).

## Licentie
YA-MS is kosteloos voor elk niet-commercieel gebruik (persoonlijk, amateurradio, studie en onderzoek, ook door scholen, verenigingen en overheidsinstanties) onder de PolyForm Noncommercial License 1.0.0 (bestand [LICENSE.md](LICENSE.md); de Engelse tekst is bindend). Commercieel gebruik is niet toegestaan zonder toestemming van de auteur. Het wordt verspreid zonder enige garantie. Versies tot en met 1.8.27 blijven onder de GNU GPL-3.0. Kennisgeving en onderdelen van derden: [NOTICE.md](NOTICE.md).

## Steun het project
YA-MS is gratis. Als u het nuttig vindt, kunt u me een kop koffie trakteren op **[Ko-fi](https://ko-fi.com/ic8tem)**.
