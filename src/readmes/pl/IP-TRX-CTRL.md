<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

Zdalne sterowanie radiostacją KF przez internet: dwukierunkowy dźwięk z szyfrowaniem AES-256 (Opus od 0.3.6, PCM 8 kHz we wcześniejszych wersjach i w przeglądarce), sterowanie CAT przez Hamlib lub TCI (także dźwięk radia przez TCI, bez kart dźwiękowych i kabli), PTT (CAT, RTS, DTR, VOX, TCI), keyer z komunikatami WAV w SSB i makrami tekstowymi w CW, wodospad i dekoder CW, VFO B ze splitem, moc nadawania, dostęp także z przeglądarki telefonu, tabletu lub PC bez instalowania czegokolwiek (od 0.3.1), zabezpieczenie SWR (ostrzeżenie i blokada nadawania), maksymalny czas nadawania, pierwszeństwo dla osoby przy radiu, klienci tylko do nasłuchu, sterowanie radiem (NR, NB, Notch, ATT, przedwzmacniacz, AGC, kompresor, squelch, ALC), pasma, krok i pamięci, panadapter radia (Icom przez CI-V, SDR przez TCI), wyciszanie kart dźwiękowych serwera. Po stronie klienta: programy cyfrowe (WSJT-X, JTDX, fldigi…) z lokalnym rigctld i wirtualnymi kablami audio, przełącznik nożny PTT i mechaniczny klucz CW na porcie szeregowym, klucze CW USB i MIDI (VBand, Vail) z keyerem jambicznym, log QSO wysyłany przez UDP do programów logujących (GridTracker, JTAlert, Log4OM) i eksport ADIF. Po stronie serwera: kilku słuchaczy jednocześnie, gdy jeden operuje, oraz radiostacje Icom podłączone do sieci (IC-7610, IC-9700, IC-705…) bez kabli USB, jak wfview (od 0.3.6). Od 0.3.9: dekodowanie CW siecią neuronową DeepCW (także poniżej poziomu szumów, z automatycznym dostrajaniem), wodospad CW w stylu SkyRoof (VE3NEA) z kontrastem i paletami, mniej RAM i bez marnowania CPU na szukanie routera. Od 0.3.8: szyfrowane (TLS) połączenie z brokerami MQTT, efemeryczne klucze dla każdej sesji i globalny limit prób kodu. Od 0.3.7: neuronowa redukcja szumów (HamNoise) dla fonii i CW, VOX z przyciskiem obok PTT, squelch głosowy, notatki między operatorem a słuchaczami, nagrywanie QSO, bezpośrednie połączenie IPv6 z PCP, serwer bez okna (Raspberry Pi bez monitora, usługa systemd) i emulacja WinKeyera dla programów logujących. Porty otwierane przez UPnP i sprawdzane z zewnątrz, połączenie odwrotne i dźwięk przez UDP, gdy to możliwe.

Jeden program dla obu komputerów: **serwer** (tu podłączone jest radio) i **klient** (operator). Role wybiera się przy pierwszym uruchomieniu i można je zamienić.

Wersje: Windows 10/11 64 i 32 bit oraz ARM, Windows 7 SP1, 8 i 8.1 (64 i 32 bit), Linux (Debian i pochodne, Fedora, openSUSE, Arch, Slackware, Alpine, AppImage dla wszystkich), Raspberry Pi 64 i 32 bit, macOS Apple Silicon i Intel.

## Pobieranie

Pliki są na stronie **Releases**; na górze każdego wydania jest tabela «Pobierz wersję dla swojego systemu» z bezpośrednim odnośnikiem do każdego pakietu.

| Dystrybucja | Plik do pobrania | Aktualizuje się sam | Uwagi |
|---|---|---|---|
| **Windows 64 bit** | `IP-TRX-CTRL-…-win-x64-setup.exe` (przenośna: `…-win-x64-portatile.zip`) | tak | Hamlib w zestawie; instalator proponuje także wirtualny kabel audio VB-CABLE dla programów cyfrowych |
| **Windows 32 bit** | `IP-TRX-CTRL-…-win-x86-setup.exe` (przenośna: `…-win-x86-portatile.zip`) | tak | Hamlib w zestawie |
| **Windows 7 SP1, 8, 8.1** (64 i 32 bit) | `IP-TRX-CTRL-…-win7-x64-setup.exe` lub `…-win7-x86-setup.exe` (przenośna: `…-win7-x64-portatile.zip`, `…-win7-x86-portatile.zip`) | tak | od 0.3.5, z .NET 6 (ostatnim, który działa na tych wersjach Windows); Hamlib w zestawie. Pakiety `-win-` wymagają Windows 10 lub 11 |
| **Windows ARM** (Snapdragon) | `IP-TRX-CTRL-…-win-arm64-setup.exe` (przenośna: `…-win-arm64-portatile.zip`) | tak | Hamlib w zestawie (rigctld x64, uruchamiany przez emulację Windows 11) |
| **Debian, Ubuntu, Mint** (x86_64) | `ip-trx-ctrl_…_amd64.deb` | nie, powiadamia | `sudo apt install ./<file>.deb` instaluje także Hamlib |
| **Fedora, openSUSE, RHEL** | `ip-trx-ctrl-….x86_64.rpm` (lub `.aarch64.rpm`, `.armv7hl.rpm`) | nie, powiadamia | `sudo dnf install ./<file>.rpm` lub `sudo zypper install ./<file>.rpm`; zalecany Hamlib (`hamlib`) |
| **Arch, Manjaro, EndeavourOS, Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst` (lub `-aarch64`) | nie, powiadamia | `sudo pacman -U ./<file>.pkg.tar.zst` instaluje także Hamlib |
| **Slackware** (x86_64 i ARM64) | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz` (lub `-aarch64-`) | nie, powiadamia | jako root `installpkg <file>.txz` (kolejne wersje: `upgradepkg`); Hamlib z SlackBuilds |
| **Dowolny Linux** (x86_64 i ARM64) | `IP-TRX-CTRL-…-x86_64.AppImage` (lub `-aarch64`) | tak | jeden plik: nadaj mu prawo wykonywania i uruchom; Hamlib i ALSA z systemu |
| **Linux x86_64 przenośna** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | tak | rozpakuj i uruchom; Hamlib z menedżera pakietów |
| **Linux i686** (32 bit) | — | — | niedostępna: .NET 8, na którym zbudowany jest program, nie istnieje dla 32-bitowego Linuksa na PC |
| **Alpine Linux** (musl, x86_64 i ARM64) | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz` (lub `-linux-musl-arm64-`) | tak | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi (ARM)** | `ip-trx-ctrl_…_arm64.deb` (Raspberry Pi OS 64 bit) lub `…_armhf.deb` (32 bit) | nie, powiadamia | `sudo apt install ./<file>.deb` instaluje także Hamlib; dla automatycznych aktualizacji jest wersja przenośna `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` lub `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | przenośna tak | Hamlib z SlackBuilds (`hamlib`) |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`, `ip-trx-ctrl-….armv7hl.rpm` lub `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | przenośna tak | 32-bitowy ARM; Hamlib z menedżera pakietów |
| **FreeBSD amd64** | — | — | niedostępna: .NET 8 nie ma oficjalnej wersji dla FreeBSD (tylko kompilacje społeczności, nieodpowiednie dla programu sterującego nadajnikiem) |
| **macOS** | `…-osx-arm64.dmg` (Apple Silicon) lub `…-osx-x64.dmg` (Intel); sama aplikacja: `…-app.zip` | tak, jeśli aplikacja jest w Applications lub innym folderze z prawem zapisu | Hamlib przez `brew install hamlib`; przy pierwszym uruchomieniu kliknij aplikację prawym przyciskiem › Otwórz |

### Instalacja menedżerem pakietów

**macOS — Homebrew** (Apple Silicon i Intel, [ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)):

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget**: `winget install ic8tem.IP-TRX-CTRL` (x64, x86 i ARM64), gdy tylko Microsoft zaakceptuje pakiet ([zgłoszenie](https://github.com/microsoft/winget-pkgs/pull/494933)).

## Automatyczne aktualizacje

Od **0.3.2** program aktualizuje się sam. Przy uruchomieniu, a potem co 6 godzin, sprawdza najnowszą wersję opublikowaną tutaj na GitHubie; jeśli jest nowsza, pobiera pakiet dla danego komputera, sprawdza jego rozmiar i odcisk SHA-256 i uruchamia się ponownie w nowej wersji. Robi to **tylko wtedy, gdy nie trwa żadna sesja i nic nie jest nadawane**: jeśli sesja jest otwarta, nowa wersja czeka i zostaje zainstalowana zaraz po jej zakończeniu. Pozostawiony włączony serwer aktualizuje się i uruchamia ponownie sam, z tymi samymi ustawieniami. Ustawienia, klucze, parowania i logi pozostają nietknięte.

Same aktualizują się: instalator i przenośny zip dla Windows, przenośne archiwa tar.gz (Linux, Raspberry Pi, Alpine), AppImage, IP-TRX-CTRL.app na Macu (przeniesiony do Applications lub innego folderu, do którego użytkownik może zapisywać).

Pakiety systemowych menedżerów pakietów **nie** aktualizują się same: **.deb** (Debian, Ubuntu, Mint, Raspberry Pi OS), **.rpm** (Fedora, openSUSE), **Arch** i **Slackware**. Są instalowane przez roota w `/opt` i należą do menedżera pakietów: program pokazuje tylko powiadomienie o nowej wersji, a instalujesz ją tym samym poleceniem co za pierwszym razem. Jeśli chcesz automatycznych aktualizacji, użyj AppImage lub przenośnego tar.gz.

Można je wyłączyć w **Ustawienia › Okno główne** (pole «Automatyczne aktualizacje»): powiadomienie pozostaje, z przyciskiem «Aktualizuj teraz». Wersje 0.3.0 i 0.3.1 nie aktualizują się same: zainstaluj ręcznie 0.3.2 jeden raz, a kolejne wersje przyjdą same. Nowe wersje tego samego protokołu porozumiewają się z wcześniejszymi; jeśli kiedyś protokół się zmieni, oba komputery wyrównają się przy pierwszym sprawdzeniu (przy uruchomieniu lub w ciągu 6 godzin).

Możesz także użyć **przeglądarki** bez instalowania czegokolwiek (od 0.3.1): patrz [docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md).

## Błędy i logi

Program zapisuje błędy w `errori.log`, a log połączeń w `sessioni.log`, w folderze danych:

- Windows: `%APPDATA%\IP-TRX-CTRL` (Win+R, wpisz ścieżkę i naciśnij Enter)
- Linux i Raspberry Pi: `~/.config/IP-TRX-CTRL`
- macOS: `~/.config/IP-TRX-CTRL`

Z programu: **Ustawienia › Otwórz folder danych**. Aby zgłosić problem, otwórz **Issue** i dołącz `errori.log` (oraz `sessioni.log` przy problemach z połączeniem). Szczegóły w `docs/Registri-e-risoluzione-problemi.md`.

Dokumentacja jest w folderze `docs`. Informacje licencyjne komponentów stron trzecich są w `THIRD-PARTY-NOTICES.txt` i w oknie programu «O programie i licencje».

Deklarowane zastosowanie: działalność krótkofalarska.

## Zgodne wersje

Serwer i klient muszą mieć wersje tego samego protokołu:

| Wersje | Protokół | Zgodne z |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | tylko 0.1.x |
| 0.2.0 – 0.2.8 | 2 | wszystkie 0.2.x (niektóre funkcje wymagają minimalnej wersji na obu komputerach) |
| 0.3.0 – 0.3.9 | 3 | tylko 0.3.x (numer 10-cyfrowy, stały kod serwera, kilku klientów na serwerze, bezpieczeństwo nadawania, panadapter; od 0.3.1 dostęp z przeglądarki; od 0.3.2 automatyczne aktualizacje) |

Szczegóły i automatyczna kontrola: [docs/Versioni-compatibili.md](docs/Versioni-compatibili.md).

## Wesprzyj projekt

IP-TRX-CTRL jest bezpłatny. Jeśli uważasz go za przydatny i chcesz wesprzeć jego rozwój: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem).

## Licencja

IP-TRX-CTRL jest wolnym oprogramowaniem, Copyright (C) 2026 Costantino Cerrotta IC8TEM, rozpowszechnianym na licencji **GNU Affero General Public License w wersji 3 lub późniejszej** (AGPL-3.0-or-later, plik [`LICENSE`](LICENSE)), bez żadnej gwarancji. To GPL 3 z dodatkową klauzulą dla programów używanych przez sieć: kto modyfikuje program i pozwala innym korzystać ze swojej wersji przez sieć (na przykład strona «Dostęp z przeglądarki»), musi udostępnić im również kod źródłowy. Od 0.3.6; wersje do 0.3.5 pozostają na licencji GPL 3.0 lub późniejszej. Kod GPL 3 z innych projektów (na przykład wfview) nadal może być używany, ponieważ obie licencje można łączyć. Licencje komponentów stron trzecich są w `THIRD-PARTY-NOTICES.txt`.
