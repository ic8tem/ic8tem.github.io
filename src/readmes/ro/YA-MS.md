<!-- src: 48edb74d944c -->
# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

**YA-MS** calculează, în timp real și ca prognoză, eficiența curenților de meteori pentru legăturile radioamatoricești prin **meteor scatter** (50–432 MHz): unde se află radianții, ce hot spot-uri să folosiți, când funcționează cel mai bine traseul și cât semnal ajunge.
De Costantino Cerrotta IC8TEM. Gratuit, pentru Windows, Linux, Raspberry Pi și Mac. Interfață în 37 de limbi (slovaca adăugată pe 27/11/2026), wiki și manuale în 36.

![Calcul de prognoză: vederea cerului, harta traseului și hot spot-uri](docs/screenshots/readme/en-1.png)

## Ce face
- **Calcul de prognoză**: vederea cerului cu radianții, harta traseului cu Hot A / Hot B, lobul antenei, zonele PREV și cele mai bune direcții; o bandă de rezumat cu eficiența în momentul ales (data și orele de la −12 la +36 h).
- **Calculul eficienței** oră cu oră pentru fiecare curent de meteori, comparat cu formula DH9GCD, cu setările predefinite *Prudent* (implicit) și *Ca DJ5HG*.
- **Geometrie și atenuare pe traseu**: atenuarea pe traseu (McKinley, ITU-R P.843) și bilanțul legăturii cu valori prudente.
- **Date în timp real**: fluxul radarelor de meteori SKiYMET (Collm, Sodankylä) cu o estimare la 50/144/432 MHz, radarul GRAVES, colectarea spoturilor MS din DX cluster, Reverse Beacon Network și PSKReporter (și MQTT), traficul în timp real pe hartă.
- **Documente tehnice**: surse cu comparații, manual de calcul și explicația eficienței cu toate ecuațiile.

![Calculul orar al eficienței](docs/screenshots/readme/en-2.png)

![Fluxul radarelor de meteori](docs/screenshots/readme/en-3.png)

## Instalare
Din pagina **[Releases](https://github.com/ic8tem/YA-MS/releases/latest)**:
- **Windows**: `...-windows-x64-setup.exe` (32-bit: `...-windows-x86-setup.exe`, ARM/Snapdragon: `...-windows-arm64-setup.exe`) sau zip-ul portabil;
- **Linux**: `ya-ms_..._amd64.deb` sau `...-linux-x64.tar.gz`;
- **Fedora, openSUSE**: `ya-ms-....x86_64.rpm` sau `.aarch64.rpm` / `.armv7hl.rpm` (`sudo dnf install` / `sudo zypper install`);
- **Arch, Manjaro, Arch Linux ARM**: `ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst` (`sudo pacman -U`);
- **Slackware64, Slackware ARM64**: `ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz` (`installpkg`);
- **AppImage**: `YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`;
- **Flatpak** (Linux x86_64): `YA-MS-...-linux-x86_64.flatpak` (`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`; actualizarea se face instalând noul pachet);
- **FreeBSD amd64** (experimental, netestat): `YA-MS-...-freebsd-amd64-sperimentale.tar.gz` (vedeți `LEGGIMI-FREEBSD.txt`);
- **Alpine Linux** (musl): `YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`;
- **Raspberry Pi**: `ya-ms_..._arm64.deb` / `_armhf.deb` sau tar.gz-urile pe 64 și 32 de biți;
- **Linux ARM** (de ex. Slackware ARM64, plăci armv7l): `...-linux-arm64.tar.gz` sau `...-linux-armv7l.tar.gz`;
- **Mac**: `...-mac-apple-silicon.dmg` sau `...-mac-intel.dmg` (sau app.zip). Dacă macOS blochează prima lansare: System Settings > Privacy & Security > **Open Anyway**. Pe macOS 11-13: pachetele `...-mac-legacy-...` (.NET 8).
- **Mac cu Homebrew**: `brew tap ic8tem/tap`, `brew trust --cask ic8tem/tap/ya-ms`, `brew install --cask ic8tem/tap/ya-ms` (se instalează în Applications/YA-MS);

Datele rămân în folderul `data` de lângă program. Instrucțiuni complete în **[wiki](https://github.com/ic8tem/YA-MS/wiki)** și în `LEGGIMI.txt`.

Începând cu 1.8.0, YA-MS verifică singur pe GitHub dacă există o versiune nouă și se actualizează cu un clic (butonul **Actualizări** din partea de jos), păstrând folderul `data`; dacă lipsesc fișiere ale programului, oferă descărcarea lor din nou.

## Sursa principală
C. Cerrotta IC8TEM, G. Sartori IV3GTH, «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026 (Meteor scatter: cum să lucrezi toată Europa în VHF tot anul fără mijloace deosebite). Celelalte surse sunt enumerate în program și în wiki.

## Compilare
Programele de instalare sunt produse de GitHub Actions (`.github/workflows/build.yml`) ori de câte ori ramura `release` este actualizată (versiunea din fișierul `VERSION`). Local: `dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`. Documentele în toate limbile sunt regenerate cu `tools/build_documenti.sh`.

Datele radar aparțin proprietarilor lor (University of Leipzig / IAP Kühlungsborn, Sodankylä Geophysical Observatory).

## Licență
YA-MS este gratuit pentru orice utilizare necomercială (personală, radioamatorism, studiu și cercetare, inclusiv de către școli, asociații și instituții publice) sub licența PolyForm Noncommercial License 1.0.0 (fișierul [LICENSE.md](LICENSE.md); textul în engleză este cel autentic). Utilizarea comercială nu este permisă fără permisiunea autorului. Este distribuit fără nicio garanție. Versiunile până la 1.8.27 rămân sub GNU GPL-3.0. Notificare și părți terțe: [NOTICE.md](NOTICE.md).

## Susțineți proiectul
YA-MS este gratuit. Dacă vi se pare util, îmi puteți oferi o cafea pe **[Ko-fi](https://ko-fi.com/ic8tem)**.
