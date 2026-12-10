<!-- src: 66179f479ff2 -->
# YA-GT

![YA-GT](assets/screenshot-linux.jpg)

YA-GT pasaules kartē parāda, kas dzird jūsu izsaukuma signālu un ko dzirdat jūs, ar **labi redzamu SNR burbuli** katrai stacijai, kopā ar jūsu LoTW, QLog un citu stacijas žurnālu QSO, jūsu UDP dekodējumiem, greyline, KC2G izplatīšanos un NOAA auroru. **Katra funkcija ir kartes slānis**, ko var ieslēgt vai izslēgt.

Saskarne **37 valodās** (tās pašas, kas visām IC8TEM programmām): pirmajā palaišanā sistēmas valoda, pēc tam to izvēlas sadaļā *Settings > Language*.

Autors: **Costantino Cerrotta • IC8TEM** — ccerrotta@gmail.com · ic8tem@gmail.com · [qrz.com/db/ic8tem](https://www.qrz.com/db/ic8tem) · [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)

- **Sākuma logs**: izsaukuma signāls un 6 rakstzīmju lokators (azimutālās kartes centrs, katra spota attālums un azimuts).
- **Karte**: Merkatora vai azimutālā vienādattāluma projekcija ar centru jūsu lokatorā; tālummaiņa ar ritentiņu, vilkšana pārvietošanai, dubultklikšķis visam skatam; novietojiet kursoru virs burbuļa, lai redzētu detaļas. Nolaižamā izvēlne **Datu atsvaidzināšana**: 1, 3, 5, 10, 15 vai 30 minūtes.
- **Slāņi**: dzirdēja mani (taisnstūra SNR burbuļi, zila mala) · es dzirdēju (violeta mala) · mani UDP dekodējumi (ovāls domu burbulis, cita forma) · lielā loka trases · Maidenhead režģis · greyline · KC2G MUF/foF2 · NOAA aurora (OVATION) · LoTW kvadrāti · QSO no QLog un citiem žurnāliem.
- **Avoti**: PSKReporter MQTT (plus pēdējās stundas HTTP vēsture), Reverse Beacon Network (porti 7000/7001), DM4X telnet cluster `dm4x.ddns.net:8500`, otrs telnet cluster DXMAPS `dxmaps.com:7300` ar pārslēdzamu skimmer tīklu, WSJT-X UDP protokols ar **divvirzienu UDP retranslāciju** uz vienu vai vairākiem `host:port` mērķiem: paketes iziet cauri nemainītas (ieskaitot žurnālā ierakstītos QSO, tāpēc QLog pats ieraksta QSO), un atbildes atgriežas digitālo režīmu programmā.
- **Staciju pozīcijas**: pievienotais ~18 MB **CALL3.TXT** (LIVETROPOVHF apvienots ar MSHV-IC8TEM lokatoru datubāzēm), viens universāls fails; tīmekļa labojumi tiek ierakstīti tajā; automātiska meklēšana (G7VRD) ik pēc 6 stundām; cty.dat valsts pozīcija kā pēdējā iespēja.
- **LoTW** (no LoTW Grid Map v2): oranžs = nostrādāts, zaļš = apstiprināts LoTW, zils = tikai QSL, pelēks = apstiprināts **katrā** no 80, 40, 30, 20, 17, 15, 12 un 10 m (izņemot 60 m); grupas Visas, HF 80-10 m, VHF, UHF un atsevišķas joslas. Parole nekad netiek saglabāta.
- **QLog**: nolasa `qlog.db` kopiju (tabula `contacts`), nekad nemaina QLog failu.
- **UDP pārbaude**: nolasa un pēc pieprasījuma labo WSJT-X, JTDX, MSHV, MadModem, Aurora, N1MM Logger+, CQRLOG un QLog UDP iestatījumus (tikai tad, kad tās ir aizvērtas, pēc rezerves kopijas izveides); arī palaišanas brīdī.
- **Citi stacijas žurnāli**: ADIF/ADX (WSJT-X, JTDX, MSHV, Logger32…), Cabrillo, SQLite (Log4OM 2/1, N1MM Logger+, KLog, MacLoggerDX), Access uz Windows (DXKeeper, ACLog, Swisslog, HRD), MySQL/MariaDB (CQRLOG, HRD), Wavelog/Cloudlog un QRZ Logbook API. Citu programmu faili nekad netiek mainīti: datubāzes tiek nolasītas no kopijas.
- **Cilne Izplatīšanās (eksperimentāla)**: noklikšķiniet uz burbuļa (vai ierakstiet lokatoru), lai iegūtu **VOACAP** prognozi uz šo staciju, izmantojot VE3NEA DVOACAP (MIT) C# portu, kas pārbaudīts ar tā testa gadījumiem. 24 UTC stundas × 160-10 m joslas (krāsa = uzticamība, skaitlis = mediānais SNR 2500 Hz joslā), trases MUF, labākā josla katrai stundai; īsais vai garais ceļš, es raidu vai es uztveru, režīms ar nepieciešamo SNR, jauda, vietējais troksnis; dienas eSSN no KC2G (NOAA prognozētais SSN vai manuāli kā rezerve) un NOAA Kp; **prognoze pret dzirdēto**: pēdējās stundas spoti koriģē stundas ap pašreizējo brīdi; jūsu antena no gataviem modeļiem (dipols, inverted V, λ/4 un 5/8 λ vertikālās, 2-6 elementu Yagi ar savstarpējās impedances strāvām, Moxon, quad, delta loop) virs izvēlētās zemes, VOACAP antenu faili (tipi 11, 13, 14), viena antena katrai joslai, vai **uz reālā reljefa** (YA-NEC HFTA stila aprēķins uz Copernicus GLO-30 profila stacijas virzienā); **eksports uz voacapl** (`voacapx.dat`) un VOACAP for Windows (`.voa`), ar jūsu antenu kā tipa 14 failu (`ya-gt.ant`). Mēneša mediānas modelis: nav Es, izkliedes, auroras, TEP, greyline pastiprinājuma vai pašreizējo vētru.
- **Automātiskā atjaunināšana** no GitHub ik pēc 3 minūtēm (parakstītas pakotnes; YA-GT.ini, CALL3.TXT un Dati nekad netiek skarti).
- **Instalēšana**: Windows 10/11 setup vai portatīvais zip; Linux x86_64/aarch64 tar.gz vai Flatpak pakotne (`flatpak install --user ./YA-GT-…-linux-x86_64.flatpak`); Mac (macOS 14+, Apple Silicon vai Intel) dmg/zip vai Homebrew `brew install --cask ic8tem/tap/ya-gt`; Windows 7 SP1/8.1 pakotnes .NET Framework 4.8. Visi dati paliek blakus programmai, nekas AppData.

Pateicības, kā uzskaitīts iepriekš.
