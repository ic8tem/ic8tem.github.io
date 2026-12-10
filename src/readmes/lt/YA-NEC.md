<!-- src: 403c441b1598 -->
[Italiano](README.md) · **English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# YA-NEC

**NEC-2 vielinių antenų simuliatorius**, skirtas Windows, Linux ir macOS (C#, .NET 8, Avalonia).
Autorius – Costantino Cerrotta **IC8TEM**.

> *Šios programos istoriją parašysite jūs: savo projektais, idėjomis, išradingumu, atradimais ir įsitikinimais.*

Skaičiavimo variklis yra **nec2c** (Lawrence Livermore National Laboratory NEC-2) vertimas į C#, kiekvienoje laidoje tikrinamas lyginant su nec2c ir EZNEC. Jis atveria **NEC (.nec)**, **MMANA (.maa)**, **AutoEZ (.weq)**, **EZNEC (.ez)**, **K6STI YO/AO (.yag, .ant)** modelius ir savo paties **.yanec** formatą.

Funkcijos: impedansas, SWR, stiprinimas, 2D ir 3D spinduliavimo diagramos, dažnių skenavimas ir Smito diagrama; Leeson korekcija teleskopiniams (laiptuoto skersmens) vamzdžiams, kaip EZNEC; žemė (ideali, atspindžio koeficientas, Sommerfeld, radialų tinklas); kintamieji, formulės ir optimizatorius; daugiau nei 40 skaičiuoklių (DL6WU ilgoji Yagi, Quagi, LPDA, Moxon, hexbeam, daugiajuosčiai dipoliai ir Yagi, four-square, vertikalės, parabolės ir švitintuvai, elementų laikikliai ir kt.); priėmimo antenos ir RDF; triukšmas, G/T ir antenų sujungimas (stacking); koaksialinio kabelio diagrama, suderinimo linijos ir balunai; įvesties duomenų patikra. Kiekvienas skaičiavimo pasirinkimas ir kiekvienas žymimasis langelis paaiškinti [vadove](doc/Manuale_d_uso.pdf), kuris pasiekiamas ir programoje (skirtukas „Vadovas“). Daugiau – [Wiki](https://github.com/ic8tem/YA-NEC/wiki).

**Kalba:** sąsaja prieinama 37 kalbomis (meniu „Kalba“, viršuje dešinėje); Wiki taip pat. Vadovas yra italų kalba.

## Ekrano nuotraukos

<table><tr><td width="50%" align="center"><a href="docs/screenshots/struttura-3d.png"><img src="docs/screenshots/struttura-3d.png" alt="3D struktūra su srovėmis ir spinduliavimo lapu"></a><br><sub>3D struktūra su srovėmis ir spinduliavimo lapu</sub></td><td width="50%" align="center"><a href="docs/screenshots/terreno-reale.png"><img src="docs/screenshots/terreno-reale.png" alt="Tikrasis reljefas HFTA principu pagal DEM profilį"></a><br><sub>Tikrasis reljefas HFTA principu pagal DEM profilį</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/ricezione-rdf.png"><img src="docs/screenshots/ricezione-rdf.png" alt="Priėmimas: RDF, DMF ir triukšmas"></a><br><sub>Priėmimas: RDF, DMF ir triukšmas</sub></td><td width="50%" align="center"><a href="docs/screenshots/tolleranze.png"><img src="docs/screenshots/tolleranze.png" alt="Gamybos tolerancijos (Monte Carlo)"></a><br><sub>Gamybos tolerancijos (Monte Carlo)</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/cavo-balun.png"><img src="docs/screenshots/cavo-balun.png" alt="Kabelis ir balunas: bendrojo režimo srovė"></a><br><sub>Kabelis ir balunas: bendrojo režimo srovė</sub></td><td width="50%" align="center"><a href="docs/screenshots/yagi-incrociate.png"><img src="docs/screenshots/yagi-incrociate.png" alt="Sukryžiuotos Yagi: RHCP, LHCP, ašinis santykis"></a><br><sub>Sukryžiuotos Yagi: RHCP, LHCP, ašinis santykis</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/vento.png"><img src="docs/screenshots/vento.png" alt="Mechaniniai skaičiavimai: vėjas (NTC 2018)"></a><br><sub>Mechaniniai skaičiavimai: vėjas (NTC 2018)</sub></td><td width="50%" align="center"><a href="docs/screenshots/divisori.png"><img src="docs/screenshots/divisori.png" alt="Galios dalikliai ir fazavimo linijos"></a><br><sub>Galios dalikliai ir fazavimo linijos</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/carichi-hf.png"><img src="docs/screenshots/carichi-hf.png" alt="HF apkrovos: trapai ir ritės"></a><br><sub>HF apkrovos: trapai ir ritės</sub></td><td width="50%" align="center"><a href="docs/screenshots/smith.png"><img src="docs/screenshots/smith.png" alt="Smito diagrama"></a><br><sub>Smito diagrama</sub></td></tr></table>

## Kas naujo 1.7 versijoje

- **Naujos skaičiuoklės**: 2–3 elementų HF Yagi su derinimo vadovu, persipynusi dviejų juostų Yagi, daugiajuostė vertikalė su trapais, inverted L / T 160 m juostai, half-sloper ant bokšto, plačiajuostis dipolis, daugiajuostis dipolis su relėmis, linijinis apkrovimas, harmonikose rezonuojantis laidas, gamma match ir suderinimas šleifu su Smito diagrama.
- **Daugiajuostis quad** su nemaitinamų juostų linijomis ir atsiejimo linijomis; **magnetinė kilpa** stačiakampė, su lygiagrečiomis vijomis, su transformatoriumi ir L grandine; **Vielinės antenos** su laido medžiaga ir FT-82-43.
- **Stack** su efektyviuoju plotu; **SWR**, rodantis, kurioje pusėje yra R; **Tikrasis reljefas** su spinduliavimo kampais lokatoriaus kryptimi; efektyvumas skaičiuoklėse su ritėmis ir trapais; naujas skirtukas **Patarimai**.
- **1.7.1**: 3D struktūroje spustelimi aukščiai; skirtuke „Diagramos“ antenų sujungimo (stack) atstumas keičiasi realiuoju laiku.
- **1.7.2 (saugumas)**: automatinis atnaujinimas diegia tik YA-NEC pasirašytus paketus; specialiai paruošti failai nebeuždaro programos.

Ankstesnių versijų (nuo 1.1 iki 1.6) naujienos – [laidų pastabose](https://github.com/ic8tem/YA-NEC/releases), [Wiki](https://github.com/ic8tem/YA-NEC/wiki) ir vadove.

## Atsisiuntimas

Puslapyje **[Releases](https://github.com/ic8tem/YA-NEC/releases)** atsisiųskite savo platformai skirtą zip, išskleiskite jį į **aplanką su rašymo teisėmis** (pavyzdžiui, `C:\YA-NEC` arba `~/YA-NEC`) ir paleiskite `YA-NEC.exe` (Linux ir macOS: `YA-NEC`). .NET diegti nereikia. Nustatymai ir duomenys lieka aplanke `data` šalia programos: jokio AppData, jokio registro.

| Sistema | Paketas |
|---|---|
| Windows 10/11 64 bitų | `YA-NEC-<version>-windows-x64-portatile.zip` |
| Windows 10/11 32 bitų | `YA-NEC-<version>-windows-x86-portatile.zip` |
| Windows on ARM (Snapdragon) | `YA-NEC-<version>-windows-arm64-portatile.zip` |
| Windows 7 SP1, 8, 8.1 (.NET 6) | `YA-NEC-<version>-windows7-x64-portatile.zip`, `-windows7-x86-portatile.zip` (būtini atnaujinimai KB2533623 ir KB2999226) |
| Linux x86_64 | `YA-NEC-<version>-linux-x64.tar.gz` |
| Linux ARM64 (Raspberry Pi OS 64 bitų, kitos aarch64) | `YA-NEC-<version>-linux-arm64.tar.gz` |
| Linux ARM 32 bitų (Raspberry Pi OS 32 bitų, armv7l) | `YA-NEC-<version>-linux-armv7l.tar.gz` |
| Alpine ir kitos musl Linux | `YA-NEC-<version>-alpine-x64.tar.gz`, `-alpine-arm64.tar.gz` |
| macOS Apple Silicon (M1-M4) | `YA-NEC-<version>-mac-apple-silicon-app.zip` |
| macOS Intel | `YA-NEC-<version>-mac-intel-app.zip` |

Prie kiekvieno zip pridedama jo `.sha256` kontrolinė suma.

- **Linux**: išskleidus, jei reikia, `chmod +x YA-NEC`; reikalingi `libfontconfig1` ir `libicu` (darbalaukio distribucijose jau yra).
- **macOS**: programa nepasirašyta Apple. Išskleidus, terminale: `xattr -dr com.apple.quarantine ~/YA-NEC` (išskleistas aplankas), tada `~/YA-NEC/YA-NEC`.

## Automatinis atnaujinimas

Praėjus 10 sekundžių po paleidimo, o vėliau kas 3 minutes programa čia tikrina, ar yra nauja versija. Jei yra, ją atsisiunčia ir patikrina SHA-256 kontrolinę sumą bei, nuo 1.7.2, **YA-NEC parašą** (ECDSA P-256): be parašo arba su neteisingu parašu niekas nediegiama. Nauja versija pasileidžia po perkrovimo, kurį programa atlieka pati, vėl atverdama modelį; ankstesnė išsaugoma aplanke `data/aggiornamenti/precedente-<version>`, nustatymai ir modeliai neliečiami. Išjungti galima **Nustatymai > Atnaujinimas**.

**Išimtis: Debian/Ubuntu (.deb) ir Fedora/openSUSE (.rpm) paketai.** Kai jie bus prieinami, jie bus diegiami į sistemos aplankus su administratoriaus teisėmis, todėl programa negali (ir neturi) pati savęs keisti: jie bus atnaujinami paketų tvarkykle. Šiuose paketuose automatinis atnaujinimas išjungtas, ir tai nurodyta nustatymuose.

## Kompiliavimas iš šaltinio kodo

Reikalingas .NET 8 SDK. Windows: `compila.bat` (programa `build\win-x64`), `compila.bat /distribuzione` savarankiškai versijai, `compila_win7.bat` Windows 7. Linux ir macOS: `./compila.sh`. Išsamiau – [LEGGIMI.txt](LEGGIMI.txt) (italų kalba).

## Padėkos ir licencija

**GPL-3.0-or-later** ([LICENSE](LICENSE), [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)), kaip ir nec2c bei xnec2c, iš kurių kilęs variklis. YA-NEC egzistuoja kolegų radijo mėgėjų ir tyrėjų darbo dėka: visas sąrašas yra [CREDITI.txt](CREDITI.txt) ir skirtuke **Padėkos**. Dėkoju Luis IV3PRK už nemokamas publikacijas jo svetainėje. Pavadinimas „YA-NEC“, logotipas ir IC8TEM parašas nelicencijuojami komerciniam naudojimui, o modifikuotos versijos turi būti platinamos kitu pavadinimu: papildomos sąlygos (GPL 7 skirsnis) – [TERMINI-AGGIUNTIVI.txt](TERMINI-AGGIUNTIVI.txt).

## Kontaktai

ic8tem@gmail.com · [QRZ](https://www.qrz.com/db/ic8tem) · [Facebook grupė](https://www.facebook.com/groups/1675310160982493) · parama: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)
