<!-- src: 48edb74d944c -->
# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

Kinakalkula ng **YA-MS**, nang live at bilang forecast, ang efficiency ng mga meteor shower para sa mga contact sa amateur radio sa **meteor scatter** (50–432 MHz): kung nasaan ang mga radiant, aling mga hot spot ang gagamitin, kailan pinakamahusay gumagana ang path at gaano kalakas ang signal na dumarating.
Gawa ni Costantino Cerrotta IC8TEM. Libre, para sa Windows, Linux, Raspberry Pi at Mac. Interface sa 37 wika (idinagdag ang Slovak noong 27/11/2026), wiki at mga manwal sa 36.

![Forecast na kalkulasyon: tanaw ng langit, mapa ng path at mga hot spot](docs/screenshots/readme/en-1.png)

## Ano ang ginagawa nito
- **Forecast na kalkulasyon**: tanaw ng langit na may mga radiant, mapa ng path na may Hot A / Hot B, lobe ng antenna, mga PREV zone at pinakamahusay na direksyon; isang buod na strip na may efficiency sa piniling sandali (petsa at oras mula −12 hanggang +36 h).
- **Kalkulasyon ng efficiency** oras-oras para sa bawat shower, inihahambing sa formula ng DH9GCD, na may mga handang setting na *Maingat* (default) at *Gaya ng DJ5HG*.
- **Heometriya at path loss**: path loss (McKinley, ITU-R P.843) at link budget na may maingat na mga halaga.
- **Live na data**: flux ng mga SKiYMET meteor radar (Collm, Sodankylä) na may tantiya sa 50/144/432 MHz, ang GRAVES radar, pagkolekta ng mga MS spot mula sa DX cluster, Reverse Beacon Network at PSKReporter (pati MQTT), live na trapiko sa mapa.
- **Mga teknikal na dokumento**: mga source na may paghahambing, manwal ng kalkulasyon at paliwanag ng efficiency kasama ang lahat ng equation.

![Oras-oras na kalkulasyon ng efficiency](docs/screenshots/readme/en-2.png)

![Flux ng meteor radar](docs/screenshots/readme/en-3.png)

## Pag-install
Mula sa pahinang **[Releases](https://github.com/ic8tem/YA-MS/releases/latest)**:
- **Windows**: `...-windows-x64-setup.exe` (32-bit: `...-windows-x86-setup.exe`, ARM/Snapdragon: `...-windows-arm64-setup.exe`) o ang portable na zip;
- **Linux**: `ya-ms_..._amd64.deb` o `...-linux-x64.tar.gz`;
- **Fedora, openSUSE**: `ya-ms-....x86_64.rpm` o `.aarch64.rpm` / `.armv7hl.rpm` (`sudo dnf install` / `sudo zypper install`);
- **Arch, Manjaro, Arch Linux ARM**: `ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst` (`sudo pacman -U`);
- **Slackware64, Slackware ARM64**: `ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz` (`installpkg`);
- **AppImage**: `YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`;
- **Flatpak** (Linux x86_64): `YA-MS-...-linux-x86_64.flatpak` (`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`; i-update sa pamamagitan ng pag-install ng bagong package);
- **FreeBSD amd64** (eksperimental, hindi pa nasusubukan): `YA-MS-...-freebsd-amd64-sperimentale.tar.gz` (tingnan ang `LEGGIMI-FREEBSD.txt`);
- **Alpine Linux** (musl): `YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`;
- **Raspberry Pi**: `ya-ms_..._arm64.deb` / `_armhf.deb` o ang 64- at 32-bit na tar.gz;
- **Linux ARM** (hal. Slackware ARM64, mga armv7l board): `...-linux-arm64.tar.gz` o `...-linux-armv7l.tar.gz`;
- **Mac**: `...-mac-apple-silicon.dmg` o `...-mac-intel.dmg` (o ang app.zip). Kung hinarangan ng macOS ang unang pagbukas: System Settings > Privacy & Security > **Open Anyway**. Sa macOS 11-13: ang mga package na `...-mac-legacy-...` (.NET 8).
- **Mac na may Homebrew**: `brew tap ic8tem/tap`, `brew trust --cask ic8tem/tap/ya-ms`, `brew install --cask ic8tem/tap/ya-ms` (nag-i-install sa Applications/YA-MS);

Ang data ay nananatili sa folder na `data` katabi ng programa. Kumpletong mga tagubilin sa **[wiki](https://github.com/ic8tem/YA-MS/wiki)** at sa `LEGGIMI.txt`.

Mula sa 1.8.0, kusang sinusuri ng YA-MS sa GitHub kung may bagong bersyon at nag-a-update sa isang click (button na **Updates** sa ibaba), at pinananatili ang folder na `data`; kung may kulang na file ng programa, iniaalok nitong i-download muli ang mga ito.

## Pangunahing source
C. Cerrotta IC8TEM, G. Sartori IV3GTH, «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026 (Meteor scatter: paano maabot ang buong Europa sa VHF buong taon nang walang malalaking kagamitan). Ang iba pang source ay nakalista sa programa at sa wiki.

## Pag-build
Ang mga installer ay ginagawa ng GitHub Actions (`.github/workflows/build.yml`) tuwing ina-update ang branch na `release` (bersyon mula sa file na `VERSION`). Lokal: `dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`. Ang mga dokumento sa lahat ng wika ay muling binubuo gamit ang `tools/build_documenti.sh`.

Ang radar data ay pag-aari ng kanilang mga may-ari (University of Leipzig / IAP Kühlungsborn, Sodankylä Geophysical Observatory).

## Lisensya
Ang YA-MS ay libre para sa anumang hindi komersyal na paggamit (personal, amateur radio, pag-aaral at pananaliksik, pati ng mga paaralan, asosasyon at pampublikong institusyon) sa ilalim ng PolyForm Noncommercial License 1.0.0 (file na [LICENSE.md](LICENSE.md); ang tekstong Ingles ang may bisa). Hindi pinapayagan ang komersyal na paggamit nang walang pahintulot ng may-akda. Ipinamamahagi ito nang walang anumang garantiya. Ang mga bersyon hanggang 1.8.27 ay nananatili sa ilalim ng GNU GPL-3.0. Paunawa at mga bahagi ng third-party: [NOTICE.md](NOTICE.md).

## Suportahan ang proyekto
Libre ang YA-MS. Kung kapaki-pakinabang ito sa inyo, maaari ninyo akong ilibre ng kape sa **[Ko-fi](https://ko-fi.com/ic8tem)**.
