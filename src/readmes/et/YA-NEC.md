<!-- src: 403c441b1598 -->
[Italiano](README.md) · **English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# YA-NEC

**NEC-2 traatantennide simulaator** Windowsile, Linuxile ja macOS-ile (C#, .NET 8, Avalonia).
Autor Costantino Cerrotta **IC8TEM**.

> *Selle programmi loo kirjutate teie: oma projektide, ideede, leidlikkuse, avastuste ja kindlustundega.*

Mootor on **nec2c** (Lawrence Livermore National Laboratory NEC-2) tõlge C#-i, mida igas väljalaskes kontrollitakse nec2c ja EZNEC-i vastu. See avab **NEC (.nec)**, **MMANA (.maa)**, **AutoEZ (.weq)**, **EZNEC (.ez)**, **K6STI YO/AO (.yag, .ant)** mudeleid ja oma **.yanec**-vormingut.

Võimalused: impedants, SWR, võimendus, 2D- ja 3D-suunadiagrammid, sageduspühkimine ja Smithi diagramm; Leesoni korrektsioon teleskoopiliste (astmelise läbimõõduga) torude jaoks, nagu EZNEC-is; maapinnad (ideaalne, peegeldustegur, Sommerfeld, radiaalvõrk); muutujad, valemid ja optimeerija; üle 40 kalkulaatori (DL6WU pikk Yagi, Quagi, LPDA, Moxon, hexbeam, mitmealalised dipoolid ja Yagid, four-square, vertikaalid, paraboolid ja kiiritid, elementide kinnitused ja palju muud); vastuvõtuantennid ja RDF; müra, G/T ja stäkkimine; koaksiaalkaablite tabel, sobitusliinid ja balunid; sisendandmete kontroll. Iga arvutusvalik ja iga märkeruut on selgitatud [käsiraamatus](doc/Manuale_d_uso.pdf), mis on saadaval ka programmi sees (vahekaart Käsiraamat). Rohkem [Wikis](https://github.com/ic8tem/YA-NEC/wiki).

**Keel:** kasutajaliides on saadaval 37 keeles (menüü Keel, üleval paremal); Wiki samuti. Käsiraamat on itaalia keeles.

## Ekraanipildid

<table><tr><td width="50%" align="center"><a href="docs/screenshots/struttura-3d.png"><img src="docs/screenshots/struttura-3d.png" alt="3D-struktuur voolude ja keeglaga"></a><br><sub>3D-struktuur voolude ja keeglaga</sub></td><td width="50%" align="center"><a href="docs/screenshots/terreno-reale.png"><img src="docs/screenshots/terreno-reale.png" alt="HFTA-stiilis tegelik maastik DEM-profiilil"></a><br><sub>HFTA-stiilis tegelik maastik DEM-profiilil</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/ricezione-rdf.png"><img src="docs/screenshots/ricezione-rdf.png" alt="Vastuvõtt: RDF, DMF ja müra"></a><br><sub>Vastuvõtt: RDF, DMF ja müra</sub></td><td width="50%" align="center"><a href="docs/screenshots/tolleranze.png"><img src="docs/screenshots/tolleranze.png" alt="Ehitustolerantsid (Monte Carlo)"></a><br><sub>Ehitustolerantsid (Monte Carlo)</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/cavo-balun.png"><img src="docs/screenshots/cavo-balun.png" alt="Kaabel ja balun: sünfaasvool"></a><br><sub>Kaabel ja balun: sünfaasvool</sub></td><td width="50%" align="center"><a href="docs/screenshots/yagi-incrociate.png"><img src="docs/screenshots/yagi-incrociate.png" alt="Ristatud Yagid: RHCP, LHCP, teljesuhe"></a><br><sub>Ristatud Yagid: RHCP, LHCP, teljesuhe</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/vento.png"><img src="docs/screenshots/vento.png" alt="Mehaanilised arvutused: tuul (NTC 2018)"></a><br><sub>Mehaanilised arvutused: tuul (NTC 2018)</sub></td><td width="50%" align="center"><a href="docs/screenshots/divisori.png"><img src="docs/screenshots/divisori.png" alt="Võimsusjagurid ja faasimisliinid"></a><br><sub>Võimsusjagurid ja faasimisliinid</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/carichi-hf.png"><img src="docs/screenshots/carichi-hf.png" alt="KL-koormused: lõksud ja poolid"></a><br><sub>KL-koormused: lõksud ja poolid</sub></td><td width="50%" align="center"><a href="docs/screenshots/smith.png"><img src="docs/screenshots/smith.png" alt="Smithi diagramm"></a><br><sub>Smithi diagramm</sub></td></tr></table>

## Mis on uut versioonis 1.7

- **Uued kalkulaatorid**: 2-3 elemendiga KL-Yagi koos häälestusjuhendiga, põimitud kaheribaline Yagi, lõksudega mitmealaline vertikaal, inverted L / T 160 m jaoks, half-sloper mastil, lairiba dipool, releedega mitmealaline dipool, lineaarne koormamine, harmoonikutel resoneeriv traat, gamma-sobitus ja stub-sobitus Smithi diagrammiga.
- **Mitmealaline quad** toiteta alade liinide ja lahutusliinidega; **magnetsilmus** ristkülikukujuline, paralleelsete keerdudega, trafoga ja L-ahelaga; **Traatantennid** traadi materjali ja FT-82-43-ga.
- **Stäkk** efektiivpinnaga; **SWR** näitab, kummal pool R asub; **Tegelik maastik** stardinurkadega lokaatori suunas; kasutegur poolide ja lõksudega kalkulaatorites; uus vahekaart **Nõuanded**.
- **1.7.1**: klõpsatavad kõrgused 3D-struktuuris; suunadiagrammides muutub stäki vahekaugus reaalajas.
- **1.7.2 (turvalisus)**: automaatne uuendus paigaldab ainult YA-NEC-i allkirjastatud pakette; meelega koostatud failid ei sulge enam programmi.

Varasemate versioonide (1.1 kuni 1.6) uuendused on [väljalaskemärkmetes](https://github.com/ic8tem/YA-NEC/releases), [Wikis](https://github.com/ic8tem/YA-NEC/wiki) ja käsiraamatus.

## Allalaadimine

Laadige lehelt **[Releases](https://github.com/ic8tem/YA-NEC/releases)** alla oma platvormi zip, pakkige see lahti **kirjutatavasse kausta** (näiteks `C:\YA-NEC` või `~/YA-NEC`) ja käivitage `YA-NEC.exe` (Linux ja macOS: `YA-NEC`). .NET-i paigaldamine pole vajalik. Seaded ja andmed jäävad programmi kõrval olevasse kausta `data`: ei mingit AppData-t ega registrit.

| Süsteem | Pakett |
|---|---|
| Windows 10/11 64-bitine | `YA-NEC-<version>-windows-x64-portatile.zip` |
| Windows 10/11 32-bitine | `YA-NEC-<version>-windows-x86-portatile.zip` |
| Windows on ARM (Snapdragon) | `YA-NEC-<version>-windows-arm64-portatile.zip` |
| Windows 7 SP1, 8, 8.1 (.NET 6) | `YA-NEC-<version>-windows7-x64-portatile.zip`, `-windows7-x86-portatile.zip` (vajalikud uuendused KB2533623 ja KB2999226) |
| Linux x86_64 | `YA-NEC-<version>-linux-x64.tar.gz` |
| Linux ARM64 (Raspberry Pi OS 64-bitine, muud aarch64) | `YA-NEC-<version>-linux-arm64.tar.gz` |
| Linux ARM 32-bitine (Raspberry Pi OS 32-bitine, armv7l) | `YA-NEC-<version>-linux-armv7l.tar.gz` |
| Alpine ja muud musl-Linuxid | `YA-NEC-<version>-alpine-x64.tar.gz`, `-alpine-arm64.tar.gz` |
| macOS Apple Silicon (M1-M4) | `YA-NEC-<version>-mac-apple-silicon-app.zip` |
| macOS Intel | `YA-NEC-<version>-mac-intel-app.zip` |

Iga zipiga on kaasas selle `.sha256` kontrollsumma.

- **Linux**: pärast lahtipakkimist vajadusel `chmod +x YA-NEC`; vajalikud on `libfontconfig1` ja `libicu` (töölauadistributsioonides juba olemas).
- **macOS**: programm ei ole Apple'i poolt allkirjastatud. Pärast lahtipakkimist käivitage Terminalis: `xattr -dr com.apple.quarantine ~/YA-NEC` (lahtipakitud kaust), seejärel `~/YA-NEC/YA-NEC`.

## Automaatne uuendus

Programm kontrollib siit uut versiooni 10 sekundit pärast käivitamist ja seejärel iga 3 minuti järel. Kui see on olemas, laadib programm selle alla ja kontrollib selle SHA-256 kontrollsummat ning alates 1.7.2 ka **YA-NEC-i allkirja** (ECDSA P-256): ilma allkirjata või vale allkirjaga ei paigaldata midagi. Uus versioon käivitub taaskäivitusel, mille programm teeb ise, avades mudeli uuesti; eelmine versioon jäetakse kausta `data/aggiornamenti/precedente-<version>`, seadeid ja mudeleid ei puudutata. Selle saab välja lülitada menüüs **Seaded > Uuendus**.

**Erand: Debiani/Ubuntu (.deb) ja Fedora/openSUSE (.rpm) paketid.** Kui need on saadaval, paigalduvad need administraatoriõigustega süsteemikaustadesse, nii et programm ei saa (ega tohi) ennast ise muuta: neid uuendatakse paketihalduriga. Nendes pakettides on automaatne uuendus välja lülitatud ja Seaded ütlevad seda.

## Lähtekoodist kompileerimine

Vajalik on .NET 8 SDK. Windows: `compila.bat` (programm kaustas `build\win-x64`), `compila.bat /distribuzione` iseseisva versiooni jaoks, `compila_win7.bat` Windows 7 jaoks. Linux ja macOS: `./compila.sh`. Üksikasjad failis [LEGGIMI.txt](LEGGIMI.txt) (itaalia keeles).

## Tänuavaldused ja litsents

**GPL-3.0-or-later** ([LICENSE](LICENSE), [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)), nagu nec2c ja xnec2c, millest mootor pärineb. YA-NEC on olemas tänu kaasraadioamatööride ja teadlaste tööle: täielik nimekiri on failis [CREDITI.txt](CREDITI.txt) ja vahekaardil **Tänuavaldused**. Täname Luis IV3PRK-d tasuta publikatsioonide eest tema veebilehel. Nimi "YA-NEC", logo ja IC8TEM-i allkiri ei ole litsentseeritud kaubanduslikuks kasutamiseks ning muudetud versioone tuleb levitada teise nime all: lisatingimused (GPL jaotis 7) failis [TERMINI-AGGIUNTIVI.txt](TERMINI-AGGIUNTIVI.txt).

## Kontaktid

ic8tem@gmail.com · [QRZ](https://www.qrz.com/db/ic8tem) · [Facebooki grupp](https://www.facebook.com/groups/1675310160982493) · annetused: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)
