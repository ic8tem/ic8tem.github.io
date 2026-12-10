<!-- src: 66179f479ff2 -->
# YA-GT

![YA-GT](assets/screenshot-linux.jpg)

YA-GT viser på et verdenskort, hvem der hører dit kaldesignal, og hvem du hører, med en **tydeligt synlig SNR-boble** for hver station, sammen med dine QSO'er fra LoTW, QLog og andre stationslogge, dine UDP-dekodninger, greyline, KC2G-udbredelse og NOAA-aurora. **Hver funktion er et kortlag**, der kan slås til eller fra.

Brugerflade på **37 sprog** (de samme som i alle IC8TEM-programmer): systemets sprog ved første start, derefter vælges det under *Settings > Language*.

Af **Costantino Cerrotta • IC8TEM** — ccerrotta@gmail.com · ic8tem@gmail.com · [qrz.com/db/ic8tem](https://www.qrz.com/db/ic8tem) · [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)

- **Startvindue**: kaldesignal og 6-tegns locator (centrum af det azimutale kort, afstand og retning til hvert spot).
- **Kort**: Mercator eller azimutal ækvidistant centreret på din locator; zoom med hjulet, træk for at panorere, dobbeltklik for hele visningen; hold musen over en boble for detaljer. Rullelisten **Dataopdatering**: 1, 3, 5, 10, 15 eller 30 minutter.
- **Lag**: hørte mig (rektangulære SNR-bobler, blå kant) · jeg hørte (lilla kant) · mine UDP-dekodninger (oval tankeboble, en anden form) · storcirkelruter · Maidenhead-gitter · greyline · KC2G MUF/foF2 · NOAA-aurora (OVATION) · LoTW-felter · QSO'er fra QLog og andre logge.
- **Kilder**: PSKReporter MQTT (plus HTTP-historik for den sidste time), Reverse Beacon Network (porte 7000/7001), DM4X telnet-cluster `dm4x.ddns.net:8500`, andet telnet-cluster DXMAPS `dxmaps.com:7300` med skimmer-netværk, der kan slås til og fra, WSJT-X UDP-protokol med **tovejs UDP-relæ** til ét eller flere `host:port`-mål: pakkerne passerer uændret (loggede QSO'er inklusive, så QLog selv logger QSO'en), og svarene går tilbage til programmet til digitale modes.
- **Stationspositioner**: den medfølgende **CALL3.TXT** på ~18 MB (LIVETROPOVHF flettet med MSHV-IC8TEM's locatordatabaser), én universel fil; rettelser fra nettet skrives ind i den; automatiske opslag (G7VRD) hver 6. time; landets position fra cty.dat som sidste udvej.
- **LoTW** (fra LoTW Grid Map v2): orange = kørt, grøn = LoTW-bekræftet, blå = kun QSL, grå = bekræftet på **hvert** af 80, 40, 30, 20, 17, 15, 12 og 10 m (60 m undtaget); grupperne Alle, HF 80-10 m, VHF, UHF og enkelte bånd. Adgangskoden gemmes aldrig.
- **QLog**: læser en kopi af `qlog.db` (tabellen `contacts`), ændrer aldrig QLogs fil.
- **UDP-kontrol**: læser og, efter anmodning, retter UDP-indstillingerne i WSJT-X, JTDX, MSHV, MadModem, Aurora, N1MM Logger+, CQRLOG og QLog (kun når de er lukket, efter en sikkerhedskopi); også ved opstart.
- **Andre stationslogge**: ADIF/ADX (WSJT-X, JTDX, MSHV, Logger32…), Cabrillo, SQLite (Log4OM 2/1, N1MM Logger+, KLog, MacLoggerDX), Access på Windows (DXKeeper, ACLog, Swisslog, HRD), MySQL/MariaDB (CQRLOG, HRD), Wavelog/Cloudlog og QRZ Logbook API'er. Andre programmers filer ændres aldrig: databaser læses fra en kopi.
- **Fanen Udbredelse (eksperimentel)**: klik på en boble (eller skriv en locator) for en **VOACAP**-prognose til den station, med en C#-port af VE3NEA's DVOACAP (MIT), kontrolleret mod dens testcases. 24 UTC-timer × båndene 160-10 m (farve = pålidelighed, tal = median-SNR i 2500 Hz), kredsløbets MUF, bedste bånd pr. time; kort eller lang vej, jeg sender eller jeg modtager, mode med krævet SNR, effekt, lokal støj; daglig eSSN fra KC2G (NOAA's forudsagte SSN eller manuel som reserve) og NOAA Kp; **prognose mod hørt**: spots fra den sidste time korrigerer timerne omkring nu; din antenne fra færdige modeller (dipol, inverted V, λ/4- og 5/8 λ-vertikaler, Yagier med 2-6 elementer med strømme fra gensidig impedans, Moxon, quad, delta loop) over den valgte jord, VOACAP-antennefiler (typerne 11, 13, 14), én antenne pr. bånd, eller **på det reelle terræn** (YA-NEC's beregning i HFTA-stil på en Copernicus GLO-30-profil mod stationen); **eksport til voacapl** (`voacapx.dat`) og VOACAP for Windows (`.voa`), med din antenne som type 14-fil (`ya-gt.ant`). Månedlig medianmodel: ingen Es, scatter, aurora, TEP, greyline-forstærkning eller aktuelle storme.
- **Automatiske opdateringer** fra GitHub hvert 3. minut (signerede pakker; YA-GT.ini, CALL3.TXT og Dati røres aldrig).
- **Installation**: Windows 10/11 setup eller portabel zip; Linux x86_64/aarch64 tar.gz eller Flatpak-bundle (`flatpak install --user ./YA-GT-…-linux-x86_64.flatpak`); Mac (macOS 14+, Apple Silicon eller Intel) dmg/zip eller Homebrew `brew install --cask ic8tem/tap/ya-gt`; Windows 7 SP1/8.1-pakker til .NET Framework 4.8. Alle data bliver ved siden af programmet, intet i AppData.

Tak som angivet ovenfor.
