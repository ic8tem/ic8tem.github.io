<!-- src: 66179f479ff2 -->
# YA-GT

![YA-GT](assets/screenshot-linux.jpg)

YA-GT toont op een wereldkaart wie uw roepnaam hoort en wie u hoort, met een **goed zichtbare SNR-ballon** voor elk station, samen met uw QSO's uit LoTW, QLog en andere stationslogs, uw UDP-decodes, de greyline, KC2G-propagatie en NOAA-aurora. **Elke functie is een kaartlaag** die aan of uit kan worden gezet.

Interface in **37 talen** (dezelfde als alle IC8TEM-programma's): bij de eerste start de systeemtaal, daarna te kiezen in *Instellingen > Taal*.

Door **Costantino Cerrotta • IC8TEM** — ccerrotta@gmail.com · ic8tem@gmail.com · [qrz.com/db/ic8tem](https://www.qrz.com/db/ic8tem) · [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)

- **Startvenster**: roepnaam en locator van 6 tekens (middelpunt van de azimutale kaart, afstand en richting van elke spot).
- **Kaart**: Mercator of azimutaal equidistant, gecentreerd op uw locator; zoomen met het scrollwiel, slepen om te verschuiven, dubbelklik voor het hele beeld; beweeg over een ballon voor details. Keuzelijst **Gegevens verversen**: 1, 3, 5, 10, 15 of 30 minuten.
- **Lagen**: hoorde mij (rechthoekige SNR-ballonnen, blauwe rand) · ik hoorde (paarse rand) · mijn UDP-decodes (ovale gedachteballon, een andere vorm) · grootcirkelpaden · Maidenhead-raster · greyline · KC2G MUF/foF2 · NOAA-aurora (OVATION) · LoTW-vakken · QSO's uit QLog en andere logs.
- **Bronnen**: PSKReporter MQTT (plus HTTP-geschiedenis van het laatste uur), Reverse Beacon Network (poorten 7000/7001), DM4X-telnetcluster `dm4x.ddns.net:8500`, tweede telnetcluster DXMAPS `dxmaps.com:7300` met omschakelbaar skimmernetwerk, WSJT-X-UDP-protocol met **UDP-relay in twee richtingen** naar een of meer `host:port`-doelen: pakketten gaan ongewijzigd door (inclusief gelogde QSO's, zodat QLog het QSO zelf logt) en antwoorden gaan terug naar het programma voor digitale modes.
- **Stationsposities**: de meegeleverde **CALL3.TXT** van ~18 MB (LIVETROPOVHF samengevoegd met de locatordatabases van MSHV-IC8TEM), één universeel bestand; correcties van internet worden erin geschreven; automatische opzoekingen (G7VRD) elke 6 uur; landpositie uit cty.dat als laatste redmiddel.
- **LoTW** (uit LoTW Grid Map v2): oranje = gewerkt, groen = bevestigd via LoTW, blauw = alleen QSL, grijs = bevestigd op **elk** van 80, 40, 30, 20, 17, 15, 12 en 10 m (60 m uitgesloten); groepen Alle, HF 80-10 m, VHF, UHF en losse banden. Het wachtwoord wordt nooit opgeslagen.
- **QLog**: leest een kopie van `qlog.db` (tabel `contacts`), wijzigt nooit het bestand van QLog.
- **UDP-controle**: leest en, op verzoek, corrigeert de UDP-instellingen van WSJT-X, JTDX, MSHV, MadModem, Aurora, N1MM Logger+, CQRLOG en QLog (alleen als ze gesloten zijn, na een reservekopie); ook bij het opstarten.
- **Andere stationslogs**: ADIF/ADX (WSJT-X, JTDX, MSHV, Logger32…), Cabrillo, SQLite (Log4OM 2/1, N1MM Logger+, KLog, MacLoggerDX), Access op Windows (DXKeeper, ACLog, Swisslog, HRD), MySQL/MariaDB (CQRLOG, HRD), API's van Wavelog/Cloudlog en QRZ Logbook. Bestanden van andere programma's worden nooit gewijzigd: databases worden uit een kopie gelezen.
- **Tabblad Propagatie (experimenteel)**: klik op een ballon (of typ een locator) voor een **VOACAP**-voorspelling naar dat station, met een C#-port van DVOACAP van VE3NEA (MIT), gecontroleerd tegen de testgevallen daarvan. 24 UTC-uren × banden 160-10 m (kleur = betrouwbaarheid, getal = mediane SNR in 2500 Hz), circuit-MUF, beste band per uur; short of long path, ik zend of ik ontvang, mode met vereiste SNR, vermogen, lokale ruis; dagelijkse eSSN van KC2G (door NOAA voorspelde SSN of handmatig als terugvaloptie) en NOAA Kp; **voorspeld vs gehoord**: spots van het laatste uur corrigeren de uren rond nu; uw antenne uit kant-en-klare modellen (dipool, inverted V, λ/4- en 5/8 λ-verticals, Yagi's met 2-6 elementen met stromen uit wederzijdse impedanties, Moxon, quad, delta loop) boven de gekozen grond, VOACAP-antennebestanden (types 11, 13, 14), één antenne per band, of **op het echte terrein** (de HFTA-achtige berekening van YA-NEC op een Copernicus GLO-30-profiel richting het station); **export voor voacapl** (`voacapx.dat`) en VOACAP for Windows (`.voa`), met uw antenne als type 14-bestand (`ya-gt.ant`). Maandelijks mediaanmodel: geen Es, scatter, aurora, TEP, greyline-versterking of actuele stormen.
- **Automatische updates** van GitHub elke 3 minuten (ondertekende pakketten; YA-GT.ini, CALL3.TXT en Dati worden nooit aangeraakt).
- **Installatie**: Windows 10/11-setup of draagbare zip; Linux x86_64/aarch64 tar.gz of Flatpak-bundel (`flatpak install --user ./YA-GT-…-linux-x86_64.flatpak`); Mac (macOS 14+, Apple Silicon of Intel) dmg/zip of Homebrew `brew install --cask ic8tem/tap/ya-gt`; Windows 7 SP1/8.1-pakketten voor .NET Framework 4.8. Alle gegevens blijven naast het programma, niets in AppData.

Dankbetuigingen zoals hierboven vermeld.
