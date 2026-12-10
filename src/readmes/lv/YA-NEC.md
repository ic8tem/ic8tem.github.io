<!-- src: 403c441b1598 -->
[Italiano](README.md) · **English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# YA-NEC

**NEC-2 vadu antenu simulators** operētājsistēmām Windows, Linux un macOS (C#, .NET 8, Avalonia).
Autors: Costantino Cerrotta **IC8TEM**.

> *Šīs programmas vēsturi rakstīsiet jūs: ar saviem projektiem, savām idejām, savu atjautību, saviem atklājumiem un savām pārliecībām.*

Dzinējs ir **nec2c** (Lawrence Livermore National Laboratory NEC-2) tulkojums C# valodā, ko katrā laidienā salīdzina ar nec2c un EZNEC. Tas atver **NEC (.nec)**, **MMANA (.maa)**, **AutoEZ (.weq)**, **EZNEC (.ez)**, **K6STI YO/AO (.yag, .ant)** modeļus un savu **.yanec** formātu.

Iespējas: impedance, SWR, pastiprinājums, 2D un 3D virziena diagrammas, frekvenču skenēšana un Smita diagramma; Leesona korekcija teleskopiskām (pakāpeniska diametra) caurulēm, kā EZNEC; zemes modeļi (ideāla, atstarošanas koeficients, Sommerfeld, radiālu tīkls); mainīgie, formulas un optimizētājs; vairāk nekā 40 kalkulatori (DL6WU garā Yagi, Quagi, LPDA, Moxon, hexbeam, daudzjoslu dipoli un Yagi, four-square, vertikālās antenas, paraboliskās antenas un apstarotāji, elementu stiprinājumi un citi); uztveršanas antenas un RDF; troksnis, G/T un antenu grupēšana (stacking); koaksiālā kabeļa diagramma, saskaņošanas līnijas un baluni; ievaddatu pārbaudes. Katra aprēķina izvēle un katra izvēles rūtiņa ir izskaidrota [rokasgrāmatā](doc/Manuale_d_uso.pdf), kas pieejama arī programmā (cilne Manual). Vairāk [Wiki](https://github.com/ic8tem/YA-NEC/wiki).

**Valoda:** saskarne ir pieejama 37 valodās (izvēlne Language augšējā labajā stūrī); arī Wiki. Rokasgrāmata ir itāļu valodā.

## Ekrānuzņēmumi

<table><tr><td width="50%" align="center"><a href="docs/screenshots/struttura-3d.png"><img src="docs/screenshots/struttura-3d.png" alt="3D struktūra ar strāvām un starojuma lapu"></a><br><sub>3D struktūra ar strāvām un starojuma lapu</sub></td><td width="50%" align="center"><a href="docs/screenshots/terreno-reale.png"><img src="docs/screenshots/terreno-reale.png" alt="Reālais reljefs HFTA stilā uz DEM profila"></a><br><sub>Reālais reljefs HFTA stilā uz DEM profila</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/ricezione-rdf.png"><img src="docs/screenshots/ricezione-rdf.png" alt="Uztveršana: RDF, DMF un troksnis"></a><br><sub>Uztveršana: RDF, DMF un troksnis</sub></td><td width="50%" align="center"><a href="docs/screenshots/tolleranze.png"><img src="docs/screenshots/tolleranze.png" alt="Izgatavošanas pielaides (Monte Carlo)"></a><br><sub>Izgatavošanas pielaides (Monte Carlo)</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/cavo-balun.png"><img src="docs/screenshots/cavo-balun.png" alt="Kabelis un balun: sinfāzā (common-mode) strāva"></a><br><sub>Kabelis un balun: sinfāzā (common-mode) strāva</sub></td><td width="50%" align="center"><a href="docs/screenshots/yagi-incrociate.png"><img src="docs/screenshots/yagi-incrociate.png" alt="Krustotas Yagi: RHCP, LHCP, aksiālā attiecība"></a><br><sub>Krustotas Yagi: RHCP, LHCP, aksiālā attiecība</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/vento.png"><img src="docs/screenshots/vento.png" alt="Mehāniskie aprēķini: vējš (NTC 2018)"></a><br><sub>Mehāniskie aprēķini: vējš (NTC 2018)</sub></td><td width="50%" align="center"><a href="docs/screenshots/divisori.png"><img src="docs/screenshots/divisori.png" alt="Jaudas dalītāji un fāzēšanas līnijas"></a><br><sub>Jaudas dalītāji un fāzēšanas līnijas</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/carichi-hf.png"><img src="docs/screenshots/carichi-hf.png" alt="HF slodzes: trapi un spoles"></a><br><sub>HF slodzes: trapi un spoles</sub></td><td width="50%" align="center"><a href="docs/screenshots/smith.png"><img src="docs/screenshots/smith.png" alt="Smita diagramma"></a><br><sub>Smita diagramma</sub></td></tr></table>

## Jaunumi versijā 1.7

- **Jauni kalkulatori**: 2-3 elementu HF Yagi ar skaņošanas ceļvedi, savīta divjoslu Yagi, daudzjoslu vertikālā antena ar trapiem, inverted L / T 160 m joslai, half-sloper pie masta, platjoslas dipols, daudzjoslu dipols ar relejiem, lineārā noslodze, vads, kas rezonē uz harmonikām, gamma match un saskaņošana ar šleifiem (stub) ar Smita diagrammu.
- **Daudzjoslu quad** ar nebarojamo joslu līnijām un atsaistes līnijām; **magnētiskā cilpa** taisnstūra, ar paralēliem vijumiem, ar transformatoru un L ķēdi; **Vadu antenas** ar vada materiālu un FT-82-43.
- **Stack** ar efektīvo laukumu; **SWR** rāda, kurā pusē atrodas R; **Reālais reljefs** ar starojuma (take-off) leņķiem uz lokatoru; lietderības koeficients kalkulatoros ar spolēm un trapiem; jauna cilne **Padomi**.
- **1.7.1**: noklikšķināmi augstumi 3D struktūrā; sadaļā Diagrammas stack attālums mainās reāllaikā.
- **1.7.2 (drošība)**: automātiskā atjaunināšana instalē tikai YA-NEC parakstītas pakotnes; speciāli sagatavoti faili vairs neaizver programmu.

Jaunumi iepriekšējās versijās (no 1.1 līdz 1.6) ir atrodami [laidienu piezīmēs](https://github.com/ic8tem/YA-NEC/releases), [Wiki](https://github.com/ic8tem/YA-NEC/wiki) un rokasgrāmatā.

## Lejupielāde

Lapā **[Releases](https://github.com/ic8tem/YA-NEC/releases)** lejupielādējiet savai platformai paredzēto zip, izpakojiet to **mapē ar rakstīšanas tiesībām** (piemēram, `C:\YA-NEC` vai `~/YA-NEC`) un palaidiet `YA-NEC.exe` (Linux un macOS: `YA-NEC`). .NET instalēšana nav nepieciešama. Iestatījumi un dati paliek mapē `data` blakus programmai: nekāda AppData, nekāda reģistra.

| Sistēma | Pakotne |
|---|---|
| Windows 10/11 64 bitu | `YA-NEC-<version>-windows-x64-portatile.zip` |
| Windows 10/11 32 bitu | `YA-NEC-<version>-windows-x86-portatile.zip` |
| Windows uz ARM (Snapdragon) | `YA-NEC-<version>-windows-arm64-portatile.zip` |
| Windows 7 SP1, 8, 8.1 (.NET 6) | `YA-NEC-<version>-windows7-x64-portatile.zip`, `-windows7-x86-portatile.zip` (nepieciešami atjauninājumi KB2533623 un KB2999226) |
| Linux x86_64 | `YA-NEC-<version>-linux-x64.tar.gz` |
| Linux ARM64 (Raspberry Pi OS 64 bitu, citas aarch64) | `YA-NEC-<version>-linux-arm64.tar.gz` |
| Linux ARM 32 bitu (Raspberry Pi OS 32 bitu, armv7l) | `YA-NEC-<version>-linux-armv7l.tar.gz` |
| Alpine un citas musl Linux | `YA-NEC-<version>-alpine-x64.tar.gz`, `-alpine-arm64.tar.gz` |
| macOS Apple Silicon (M1-M4) | `YA-NEC-<version>-mac-apple-silicon-app.zip` |
| macOS Intel | `YA-NEC-<version>-mac-intel-app.zip` |

Katram zip ir pievienota `.sha256` kontrolsumma.

- **Linux**: pēc izpakošanas, ja nepieciešams, `chmod +x YA-NEC`; nepieciešami `libfontconfig1` un `libicu` (darbvirsmas distribūcijās jau ir).
- **macOS**: programmu nav parakstījis Apple. Pēc izpakošanas terminālī: `xattr -dr com.apple.quarantine ~/YA-NEC` (izpakotā mape), tad `~/YA-NEC/YA-NEC`.

## Automātiskā atjaunināšana

Programma 10 sekundes pēc palaišanas un pēc tam ik pēc 3 minūtēm šeit pārbauda, vai ir jauna versija. Ja tāda ir, tā to lejupielādē un pārbauda tās SHA-256 kontrolsummu un, sākot no 1.7.2, **YA-NEC parakstu** (ECDSA P-256): bez paraksta vai ar nepareizu parakstu nekas netiek instalēts. Jaunā versija sāk darboties pēc restartēšanas, ko programma veic pati, atkārtoti atverot modeli; iepriekšējā versija tiek saglabāta mapē `data/aggiornamenti/precedente-<version>`, iestatījumi un modeļi netiek skarti. To var izslēgt sadaļā **Settings > Update**.

**Izņēmums: Debian/Ubuntu (.deb) un Fedora/openSUSE (.rpm) pakotnes.** Kad tās būs pieejamas, tās tiks instalētas sistēmas mapēs ar administratora tiesībām, tāpēc programma nevar (un nedrīkst) mainīt pati sevi: tās tiks atjauninātas ar pakotņu pārvaldnieku. Šajās pakotnēs automātiskā atjaunināšana ir izslēgta, un iestatījumos tas ir norādīts.

## Kompilēšana no pirmkoda

Nepieciešams .NET 8 SDK. Windows: `compila.bat` (programma mapē `build\win-x64`), `compila.bat /distribuzione` pašpietiekamajai versijai, `compila_win7.bat` operētājsistēmai Windows 7. Linux un macOS: `./compila.sh`. Sīkāka informācija failā [LEGGIMI.txt](LEGGIMI.txt) (itāļu valodā).

## Pateicības un licence

**GPL-3.0-or-later** ([LICENSE](LICENSE), [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)), tāpat kā nec2c un xnec2c, no kuriem cēlies dzinējs. YA-NEC pastāv, pateicoties kolēģu radioamatieru un pētnieku darbam: pilns saraksts ir failā [CREDITI.txt](CREDITI.txt) un cilnē **Credits**. Paldies Luis IV3PRK par bezmaksas publikācijām viņa tīmekļa vietnē. Nosaukums "YA-NEC", logotips un IC8TEM paraksts nav licencēti komerciālai izmantošanai, un modificētās versijas jāizplata ar citu nosaukumu: papildu noteikumi (GPL 7. sadaļa) failā [TERMINI-AGGIUNTIVI.txt](TERMINI-AGGIUNTIVI.txt).

## Kontakti

ic8tem@gmail.com · [QRZ](https://www.qrz.com/db/ic8tem) · [Facebook grupa](https://www.facebook.com/groups/1675310160982493) · ziedojumi: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)
