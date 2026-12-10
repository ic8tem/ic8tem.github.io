<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – analiza rodzajów propagacji VHF związanych z warstwą E: sporadyczna E (także wieloskokowa i międzykontynentalna), FAI, meteor scatter (z wbudowanym programem YA-MS) i radiozorza (aurora).
Autor: Costantino Cerrotta IC8TEM. .NET 8 + Avalonia, ten sam wygląd co YA-MS.
Żadnych danych w AppData: wszystko pozostaje w folderze `data` obok programu.

## Dystrybucje i aktualizacje

| System | Pakiet (strona Releases) | Automatyczna aktualizacja |
|---|---|---|
| Windows 10 i 11: 64 bit, 32 bit, ARM64 (Snapdragon) | `-win-x64-setup.exe`, `-win-x86-`, `-win-arm64-` lub przenośne zipy | tak |
| Windows 7 SP1, 8 i 8.1 (64 i 32 bit, .NET 6) | `-win7-x64-setup.exe`, `-win7-x86-` lub przenośne zipy `-win7-...` | tak |
| Mac Apple Silicon i Intel | `-osx-arm64.dmg`, `-osx-x64.dmg` lub `-app.zip` | tak |
| Dowolny Linux x86_64 i aarch64 | `.AppImage` lub `-linux-x64-portatile.tar.gz`, `-linux-arm64-portatile.tar.gz` | tak |
| Raspberry Pi OS 64 i 32 bit, Linux armv7l | `-linux-arm64-`, `-linux-arm-`, `-linux-armv7l-portatile.tar.gz` | tak |
| Alpine Linux (musl) x86_64 i aarch64 | `-alpine-x64-portatile.tar.gz`, `-alpine-arm64-portatile.tar.gz` | tak |
| Debian, Ubuntu, Mint, Raspberry Pi OS | `_amd64.deb`, `_arm64.deb`, `_armhf.deb` | **nie**: zainstaluj nowy `.deb` |
| Fedora, openSUSE | `.x86_64.rpm`, `.aarch64.rpm`, `.armv7hl.rpm` | **nie**: zainstaluj nowy `.rpm` |
| Arch, Manjaro, EndeavourOS, Arch Linux ARM | `-x86_64.pkg.tar.zst`, `-aarch64.pkg.tar.zst` | **nie**: zainstaluj nowy pakiet |
| Slackware x86_64 i ARM64 | `-x86_64-1_ic8tem.txz`, `-aarch64-1_ic8tem.txz` | **nie**: `upgradepkg` z nowym pakietem |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**eksperymentalny, nietestowany**) | tak, jeśli program się uruchomi |

Automatyczne, ciche aktualizacje działają z każdym pakietem **z wyjątkiem pakietów systemowych menedżerów pakietów** (`.deb`, `.rpm`, Arch, Slackware): tam program informuje o nowej wersji, którą instalujesz nowym pakietem, tak jak za pierwszym razem.
Nie ma wersji dla Linux i686 (komputery 32-bitowe) ani OpenBSD, ponieważ .NET nie istnieje dla tych systemów.

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| Zakładka | Zawartość |
|---|---|
| SPORADIC-E | mapa azymutalna (pojedynczy skok lub maksymalna odległość) lub mapa prostokątna, spoty z pierwszymi skokami obu stacji, chmury Es na kwadratach Maidenhead, tabela skoków IK3XTV, reguła 144 MHz |
| BENCHMARK Es | cały log ADIF (także innych stacji): QSO według dni i godzin, strefa martwa według sektorów, foEs, kontrola wieloskokowa, ruch chmur |
| JONOSONDY | foEs, foF2 i MUF(D) na żywo z jonosond GIRO (co 15 minut), wykres 24-godzinny, MUF sporadycznej E na 1000-2400 km z otwierającymi się pasmami, porównanie z foEs wyznaczoną ze spotów |
| CHMURY Es W CZASIE | chmury Es krok po kroku (5-15 minut) na komórkach 1-4°, minimalna foEs i NmE metodą Chartier 2022, ze spotów sesji, logu ADIF lub spotów CSV |
| Łańcuchy wieloskokowe 50 MHz | w SPORADIC-E, Prekursory wieloskokowe: pierwszy i ostatni krótki skok z MUF około 50 MHz i skoki środkowe (warunki IC8TEM), łańcuchy z Twojego QTH, korytarze na całym świecie i «znajdź chmurę» (tylko tam, gdzie są stacje), rzut Twojego własnego sygnału (różowe kropki), ostrzeżenie u góry, kontrola w BENCHMARK 50 MHz ze spotami CSV; równy podwójny skok do około 4700 km (skoki «2 =», ITU-R P.534-6) |
| FAI | ślad rozpraszania punktów rozpraszania dla pary stacji i krzywe izoodbicia (IGRF-14) |
| METEOR SCATTER | kompletny YA-MS (najnowsza wersja) |
| AURORA | owal OVATION, Kp, wiatr słoneczny (NOAA SWPC), ślad rozpraszania zorzowego i izoodbicie, spoty <AU>/<AUR> z obliczeniami |
| ZBIERANIE DANYCH | 3 sesje telnet (wybrany cluster, RBN, cluster DM4X z PSKReporter), PSKReporter MQTT, WSJT-X UDP, zebrane spoty, archiwum CALL3 |
| USTAWIENIA | opcje ogólne (stacja, język, kolory, czcionka, kontynent, czas, aktualizacje) i rozdział spotów między zakładki, z filtrami i testem jednowierszowym |
| LOG ADIF | zrobione i potwierdzone kwadraty, pasmo po paśmie od 28 MHz w górę |
| ŹRÓDŁA | źródła cytowane przez program |
| PODSUMOWANIE WYBORÓW OBLICZENIOWYCH / INSTRUKCJA OBSŁUGI / RAPORT TECHNICZNY | wzory i wybory obliczeniowe, szczegółowa instrukcja obsługi, raport techniczny o dokonanych wyborach (eksport do Worda) |
| TABELA SKOKÓW | ile skoków potrzeba na 50 MHz od 500 do 12000 km (co 100 km), z foEs każdego skoku i źródłami (eksport do Worda) |

Główne źródła: G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011);
https://qsl.net/ic8fax/page4.html; tabela skoków Es autorstwa F. Egano IK3XTV.

## Kompilacja
Instalatory są tworzone przez GitHub Actions (`.github/workflows/build.yml`) przy każdej aktualizacji gałęzi `release`
(wersja z pliku `VERSION`). Przy każdym pushu do `main`: kontrolna kompilacja na Linuksie, log na gałęzi `ci-log`
i zrzuty ekranu zakładek na gałęzi `ci-screenshots`.
Lokalnie: `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`; pakiety linuksowe za pomocą `installer/make-deb.sh`, `make-rpm.sh`, `make-arch.sh`, `make-txz.sh`, `make-appimage.sh`.
Dokumenty Word: `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`.

## Podziękowania
Za rozwój sporadycznej E na 50 MHz: Johan IW2DNI i Fabio IZ7NLJ.

## Licencja
E-LAYER ANALYZER jest wolnym oprogramowaniem: możesz je rozpowszechniać i modyfikować na warunkach GNU General Public License w wersji 3 ([COPYING](COPYING)), tej samej co YA-MS, który program zawiera. Jest rozpowszechniany bez żadnej gwarancji. Dane ze źródeł zewnętrznych pozostają własnością odpowiednich instytucji, na ich własnych warunkach (na przykład dane jonosond GIRO, CC BY-NC-SA 4.0, wyłącznie do użytku niekomercyjnego); lista znajduje się w zakładce ŹRÓDŁA.

### Kontrola licencji (23/11/2026)
- **Kod**: GNU GPL-3.0; `COPYING` to oficjalny, niezmieniony tekst Free Software Foundation, a GitHub rozpoznaje licencję.
- **Dołączone biblioteki**: Avalonia 11.2.3 (MIT), czcionka Inter (SIL Open Font License 1.1), środowisko uruchomieniowe .NET (MIT): wszystkie zgodne z GPL-3.0.
- **Dane dołączone do pakietu**: współczynniki IGRF-14 (IAGA, rozpowszechniane przez NOAA NCEI jako materiał rządowy niepodlegający prawu autorskiemu); `call3.txt` z JTDX (archiwum znak → lokator, źródło [21]).
- **Dane pobierane podczas działania programu** (niedołączone do pakietu): Natural Earth (domena publiczna); NOAA SWPC (dane rządu USA, domena publiczna); jonosondy GIRO (CC BY-NC-SA 4.0, wyłącznie do użytku niekomercyjnego); APRS-IS tylko do odczytu, bez hasła i bez wysyłania pakietów; publiczne spoty DX cluster, RBN i PSKReporter. Archiwum spotów pozostaje na komputerze użytkownika.

## Wesprzyj projekt
E-LAYER ANALYZER jest bezpłatny. Jeśli uważasz go za przydatny, możesz postawić mi kawę na **[Ko-fi](https://ko-fi.com/ic8tem)**.
