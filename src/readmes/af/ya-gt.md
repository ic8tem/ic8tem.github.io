<!-- src: 66179f479ff2 -->
# YA-GT

![YA-GT](assets/screenshot-linux.jpg)

YA-GT wys op 'n wêreldkaart wie jou roepnaam hoor en wie jy hoor, met 'n **duidelik sigbare SNR-borrel** vir elke stasie, saam met jou LoTW-, QLog- en ander stasielog-QSO's, jou UDP-dekoderings, die grys lyn, KC2G-voortplanting en NOAA-aurora. **Elke funksie is 'n kaartlaag** wat aan- of afgeskakel kan word.

Koppelvlak in **37 tale** (dieselfde as alle IC8TEM-programme): die stelseltaal by die eerste begin, kies dit daarna in *Instellings > Taal*.

Deur **Costantino Cerrotta • IC8TEM** — ccerrotta@gmail.com · ic8tem@gmail.com · [qrz.com/db/ic8tem](https://www.qrz.com/db/ic8tem) · [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)

- **Beginvenster**: roepnaam en 6-karakter-lokator (middelpunt van die asimutale kaart, afstand en peiling van elke spot).
- **Kaart**: Mercator of asimutaal ekwidistant gesentreer op jou lokator; zoem met die wiel, sleep om te skuif, dubbelklik vir die hele aansig; beweeg oor 'n borrel vir besonderhede. **Dataverfrissing**-aftreklys: 1, 3, 5, 10, 15 of 30 minute.
- **Lae**: het my gehoor (reghoekige SNR-borrels, blou rand) · ek het gehoor (pers rand) · my UDP-dekoderings (ovaal denkborrel, 'n ander vorm) · grootsirkelpaaie · Maidenhead-rooster · grys lyn · KC2G MUF/foF2 · NOAA-aurora (OVATION) · LoTW-vierkante · QSO's uit QLog en ander logs.
- **Bronne**: PSKReporter MQTT (plus HTTP-geskiedenis van die laaste uur), Reverse Beacon Network (poorte 7000/7001), DM4X-telnet-cluster `dm4x.ddns.net:8500`, tweede telnet-cluster DXMAPS `dxmaps.com:7300` met skakelbare skimmer-netwerk, WSJT-X UDP-protokol met **tweerigting-UDP-aanstuur** na een of meer `host:port`-teikens: pakkies gaan onveranderd deur (gelogde QSO's ingesluit, sodat QLog self die QSO log) en antwoorde gaan terug na die digitale-modus-program.
- **Stasieposisies**: die meegeleverde ~18 MB **CALL3.TXT** (LIVETROPOVHF saamgevoeg met die MSHV-IC8TEM-lokatordatabasisse), een universele lêer; webkorreksies word daarin geskryf; outomatiese opsoekings (G7VRD) elke 6 uur; cty.dat-landposisie as laaste uitweg.
- **LoTW** (uit LoTW Grid Map v2): oranje = gewerk, groen = LoTW-bevestig, blou = slegs QSL, grys = bevestig op **elk** van 80, 40, 30, 20, 17, 15, 12 en 10 m (60 m uitgesluit); groepe Alles, HF 80-10 m, VHF, UHF en enkele bande. Die wagwoord word nooit gestoor nie.
- **QLog**: lees 'n kopie van `qlog.db` (tabel `contacts`), wysig nooit QLog se lêer nie.
- **UDP-kontrole**: lees en, op versoek, herstel die UDP-instellings van WSJT-X, JTDX, MSHV, MadModem, Aurora, N1MM Logger+, CQRLOG en QLog (slegs wanneer hulle gesluit is, na 'n rugsteunkopie); ook by opstart.
- **Ander stasielogs**: ADIF/ADX (WSJT-X, JTDX, MSHV, Logger32…), Cabrillo, SQLite (Log4OM 2/1, N1MM Logger+, KLog, MacLoggerDX), Access op Windows (DXKeeper, ACLog, Swisslog, HRD), MySQL/MariaDB (CQRLOG, HRD), Wavelog/Cloudlog- en QRZ Logbook-API's. Ander programme se lêers word nooit gewysig nie: databasisse word uit 'n kopie gelees.
- **Voortplanting (eksperimenteel)-oortjie**: klik op 'n borrel (of tik 'n lokator) vir 'n **VOACAP**-voorspelling na daardie stasie, met 'n C#-port van VE3NEA se DVOACAP (MIT), nagegaan teen sy toetsgevalle. 24 UTC-ure × bande 160-10 m (kleur = betroubaarheid, getal = mediaan-SNR in 2500 Hz), stroombaan-MUF, beste band per uur; kort of lang pad, ek saai uit of ek ontvang, modus met vereiste SNR, drywing, plaaslike ruis; daaglikse eSSN van KC2G (NOAA voorspelde SSN of handmatig as terugval) en NOAA Kp; **voorspelling teenoor gehoor**: spots van die laaste uur korrigeer die ure rondom nou; jou antenne uit gereed-gemaakte modelle (dipool, omgekeerde V, λ/4- en 5/8 λ-vertikale, Yagi's met 2-6 elemente met wedersydse-impedansie-strome, Moxon, quad, delta loop) oor die gekose grond, VOACAP-antennelêers (tipes 11, 13, 14), een antenne per band, of **op die werklike terrein** (YA-NEC se berekening in HFTA-styl op 'n Copernicus GLO-30-profiel na die stasie); **uitvoer vir voacapl** (`voacapx.dat`) en VOACAP vir Windows (`.voa`), met jou antenne as 'n tipe 14-lêer (`ya-gt.ant`). Maandelikse mediaanmodel: geen Es, scatter, aurora, TEP, grys-lyn-versterking of huidige storms nie.
- **Outomatiese opdaterings** van GitHub elke 3 minute (ondertekende pakkette; YA-GT.ini, CALL3.TXT en Dati word nooit aangeraak nie).
- **Installeer**: Windows 10/11-setup of draagbare zip; Linux x86_64/aarch64 tar.gz of Flatpak-bundel (`flatpak install --user ./YA-GT-…-linux-x86_64.flatpak`); Mac (macOS 14+, Apple Silicon of Intel) dmg/zip of Homebrew `brew install --cask ic8tem/tap/ya-gt`; Windows 7 SP1/8.1-pakkette vir .NET Framework 4.8. Alle data bly langs die program, niks in AppData nie.

Erkennings soos hierbo gelys.
