<!-- src: 403c441b1598 -->
[Italiano](README.md) · **English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# YA-NEC

**Symulator anten drutowych NEC-2** dla Windows, Linux i macOS (C#, .NET 8, Avalonia).
Autor: Costantino Cerrotta **IC8TEM**.

> *Historię tego programu napiszecie Wy: swoimi projektami, pomysłami, pomysłowością, odkryciami i pewnikami.*

Silnik to przekład na C# programu **nec2c** (NEC-2 z Lawrence Livermore National Laboratory), sprawdzany przy każdym wydaniu z nec2c i EZNEC. Otwiera modele **NEC (.nec)**, **MMANA (.maa)**, **AutoEZ (.weq)**, **EZNEC (.ez)**, **K6STI YO/AO (.yag, .ant)** oraz własny format **.yanec**.

Funkcje: impedancja, SWR, zysk, charakterystyki promieniowania 2D i 3D, przemiatanie częstotliwości i wykres Smitha; korekcja Leesona dla rur teleskopowych (o stopniowanej średnicy), jak w EZNEC; grunty (idealny, współczynnik odbicia, Sommerfeld, siatka radialna); zmienne, formuły i optymalizator; ponad 40 kalkulatorów (długa Yagi DL6WU, Quagi, LPDA, Moxon, hexbeam, dipole i Yagi wielopasmowe, four-square, anteny pionowe, czasze i oświetlacze, uchwyty elementów i inne); anteny odbiorcze i RDF; szumy, G/T i zestawianie anten (stacking); wykres kabla koncentrycznego, linie dopasowujące i baluny; kontrola danych wejściowych. Każdy wybór obliczeniowy i każde pole wyboru są objaśnione w [instrukcji](doc/Manuale_d_uso.pdf), dostępnej także w programie (zakładka Instrukcja). Więcej w [Wiki](https://github.com/ic8tem/YA-NEC/wiki).

**Język:** interfejs jest dostępny w 37 językach (menu Język, w prawym górnym rogu); Wiki również. Instrukcja jest po włosku.

## Zrzuty ekranu

<table><tr><td width="50%" align="center"><a href="docs/screenshots/struttura-3d.png"><img src="docs/screenshots/struttura-3d.png" alt="Struktura 3D z prądami i listkiem"></a><br><sub>Struktura 3D z prądami i listkiem</sub></td><td width="50%" align="center"><a href="docs/screenshots/terreno-reale.png"><img src="docs/screenshots/terreno-reale.png" alt="Rzeczywisty teren w stylu HFTA na profilu DEM"></a><br><sub>Rzeczywisty teren w stylu HFTA na profilu DEM</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/ricezione-rdf.png"><img src="docs/screenshots/ricezione-rdf.png" alt="Odbiór: RDF, DMF i szumy"></a><br><sub>Odbiór: RDF, DMF i szumy</sub></td><td width="50%" align="center"><a href="docs/screenshots/tolleranze.png"><img src="docs/screenshots/tolleranze.png" alt="Tolerancje wykonania (Monte Carlo)"></a><br><sub>Tolerancje wykonania (Monte Carlo)</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/cavo-balun.png"><img src="docs/screenshots/cavo-balun.png" alt="Kabel i balun: prąd wspólny (common-mode)"></a><br><sub>Kabel i balun: prąd wspólny (common-mode)</sub></td><td width="50%" align="center"><a href="docs/screenshots/yagi-incrociate.png"><img src="docs/screenshots/yagi-incrociate.png" alt="Skrzyżowane Yagi: RHCP, LHCP, współczynnik osiowy"></a><br><sub>Skrzyżowane Yagi: RHCP, LHCP, współczynnik osiowy</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/vento.png"><img src="docs/screenshots/vento.png" alt="Obliczenia mechaniczne: wiatr (NTC 2018)"></a><br><sub>Obliczenia mechaniczne: wiatr (NTC 2018)</sub></td><td width="50%" align="center"><a href="docs/screenshots/divisori.png"><img src="docs/screenshots/divisori.png" alt="Dzielniki mocy i linie fazujące"></a><br><sub>Dzielniki mocy i linie fazujące</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/carichi-hf.png"><img src="docs/screenshots/carichi-hf.png" alt="Obciążenia KF: trapy i cewki"></a><br><sub>Obciążenia KF: trapy i cewki</sub></td><td width="50%" align="center"><a href="docs/screenshots/smith.png"><img src="docs/screenshots/smith.png" alt="Wykres Smitha"></a><br><sub>Wykres Smitha</sub></td></tr></table>

## Co nowego w 1.7

- **Nowe kalkulatory**: Yagi KF 2-3 elementowa z poradnikiem strojenia, przeplatana Yagi dwupasmowa, wielopasmowa antena pionowa z trapami, odwrócone L / T na 160 m, half-sloper na maszcie kratowym, dipol szerokopasmowy, dipol wielopasmowy z przekaźnikami, skracanie liniowe (linear loading), drut rezonansowy na harmonicznych, dopasowanie gamma i dopasowanie stubem z wykresem Smitha.
- **Wielopasmowy quad** z liniami niezasilanych pasm i liniami odsprzęgającymi; **pętla magnetyczna** prostokątna, ze zwojami równoległymi, z transformatorem i układem L; **Anteny drutowe** z materiałem drutu i FT-82-43.
- **Stack** z powierzchnią skuteczną; **SWR** pokazujący, po której stronie leży R; **Rzeczywisty teren** z kątami startu w kierunku lokatora; sprawność w kalkulatorach z cewkami i trapami; nowa zakładka **Wskazówki**.
- **1.7.1**: klikalne wysokości w strukturze 3D; w Charakterystykach odstęp w stacku zmienia się na żywo.
- **1.7.2 (bezpieczeństwo)**: automatyczna aktualizacja instaluje tylko pakiety podpisane przez YA-NEC; specjalnie spreparowane pliki nie zamykają już programu.

Nowości z wcześniejszych wersji (od 1.1 do 1.6) są w [informacjach o wydaniach](https://github.com/ic8tem/YA-NEC/releases), w [Wiki](https://github.com/ic8tem/YA-NEC/wiki) i w instrukcji.

## Pobieranie

Ze strony **[Releases](https://github.com/ic8tem/YA-NEC/releases)** pobierz zip dla swojej platformy, rozpakuj go do **folderu z prawem zapisu** (na przykład `C:\YA-NEC` lub `~/YA-NEC`) i uruchom `YA-NEC.exe` (Linux i macOS: `YA-NEC`). Instalacja .NET nie jest potrzebna. Ustawienia i dane pozostają w folderze `data` obok programu: bez AppData, bez rejestru.

| System | Pakiet |
|---|---|
| Windows 10/11 64-bit | `YA-NEC-<version>-windows-x64-portatile.zip` |
| Windows 10/11 32-bit | `YA-NEC-<version>-windows-x86-portatile.zip` |
| Windows na ARM (Snapdragon) | `YA-NEC-<version>-windows-arm64-portatile.zip` |
| Windows 7 SP1, 8, 8.1 (.NET 6) | `YA-NEC-<version>-windows7-x64-portatile.zip`, `-windows7-x86-portatile.zip` (wymagane aktualizacje KB2533623 i KB2999226) |
| Linux x86_64 | `YA-NEC-<version>-linux-x64.tar.gz` |
| Linux ARM64 (Raspberry Pi OS 64-bit, inne aarch64) | `YA-NEC-<version>-linux-arm64.tar.gz` |
| Linux ARM 32-bit (Raspberry Pi OS 32-bit, armv7l) | `YA-NEC-<version>-linux-armv7l.tar.gz` |
| Alpine i inne Linuksy z musl | `YA-NEC-<version>-alpine-x64.tar.gz`, `-alpine-arm64.tar.gz` |
| macOS Apple Silicon (M1-M4) | `YA-NEC-<version>-mac-apple-silicon-app.zip` |
| macOS Intel | `YA-NEC-<version>-mac-intel-app.zip` |

Do każdego zipa dołączona jest suma kontrolna `.sha256`.

- **Linux**: po rozpakowaniu, w razie potrzeby, `chmod +x YA-NEC`; wymagane są `libfontconfig1` i `libicu` (obecne już w dystrybucjach desktopowych).
- **macOS**: program nie jest podpisany przez Apple. Po rozpakowaniu, w Terminalu: `xattr -dr com.apple.quarantine ~/YA-NEC` (rozpakowany folder), a następnie `~/YA-NEC/YA-NEC`.

## Automatyczna aktualizacja

Program sprawdza tutaj dostępność nowej wersji 10 sekund po uruchomieniu, a potem co 3 minuty. Jeśli jest, pobiera ją i weryfikuje sumę kontrolną SHA-256 oraz, od 1.7.2, **podpis YA-NEC** (ECDSA P-256): bez podpisu lub z błędnym podpisem nic nie zostaje zainstalowane. Nowa wersja startuje po ponownym uruchomieniu, które program wykonuje sam, otwierając z powrotem model; poprzednia wersja jest zachowywana w `data/aggiornamenti/precedente-<version>`, ustawienia i modele pozostają nietknięte. Można ją wyłączyć w **Ustawienia > Aktualizacja**.

**Wyjątek: pakiety Debian/Ubuntu (.deb) i Fedora/openSUSE (.rpm).** Gdy będą dostępne, będą instalowane w folderach systemowych z uprawnieniami administratora, więc program nie może (i nie powinien) zmieniać sam siebie: będą aktualizowane menedżerem pakietów. W tych pakietach automatyczna aktualizacja jest wyłączona, o czym informują Ustawienia.

## Kompilacja ze źródeł

Wymagany .NET 8 SDK. Windows: `compila.bat` (program w `build\win-x64`), `compila.bat /distribuzione` dla wersji samodzielnej (self-contained), `compila_win7.bat` dla Windows 7. Linux i macOS: `./compila.sh`. Szczegóły w [LEGGIMI.txt](LEGGIMI.txt) (po włosku).

## Podziękowania i licencja

**GPL-3.0-or-later** ([LICENSE](LICENSE), [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)), podobnie jak nec2c i xnec2c, z których wywodzi się silnik. YA-NEC istnieje dzięki pracy kolegów krótkofalowców i badaczy: pełna lista jest w [CREDITI.txt](CREDITI.txt) i w zakładce **Podziękowania**. Dziękuję Luisowi IV3PRK za bezpłatne publikacje na jego stronie. Nazwa „YA-NEC”, logo i podpis IC8TEM nie są licencjonowane do użytku komercyjnego, a zmodyfikowane wersje muszą być rozpowszechniane pod inną nazwą: dodatkowe warunki (sekcja 7 GPL) w [TERMINI-AGGIUNTIVI.txt](TERMINI-AGGIUNTIVI.txt).

## Kontakt

ic8tem@gmail.com · [QRZ](https://www.qrz.com/db/ic8tem) · [Grupa na Facebooku](https://www.facebook.com/groups/1675310160982493) · darowizny: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)
