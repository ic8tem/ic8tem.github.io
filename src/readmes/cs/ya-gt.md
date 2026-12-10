<!-- src: 66179f479ff2 -->
# YA-GT

![YA-GT](assets/screenshot-linux.jpg)

YA-GT zobrazuje na mapě světa, kdo slyší vaši značku a koho slyšíte vy, s **dobře viditelnou bublinou SNR** pro každou stanici, spolu s vašimi spojeními z LoTW, QLog a dalších staničních deníků, vašimi dekódy přes UDP, šedou linií (greyline), předpovědí šíření KC2G a polární září NOAA. **Každá funkce je vrstva mapy**, kterou lze zapnout nebo vypnout.

Rozhraní ve **37 jazycích** (stejných jako u všech programů IC8TEM): při prvním spuštění jazyk systému, poté jej zvolte v *Nastavení > Jazyk*.

Autor: **Costantino Cerrotta • IC8TEM** — ccerrotta@gmail.com · ic8tem@gmail.com · [qrz.com/db/ic8tem](https://www.qrz.com/db/ic8tem) · [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)

- **Úvodní okno**: značka a 6místný lokátor (střed azimutální mapy, vzdálenost a směr každého spotu).
- **Mapa**: Mercatorova nebo azimutální ekvidistantní se středem ve vašem lokátoru; zoom kolečkem, posun tažením, dvojklik pro celkový pohled; po najetí myší na bublinu se zobrazí podrobnosti. Rozbalovací nabídka **Obnovení dat**: 1, 3, 5, 10, 15 nebo 30 minut.
- **Vrstvy**: slyšeli mě (obdélníkové bubliny SNR, modrý okraj) · slyšel jsem (fialový okraj) · moje dekódy přes UDP (oválná myšlenková bublina, jiný tvar) · trasy po hlavní kružnici · mřížka Maidenhead · greyline · KC2G MUF/foF2 · polární záře NOAA (OVATION) · čtverce LoTW · spojení z QLog a dalších deníků.
- **Zdroje**: PSKReporter MQTT (plus historie HTTP za poslední hodinu), Reverse Beacon Network (porty 7000/7001), telnetový cluster DM4X `dm4x.ddns.net:8500`, druhý telnetový cluster DXMAPS `dxmaps.com:7300` s přepínatelnou sítí skimmerů, protokol WSJT-X UDP s **obousměrným přeposíláním UDP** na jeden nebo více cílů `host:port`: pakety procházejí beze změny (včetně zalogovaných spojení, takže QLog spojení zapíše sám) a odpovědi se vracejí do programu pro digitální provoz.
- **Polohy stanic**: přiložený soubor **CALL3.TXT** o velikosti ~18 MB (LIVETROPOVHF sloučený s databázemi lokátorů MSHV-IC8TEM), jediný univerzální soubor; opravy z webu se do něj zapisují; automatické vyhledávání (G7VRD) každých 6 hodin; poloha země z cty.dat jako poslední možnost.
- **LoTW** (z LoTW Grid Map v2): oranžová = pracováno, zelená = potvrzeno v LoTW, modrá = jen QSL, šedá = potvrzeno na **každém** z pásem 80, 40, 30, 20, 17, 15, 12 a 10 m (bez 60 m); skupiny Vše, KV 80-10 m, VKV, UKV a jednotlivá pásma. Heslo se nikdy neukládá.
- **QLog**: čte kopii `qlog.db` (tabulka `contacts`), soubor QLog nikdy nemění.
- **Kontrola UDP**: čte a na požádání opraví nastavení UDP ve WSJT-X, JTDX, MSHV, MadModem, Aurora, N1MM Logger+, CQRLOG a QLog (jen když jsou zavřené, po vytvoření záložní kopie); také při spuštění.
- **Další staniční deníky**: ADIF/ADX (WSJT-X, JTDX, MSHV, Logger32…), Cabrillo, SQLite (Log4OM 2/1, N1MM Logger+, KLog, MacLoggerDX), Access ve Windows (DXKeeper, ACLog, Swisslog, HRD), MySQL/MariaDB (CQRLOG, HRD), API Wavelog/Cloudlog a QRZ Logbook. Soubory jiných programů se nikdy nemění: databáze se čtou z kopie.
- **Záložka Šíření (experimentální)**: klikněte na bublinu (nebo zadejte lokátor) pro předpověď **VOACAP** k dané stanici, s použitím portu DVOACAP od VE3NEA (MIT) do C#, ověřeného proti jeho testovacím případům. 24 hodin UTC × pásma 160-10 m (barva = spolehlivost, číslo = medián SNR ve 2500 Hz), MUF trasy, nejlepší pásmo pro každou hodinu; krátká nebo dlouhá cesta, vysílám nebo přijímám, druh provozu s požadovaným SNR, výkon, místní šum; denní eSSN z KC2G (předpovídané SSN z NOAA nebo ruční jako záloha) a Kp z NOAA; **předpověď vs. slyšené**: spoty z poslední hodiny korigují hodiny kolem současnosti; vaše anténa z hotových modelů (dipól, obrácené V, vertikály λ/4 a 5/8 λ, 2-6prvkové Yagi s proudy ze vzájemných impedancí, Moxon, quad, delta loop) nad zvolenou zemí, anténní soubory VOACAP (typy 11, 13, 14), jedna anténa na pásmo, nebo **na reálném terénu** (výpočet ve stylu HFTA z YA-NEC na profilu Copernicus GLO-30 směrem ke stanici); **export pro voacapl** (`voacapx.dat`) a VOACAP pro Windows (`.voa`), s vaší anténou jako souborem typu 14 (`ya-gt.ant`). Model měsíčního mediánu: bez Es, rozptylu, polární záře, TEP, zesílení na greyline a aktuálních bouří.
- **Automatické aktualizace** z GitHubu každé 3 minuty (podepsané balíčky; YA-GT.ini, CALL3.TXT a Dati zůstávají vždy nedotčeny).
- **Instalace**: instalátor nebo přenosný zip pro Windows 10/11; Linux x86_64/aarch64 tar.gz nebo balíček Flatpak (`flatpak install --user ./YA-GT-…-linux-x86_64.flatpak`); Mac (macOS 14+, Apple Silicon nebo Intel) dmg/zip nebo Homebrew `brew install --cask ic8tem/tap/ya-gt`; balíčky pro Windows 7 SP1/8.1 pro .NET Framework 4.8. Všechna data zůstávají vedle programu, nic v AppData.

Poděkování viz výše.
