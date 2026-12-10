<!-- src: 66179f479ff2 -->
# YA-GT

![YA-GT](assets/screenshot-linux.jpg)

YA-GT pasaulio žemėlapyje rodo, kas girdi jūsų šaukinį ir ką girdite jūs, su **aiškiai matomu SNR burbulu** kiekvienai stočiai, kartu su jūsų LoTW, QLog ir kitų stoties žurnalų QSO, jūsų UDP dekodavimais, greyline, KC2G sklidimu ir NOAA aurora. **Kiekviena funkcija yra žemėlapio sluoksnis**, kurį galima įjungti arba išjungti.

Sąsaja **37 kalbomis** (tomis pačiomis kaip visos IC8TEM programos): pirmą kartą paleidus – sistemos kalba, vėliau ją pasirinkite *Nustatymai > Kalba*.

Autorius **Costantino Cerrotta • IC8TEM** — ccerrotta@gmail.com · ic8tem@gmail.com · [qrz.com/db/ic8tem](https://www.qrz.com/db/ic8tem) · [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)

- **Pradžios langas**: šaukinys ir 6 simbolių lokatorius (azimutinio žemėlapio centras, kiekvieno pranešimo atstumas ir azimutas).
- **Žemėlapis**: Merkatoriaus arba azimutinis vienodų atstumų su centru jūsų lokatoriuje; mastelis ratuku, vilkimas – poslinkis, dvigubas spustelėjimas – visas vaizdas; užveskite pelę ant burbulo, kad pamatytumėte detales. Išskleidžiamasis sąrašas **Duomenų atnaujinimas**: 1, 3, 5, 10, 15 arba 30 minučių.
- **Sluoksniai**: girdėjo mane (stačiakampiai SNR burbulai, mėlynas rėmelis) · girdėjau aš (violetinis rėmelis) · mano UDP dekodavimai (ovalus minčių burbulas, kitokios formos) · didžiojo apskritimo trasos · Maidenhead tinklelis · greyline · KC2G MUF/foF2 · NOAA aurora (OVATION) · LoTW kvadratai · QSO iš QLog ir kitų žurnalų.
- **Šaltiniai**: PSKReporter MQTT (plius paskutinės valandos HTTP istorija), Reverse Beacon Network (prievadai 7000/7001), DM4X telnet cluster `dm4x.ddns.net:8500`, antrasis telnet cluster DXMAPS `dxmaps.com:7300` su perjungiamu skimerių tinklu, WSJT-X UDP protokolas su **dvikrypčiu UDP perdavimu** į vieną ar daugiau `host:port` adresatų: paketai praeina nepakeisti (įskaitant užregistruotus QSO, todėl QLog pati įrašo QSO), o atsakymai grįžta į skaitmeninių režimų programą.
- **Stočių padėtys**: pridedamas ~18 MB **CALL3.TXT** (LIVETROPOVHF, sujungtas su MSHV-IC8TEM lokatorių duomenų bazėmis), vienas universalus failas; į jį įrašomos pataisos iš interneto; automatinės paieškos (G7VRD) kas 6 valandas; cty.dat šalies padėtis kaip paskutinė priemonė.
- **LoTW** (iš LoTW Grid Map v2): oranžinė = dirbta, žalia = patvirtinta LoTW, mėlyna = tik QSL, pilka = patvirtinta **kiekvienoje** iš 80, 40, 30, 20, 17, 15, 12 ir 10 m (be 60 m); grupės Visos, HF 80-10 m, VHF, UHF ir atskiros juostos. Slaptažodis niekada nesaugomas.
- **QLog**: skaito `qlog.db` kopiją (lentelė `contacts`), niekada nekeičia QLog failo.
- **UDP patikra**: skaito ir, paprašius, pataiso WSJT-X, JTDX, MSHV, MadModem, Aurora, N1MM Logger+, CQRLOG ir QLog UDP nustatymus (tik kai jos uždarytos, padarius atsarginę kopiją); taip pat paleidžiant.
- **Kiti stoties žurnalai**: ADIF/ADX (WSJT-X, JTDX, MSHV, Logger32…), Cabrillo, SQLite (Log4OM 2/1, N1MM Logger+, KLog, MacLoggerDX), Access Windows sistemoje (DXKeeper, ACLog, Swisslog, HRD), MySQL/MariaDB (CQRLOG, HRD), Wavelog/Cloudlog ir QRZ Logbook API. Kitų programų failai niekada nekeičiami: duomenų bazės skaitomos iš kopijos.
- **Skirtukas „Sklidimas“ (eksperimentinis)**: spustelėkite burbulą (arba įveskite lokatorių), kad gautumėte **VOACAP** prognozę iki tos stoties, naudojant VE3NEA DVOACAP (MIT) perkėlimą į C#, patikrintą pagal jo testinius atvejus. 24 UTC valandos × 160-10 m juostos (spalva = patikimumas, skaičius = SNR mediana 2500 Hz juostoje), trasos MUF, geriausia juosta kiekvienai valandai; trumpasis arba ilgasis kelias, aš siunčiu arba aš priimu, režimas su reikiamu SNR, galia, vietinis triukšmas; dienos eSSN iš KC2G (NOAA prognozuojamas SSN arba rankinis kaip atsarginis) ir NOAA Kp; **prognozė prieš girdėtus**: paskutinės valandos pranešimai pataiso valandas apie dabartinį laiką; jūsų antena iš paruoštų modelių (dipolis, inverted V, λ/4 ir 5/8 λ vertikalės, 2-6 elementų Yagi su abipusio impedanso srovėmis, Moxon, quad, delta loop) virš pasirinktos žemės, VOACAP antenų failai (tipai 11, 13, 14), viena antena kiekvienai juostai, arba **ant tikrojo reljefo** (YA-NEC HFTA principo skaičiavimas pagal Copernicus GLO-30 profilį stoties kryptimi); **eksportas į voacapl** (`voacapx.dat`) ir VOACAP for Windows (`.voa`), su jūsų antena kaip 14 tipo failu (`ya-gt.ant`). Mėnesio medianos modelis: be Es, sklaidos, auroros, TEP, greyline sustiprėjimo ar esamų audrų.
- **Automatiniai atnaujinimai** iš GitHub kas 3 minutes (pasirašyti paketai; YA-GT.ini, CALL3.TXT ir Dati niekada neliečiami).
- **Diegimas**: Windows 10/11 setup arba nešiojamasis zip; Linux x86_64/aarch64 tar.gz arba Flatpak paketas (`flatpak install --user ./YA-GT-…-linux-x86_64.flatpak`); Mac (macOS 14+, Apple Silicon arba Intel) dmg/zip arba Homebrew `brew install --cask ic8tem/tap/ya-gt`; Windows 7 SP1/8.1 paketai .NET Framework 4.8. Visi duomenys lieka šalia programos, nieko AppData.

Padėkos – kaip išvardyta aukščiau.
