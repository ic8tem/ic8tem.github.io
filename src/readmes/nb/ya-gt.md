<!-- src: 66179f479ff2 -->
# YA-GT

![YA-GT](assets/screenshot-linux.jpg)

YA-GT viser på et verdenskart hvem som hører kallesignalet ditt og hvem du hører, med en **godt synlig SNR-boble** for hver stasjon, sammen med QSO-ene dine fra LoTW, QLog og andre stasjonslogger, UDP-dekodingene dine, gråsonen (greyline), KC2G-utbredelse og NOAA-nordlys. **Hver funksjon er et kartlag** som kan slås av eller på.

Grensesnitt på **37 språk** (de samme som i alle IC8TEM-programmer): systemspråket ved første oppstart, deretter velger du det i *Innstillinger > Språk*.

Av **Costantino Cerrotta • IC8TEM** — ccerrotta@gmail.com · ic8tem@gmail.com · [qrz.com/db/ic8tem](https://www.qrz.com/db/ic8tem) · [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)

- **Startvindu**: kallesignal og 6-tegns lokator (sentrum for det asimutale kartet, avstand og retning til hver spot).
- **Kart**: Mercator eller asimutal ekvidistant sentrert på lokatoren din; zoom med hjulet, dra for å panorere, dobbeltklikk for hele visningen; hold musen over en boble for detaljer. Nedtrekksmenyen **Dataoppdatering**: 1, 3, 5, 10, 15 eller 30 minutter.
- **Lag**: hørte meg (rektangulære SNR-bobler, blå kant) · jeg hørte (lilla kant) · mine UDP-dekodinger (oval tankeboble, en annen form) · storsirkelbaner · Maidenhead-rutenett · gråsone · KC2G MUF/foF2 · NOAA-nordlys (OVATION) · LoTW-ruter · QSO-er fra QLog og andre logger.
- **Kilder**: PSKReporter MQTT (pluss HTTP-historikk for siste time), Reverse Beacon Network (portene 7000/7001), DM4X telnet-cluster `dm4x.ddns.net:8500`, andre telnet-cluster DXMAPS `dxmaps.com:7300` med skimmernettverk som kan slås av og på, WSJT-X UDP-protokoll med **toveis UDP-relé** til ett eller flere `host:port`-mål: pakkene går uendret videre (loggførte QSO-er inkludert, så QLog logger selve QSO-en) og svarene går tilbake til programmet for digitale moduser.
- **Stasjonsposisjoner**: den medfølgende **CALL3.TXT** på ~18 MB (LIVETROPOVHF slått sammen med lokatordatabasene til MSHV-IC8TEM), én universell fil; korreksjoner fra nettet skrives inn i den; automatiske oppslag (G7VRD) hver 6. time; landposisjon fra cty.dat som siste utvei.
- **LoTW** (fra LoTW Grid Map v2): oransje = kjørt, grønn = bekreftet i LoTW, blå = bare QSL, grå = bekreftet på **hvert** av 80, 40, 30, 20, 17, 15, 12 og 10 m (60 m utelatt); grupper Alle, HF 80-10 m, VHF, UHF og enkeltbånd. Passordet lagres aldri.
- **QLog**: leser en kopi av `qlog.db` (tabellen `contacts`), endrer aldri QLogs fil.
- **UDP-kontroll**: leser og, på forespørsel, retter UDP-innstillingene i WSJT-X, JTDX, MSHV, MadModem, Aurora, N1MM Logger+, CQRLOG og QLog (bare når de er lukket, etter en sikkerhetskopi); også ved oppstart.
- **Andre stasjonslogger**: ADIF/ADX (WSJT-X, JTDX, MSHV, Logger32…), Cabrillo, SQLite (Log4OM 2/1, N1MM Logger+, KLog, MacLoggerDX), Access på Windows (DXKeeper, ACLog, Swisslog, HRD), MySQL/MariaDB (CQRLOG, HRD), API-ene til Wavelog/Cloudlog og QRZ Logbook. Andre programmers filer endres aldri: databaser leses fra en kopi.
- **Fanen Utbredelse (eksperimentell)**: klikk på en boble (eller skriv inn en lokator) for en **VOACAP**-prognose til den stasjonen, med en C#-port av DVOACAP fra VE3NEA (MIT), kontrollert mot testtilfellene dens. 24 UTC-timer × båndene 160-10 m (farge = pålitelighet, tall = median-SNR i 2500 Hz), kretsens MUF, beste bånd per time; short path eller long path, jeg sender eller jeg mottar, modus med nødvendig SNR, effekt, lokal støy; daglig eSSN fra KC2G (NOAAs predikerte SSN eller manuell som reserve) og NOAA Kp; **prognose mot hørt**: spotter fra siste time korrigerer timene rundt nå; antennen din fra ferdige modeller (dipol, invertert V, λ/4- og 5/8 λ-vertikaler, 2-6 elements Yagier med strømmer fra gjensidig impedans, Moxon, quad, delta loop) over valgt jord, VOACAP-antennefiler (typene 11, 13, 14), én antenne per bånd, eller **på reelt terreng** (YA-NECs beregning i HFTA-stil på en Copernicus GLO-30-profil mot stasjonen); **eksport for voacapl** (`voacapx.dat`) og VOACAP for Windows (`.voa`), med antennen din som en type 14-fil (`ya-gt.ant`). Månedlig medianmodell: ingen Es, scatter, nordlys, TEP, greyline-forsterkning eller pågående stormer.
- **Automatiske oppdateringer** fra GitHub hvert 3. minutt (signerte pakker; YA-GT.ini, CALL3.TXT og Dati røres aldri).
- **Installasjon**: Windows 10/11-installasjon eller portabel zip; Linux x86_64/aarch64 tar.gz eller Flatpak-pakke (`flatpak install --user ./YA-GT-…-linux-x86_64.flatpak`); Mac (macOS 14+, Apple Silicon eller Intel) dmg/zip eller Homebrew `brew install --cask ic8tem/tap/ya-gt`; Windows 7 SP1/8.1-pakker for .NET Framework 4.8. Alle data blir liggende ved siden av programmet, ingenting i AppData.

Takk som oppført ovenfor.
