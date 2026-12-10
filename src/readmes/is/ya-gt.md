<!-- src: 66179f479ff2 -->
# YA-GT

![YA-GT](assets/screenshot-linux.jpg)

YA-GT sýnir á heimskorti hver heyrir kallmerkið þitt og hverja þú heyrir, með **vel sýnilegri SNR-blöðru** fyrir hverja stöð, ásamt QSO-um þínum úr LoTW, QLog og öðrum stöðvardagbókum, UDP-afkóðunum þínum, greyline, KC2G-útbreiðslu og NOAA-norðurljósum. **Hver eiginleiki er lag á kortinu** sem hægt er að kveikja eða slökkva á.

Viðmót á **37 tungumálum** (þau sömu og í öllum forritum IC8TEM): tungumál kerfisins við fyrstu ræsingu, síðan er það valið í *Stillingar > Tungumál*.

Eftir **Costantino Cerrotta • IC8TEM** — ccerrotta@gmail.com · ic8tem@gmail.com · [qrz.com/db/ic8tem](https://www.qrz.com/db/ic8tem) · [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)

- **Upphafsgluggi**: kallmerki og 6 stafa locator (miðja jafnfjarlægðarkortsins, fjarlægð og stefna hvers spotta).
- **Kort**: Mercator eða jafnfjarlægðarvörpun (azimuthal equidistant) með miðju á locatornum þínum; aðdráttur með hjóli, dragðu til að hliðra, tvísmelltu fyrir alla sýnina; færðu músina yfir blöðru fyrir nánari upplýsingar. Fellilistinn **Endurnýjun gagna**: 1, 3, 5, 10, 15 eða 30 mínútur.
- **Lög**: heyrðu í mér (rétthyrndar SNR-blöðrur, blár rammi) · ég heyrði (fjólublár rammi) · mínar UDP-afkóðanir (sporöskjulaga hugsanablaðra, önnur lögun) · stórbaugsleiðir · Maidenhead-net · greyline · KC2G MUF/foF2 · NOAA-norðurljós (OVATION) · LoTW-reitir · QSO úr QLog og öðrum dagbókum.
- **Heimildir**: PSKReporter MQTT (auk HTTP-sögu síðustu klukkustundar), Reverse Beacon Network (gáttir 7000/7001), DM4X telnet cluster `dm4x.ddns.net:8500`, annar telnet cluster DXMAPS `dxmaps.com:7300` með skimmer-neti sem hægt er að kveikja á, WSJT-X UDP-samskiptaregla með **tvíátta UDP-endurvarpi** til eins eða fleiri `host:port` markmiða: pakkar fara óbreyttir í gegn (skráð QSO meðtalin, svo QLog skráir QSO-ið sjálft) og svör fara aftur til forritsins fyrir stafræna hætti.
- **Staðsetningar stöðva**: meðfylgjandi ~18 MB **CALL3.TXT** (LIVETROPOVHF sameinað locator-gagnagrunnum MSHV-IC8TEM), ein alhliða skrá; leiðréttingar af vefnum eru skrifaðar í hana; sjálfvirkar uppflettingar (G7VRD) á 6 klukkustunda fresti; staðsetning lands úr cty.dat sem síðasta úrræði.
- **LoTW** (úr LoTW Grid Map v2): appelsínugult = unnið, grænt = staðfest í LoTW, blátt = aðeins QSL, grátt = staðfest á **hverju** af 80, 40, 30, 20, 17, 15, 12 og 10 m (60 m undanskilið); hóparnir Allt, HF 80-10 m, VHF, UHF og stök bönd. Lykilorðið er aldrei vistað.
- **QLog**: les afrit af `qlog.db` (taflan `contacts`), breytir aldrei skrá QLog.
- **UDP-athugun**: les og, ef óskað er, lagfærir UDP-stillingar WSJT-X, JTDX, MSHV, MadModem, Aurora, N1MM Logger+, CQRLOG og QLog (aðeins þegar þau eru lokuð, eftir öryggisafrit); einnig við ræsingu.
- **Aðrar stöðvardagbækur**: ADIF/ADX (WSJT-X, JTDX, MSHV, Logger32…), Cabrillo, SQLite (Log4OM 2/1, N1MM Logger+, KLog, MacLoggerDX), Access á Windows (DXKeeper, ACLog, Swisslog, HRD), MySQL/MariaDB (CQRLOG, HRD), Wavelog/Cloudlog og QRZ Logbook API. Skrám annarra forrita er aldrei breytt: gagnagrunnar eru lesnir úr afriti.
- **Flipinn Útbreiðsla (tilraunaútgáfa)**: smelltu á blöðru (eða sláðu inn locator) fyrir **VOACAP**-spá til þeirrar stöðvar, með C#-porti af DVOACAP eftir VE3NEA (MIT), prófuðu gegn prófunartilvikum þess. 24 UTC-klukkustundir × bönd 160-10 m (litur = áreiðanleiki, tala = miðgildi SNR í 2500 Hz), MUF leiðarinnar, besta band á hverri klukkustund; stutt eða löng leið, ég sendi eða ég tek á móti, háttur með nauðsynlegu SNR, afl, staðbundið suð; daglegt eSSN frá KC2G (NOAA spáð SSN eða handvirkt til vara) og NOAA Kp; **spá vs heyrt**: spottar síðustu klukkustundar leiðrétta klukkustundirnar í kringum núið; loftnetið þitt úr tilbúnum líkönum (tvípóll, inverted V, λ/4 og 5/8 λ lóðrétt loftnet, 2-6 eininga Yagi með straumum út frá gagnkvæmu viðnámi, Moxon, quad, delta loop) yfir valinni jörð, VOACAP-loftnetsskrár (gerðir 11, 13, 14), eitt loftnet á hvert band, eða **á raunlandslagi** (útreikningur YA-NEC í stíl HFTA á Copernicus GLO-30 sniði í átt að stöðinni); **útflutningur fyrir voacapl** (`voacapx.dat`) og VOACAP for Windows (`.voa`), með loftnetinu þínu sem skrá af gerð 14 (`ya-gt.ant`). Mánaðarlegt miðgildislíkan: engin Es, scatter, aurora, TEP, greyline-aukning eða yfirstandandi stormar.
- **Sjálfvirkar uppfærslur** frá GitHub á 3 mínútna fresti (undirritaðir pakkar; YA-GT.ini, CALL3.TXT og Dati er aldrei breytt).
- **Uppsetning**: Windows 10/11 uppsetning eða færanleg zip-skrá; Linux x86_64/aarch64 tar.gz eða Flatpak-búnt (`flatpak install --user ./YA-GT-…-linux-x86_64.flatpak`); Mac (macOS 14+, Apple Silicon eða Intel) dmg/zip eða Homebrew `brew install --cask ic8tem/tap/ya-gt`; Windows 7 SP1/8.1 pakkar fyrir .NET Framework 4.8. Öll gögn eru geymd við hlið forritsins, ekkert í AppData.

Þakkir eins og taldar eru upp hér að ofan.
