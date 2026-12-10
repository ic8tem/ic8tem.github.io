<!-- src: 403c441b1598 -->
[Italiano](README.md) · **English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# YA-NEC

**NEC-2 hermir fyrir vírloftnet** fyrir Windows, Linux og macOS (C#, .NET 8, Avalonia).
Eftir Costantino Cerrotta **IC8TEM**.

> *Saga þessa forrits verður skrifuð af ykkur: með verkefnum ykkar, hugmyndum, hugviti, uppgötvunum og vissu.*

Reiknivélin er C#-þýðing á **nec2c** (NEC-2 frá Lawrence Livermore National Laboratory), borin saman við nec2c og EZNEC við hverja útgáfu. Hún opnar líkön á sniðunum **NEC (.nec)**, **MMANA (.maa)**, **AutoEZ (.weq)**, **EZNEC (.ez)**, **K6STI YO/AO (.yag, .ant)** og eigið snið **.yanec**.

Eiginleikar: viðnám, SWR, mögnun (gain), 2D og 3D geislunarmynstur, tíðnisóp og Smith-kort; Leeson-leiðrétting fyrir sjónaukarör (þrepaskipt þvermál), eins og í EZNEC; jörð (fullkomin, endurkastsstuðull, Sommerfeld, geislanet/radíalar); breytur, formúlur og bestun (optimizer); meira en 40 reiknivélar (löng Yagi DL6WU, Quagi, LPDA, Moxon, hexbeam, fjölbanda tvípólar og Yagi-loftnet, four-square, lóðrétt loftnet, diskar og fæðingar, festingar fyrir einingar og fleira); móttökuloftnet og RDF; suð, G/T og stöflun (stacking); kóaxkort, samhæfingarlínur og balúnar; athugun inntaksgagna. Hvert val í útreikningum og hver gátreitur er útskýrður í [handbókinni](doc/Manuale_d_uso.pdf), sem er einnig aðgengileg inni í forritinu (flipinn Handbók). Meira í [Wiki](https://github.com/ic8tem/YA-NEC/wiki).

**Tungumál:** viðmótið er fáanlegt á 37 tungumálum (valmyndin Tungumál, efst til hægri); Wiki líka. Handbókin er á ítölsku.

## Skjámyndir

<table><tr><td width="50%" align="center"><a href="docs/screenshots/struttura-3d.png"><img src="docs/screenshots/struttura-3d.png" alt="3D uppbygging með straumum og geisla"></a><br><sub>3D uppbygging með straumum og geisla</sub></td><td width="50%" align="center"><a href="docs/screenshots/terreno-reale.png"><img src="docs/screenshots/terreno-reale.png" alt="Raunlandslag í stíl HFTA á DEM-sniði"></a><br><sub>Raunlandslag í stíl HFTA á DEM-sniði</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/ricezione-rdf.png"><img src="docs/screenshots/ricezione-rdf.png" alt="Móttaka: RDF, DMF og suð"></a><br><sub>Móttaka: RDF, DMF og suð</sub></td><td width="50%" align="center"><a href="docs/screenshots/tolleranze.png"><img src="docs/screenshots/tolleranze.png" alt="Smíðavikmörk (Monte Carlo)"></a><br><sub>Smíðavikmörk (Monte Carlo)</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/cavo-balun.png"><img src="docs/screenshots/cavo-balun.png" alt="Kapall og balún: sameiginlegur straumur (common-mode)"></a><br><sub>Kapall og balún: sameiginlegur straumur (common-mode)</sub></td><td width="50%" align="center"><a href="docs/screenshots/yagi-incrociate.png"><img src="docs/screenshots/yagi-incrociate.png" alt="Krossuð Yagi-loftnet: RHCP, LHCP, ásahlutfall"></a><br><sub>Krossuð Yagi-loftnet: RHCP, LHCP, ásahlutfall</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/vento.png"><img src="docs/screenshots/vento.png" alt="Burðarþolsreikningar: vindur (NTC 2018)"></a><br><sub>Burðarþolsreikningar: vindur (NTC 2018)</sub></td><td width="50%" align="center"><a href="docs/screenshots/divisori.png"><img src="docs/screenshots/divisori.png" alt="Aflskiptar og fasalínur"></a><br><sub>Aflskiptar og fasalínur</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/carichi-hf.png"><img src="docs/screenshots/carichi-hf.png" alt="HF-álag: gildrur (traps) og spólur"></a><br><sub>HF-álag: gildrur (traps) og spólur</sub></td><td width="50%" align="center"><a href="docs/screenshots/smith.png"><img src="docs/screenshots/smith.png" alt="Smith-kort"></a><br><sub>Smith-kort</sub></td></tr></table>

## Nýtt í 1.7

- **Nýjar reiknivélar**: 2-3 eininga HF Yagi með stillingarleiðbeiningum, samfléttað tvíbanda Yagi, fjölbanda lóðrétt loftnet með gildrum, inverted L / T fyrir 160 m, half-sloper á mastrinu, breiðbanda tvípóll, fjölbanda tvípóll með liðum (relay), línuleg hleðsla (linear loading), vír sem resónerar á yfirtónum, gamma match og stubbasamhæfing með Smith-korti.
- **Fjölbanda quad** með línum ófæddu bandanna og aftengingarlínum; **segullykkja** (magnetic loop) rétthyrnd, með hliðtengdum vafningum, með spenni og L-neti; **Vírloftnet** með efni vírsins og FT-82-43.
- **Stöflun** með virku flatarmáli; **SWR** sem sýnir á hvorri hlið R liggur; **Raunlandslag** með útgeislunarhornum í átt að locator; nýtni í reiknivélum með spólum og gildrum; nýr flipi **Ábendingar**.
- **1.7.1**: smellanlegar hæðir í 3D uppbyggingunni; í Geislunarmynstrum breytist bil stöflunar í rauntíma.
- **1.7.2 (öryggi)**: sjálfvirka uppfærslan setur aðeins upp pakka sem YA-NEC hefur undirritað; skrár sem eru útbúnar af ásetningi loka ekki lengur forritinu.

Nýjungar fyrri útgáfa (1.1 til 1.6) eru í [útgáfuskýringunum](https://github.com/ic8tem/YA-NEC/releases), í [Wiki](https://github.com/ic8tem/YA-NEC/wiki) og í handbókinni.

## Niðurhal

Á síðunni **[Releases](https://github.com/ic8tem/YA-NEC/releases)** skaltu sækja zip-skrána fyrir þitt kerfi, afþjappa hana í **möppu með skrifaðgangi** (til dæmis `C:\YA-NEC` eða `~/YA-NEC`) og keyra `YA-NEC.exe` (Linux og macOS: `YA-NEC`). Engin uppsetning á .NET er nauðsynleg. Stillingar og gögn eru geymd í möppunni `data` við hlið forritsins: ekkert AppData, engin registry.

| Kerfi | Pakki |
|---|---|
| Windows 10/11 64-bita | `YA-NEC-<version>-windows-x64-portatile.zip` |
| Windows 10/11 32-bita | `YA-NEC-<version>-windows-x86-portatile.zip` |
| Windows á ARM (Snapdragon) | `YA-NEC-<version>-windows-arm64-portatile.zip` |
| Windows 7 SP1, 8, 8.1 (.NET 6) | `YA-NEC-<version>-windows7-x64-portatile.zip`, `-windows7-x86-portatile.zip` (uppfærslurnar KB2533623 og KB2999226 nauðsynlegar) |
| Linux x86_64 | `YA-NEC-<version>-linux-x64.tar.gz` |
| Linux ARM64 (Raspberry Pi OS 64-bita, önnur aarch64) | `YA-NEC-<version>-linux-arm64.tar.gz` |
| Linux ARM 32-bita (Raspberry Pi OS 32-bita, armv7l) | `YA-NEC-<version>-linux-armv7l.tar.gz` |
| Alpine og önnur musl Linux | `YA-NEC-<version>-alpine-x64.tar.gz`, `-alpine-arm64.tar.gz` |
| macOS Apple Silicon (M1-M4) | `YA-NEC-<version>-mac-apple-silicon-app.zip` |
| macOS Intel | `YA-NEC-<version>-mac-intel-app.zip` |

Hverri zip-skrá fylgir `.sha256` gátsumma hennar.

- **Linux**: eftir afþjöppun, `chmod +x YA-NEC` ef þarf; `libfontconfig1` og `libicu` eru nauðsynleg (þegar til staðar í skjáborðsdreifingum).
- **macOS**: forritið er ekki undirritað af Apple. Eftir afþjöppun, í Terminal: `xattr -dr com.apple.quarantine ~/YA-NEC` (afþjappaða mappan), síðan `~/YA-NEC/YA-NEC`.

## Sjálfvirk uppfærsla

Forritið athugar 10 sekúndum eftir ræsingu og síðan á 3 mínútna fresti hvort ný útgáfa sé komin hér. Ef svo er sækir það hana og sannreynir SHA-256 gátsummuna og, frá 1.7.2, **YA-NEC undirskriftina** (ECDSA P-256): án undirskriftar, eða með rangri, er ekkert sett upp. Nýja útgáfan fer í gang við endurræsingu, sem forritið framkvæmir sjálft og opnar líkanið aftur; fyrri útgáfan er geymd í `data/aggiornamenti/precedente-<version>`, stillingum og líkönum er ekki breytt. Hægt er að slökkva á þessu í **Stillingar > Uppfærsla**.

**Undantekning: Debian/Ubuntu (.deb) og Fedora/openSUSE (.rpm) pakkar.** Þegar þeir verða fáanlegir munu þeir setjast upp í kerfismöppur með stjórnandaréttindum, svo forritið getur ekki (og má ekki) breytt sjálfu sér: þeir verða uppfærðir með pakkastjóranum. Í þeim pökkum er slökkt á sjálfvirkri uppfærslu og Stillingar segja frá því.

## Smíði úr frumkóða

.NET 8 SDK er nauðsynlegt. Windows: `compila.bat` (forritið í `build\win-x64`), `compila.bat /distribuzione` fyrir sjálfstæðu útgáfuna, `compila_win7.bat` fyrir Windows 7. Linux og macOS: `./compila.sh`. Nánar í [LEGGIMI.txt](LEGGIMI.txt) (á ítölsku).

## Þakkir og leyfi

**GPL-3.0-or-later** ([LICENSE](LICENSE), [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)), eins og nec2c og xnec2c sem reiknivélin er leidd af. YA-NEC er til þökk sé vinnu annarra radíóamatöra og vísindamanna: allur listinn er í [CREDITI.txt](CREDITI.txt) og í flipanum **Þakkir**. Þakkir til Luis IV3PRK fyrir ókeypis útgáfurnar á vefsíðu hans. Nafnið „YA-NEC“, merkið og undirskriftin IC8TEM eru ekki leyfð til notkunar í atvinnuskyni, og breyttum útgáfum verður að dreifa undir öðru nafni: viðbótarskilmálar (7. grein GPL) í [TERMINI-AGGIUNTIVI.txt](TERMINI-AGGIUNTIVI.txt).

## Tengiliðir

ic8tem@gmail.com · [QRZ](https://www.qrz.com/db/ic8tem) · [Facebook-hópur](https://www.facebook.com/groups/1675310160982493) · framlög: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)
