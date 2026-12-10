<!-- src: 66179f479ff2 -->
# YA-GT

![YA-GT](assets/screenshot-linux.jpg)

YA-GT visar på en världskarta vem som hör din anropssignal och vem du hör, med en **tydligt synlig SNR-bubbla** för varje station, tillsammans med dina QSO från LoTW, QLog och andra stationsloggar, dina UDP-avkodningar, gråzonen (greyline), KC2G-utbredning och NOAA-norrsken. **Varje funktion är ett kartlager** som kan slås på eller av.

Gränssnitt på **37 språk** (samma som i alla IC8TEM-program): systemspråket vid första starten, därefter väljer du det under *Inställningar > Språk*.

Av **Costantino Cerrotta • IC8TEM** — ccerrotta@gmail.com · ic8tem@gmail.com · [qrz.com/db/ic8tem](https://www.qrz.com/db/ic8tem) · [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)

- **Startfönster**: anropssignal och 6-teckens lokator (mittpunkt för den azimutala kartan, avstånd och riktning till varje spot).
- **Karta**: Mercator eller azimutal ekvidistant centrerad på din lokator; zoom med hjulet, dra för att panorera, dubbelklicka för hela vyn; håll muspekaren över en bubbla för detaljer. Rullgardinsmenyn **Datauppdatering**: 1, 3, 5, 10, 15 eller 30 minuter.
- **Lager**: hörde mig (rektangulära SNR-bubblor, blå kant) · jag hörde (lila kant) · mina UDP-avkodningar (oval tankebubbla, en annan form) · storcirkelvägar · Maidenhead-rutnät · gråzon · KC2G MUF/foF2 · NOAA-norrsken (OVATION) · LoTW-rutor · QSO från QLog och andra loggar.
- **Källor**: PSKReporter MQTT (plus HTTP-historik för senaste timmen), Reverse Beacon Network (portarna 7000/7001), DM4X telnet-kluster `dm4x.ddns.net:8500`, andra telnet-kluster DXMAPS `dxmaps.com:7300` med omkopplingsbart skimmernätverk, WSJT-X UDP-protokoll med **dubbelriktad UDP-vidarebefordran** till ett eller flera mål `host:port`: paketen passerar oförändrade (loggade QSO inräknade, så att QLog själv loggar QSO:t) och svaren går tillbaka till programmet för digitala moder.
- **Stationspositioner**: den medföljande **CALL3.TXT** på ~18 MB (LIVETROPOVHF sammanslagen med lokatordatabaserna från MSHV-IC8TEM), en universell fil; korrigeringar från webben skrivs in i den; automatiska uppslagningar (G7VRD) var 6:e timme; landets position från cty.dat som sista utväg.
- **LoTW** (från LoTW Grid Map v2): orange = körd, grön = bekräftad på LoTW, blå = endast QSL, grå = bekräftad på **vart och ett** av 80, 40, 30, 20, 17, 15, 12 och 10 m (60 m undantaget); grupperna Alla, HF 80-10 m, VHF, UHF och enskilda band. Lösenordet sparas aldrig.
- **QLog**: läser en kopia av `qlog.db` (tabellen `contacts`), ändrar aldrig QLog:s fil.
- **UDP-kontroll**: läser och, på begäran, rättar UDP-inställningarna i WSJT-X, JTDX, MSHV, MadModem, Aurora, N1MM Logger+, CQRLOG och QLog (bara när de är stängda, efter en säkerhetskopia); även vid start.
- **Andra stationsloggar**: ADIF/ADX (WSJT-X, JTDX, MSHV, Logger32…), Cabrillo, SQLite (Log4OM 2/1, N1MM Logger+, KLog, MacLoggerDX), Access på Windows (DXKeeper, ACLog, Swisslog, HRD), MySQL/MariaDB (CQRLOG, HRD), Wavelog/Cloudlog och QRZ Logbook-API:er. Andra programs filer ändras aldrig: databaser läses från en kopia.
- **Fliken Utbredning (experimentell)**: klicka på en bubbla (eller skriv en lokator) för en **VOACAP**-prognos till den stationen, med en C#-port av VE3NEA:s DVOACAP (MIT), kontrollerad mot dess testfall. 24 UTC-timmar × band 160-10 m (färg = tillförlitlighet, siffra = median-SNR i 2500 Hz), kretsens MUF, bästa band per timme; kort eller lång väg, jag sänder eller jag tar emot, mod med erforderligt SNR, effekt, lokalt brus; dagligt eSSN från KC2G (NOAA:s predikterade SSN eller manuellt som reserv) och NOAA Kp; **prognos mot hört**: spots från senaste timmen korrigerar timmarna kring nu; din antenn från färdiga modeller (dipol, inverterad V, λ/4- och 5/8 λ-vertikaler, Yagis med 2-6 element med strömmar från ömsesidig impedans, Moxon, quad, delta loop) över vald mark, VOACAP-antennfiler (typ 11, 13, 14), en antenn per band, eller **på den verkliga terrängen** (YA-NEC:s beräkning i HFTA-stil på en Copernicus GLO-30-profil mot stationen); **export för voacapl** (`voacapx.dat`) och VOACAP för Windows (`.voa`), med din antenn som en fil av typ 14 (`ya-gt.ant`). Månatlig medianmodell: inget Es, scatter, norrsken, TEP, greyline-förstärkning eller pågående stormar.
- **Automatiska uppdateringar** från GitHub var tredje minut (signerade paket; YA-GT.ini, CALL3.TXT och Dati rörs aldrig).
- **Installation**: Windows 10/11 setup eller portabel zip; Linux x86_64/aarch64 tar.gz eller Flatpak-paket (`flatpak install --user ./YA-GT-…-linux-x86_64.flatpak`); Mac (macOS 14+, Apple Silicon eller Intel) dmg/zip eller Homebrew `brew install --cask ic8tem/tap/ya-gt`; Windows 7 SP1/8.1-paket för .NET Framework 4.8. Alla data stannar bredvid programmet, ingenting i AppData.

Tack enligt listan ovan.
