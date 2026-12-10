<!-- src: 66179f479ff2 -->
# YA-GT

![YA-GT](assets/screenshot-linux.jpg)

YA-GT pokazuje na mapie świata, kto słyszy Twój znak i kogo Ty słyszysz, z **dobrze widocznym dymkiem SNR** dla każdej stacji, razem z Twoimi QSO z LoTW, QLog i innych logów stacyjnych, Twoimi dekodowaniami UDP, greyline, propagacją KC2G i zorzą NOAA. **Każda funkcja to warstwa mapy**, którą można włączyć lub wyłączyć.

Interfejs w **37 językach** (tych samych co we wszystkich programach IC8TEM): przy pierwszym uruchomieniu język systemu, potem wybierz go w *Ustawienia > Język*.

Autor: **Costantino Cerrotta • IC8TEM** — ccerrotta@gmail.com · ic8tem@gmail.com · [qrz.com/db/ic8tem](https://www.qrz.com/db/ic8tem) · [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)

- **Okno startowe**: znak i 6-znakowy lokator (środek mapy azymutalnej, odległość i azymut każdego spotu).
- **Mapa**: Merkator lub azymutalna równoodległościowa wyśrodkowana na Twoim lokatorze; powiększanie kółkiem, przeciąganie do przesuwania, dwuklik dla całego widoku; najedź na dymek, aby zobaczyć szczegóły. Lista rozwijana **Odświeżanie danych**: 1, 3, 5, 10, 15 lub 30 minut.
- **Warstwy**: słyszeli mnie (prostokątne dymki SNR, niebieska ramka) · ja słyszałem (fioletowa ramka) · moje dekodowania UDP (owalny dymek myśli, inny kształt) · trasy po ortodromie · siatka Maidenhead · greyline · KC2G MUF/foF2 · zorza NOAA (OVATION) · kwadraty LoTW · QSO z QLog i innych logów.
- **Źródła**: PSKReporter MQTT (plus historia HTTP z ostatniej godziny), Reverse Beacon Network (porty 7000/7001), cluster telnet DM4X `dm4x.ddns.net:8500`, drugi cluster telnet DXMAPS `dxmaps.com:7300` z przełączaną siecią skimmerów, protokół UDP WSJT-X z **dwukierunkowym przekaźnikiem UDP** do jednego lub kilku celów `host:port`: pakiety przechodzą bez zmian (łącznie z zalogowanymi QSO, więc QLog sam loguje QSO), a odpowiedzi wracają do programu emisji cyfrowych.
- **Pozycje stacji**: dołączony plik **CALL3.TXT** o rozmiarze ~18 MB (LIVETROPOVHF połączony z bazami lokatorów MSHV-IC8TEM), jeden uniwersalny plik; poprawki z sieci są w nim zapisywane; automatyczne wyszukiwania (G7VRD) co 6 godzin; pozycja kraju z cty.dat w ostateczności.
- **LoTW** (z LoTW Grid Map v2): pomarańczowy = zrobiony, zielony = potwierdzony w LoTW, niebieski = tylko QSL, szary = potwierdzony na **każdym** z pasm 80, 40, 30, 20, 17, 15, 12 i 10 m (z wyłączeniem 60 m); grupy Wszystkie, KF 80-10 m, VHF, UHF i pojedyncze pasma. Hasło nigdy nie jest zapisywane.
- **QLog**: odczytuje kopię `qlog.db` (tabela `contacts`), nigdy nie modyfikuje pliku QLog.
- **Kontrola UDP**: odczytuje i, na żądanie, poprawia ustawienia UDP programów WSJT-X, JTDX, MSHV, MadModem, Aurora, N1MM Logger+, CQRLOG i QLog (tylko gdy są zamknięte, po wykonaniu kopii zapasowej); także przy uruchomieniu.
- **Inne logi stacyjne**: ADIF/ADX (WSJT-X, JTDX, MSHV, Logger32…), Cabrillo, SQLite (Log4OM 2/1, N1MM Logger+, KLog, MacLoggerDX), Access w Windows (DXKeeper, ACLog, Swisslog, HRD), MySQL/MariaDB (CQRLOG, HRD), API Wavelog/Cloudlog i QRZ Logbook. Pliki innych programów nigdy nie są modyfikowane: bazy danych są odczytywane z kopii.
- **Zakładka Propagacja (eksperymentalna)**: kliknij dymek (lub wpisz lokator), aby uzyskać prognozę **VOACAP** do tej stacji, z użyciem portu na C# programu DVOACAP autorstwa VE3NEA (MIT), sprawdzonego na jego przypadkach testowych. 24 godziny UTC × pasma 160-10 m (kolor = niezawodność, liczba = mediana SNR w 2500 Hz), MUF trasy, najlepsze pasmo w każdej godzinie; krótka lub długa droga, nadaję lub odbieram, emisja z wymaganym SNR, moc, lokalne szumy; dzienne eSSN z KC2G (prognozowane SSN NOAA lub ręczne jako rezerwa) i Kp z NOAA; **prognoza a usłyszane**: spoty z ostatniej godziny korygują godziny wokół chwili bieżącej; Twoja antena z gotowych modeli (dipol, odwrócone V, pionowe λ/4 i 5/8 λ, Yagi 2-6 elementowe z prądami z impedancji wzajemnych, Moxon, quad, delta loop) nad wybranym gruntem, pliki anten VOACAP (typy 11, 13, 14), jedna antena na pasmo lub **na rzeczywistym terenie** (obliczenia w stylu HFTA z YA-NEC na profilu Copernicus GLO-30 w kierunku stacji); **eksport dla voacapl** (`voacapx.dat`) i VOACAP dla Windows (`.voa`), z Twoją anteną jako plikiem typu 14 (`ya-gt.ant`). Model mediany miesięcznej: bez Es, rozpraszania, zorzy, TEP, wzmocnienia na greyline ani bieżących burz.
- **Automatyczne aktualizacje** z GitHuba co 3 minuty (podpisane pakiety; YA-GT.ini, CALL3.TXT i Dati nigdy nie są zmieniane).
- **Instalacja**: instalator Windows 10/11 lub przenośny zip; Linux x86_64/aarch64 tar.gz lub pakiet Flatpak (`flatpak install --user ./YA-GT-…-linux-x86_64.flatpak`); Mac (macOS 14+, Apple Silicon lub Intel) dmg/zip lub Homebrew `brew install --cask ic8tem/tap/ya-gt`; pakiety Windows 7 SP1/8.1 dla .NET Framework 4.8. Wszystkie dane pozostają obok programu, nic w AppData.

Podziękowania jak wymieniono powyżej.
