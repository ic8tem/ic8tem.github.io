<!-- src: 66179f479ff2 -->
# YA-GT

![YA-GT](assets/screenshot-linux.jpg)

A YA-GT világtérképen mutatja, ki hallja a hívójeledet és kit hallasz te, minden állomásnál **jól látható SNR-buborékkal**, a LoTW-, QLog- és más állomásnaplókban lévő QSO-iddal, az UDP-dekódolásaiddal, a szürkesávval (greyline), a KC2G terjedési adatokkal és a NOAA aurorával együtt. **Minden funkció egy térképréteg**, amely be- vagy kikapcsolható.

A felület **37 nyelvű** (ugyanazok, mint az összes IC8TEM programban): első indításkor a rendszer nyelve, utána a *Beállítások > Nyelv* menüben választható.

Készítette: **Costantino Cerrotta • IC8TEM** — ccerrotta@gmail.com · ic8tem@gmail.com · [qrz.com/db/ic8tem](https://www.qrz.com/db/ic8tem) · [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)

- **Kezdőablak**: hívójel és 6 karakteres lokátor (az azimutális térkép középpontja, minden spot távolsága és iránya).
- **Térkép**: Mercator vagy a lokátorodra középre állított azimutális ekvidisztáns; nagyítás görgővel, mozgatás húzással, dupla kattintás a teljes nézethez; a részletekért vidd az egeret egy buborék fölé. **Adatfrissítés** legördülő menü: 1, 3, 5, 10, 15 vagy 30 perc.
- **Rétegek**: engem hallottak (téglalap alakú SNR-buborékok, kék kerettel) · én hallottam (lila kerettel) · az UDP-dekódolásaim (ovális gondolatbuborék, eltérő alak) · főkörös útvonalak · Maidenhead-háló · szürkesáv · KC2G MUF/foF2 · NOAA aurora (OVATION) · LoTW-négyzetek · QSO-k a QLogból és más naplókból.
- **Források**: PSKReporter MQTT (plusz az utolsó óra HTTP-előzményei), Reverse Beacon Network (7000/7001-es port), DM4X telnet cluster `dm4x.ddns.net:8500`, második telnet cluster DXMAPS `dxmaps.com:7300` kapcsolható skimmer-hálózattal, WSJT-X UDP protokoll **kétirányú UDP-továbbítással** egy vagy több `host:port` célra: a csomagok változatlanul mennek át (a naplózott QSO-k is, így a QLog maga naplózza a QSO-t), a válaszok pedig visszajutnak a digitális üzemmódú programhoz.
- **Állomáspozíciók**: a mellékelt ~18 MB-os **CALL3.TXT** (a LIVETROPOVHF és az MSHV-IC8TEM lokátor-adatbázisainak egyesítése), egyetlen univerzális fájl; a webes javítások bele íródnak; automatikus lekérdezések (G7VRD) 6 óránként; végső megoldásként az ország pozíciója a cty.dat-ból.
- **LoTW** (a LoTW Grid Map v2-ből): narancs = dolgozott, zöld = LoTW-n visszaigazolt, kék = csak QSL, szürke = visszaigazolt a 80, 40, 30, 20, 17, 15, 12 és 10 m **mindegyikén** (a 60 m kivételével); csoportok: Mind, HF 80-10 m, VHF, UHF és egyes sávok. A jelszót soha nem tárolja.
- **QLog**: a `qlog.db` (`contacts` tábla) egy másolatát olvassa, a QLog fájlját soha nem módosítja.
- **UDP-ellenőrzés**: beolvassa és kérésre javítja a WSJT-X, JTDX, MSHV, MadModem, Aurora, N1MM Logger+, CQRLOG és QLog UDP-beállításait (csak ha be vannak zárva, biztonsági másolat után); indításkor is.
- **Más állomásnaplók**: ADIF/ADX (WSJT-X, JTDX, MSHV, Logger32…), Cabrillo, SQLite (Log4OM 2/1, N1MM Logger+, KLog, MacLoggerDX), Access Windowson (DXKeeper, ACLog, Swisslog, HRD), MySQL/MariaDB (CQRLOG, HRD), Wavelog/Cloudlog és QRZ Logbook API-k. Más programok fájljait soha nem módosítja: az adatbázisokat másolatból olvassa.
- **Terjedés (kísérleti) fül**: kattints egy buborékra (vagy írj be egy lokátort) az adott állomás felé szóló **VOACAP**-előrejelzésért, a VE3NEA-féle DVOACAP (MIT) C# portjával, a tesztesetei alapján ellenőrizve. 24 UTC óra × 160-10 m-es sávok (szín = megbízhatóság, szám = medián SNR 2500 Hz-en), az összeköttetés MUF-ja, óránként a legjobb sáv; rövid vagy hosszú út, én adok vagy én veszek, üzemmód a szükséges SNR-rel, teljesítmény, helyi zaj; napi eSSN a KC2G-től (tartalékként a NOAA előrejelzett SSN-je vagy kézi érték) és NOAA Kp; **előrejelzés kontra hallott**: az utolsó óra spotjai korrigálják a jelenlegi időpont körüli órákat; a saját antennád kész modellekből (dipól, fordított V, λ/4 és 5/8 λ vertikálok, 2-6 elemes Yagik kölcsönös impedanciás áramokkal, Moxon, quad, delta loop) a választott föld felett, VOACAP antennafájlok (11-es, 13-as, 14-es típus), sávonként egy antenna, vagy **a valós terepen** (a YA-NEC HFTA-szerű számítása egy, az állomás felé eső Copernicus GLO-30 profilon); **export a voacapl-hez** (`voacapx.dat`) és a VOACAP for Windowshoz (`.voa`), a saját antennáddal 14-es típusú fájlként (`ya-gt.ant`). Havi medián modell: nincs benne Es, szórás, aurora, TEP, greyline-kiemelés vagy aktuális vihar.
- **Automatikus frissítések** a GitHubról 3 percenként (aláírt csomagok; a YA-GT.ini, a CALL3.TXT és a Dati soha nem érintett).
- **Telepítés**: Windows 10/11 telepítő vagy hordozható zip; Linux x86_64/aarch64 tar.gz vagy Flatpak bundle (`flatpak install --user ./YA-GT-…-linux-x86_64.flatpak`); Mac (macOS 14+, Apple Silicon vagy Intel) dmg/zip vagy Homebrew `brew install --cask ic8tem/tap/ya-gt`; Windows 7 SP1/8.1 csomagok .NET Framework 4.8-hoz. Minden adat a program mellett marad, semmi sincs az AppData-ban.

Köszönetnyilvánítás a fent felsoroltak szerint.
