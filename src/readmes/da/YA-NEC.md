<!-- src: 403c441b1598 -->
[Italiano](README.md) · **English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# YA-NEC

**NEC-2-simulator til trådantenner** til Windows, Linux og macOS (C#, .NET 8, Avalonia).
Af Costantino Cerrotta **IC8TEM**.

> *Historien om dette program vil blive skrevet af dig: med dine projekter, dine idéer, din opfindsomhed, dine opdagelser og dine sikre erfaringer.*

Motoren er en C#-oversættelse af **nec2c** (NEC-2 fra Lawrence Livermore National Laboratory), kontrolleret ved hver udgivelse mod nec2c og EZNEC. Den åbner modeller i formaterne **NEC (.nec)**, **MMANA (.maa)**, **AutoEZ (.weq)**, **EZNEC (.ez)**, **K6STI YO/AO (.yag, .ant)** og sit eget **.yanec**-format.

Funktioner: impedans, SWR, forstærkning, 2D- og 3D-strålingsdiagrammer, frekvenssweep og Smith-diagram; Leeson-korrektion for teleskoprør (trinvis diameter), som i EZNEC; jordtyper (perfekt, refleksionskoefficient, Sommerfeld, radialnet); variabler, formler og optimering; mere end 40 beregnere (DL6WU lang Yagi, Quagi, LPDA, Moxon, hexbeam, flerbånds-dipoler og -Yagier, four-square, vertikaler, parabolspejle og fødere, elementholdere og meget mere); modtageantenner og RDF; støj, G/T og stakning; koaksdiagram, tilpasningsledninger og baluner; kontrol af inddata. Alle beregningsvalg og alle afkrydsningsfelter er forklaret i [manualen](doc/Manuale_d_uso.pdf), som også findes inde i programmet (fanen Manual). Mere i [Wiki](https://github.com/ic8tem/YA-NEC/wiki).

**Sprog:** brugerfladen findes på 37 sprog (menuen Sprog, øverst til højre); det samme gælder Wiki. Manualen er på italiensk.

## Skærmbilleder

<table><tr><td width="50%" align="center"><a href="docs/screenshots/struttura-3d.png"><img src="docs/screenshots/struttura-3d.png" alt="3D-struktur med strømme og strålingslap"></a><br><sub>3D-struktur med strømme og strålingslap</sub></td><td width="50%" align="center"><a href="docs/screenshots/terreno-reale.png"><img src="docs/screenshots/terreno-reale.png" alt="Reelt terræn i HFTA-stil på DEM-profilen"></a><br><sub>Reelt terræn i HFTA-stil på DEM-profilen</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/ricezione-rdf.png"><img src="docs/screenshots/ricezione-rdf.png" alt="Modtagelse: RDF, DMF og støj"></a><br><sub>Modtagelse: RDF, DMF og støj</sub></td><td width="50%" align="center"><a href="docs/screenshots/tolleranze.png"><img src="docs/screenshots/tolleranze.png" alt="Byggetolerancer (Monte Carlo)"></a><br><sub>Byggetolerancer (Monte Carlo)</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/cavo-balun.png"><img src="docs/screenshots/cavo-balun.png" alt="Kabel og balun: common-mode-strøm"></a><br><sub>Kabel og balun: common-mode-strøm</sub></td><td width="50%" align="center"><a href="docs/screenshots/yagi-incrociate.png"><img src="docs/screenshots/yagi-incrociate.png" alt="Krydsede Yagier: RHCP, LHCP, aksialforhold"></a><br><sub>Krydsede Yagier: RHCP, LHCP, aksialforhold</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/vento.png"><img src="docs/screenshots/vento.png" alt="Mekaniske beregninger: vind (NTC 2018)"></a><br><sub>Mekaniske beregninger: vind (NTC 2018)</sub></td><td width="50%" align="center"><a href="docs/screenshots/divisori.png"><img src="docs/screenshots/divisori.png" alt="Effektdelere og faseledninger"></a><br><sub>Effektdelere og faseledninger</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/carichi-hf.png"><img src="docs/screenshots/carichi-hf.png" alt="HF-belastninger: traps og spoler"></a><br><sub>HF-belastninger: traps og spoler</sub></td><td width="50%" align="center"><a href="docs/screenshots/smith.png"><img src="docs/screenshots/smith.png" alt="Smith-diagram"></a><br><sub>Smith-diagram</sub></td></tr></table>

## Nyheder i 1.7

- **Nye beregnere**: HF-Yagi med 2-3 elementer med trimmevejledning, sammenflettet dobbeltbånds-Yagi, flerbånds-vertikal med traps, inverted L / T til 160 m, half-sloper på masten, bredbåndsdipol, flerbåndsdipol med relæer, lineær belastning, tråd resonant på harmoniske, gamma match og stubtilpasning med Smith-diagrammet.
- **Flerbånds-quad** med ledningerne for de ikke-fødede bånd og afkoblingsledninger; **magnetisk loop** rektangulær, med parallelle vindinger, med transformer og L-led; **Trådantenner** med trådmateriale og FT-82-43.
- **Stak** med det effektive areal; **SWR** der viser, på hvilken side R ligger; **Reelt terræn** med udstrålingsvinkler mod en locator; virkningsgrad i beregnere med spoler og traps; ny fane **Tips**.
- **1.7.1**: klikbare højder i 3D-strukturen; i Strålingsdiagrammer ændres afstanden i en stak direkte.
- **1.7.2 (sikkerhed)**: den automatiske opdatering installerer kun pakker signeret af YA-NEC; bevidst manipulerede filer lukker ikke længere programmet.

Nyhederne i tidligere versioner (1.1 til 1.6) findes i [udgivelsesnoterne](https://github.com/ic8tem/YA-NEC/releases), i [Wiki](https://github.com/ic8tem/YA-NEC/wiki) og i manualen.

## Download

Fra siden **[Releases](https://github.com/ic8tem/YA-NEC/releases)** downloader du zip-filen til din platform, pakker den ud i en **mappe med skriveadgang** (for eksempel `C:\YA-NEC` eller `~/YA-NEC`) og kører `YA-NEC.exe` (Linux og macOS: `YA-NEC`). Det er ikke nødvendigt at installere .NET. Indstillinger og data bliver i mappen `data` ved siden af programmet: ingen AppData, ingen registreringsdatabase.

| System | Pakke |
|---|---|
| Windows 10/11 64-bit | `YA-NEC-<version>-windows-x64-portatile.zip` |
| Windows 10/11 32-bit | `YA-NEC-<version>-windows-x86-portatile.zip` |
| Windows på ARM (Snapdragon) | `YA-NEC-<version>-windows-arm64-portatile.zip` |
| Windows 7 SP1, 8, 8.1 (.NET 6) | `YA-NEC-<version>-windows7-x64-portatile.zip`, `-windows7-x86-portatile.zip` (opdateringerne KB2533623 og KB2999226 kræves) |
| Linux x86_64 | `YA-NEC-<version>-linux-x64.tar.gz` |
| Linux ARM64 (Raspberry Pi OS 64-bit, andre aarch64) | `YA-NEC-<version>-linux-arm64.tar.gz` |
| Linux ARM 32-bit (Raspberry Pi OS 32-bit, armv7l) | `YA-NEC-<version>-linux-armv7l.tar.gz` |
| Alpine og andre musl-Linux | `YA-NEC-<version>-alpine-x64.tar.gz`, `-alpine-arm64.tar.gz` |
| macOS Apple Silicon (M1-M4) | `YA-NEC-<version>-mac-apple-silicon-app.zip` |
| macOS Intel | `YA-NEC-<version>-mac-intel-app.zip` |

Hver zip-fil leveres med sin `.sha256`-kontrolsum.

- **Linux**: efter udpakning, `chmod +x YA-NEC` om nødvendigt; `libfontconfig1` og `libicu` kræves (findes allerede på desktop-distributioner).
- **macOS**: programmet er ikke signeret af Apple. Efter udpakning, i Terminal: `xattr -dr com.apple.quarantine ~/YA-NEC` (den udpakkede mappe), derefter `~/YA-NEC/YA-NEC`.

## Automatisk opdatering

Programmet kontrollerer 10 sekunder efter opstart og derefter hvert 3. minut, om der er en ny version her. Hvis der er en, downloader det den og verificerer dens SHA-256-kontrolsum og, fra 1.7.2, **YA-NEC-signaturen** (ECDSA P-256): uden signatur, eller med en forkert, installeres intet. Den nye version starter ved genstart, som programmet selv udfører, og modellen genåbnes; den forrige version gemmes i `data/aggiornamenti/precedente-<version>`, indstillinger og modeller røres ikke. Funktionen kan slås fra under **Indstillinger > Opdatering**.

**Undtagelse: Debian/Ubuntu (.deb)- og Fedora/openSUSE (.rpm)-pakker.** Når de er tilgængelige, installeres de i systemmapper med administratorrettigheder, så programmet kan ikke (og må ikke) ændre sig selv: de opdateres med pakkehåndteringen. I disse pakker er automatisk opdatering slået fra, og Indstillinger oplyser det.

## Kompilering fra kildekode

.NET 8 SDK kræves. Windows: `compila.bat` (programmet i `build\win-x64`), `compila.bat /distribuzione` for den selvstændige version, `compila_win7.bat` til Windows 7. Linux og macOS: `./compila.sh`. Detaljer i [LEGGIMI.txt](LEGGIMI.txt) (på italiensk).

## Tak og licens

**GPL-3.0-or-later** ([LICENSE](LICENSE), [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)), ligesom nec2c og xnec2c, som motoren stammer fra. YA-NEC findes takket være arbejdet fra andre radioamatører og forskere: den fulde liste står i [CREDITI.txt](CREDITI.txt) og i fanen **Tak**. Tak til Luis IV3PRK for de gratis publikationer på hans hjemmeside. Navnet "YA-NEC", logoet og IC8TEM-signaturen er ikke licenseret til kommerciel brug, og ændrede versioner skal distribueres under et andet navn: yderligere vilkår (GPL afsnit 7) i [TERMINI-AGGIUNTIVI.txt](TERMINI-AGGIUNTIVI.txt).

## Kontakt

ic8tem@gmail.com · [QRZ](https://www.qrz.com/db/ic8tem) · [Facebook-gruppe](https://www.facebook.com/groups/1675310160982493) · donationer: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)
