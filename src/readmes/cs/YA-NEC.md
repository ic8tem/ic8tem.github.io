<!-- src: 403c441b1598 -->
[Italiano](README.md) · **English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# YA-NEC

**Simulátor drátových antén NEC-2** pro Windows, Linux a macOS (C#, .NET 8, Avalonia).
Autor: Costantino Cerrotta **IC8TEM**.

> *Příběh tohoto programu napíšete vy: svými projekty, svými nápady, svou vynalézavostí, svými objevy a svými jistotami.*

Výpočetní jádro je překladem **nec2c** (NEC-2 z Lawrence Livermore National Laboratory) do C# a při každém vydání se ověřuje proti nec2c a EZNEC. Otevírá modely **NEC (.nec)**, **MMANA (.maa)**, **AutoEZ (.weq)**, **EZNEC (.ez)**, **K6STI YO/AO (.yag, .ant)** a vlastní formát **.yanec**.

Funkce: impedance, PSV, zisk, 2D a 3D vyzařovací diagramy, frekvenční rozmítání a Smithův diagram; Leesonova korekce pro teleskopické trubky (s odstupňovaným průměrem), jako v EZNEC; země (dokonalá, koeficient odrazu, Sommerfeld, radiálová síť); proměnné, vzorce a optimalizátor; více než 40 kalkulátorů (dlouhá Yagi DL6WU, Quagi, LPDA, Moxon, hexbeam, vícepásmové dipóly a Yagi, four-square, vertikály, paraboly a ozařovače, držáky prvků a další); přijímací antény a RDF; šum, G/T a stohování (stack); diagram koaxiálních kabelů, přizpůsobovací vedení a baluny; kontroly vstupních dat. Každá volba výpočtu a každé zaškrtávací políčko je vysvětleno v [příručce](doc/Manuale_d_uso.pdf), dostupné i přímo v programu (záložka Příručka). Více ve [Wiki](https://github.com/ic8tem/YA-NEC/wiki).

**Jazyk:** rozhraní je k dispozici v 37 jazycích (nabídka Jazyk vpravo nahoře); Wiki také. Příručka je v italštině.

## Snímky obrazovky

<table><tr><td width="50%" align="center"><a href="docs/screenshots/struttura-3d.png"><img src="docs/screenshots/struttura-3d.png" alt="3D struktura s proudy a lalokem"></a><br><sub>3D struktura s proudy a lalokem</sub></td><td width="50%" align="center"><a href="docs/screenshots/terreno-reale.png"><img src="docs/screenshots/terreno-reale.png" alt="Reálný terén ve stylu HFTA na profilu DEM"></a><br><sub>Reálný terén ve stylu HFTA na profilu DEM</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/ricezione-rdf.png"><img src="docs/screenshots/ricezione-rdf.png" alt="Příjem: RDF, DMF a šum"></a><br><sub>Příjem: RDF, DMF a šum</sub></td><td width="50%" align="center"><a href="docs/screenshots/tolleranze.png"><img src="docs/screenshots/tolleranze.png" alt="Výrobní tolerance (Monte Carlo)"></a><br><sub>Výrobní tolerance (Monte Carlo)</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/cavo-balun.png"><img src="docs/screenshots/cavo-balun.png" alt="Kabel a balun: soufázový proud"></a><br><sub>Kabel a balun: soufázový proud</sub></td><td width="50%" align="center"><a href="docs/screenshots/yagi-incrociate.png"><img src="docs/screenshots/yagi-incrociate.png" alt="Křížené Yagi: RHCP, LHCP, osový poměr"></a><br><sub>Křížené Yagi: RHCP, LHCP, osový poměr</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/vento.png"><img src="docs/screenshots/vento.png" alt="Mechanické výpočty: vítr (NTC 2018)"></a><br><sub>Mechanické výpočty: vítr (NTC 2018)</sub></td><td width="50%" align="center"><a href="docs/screenshots/divisori.png"><img src="docs/screenshots/divisori.png" alt="Výkonové děliče a fázovací vedení"></a><br><sub>Výkonové děliče a fázovací vedení</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/carichi-hf.png"><img src="docs/screenshots/carichi-hf.png" alt="KV zátěže: trapy a cívky"></a><br><sub>KV zátěže: trapy a cívky</sub></td><td width="50%" align="center"><a href="docs/screenshots/smith.png"><img src="docs/screenshots/smith.png" alt="Smithův diagram"></a><br><sub>Smithův diagram</sub></td></tr></table>

## Novinky ve verzi 1.7

- **Nové kalkulátory**: 2-3prvková KV Yagi s návodem k ladění, prokládaná dvoupásmová Yagi, vícepásmový vertikál s trapy, obrácené L / T pro 160 m, half-sloper na stožáru, širokopásmový dipól, vícepásmový dipól s relé, lineární prodlužování, drát rezonující na harmonických, gamma match a přizpůsobení pahýlem se Smithovým diagramem.
- **Vícepásmový quad** s vedeními nenapájených pásem a oddělovacími vedeními; **magnetická smyčka** obdélníková, se závity paralelně, s transformátorem a článkem L; **Drátové antény** s materiálem drátu a FT-82-43.
- **Stack** s efektivní plochou; **PSV** s údajem, na které straně leží R; **Reálný terén** s vyzařovacími úhly směrem k lokátoru; účinnost v kalkulátorech s cívkami a trapy; nová záložka **Tipy**.
- **1.7.1**: klikatelné výšky ve 3D struktuře; v Diagramech se rozteč stacku mění živě.
- **1.7.2 (zabezpečení)**: automatická aktualizace instaluje pouze balíčky podepsané YA-NEC; úmyslně upravené soubory už program neukončí.

Novinky v dřívějších verzích (1.1 až 1.6) najdete v [poznámkách k vydání](https://github.com/ic8tem/YA-NEC/releases), ve [Wiki](https://github.com/ic8tem/YA-NEC/wiki) a v příručce.

## Stažení

Ze stránky **[Releases](https://github.com/ic8tem/YA-NEC/releases)** si stáhněte zip pro svou platformu, rozbalte jej do **složky s právem zápisu** (například `C:\YA-NEC` nebo `~/YA-NEC`) a spusťte `YA-NEC.exe` (Linux a macOS: `YA-NEC`). Instalace .NET není potřeba. Nastavení a data zůstávají ve složce `data` vedle programu: žádné AppData, žádný registr.

| Systém | Balíček |
|---|---|
| Windows 10/11 64bitový | `YA-NEC-<version>-windows-x64-portatile.zip` |
| Windows 10/11 32bitový | `YA-NEC-<version>-windows-x86-portatile.zip` |
| Windows na ARM (Snapdragon) | `YA-NEC-<version>-windows-arm64-portatile.zip` |
| Windows 7 SP1, 8, 8.1 (.NET 6) | `YA-NEC-<version>-windows7-x64-portatile.zip`, `-windows7-x86-portatile.zip` (vyžadovány aktualizace KB2533623 a KB2999226) |
| Linux x86_64 | `YA-NEC-<version>-linux-x64.tar.gz` |
| Linux ARM64 (Raspberry Pi OS 64bitový, jiné aarch64) | `YA-NEC-<version>-linux-arm64.tar.gz` |
| Linux ARM 32bitový (Raspberry Pi OS 32bitový, armv7l) | `YA-NEC-<version>-linux-armv7l.tar.gz` |
| Alpine a další Linux s musl | `YA-NEC-<version>-alpine-x64.tar.gz`, `-alpine-arm64.tar.gz` |
| macOS Apple Silicon (M1-M4) | `YA-NEC-<version>-mac-apple-silicon-app.zip` |
| macOS Intel | `YA-NEC-<version>-mac-intel-app.zip` |

Ke každému zipu je přiložen kontrolní součet `.sha256`.

- **Linux**: po rozbalení případně `chmod +x YA-NEC`; jsou vyžadovány `libfontconfig1` a `libicu` (v desktopových distribucích již přítomné).
- **macOS**: program není podepsán společností Apple. Po rozbalení v Terminálu: `xattr -dr com.apple.quarantine ~/YA-NEC` (rozbalená složka), poté `~/YA-NEC/YA-NEC`.

## Automatická aktualizace

Program kontroluje 10 sekund po spuštění a poté každé 3 minuty, zda je zde nová verze. Pokud ano, stáhne ji a ověří její kontrolní součet SHA-256 a od verze 1.7.2 i **podpis YA-NEC** (ECDSA P-256): bez podpisu nebo s chybným podpisem se nic nenainstaluje. Nová verze se spustí při restartu, který program provede sám a znovu otevře model; předchozí verze se uchová v `data/aggiornamenti/precedente-<version>`, nastavení a modely zůstanou nedotčeny. Lze ji vypnout v **Nastavení > Aktualizace**.

**Výjimka: balíčky Debian/Ubuntu (.deb) a Fedora/openSUSE (.rpm).** Až budou k dispozici, budou se instalovat do systémových složek s právy správce, takže program se nemůže (a nesmí) měnit sám: budou se aktualizovat správcem balíčků. V těchto balíčcích je automatická aktualizace vypnutá a Nastavení to uvádí.

## Sestavení ze zdrojového kódu

Vyžadováno .NET 8 SDK. Windows: `compila.bat` (program v `build\win-x64`), `compila.bat /distribuzione` pro samostatnou (self-contained) verzi, `compila_win7.bat` pro Windows 7. Linux a macOS: `./compila.sh`. Podrobnosti v [LEGGIMI.txt](LEGGIMI.txt) (italsky).

## Poděkování a licence

**GPL-3.0-or-later** ([LICENSE](LICENSE), [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)), stejně jako nec2c a xnec2c, z nichž jádro vychází. YA-NEC existuje díky práci kolegů radioamatérů a výzkumníků: úplný seznam je v [CREDITI.txt](CREDITI.txt) a na záložce **Poděkování**. Děkuji Luisovi IV3PRK za volně dostupné publikace na jeho webu. Název „YA-NEC“, logo a podpis IC8TEM nejsou licencovány pro komerční použití a upravené verze musí být šířeny pod jiným názvem: dodatečné podmínky (GPL oddíl 7) v [TERMINI-AGGIUNTIVI.txt](TERMINI-AGGIUNTIVI.txt).

## Kontakty

ic8tem@gmail.com · [QRZ](https://www.qrz.com/db/ic8tem) · [Skupina na Facebooku](https://www.facebook.com/groups/1675310160982493) · dary: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)
