<!-- src: 66179f479ff2 -->
# YA-GT

![YA-GT](assets/screenshot-linux.jpg)

YA-GT zobrazuje na mape sveta, kto počuje vašu značku a koho počujete vy, s **dobre viditeľnou bublinou SNR** pre každú stanicu, spolu s vašimi QSO z LoTW, QLog a iných staničných denníkov, vašimi UDP dekódovaniami, sivou zónou (greyline), šírením podľa KC2G a polárnou žiarou NOAA. **Každá funkcia je vrstva mapy**, ktorú možno zapnúť alebo vypnúť.

Rozhranie v **37 jazykoch** (rovnakých ako vo všetkých programoch IC8TEM): pri prvom spustení jazyk systému, potom si ho zvolíte v *Nastavenia > Jazyk*.

Autor: **Costantino Cerrotta • IC8TEM** — ccerrotta@gmail.com · ic8tem@gmail.com · [qrz.com/db/ic8tem](https://www.qrz.com/db/ic8tem) · [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)

- **Úvodné okno**: značka a 6-znakový lokátor (stred azimutálnej mapy, vzdialenosť a azimut každého spotu).
- **Mapa**: Mercatorova alebo azimutálna ekvidištantná so stredom vo vašom lokátore; zoom kolieskom, posun ťahaním, dvojklik pre celý pohľad; po prejdení myšou nad bublinou sa zobrazia podrobnosti. Rozbaľovací zoznam **Obnovenie údajov**: 1, 3, 5, 10, 15 alebo 30 minút.
- **Vrstvy**: počuli ma (obdĺžnikové bubliny SNR, modrý okraj) · počul som (fialový okraj) · moje UDP dekódovania (oválna bublina myšlienok, iný tvar) · trasy po ortodróme · sieť Maidenhead · greyline · KC2G MUF/foF2 · polárna žiara NOAA (OVATION) · štvorce LoTW · QSO z QLog a iných denníkov.
- **Zdroje**: PSKReporter MQTT (plus HTTP história za poslednú hodinu), Reverse Beacon Network (porty 7000/7001), telnetový cluster DM4X `dm4x.ddns.net:8500`, druhý telnetový cluster DXMAPS `dxmaps.com:7300` s prepínateľnou sieťou skimrov, UDP protokol WSJT-X s **obojsmerným UDP relé** na jeden alebo viac cieľov `host:port`: pakety prechádzajú nezmenené (vrátane zalogovaných QSO, takže QLog si QSO zaloguje sám) a odpovede sa vracajú do programu pre digitálne druhy prevádzky.
- **Polohy staníc**: priložený **CALL3.TXT** s veľkosťou ~18 MB (LIVETROPOVHF zlúčený s databázami lokátorov MSHV-IC8TEM), jeden univerzálny súbor; opravy z webu sa doň zapisujú; automatické vyhľadávanie (G7VRD) každých 6 hodín; poloha krajiny podľa cty.dat ako posledná možnosť.
- **LoTW** (z LoTW Grid Map v2): oranžová = urobené, zelená = potvrdené cez LoTW, modrá = iba QSL, sivá = potvrdené na **každom** z pásiem 80, 40, 30, 20, 17, 15, 12 a 10 m (bez 60 m); skupiny Všetko, KV 80-10 m, VKV, UKV a jednotlivé pásma. Heslo sa nikdy neukladá.
- **QLog**: číta kópiu `qlog.db` (tabuľka `contacts`), súbor QLog nikdy nemení.
- **Kontrola UDP**: číta a na požiadanie opravuje nastavenia UDP programov WSJT-X, JTDX, MSHV, MadModem, Aurora, N1MM Logger+, CQRLOG a QLog (iba keď sú zatvorené, po vytvorení záložnej kópie); aj pri spustení.
- **Iné staničné denníky**: ADIF/ADX (WSJT-X, JTDX, MSHV, Logger32…), Cabrillo, SQLite (Log4OM 2/1, N1MM Logger+, KLog, MacLoggerDX), Access vo Windows (DXKeeper, ACLog, Swisslog, HRD), MySQL/MariaDB (CQRLOG, HRD), API Wavelog/Cloudlog a QRZ Logbook. Súbory iných programov sa nikdy nemenia: databázy sa čítajú z kópie.
- **Karta Šírenie (experimentálna)**: kliknite na bublinu (alebo zadajte lokátor) pre predpoveď **VOACAP** k danej stanici, s použitím portu DVOACAP od VE3NEA (MIT) do C#, overeného na jeho testovacích prípadoch. 24 hodín UTC × pásma 160-10 m (farba = spoľahlivosť, číslo = mediánový SNR v 2500 Hz), MUF okruhu, najlepšie pásmo pre každú hodinu; krátka alebo dlhá cesta, vysielam alebo prijímam, druh prevádzky s požadovaným SNR, výkon, miestny šum; denné eSSN z KC2G (predpovedané SSN od NOAA alebo ručne ako záloha) a Kp od NOAA; **predpoveď vs. počuté**: spoty z poslednej hodiny korigujú hodiny okolo aktuálneho času; vaša anténa z pripravených modelov (dipól, invertované V, vertikály λ/4 a 5/8 λ, 2-6 prvkové Yagi s prúdmi zo vzájomných impedancií, Moxon, quad, delta loop) nad zvolenou zemou, súbory antén VOACAP (typy 11, 13, 14), jedna anténa na pásmo, alebo **na skutočnom teréne** (výpočet YA-NEC v štýle HFTA na profile Copernicus GLO-30 smerom k stanici); **export pre voacapl** (`voacapx.dat`) a VOACAP pre Windows (`.voa`), s vašou anténou ako súborom typu 14 (`ya-gt.ant`). Model mesačného mediánu: bez Es, rozptylu, polárnej žiary, TEP, zosilnenia na greyline či aktuálnych búrok.
- **Automatické aktualizácie** z GitHubu každé 3 minúty (podpísané balíky; YA-GT.ini, CALL3.TXT a Dati sa nikdy nemenia).
- **Inštalácia**: inštalátor pre Windows 10/11 alebo prenosný zip; Linux x86_64/aarch64 tar.gz alebo balík Flatpak (`flatpak install --user ./YA-GT-…-linux-x86_64.flatpak`); Mac (macOS 14+, Apple Silicon alebo Intel) dmg/zip alebo Homebrew `brew install --cask ic8tem/tap/ya-gt`; balíky pre Windows 7 SP1/8.1 pre .NET Framework 4.8. Všetky údaje zostávajú vedľa programu, nič v AppData.

Poďakovanie podľa uvedeného vyššie.
