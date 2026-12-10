<!-- src: 403c441b1598 -->
[Italiano](README.md) · **English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# YA-NEC

**Simulátor drôtových antén NEC-2** pre Windows, Linux a macOS (C#, .NET 8, Avalonia).
Autor: Costantino Cerrotta **IC8TEM**.

> *Príbeh tohto programu napíšete vy: svojimi projektmi, svojimi nápadmi, svojou vynaliezavosťou, svojimi objavmi a svojimi istotami.*

Výpočtové jadro je prekladom **nec2c** (NEC-2 z Lawrence Livermore National Laboratory) do C#, pri každom vydaní overované voči nec2c a EZNEC. Otvára modely **NEC (.nec)**, **MMANA (.maa)**, **AutoEZ (.weq)**, **EZNEC (.ez)**, **K6STI YO/AO (.yag, .ant)** a vlastný formát **.yanec**.

Funkcie: impedancia, PSV, zisk, 2D a 3D vyžarovacie diagramy, frekvenčný rozmietaný výpočet a Smithov diagram; Leesonova korekcia pre teleskopické rúrky (s odstupňovaným priemerom), ako v EZNEC; zem (dokonalá, koeficient odrazu, Sommerfeld, radiálna sieť); premenné, vzorce a optimalizátor; viac ako 40 kalkulačiek (dlhá Yagi DL6WU, Quagi, LPDA, Moxon, hexbeam, viacpásmové dipóly a Yagi, four-square, vertikály, paraboly a ožarovače, držiaky prvkov a ďalšie); prijímacie antény a RDF; šum, G/T a skladanie antén (stacking); diagram koaxiálnych káblov, prispôsobovacie vedenia a baluny; kontroly vstupných údajov. Každá voľba výpočtu a každé začiarkavacie políčko je vysvetlené v [príručke](doc/Manuale_d_uso.pdf), ktorá je dostupná aj priamo v programe (karta Príručka). Viac vo [Wiki](https://github.com/ic8tem/YA-NEC/wiki).

**Jazyk:** rozhranie je dostupné v 37 jazykoch (ponuka Jazyk vpravo hore), rovnako aj Wiki. Príručka je v taliančine.

## Snímky obrazovky

<table><tr><td width="50%" align="center"><a href="docs/screenshots/struttura-3d.png"><img src="docs/screenshots/struttura-3d.png" alt="3D štruktúra s prúdmi a lalokom"></a><br><sub>3D štruktúra s prúdmi a lalokom</sub></td><td width="50%" align="center"><a href="docs/screenshots/terreno-reale.png"><img src="docs/screenshots/terreno-reale.png" alt="Skutočný terén v štýle HFTA na profile DEM"></a><br><sub>Skutočný terén v štýle HFTA na profile DEM</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/ricezione-rdf.png"><img src="docs/screenshots/ricezione-rdf.png" alt="Príjem: RDF, DMF a šum"></a><br><sub>Príjem: RDF, DMF a šum</sub></td><td width="50%" align="center"><a href="docs/screenshots/tolleranze.png"><img src="docs/screenshots/tolleranze.png" alt="Výrobné tolerancie (Monte Carlo)"></a><br><sub>Výrobné tolerancie (Monte Carlo)</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/cavo-balun.png"><img src="docs/screenshots/cavo-balun.png" alt="Kábel a balun: súfázový prúd"></a><br><sub>Kábel a balun: súfázový prúd</sub></td><td width="50%" align="center"><a href="docs/screenshots/yagi-incrociate.png"><img src="docs/screenshots/yagi-incrociate.png" alt="Krížené Yagi: RHCP, LHCP, osový pomer"></a><br><sub>Krížené Yagi: RHCP, LHCP, osový pomer</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/vento.png"><img src="docs/screenshots/vento.png" alt="Mechanické výpočty: vietor (NTC 2018)"></a><br><sub>Mechanické výpočty: vietor (NTC 2018)</sub></td><td width="50%" align="center"><a href="docs/screenshots/divisori.png"><img src="docs/screenshots/divisori.png" alt="Výkonové deliče a fázovacie vedenia"></a><br><sub>Výkonové deliče a fázovacie vedenia</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/carichi-hf.png"><img src="docs/screenshots/carichi-hf.png" alt="KV záťaže: trapy a cievky"></a><br><sub>KV záťaže: trapy a cievky</sub></td><td width="50%" align="center"><a href="docs/screenshots/smith.png"><img src="docs/screenshots/smith.png" alt="Smithov diagram"></a><br><sub>Smithov diagram</sub></td></tr></table>

## Novinky vo verzii 1.7

- **Nové kalkulačky**: 2-3 prvková KV Yagi s návodom na ladenie, prekladaná dvojpásmová Yagi, viacpásmová vertikála s trapmi, obrátené L / T pre 160 m, half-sloper na stožiari, širokopásmový dipól, viacpásmový dipól s relé, lineárne predĺženie, drôt rezonujúci na harmonických, gama prispôsobenie a prispôsobenie pahýľom (stub) so Smithovým diagramom.
- **Viacpásmový quad** s vedeniami nenapájaných pásiem a oddeľovacími vedeniami; **magnetická slučka** obdĺžniková, so závitmi paralelne, s transformátorom a L článkom; **Drôtové antény** s materiálom drôtu a FT-82-43.
- **Stack** s efektívnou plochou; **PSV** s uvedením, na ktorej strane leží R; **Skutočný terén** s vyžarovacími uhlami smerom k lokátoru; účinnosť v kalkulačkách s cievkami a trapmi; nová karta **Tipy**.
- **1.7.1**: klikateľné výšky v 3D štruktúre; v Diagramoch sa rozostup stacku mení naživo.
- **1.7.2 (bezpečnosť)**: automatická aktualizácia inštaluje iba balíky podpísané YA-NEC; úmyselne upravené súbory už program nezatvoria.

Novinky predchádzajúcich verzií (1.1 až 1.6) sú v [poznámkach k vydaniam](https://github.com/ic8tem/YA-NEC/releases), vo [Wiki](https://github.com/ic8tem/YA-NEC/wiki) a v príručke.

## Stiahnutie

Na stránke **[Releases](https://github.com/ic8tem/YA-NEC/releases)** si stiahnite zip pre svoju platformu, rozbaľte ho do **priečinka s právom zápisu** (napríklad `C:\YA-NEC` alebo `~/YA-NEC`) a spustite `YA-NEC.exe` (Linux a macOS: `YA-NEC`). Inštalácia .NET nie je potrebná. Nastavenia a údaje zostávajú v priečinku `data` vedľa programu: žiadne AppData, žiadny register.

| Systém | Balík |
|---|---|
| Windows 10/11 64-bit | `YA-NEC-<version>-windows-x64-portatile.zip` |
| Windows 10/11 32-bit | `YA-NEC-<version>-windows-x86-portatile.zip` |
| Windows na ARM (Snapdragon) | `YA-NEC-<version>-windows-arm64-portatile.zip` |
| Windows 7 SP1, 8, 8.1 (.NET 6) | `YA-NEC-<version>-windows7-x64-portatile.zip`, `-windows7-x86-portatile.zip` (vyžadujú sa aktualizácie KB2533623 a KB2999226) |
| Linux x86_64 | `YA-NEC-<version>-linux-x64.tar.gz` |
| Linux ARM64 (Raspberry Pi OS 64-bit, iné aarch64) | `YA-NEC-<version>-linux-arm64.tar.gz` |
| Linux ARM 32-bit (Raspberry Pi OS 32-bit, armv7l) | `YA-NEC-<version>-linux-armv7l.tar.gz` |
| Alpine a iné Linuxy s musl | `YA-NEC-<version>-alpine-x64.tar.gz`, `-alpine-arm64.tar.gz` |
| macOS Apple Silicon (M1-M4) | `YA-NEC-<version>-mac-apple-silicon-app.zip` |
| macOS Intel | `YA-NEC-<version>-mac-intel-app.zip` |

Ku každému zipu patrí kontrolný súčet `.sha256`.

- **Linux**: po rozbalení v prípade potreby `chmod +x YA-NEC`; vyžadujú sa `libfontconfig1` a `libicu` (v desktopových distribúciách už sú prítomné).
- **macOS**: program nie je podpísaný spoločnosťou Apple. Po rozbalení v Termináli: `xattr -dr com.apple.quarantine ~/YA-NEC` (rozbalený priečinok), potom `~/YA-NEC/YA-NEC`.

## Automatická aktualizácia

Program 10 sekúnd po spustení a potom každé 3 minúty kontroluje, či je tu nová verzia. Ak áno, stiahne ju a overí jej kontrolný súčet SHA-256 a od verzie 1.7.2 aj **podpis YA-NEC** (ECDSA P-256): bez podpisu alebo s nesprávnym podpisom sa nič nenainštaluje. Nová verzia sa spustí po reštarte, ktorý program vykoná sám a znovu otvorí model; predchádzajúca verzia sa uchová v `data/aggiornamenti/precedente-<version>`, nastavení a modelov sa to nedotkne. Dá sa vypnúť v **Nastavenia > Aktualizácia**.

**Výnimka: balíky Debian/Ubuntu (.deb) a Fedora/openSUSE (.rpm).** Keď budú k dispozícii, nainštalujú sa do systémových priečinkov s právami správcu, takže program sa nemôže (a nesmie) meniť sám: budú sa aktualizovať správcom balíkov. V týchto balíkoch je automatická aktualizácia vypnutá a Nastavenia to uvádzajú.

## Zostavenie zo zdrojového kódu

Vyžaduje sa .NET 8 SDK. Windows: `compila.bat` (program v `build\win-x64`), `compila.bat /distribuzione` pre samostatnú (self-contained) verziu, `compila_win7.bat` pre Windows 7. Linux a macOS: `./compila.sh`. Podrobnosti v [LEGGIMI.txt](LEGGIMI.txt) (po taliansky).

## Poďakovanie a licencia

**GPL-3.0-or-later** ([LICENSE](LICENSE), [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)), rovnako ako nec2c a xnec2c, z ktorých jadro vychádza. YA-NEC existuje vďaka práci kolegov rádioamatérov a výskumníkov: úplný zoznam je v [CREDITI.txt](CREDITI.txt) a na karte **Poďakovanie**. Vďaka Luisovi IV3PRK za bezplatné publikácie na jeho webovej stránke. Názov „YA-NEC“, logo a podpis IC8TEM nie sú licencované na komerčné použitie a upravené verzie sa musia šíriť pod iným názvom: dodatočné podmienky (oddiel 7 GPL) v [TERMINI-AGGIUNTIVI.txt](TERMINI-AGGIUNTIVI.txt).

## Kontakty

ic8tem@gmail.com · [QRZ](https://www.qrz.com/db/ic8tem) · [Skupina na Facebooku](https://www.facebook.com/groups/1675310160982493) · dary: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)
