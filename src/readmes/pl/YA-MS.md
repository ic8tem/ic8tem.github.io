<!-- src: 48edb74d944c -->
# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

**YA-MS** oblicza, na żywo i prognostycznie, efektywność rojów meteorów dla krótkofalarskich łączności **meteor scatter** (50–432 MHz): gdzie są radianty, których hot spotów użyć, kiedy trasa działa najlepiej i jaki sygnał dociera.
Autor: Costantino Cerrotta IC8TEM. Bezpłatny, dla Windows, Linux, Raspberry Pi i Mac. Interfejs w 37 językach (słowacki dodany 27/11/2026), wiki i instrukcje w 36.

![Obliczenia prognostyczne: widok nieba, mapa trasy i hot spoty](docs/screenshots/readme/en-1.png)

## Co robi
- **Obliczenia prognostyczne**: widok nieba z radiantami, mapa trasy z Hot A / Hot B, listek anteny, strefy PREV i najlepsze kierunki; pasek podsumowania z efektywnością w wybranym momencie (data i godziny od −12 do +36 h).
- **Obliczanie efektywności** godzina po godzinie dla każdego roju, w porównaniu ze wzorem DH9GCD, z gotowymi ustawieniami *Ostrożne* (domyślne) i *Jak DJ5HG*.
- **Geometria i tłumienie trasy**: tłumienie trasy (McKinley, ITU-R P.843) i bilans łącza z ostrożnymi wartościami.
- **Dane na żywo**: strumień z radarów meteorowych SKiYMET (Collm, Sodankylä) z oszacowaniem dla 50/144/432 MHz, radar GRAVES, zbieranie spotów MS z DX clustera, Reverse Beacon Network i PSKReporter (także MQTT), ruch na żywo na mapie.
- **Dokumenty techniczne**: źródła z porównaniami, instrukcja obliczeń i objaśnienie efektywności ze wszystkimi równaniami.

![Godzinowe obliczanie efektywności](docs/screenshots/readme/en-2.png)

![Strumień z radarów meteorowych](docs/screenshots/readme/en-3.png)

## Instalacja
Ze strony **[Releases](https://github.com/ic8tem/YA-MS/releases/latest)**:
- **Windows**: `...-windows-x64-setup.exe` (32-bit: `...-windows-x86-setup.exe`, ARM/Snapdragon: `...-windows-arm64-setup.exe`) lub przenośny zip;
- **Linux**: `ya-ms_..._amd64.deb` lub `...-linux-x64.tar.gz`;
- **Fedora, openSUSE**: `ya-ms-....x86_64.rpm` lub `.aarch64.rpm` / `.armv7hl.rpm` (`sudo dnf install` / `sudo zypper install`);
- **Arch, Manjaro, Arch Linux ARM**: `ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst` (`sudo pacman -U`);
- **Slackware64, Slackware ARM64**: `ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz` (`installpkg`);
- **AppImage**: `YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`;
- **Flatpak** (Linux x86_64): `YA-MS-...-linux-x86_64.flatpak` (`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`; aktualizacja przez zainstalowanie nowego pakietu);
- **FreeBSD amd64** (eksperymentalny, nietestowany): `YA-MS-...-freebsd-amd64-sperimentale.tar.gz` (patrz `LEGGIMI-FREEBSD.txt`);
- **Alpine Linux** (musl): `YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`;
- **Raspberry Pi**: `ya-ms_..._arm64.deb` / `_armhf.deb` lub tar.gz 64- i 32-bitowe;
- **Linux ARM** (np. Slackware ARM64, płytki armv7l): `...-linux-arm64.tar.gz` lub `...-linux-armv7l.tar.gz`;
- **Mac**: `...-mac-apple-silicon.dmg` lub `...-mac-intel.dmg` (albo app.zip). Jeśli macOS blokuje pierwsze uruchomienie: Ustawienia systemowe > Prywatność i ochrona > **Otwórz mimo to**. Na macOS 11-13: pakiety `...-mac-legacy-...` (.NET 8).
- **Mac z Homebrew**: `brew tap ic8tem/tap`, `brew trust --cask ic8tem/tap/ya-ms`, `brew install --cask ic8tem/tap/ya-ms` (instaluje do Applications/YA-MS);

Dane pozostają w folderze `data` obok programu. Pełne instrukcje w **[wiki](https://github.com/ic8tem/YA-MS/wiki)** i w `LEGGIMI.txt`.

Od 1.8.0 YA-MS sam sprawdza na GitHubie, czy jest nowa wersja, i aktualizuje się jednym kliknięciem (przycisk **Aktualizacje** na dole), zachowując folder `data`; jeśli brakuje plików programu, proponuje ich ponowne pobranie.

## Główne źródło
C. Cerrotta IC8TEM, G. Sartori IV3GTH, «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026 (Meteor scatter: jak łączyć się z całą Europą na VHF przez cały rok bez wielkich środków). Pozostałe źródła są wymienione w programie i w wiki.

## Kompilacja
Instalatory są tworzone przez GitHub Actions (`.github/workflows/build.yml`) przy każdej aktualizacji gałęzi `release` (wersja z pliku `VERSION`). Lokalnie: `dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`. Dokumenty we wszystkich językach są odtwarzane za pomocą `tools/build_documenti.sh`.

Dane radarowe należą do ich właścicieli (University of Leipzig / IAP Kühlungsborn, Sodankylä Geophysical Observatory).

## Licencja
YA-MS jest bezpłatny do każdego niekomercyjnego użytku (osobistego, krótkofalarskiego, nauki i badań, także przez szkoły, stowarzyszenia i instytucje publiczne) na licencji PolyForm Noncommercial License 1.0.0 (plik [LICENSE.md](LICENSE.md); wiążący jest tekst angielski). Użytek komercyjny nie jest dozwolony bez zgody autora. Jest rozpowszechniany bez żadnej gwarancji. Wersje do 1.8.27 pozostają na licencji GNU GPL-3.0. Informacje i części stron trzecich: [NOTICE.md](NOTICE.md).

## Wesprzyj projekt
YA-MS jest bezpłatny. Jeśli uważasz go za przydatny, możesz postawić mi kawę na **[Ko-fi](https://ko-fi.com/ic8tem)**.
