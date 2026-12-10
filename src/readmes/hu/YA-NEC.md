<!-- src: 403c441b1598 -->
[Italiano](README.md) · **English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# YA-NEC

**NEC-2 huzalantenna-szimulátor** Windowsra, Linuxra és macOS-re (C#, .NET 8, Avalonia).
Készítette: Costantino Cerrotta **IC8TEM**.

> *Ennek a programnak a történetét ti írjátok meg: a terveitekkel, az ötleteitekkel, a leleményességetekkel, a felfedezéseitekkel és a bizonyosságaitokkal.*

A számítómotor a **nec2c** (a Lawrence Livermore National Laboratory NEC-2-je) C# fordítása, amelyet minden kiadásnál összevetünk a nec2c-vel és az EZNEC-kel. Megnyitja a **NEC (.nec)**, **MMANA (.maa)**, **AutoEZ (.weq)**, **EZNEC (.ez)**, **K6STI YO/AO (.yag, .ant)** modelleket és a saját **.yanec** formátumát.

Funkciók: impedancia, SWR, nyereség, 2D és 3D iránykarakterisztikák, frekvenciasöprés és Smith-diagram; Leeson-korrekció teleszkópos (lépcsőzetes átmérőjű) csövekhez, mint az EZNEC-ben; föld (ideális, reflexiós tényező, Sommerfeld, radiálháló); változók, képletek és optimalizáló; több mint 40 kalkulátor (DL6WU hosszú Yagi, Quagi, LPDA, Moxon, hexbeam, többsávos dipólok és Yagik, four-square, vertikálok, parabolák és tápfejek, elemtartók és sok más); vevőantennák és RDF; zaj, G/T és stackelés; koax-diagram, illesztővonalak és balunok; bemeneti adatok ellenőrzése. Minden számítási döntést és minden jelölőnégyzetet elmagyaráz a [kézikönyv](doc/Manuale_d_uso.pdf), amely a programban is elérhető (Kézikönyv fül). Továbbiak a [Wikiben](https://github.com/ic8tem/YA-NEC/wiki).

**Nyelv:** a felület 37 nyelven érhető el (Nyelv menü, jobb felül); a Wiki is. A kézikönyv olasz nyelvű.

## Képernyőképek

<table><tr><td width="50%" align="center"><a href="docs/screenshots/struttura-3d.png"><img src="docs/screenshots/struttura-3d.png" alt="3D szerkezet áramokkal és lebennyel"></a><br><sub>3D szerkezet áramokkal és lebennyel</sub></td><td width="50%" align="center"><a href="docs/screenshots/terreno-reale.png"><img src="docs/screenshots/terreno-reale.png" alt="HFTA-szerű valós terep a DEM-profilon"></a><br><sub>HFTA-szerű valós terep a DEM-profilon</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/ricezione-rdf.png"><img src="docs/screenshots/ricezione-rdf.png" alt="Vétel: RDF, DMF és zaj"></a><br><sub>Vétel: RDF, DMF és zaj</sub></td><td width="50%" align="center"><a href="docs/screenshots/tolleranze.png"><img src="docs/screenshots/tolleranze.png" alt="Gyártási tűrések (Monte Carlo)"></a><br><sub>Gyártási tűrések (Monte Carlo)</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/cavo-balun.png"><img src="docs/screenshots/cavo-balun.png" alt="Kábel és balun: közös módusú áram"></a><br><sub>Kábel és balun: közös módusú áram</sub></td><td width="50%" align="center"><a href="docs/screenshots/yagi-incrociate.png"><img src="docs/screenshots/yagi-incrociate.png" alt="Keresztezett Yagik: RHCP, LHCP, axiális arány"></a><br><sub>Keresztezett Yagik: RHCP, LHCP, axiális arány</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/vento.png"><img src="docs/screenshots/vento.png" alt="Mechanikai számítások: szél (NTC 2018)"></a><br><sub>Mechanikai számítások: szél (NTC 2018)</sub></td><td width="50%" align="center"><a href="docs/screenshots/divisori.png"><img src="docs/screenshots/divisori.png" alt="Teljesítményosztók és fázisozó vonalak"></a><br><sub>Teljesítményosztók és fázisozó vonalak</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/carichi-hf.png"><img src="docs/screenshots/carichi-hf.png" alt="HF terhelések: trapok és tekercsek"></a><br><sub>HF terhelések: trapok és tekercsek</sub></td><td width="50%" align="center"><a href="docs/screenshots/smith.png"><img src="docs/screenshots/smith.png" alt="Smith-diagram"></a><br><sub>Smith-diagram</sub></td></tr></table>

## Az 1.7 újdonságai

- **Új kalkulátorok**: 2-3 elemes HF Yagi hangolási útmutatóval, egymásba fésült kétsávos Yagi, trapos többsávos vertikál, fordított L / T a 160 m-re, half-sloper a tornyon, szélessávú dipól, reléskapcsolású többsávos dipól, lineáris terhelés, felharmonikusokon rezonáló huzal, gamma-illesztés és csonkos illesztés a Smith-diagrammal.
- **Többsávos quad** a nem táplált sávok vonalaival és csatolásbontó vonalakkal; **mágneses loop** téglalap alakú, párhuzamos menetekkel, transzformátorral és L-taggal; **Huzalantennák** a huzal anyagával és FT-82-43-mal.
- **Stack** az effektív felülettel; **SWR**, amely mutatja, melyik oldalon van R; **Valós terep** egy lokátor felé eső kisugárzási szögekkel; hatásfok a tekercses és trapos kalkulátorokban; új **Tippek** fül.
- **1.7.1**: kattintható magasságok a 3D szerkezetben; az Iránykarakterisztikák fülön a stack távolsága élőben változik.
- **1.7.2 (biztonság)**: az automatikus frissítés csak a YA-NEC által aláírt csomagokat telepíti; a szándékosan preparált fájlok már nem zárják be a programot.

A korábbi verziók (1.1–1.6) újdonságai a [kiadási megjegyzésekben](https://github.com/ic8tem/YA-NEC/releases), a [Wikiben](https://github.com/ic8tem/YA-NEC/wiki) és a kézikönyvben találhatók.

## Letöltés

A **[Releases](https://github.com/ic8tem/YA-NEC/releases)** oldalról töltsd le a platformodnak megfelelő zipet, csomagold ki egy **írható mappába** (például `C:\YA-NEC` vagy `~/YA-NEC`), és indítsd el a `YA-NEC.exe` fájlt (Linux és macOS: `YA-NEC`). Nincs szükség .NET telepítésére. A beállítások és az adatok a program melletti `data` mappában maradnak: nincs AppData, nincs registry.

| Rendszer | Csomag |
|---|---|
| Windows 10/11 64 bites | `YA-NEC-<version>-windows-x64-portatile.zip` |
| Windows 10/11 32 bites | `YA-NEC-<version>-windows-x86-portatile.zip` |
| Windows on ARM (Snapdragon) | `YA-NEC-<version>-windows-arm64-portatile.zip` |
| Windows 7 SP1, 8, 8.1 (.NET 6) | `YA-NEC-<version>-windows7-x64-portatile.zip`, `-windows7-x86-portatile.zip` (a KB2533623 és KB2999226 frissítések szükségesek) |
| Linux x86_64 | `YA-NEC-<version>-linux-x64.tar.gz` |
| Linux ARM64 (Raspberry Pi OS 64 bites, egyéb aarch64) | `YA-NEC-<version>-linux-arm64.tar.gz` |
| Linux ARM 32 bites (Raspberry Pi OS 32 bites, armv7l) | `YA-NEC-<version>-linux-armv7l.tar.gz` |
| Alpine és más musl alapú Linux | `YA-NEC-<version>-alpine-x64.tar.gz`, `-alpine-arm64.tar.gz` |
| macOS Apple Silicon (M1-M4) | `YA-NEC-<version>-mac-apple-silicon-app.zip` |
| macOS Intel | `YA-NEC-<version>-mac-intel-app.zip` |

Minden zip mellett ott van a `.sha256` ellenőrzőösszege.

- **Linux**: kicsomagolás után szükség esetén `chmod +x YA-NEC`; a `libfontconfig1` és a `libicu` szükséges (az asztali disztribúciókban már megvannak).
- **macOS**: a programot az Apple nem írta alá. Kicsomagolás után a Terminálban: `xattr -dr com.apple.quarantine ~/YA-NEC` (a kicsomagolt mappa), majd `~/YA-NEC/YA-NEC`.

## Automatikus frissítés

A program indítás után 10 másodperccel, majd 3 percenként ellenőrzi, van-e itt új verzió. Ha van, letölti, és ellenőrzi az SHA-256 ellenőrzőösszegét, valamint az 1.7.2-től a **YA-NEC aláírást** (ECDSA P-256): aláírás nélkül vagy hibás aláírással semmi sem települ. Az új verzió az újraindításkor indul el, amelyet a program magától végez el, újra megnyitva a modellt; az előző verzió a `data/aggiornamenti/precedente-<version>` mappában marad meg, a beállításokhoz és a modellekhez nem nyúl. Kikapcsolható a **Beállítások > Frissítés** menüben.

**Kivétel: a Debian/Ubuntu (.deb) és Fedora/openSUSE (.rpm) csomagok.** Ha elérhetők lesznek, rendszermappákba települnek rendszergazdai jogokkal, ezért a program nem módosíthatja (és nem is szabad módosítania) önmagát: ezek a csomagkezelővel frissülnek. Ezekben a csomagokban az automatikus frissítés ki van kapcsolva, és a Beállítások ezt jelzi is.

## Fordítás forráskódból

.NET 8 SDK szükséges. Windows: `compila.bat` (a program a `build\win-x64` mappába kerül), `compila.bat /distribuzione` az önálló (self-contained) változathoz, `compila_win7.bat` a Windows 7-hez. Linux és macOS: `./compila.sh`. Részletek a [LEGGIMI.txt](LEGGIMI.txt) fájlban (olaszul).

## Köszönetnyilvánítás és licenc

**GPL-3.0-or-later** ([LICENSE](LICENSE), [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)), akárcsak a nec2c és az xnec2c, amelyekből a motor származik. A YA-NEC rádióamatőr társak és kutatók munkájának köszönhetően létezik: a teljes lista a [CREDITI.txt](CREDITI.txt) fájlban és a **Köszönet** fülön található. Köszönet Luis IV3PRK-nak a honlapján ingyenesen közzétett írásaiért. A "YA-NEC" név, a logó és az IC8TEM aláírás kereskedelmi célra nem licencelt, a módosított változatokat pedig más néven kell terjeszteni: a kiegészítő feltételek (GPL 7. szakasz) a [TERMINI-AGGIUNTIVI.txt](TERMINI-AGGIUNTIVI.txt) fájlban.

## Kapcsolat

ic8tem@gmail.com · [QRZ](https://www.qrz.com/db/ic8tem) · [Facebook-csoport](https://www.facebook.com/groups/1675310160982493) · adományok: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)
