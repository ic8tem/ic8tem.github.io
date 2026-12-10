<!-- src: 66179f479ff2 -->
# YA-GT

![YA-GT](assets/screenshot-linux.jpg)

YA-GT näitab maailmakaardil, kes kuuleb sinu kutsungit ja keda sina kuuled, iga jaama jaoks **selgelt nähtava SNR-mulliga**, koos sinu LoTW, QLogi ja teiste jaamalogide QSO-de, UDP-dekodeeringute, hallijoone (greyline), KC2G levi ja NOAA aurora andmetega. **Iga funktsioon on kaardikiht**, mida saab sisse või välja lülitada.

Kasutajaliides **37 keeles** (samad mis kõigil IC8TEM-i programmidel): esimesel käivitusel süsteemi keel, seejärel vali see menüüs *Seaded > Keel*.

Autor **Costantino Cerrotta • IC8TEM** — ccerrotta@gmail.com · ic8tem@gmail.com · [qrz.com/db/ic8tem](https://www.qrz.com/db/ic8tem) · [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)

- **Algaken**: kutsung ja 6-märgiline lokaator (asimutaalkaardi keskpunkt, iga spoti kaugus ja suund).
- **Kaart**: Mercator või sinu lokaatorile tsentreeritud asimutaalne ekvidistantne; ratta suum, lohistamine liigutamiseks, topeltklõps kogu vaate jaoks; üksikasjade nägemiseks hoia kursorit mulli kohal. Rippmenüü **Andmete värskendus**: 1, 3, 5, 10, 15 või 30 minutit.
- **Kihid**: kuulis mind (ristkülikukujulised SNR-mullid, sinine ääris) · mina kuulsin (lilla ääris) · minu UDP-dekodeeringud (ovaalne mõttemull, erineva kujuga) · suurringi trassid · Maidenheadi ruudustik · hallijoon · KC2G MUF/foF2 · NOAA aurora (OVATION) · LoTW ruudud · QSO-d QLogist ja teistest logidest.
- **Allikad**: PSKReporter MQTT (pluss viimase tunni HTTP-ajalugu), Reverse Beacon Network (pordid 7000/7001), DM4X telnet-klaster `dm4x.ddns.net:8500`, teine telnet-klaster DXMAPS `dxmaps.com:7300` sisse-väljalülitatava skimmerivõrguga, WSJT-X UDP-protokoll **kahesuunalise UDP-releega** ühele või mitmele sihtkohale `host:port`: paketid liiguvad muutmata (ka logitud QSO-d, nii et QLog logib QSO ise) ja vastused lähevad tagasi digimoodi programmi.
- **Jaamade asukohad**: kaasas olev ~18 MB **CALL3.TXT** (LIVETROPOVHF ühendatud MSHV-IC8TEM-i lokaatoriandmebaasidega), üks universaalne fail; veebiparandused kirjutatakse sellesse; automaatsed päringud (G7VRD) iga 6 tunni järel; viimase abinõuna cty.dat riigi asukoht.
- **LoTW** (LoTW Grid Map v2-st): oranž = töötatud, roheline = LoTW-s kinnitatud, sinine = ainult QSL, hall = kinnitatud **igal** alal 80, 40, 30, 20, 17, 15, 12 ja 10 m (60 m välja arvatud); rühmad Kõik, KL 80-10 m, VHF, UHF ja üksikud alad. Parooli ei salvestata kunagi.
- **QLog**: loeb faili `qlog.db` koopiat (tabel `contacts`), ei muuda kunagi QLogi faili.
- **UDP kontroll**: loeb ja soovi korral parandab WSJT-X, JTDX, MSHV, MadModemi, Aurora, N1MM Logger+, CQRLOG-i ja QLogi UDP-seaded (ainult siis, kui need on suletud, pärast varukoopia tegemist); ka käivitamisel.
- **Teised jaamalogid**: ADIF/ADX (WSJT-X, JTDX, MSHV, Logger32…), Cabrillo, SQLite (Log4OM 2/1, N1MM Logger+, KLog, MacLoggerDX), Access Windowsil (DXKeeper, ACLog, Swisslog, HRD), MySQL/MariaDB (CQRLOG, HRD), Wavelog/Cloudlog ja QRZ Logbook API-d. Teiste programmide faile ei muudeta kunagi: andmebaase loetakse koopiast.
- **Vahekaart Levi (eksperimentaalne)**: klõpsa mullil (või sisesta lokaator), et saada **VOACAP**-prognoos selle jaamani, kasutades VE3NEA DVOACAP-i (MIT) C#-porti, mida on kontrollitud selle testjuhtude vastu. 24 UTC tundi × 160-10 m alad (värv = usaldusväärsus, number = SNR mediaan 2500 Hz-s), trassi MUF, parim ala tunni kaupa; lühike või pikk tee, mina saadan või mina võtan vastu, mood koos nõutava SNR-iga, võimsus, kohalik müra; igapäevane eSSN KC2G-st (varuvariandina NOAA prognoositud SSN või käsitsi) ja NOAA Kp; **prognoos vs kuuldud**: viimase tunni spotid korrigeerivad praeguse hetke ümber olevaid tunde; sinu antenn valmismudelitest (dipool, inverted V, λ/4 ja 5/8 λ vertikaalid, 2-6 elemendiga Yagid vastastikuse impedantsi vooludega, Moxon, quad, delta loop) valitud maapinna kohal, VOACAP-i antennifailid (tüübid 11, 13, 14), üks antenn ala kohta või **tegelikul maastikul** (YA-NEC-i HFTA-stiilis arvutus Copernicus GLO-30 profiilil jaama suunas); **eksport voacapl jaoks** (`voacapx.dat`) ja VOACAP for Windows jaoks (`.voa`), sinu antenn tüüp 14 failina (`ya-gt.ant`). Kuu mediaani mudel: ei arvesta Es-i, hajumist, aurorat, TEP-i, hallijoone võimendust ega käimasolevaid torme.
- **Automaatsed uuendused** GitHubist iga 3 minuti järel (allkirjastatud paketid; YA-GT.ini, CALL3.TXT ja Dati ei puudutata kunagi).
- **Paigaldamine**: Windows 10/11 paigaldaja või portatiivne zip; Linux x86_64/aarch64 tar.gz või Flatpak-pakett (`flatpak install --user ./YA-GT-…-linux-x86_64.flatpak`); Mac (macOS 14+, Apple Silicon või Intel) dmg/zip või Homebrew `brew install --cask ic8tem/tap/ya-gt`; Windows 7 SP1/8.1 paketid .NET Framework 4.8 jaoks. Kõik andmed jäävad programmi kõrvale, AppData-s pole midagi.

Tänuavaldused nagu ülal loetletud.
