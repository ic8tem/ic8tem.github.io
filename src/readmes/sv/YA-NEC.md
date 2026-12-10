<!-- src: 403c441b1598 -->
[Italiano](README.md) · **English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# YA-NEC

**NEC-2-simulator för trådantenner** för Windows, Linux och macOS (C#, .NET 8, Avalonia).
Av Costantino Cerrotta **IC8TEM**.

> *Historien om det här programmet kommer att skrivas av dig: med dina projekt, dina idéer, din uppfinningsrikedom, dina upptäckter och dina säkerheter.*

Beräkningsmotorn är en C#-översättning av **nec2c** (NEC-2 från Lawrence Livermore National Laboratory), kontrollerad vid varje release mot nec2c och EZNEC. Den öppnar modeller i formaten **NEC (.nec)**, **MMANA (.maa)**, **AutoEZ (.weq)**, **EZNEC (.ez)**, **K6STI YO/AO (.yag, .ant)** samt i sitt eget format **.yanec**.

Funktioner: impedans, SWR, förstärkning, strålningsdiagram i 2D och 3D, frekvenssvep och Smithdiagram; Leeson-korrektion för teleskoprör (rör med stegvis diameter), som i EZNEC; jordmodeller (perfekt jord, reflektionskoefficient, Sommerfeld, radialnät); variabler, formler och optimerare; fler än 40 kalkylatorer (DL6WU lång Yagi, Quagi, LPDA, Moxon, hexbeam, flerbandsdipoler och flerbands-Yagis, four-square, vertikalantenner, paraboler och matare, elementfästen med mera); mottagningsantenner och RDF; brus, G/T och stackning; koaxialkabeltabell, anpassningsledningar och baluner; kontroll av indata. Varje beräkningsval och varje kryssruta förklaras i [manualen](doc/Manuale_d_uso.pdf), som också finns inne i programmet (fliken Manual). Mer i [Wikin](https://github.com/ic8tem/YA-NEC/wiki).

**Språk:** gränssnittet finns på 37 språk (menyn Language, uppe till höger); likaså Wikin. Manualen är på italienska.

## Skärmbilder

<table><tr><td width="50%" align="center"><a href="docs/screenshots/struttura-3d.png"><img src="docs/screenshots/struttura-3d.png" alt="3D-struktur med strömmar och lob"></a><br><sub>3D-struktur med strömmar och lob</sub></td><td width="50%" align="center"><a href="docs/screenshots/terreno-reale.png"><img src="docs/screenshots/terreno-reale.png" alt="Verklig terräng i HFTA-stil på DEM-profilen"></a><br><sub>Verklig terräng i HFTA-stil på DEM-profilen</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/ricezione-rdf.png"><img src="docs/screenshots/ricezione-rdf.png" alt="Mottagning: RDF, DMF och brus"></a><br><sub>Mottagning: RDF, DMF och brus</sub></td><td width="50%" align="center"><a href="docs/screenshots/tolleranze.png"><img src="docs/screenshots/tolleranze.png" alt="Byggtoleranser (Monte Carlo)"></a><br><sub>Byggtoleranser (Monte Carlo)</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/cavo-balun.png"><img src="docs/screenshots/cavo-balun.png" alt="Kabel och balun: common mode-ström"></a><br><sub>Kabel och balun: common mode-ström</sub></td><td width="50%" align="center"><a href="docs/screenshots/yagi-incrociate.png"><img src="docs/screenshots/yagi-incrociate.png" alt="Korsade Yagis: RHCP, LHCP, axialförhållande"></a><br><sub>Korsade Yagis: RHCP, LHCP, axialförhållande</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/vento.png"><img src="docs/screenshots/vento.png" alt="Mekaniska beräkningar: vind (NTC 2018)"></a><br><sub>Mekaniska beräkningar: vind (NTC 2018)</sub></td><td width="50%" align="center"><a href="docs/screenshots/divisori.png"><img src="docs/screenshots/divisori.png" alt="Effektdelare och fasningsledningar"></a><br><sub>Effektdelare och fasningsledningar</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/carichi-hf.png"><img src="docs/screenshots/carichi-hf.png" alt="HF-laster: traps och spolar"></a><br><sub>HF-laster: traps och spolar</sub></td><td width="50%" align="center"><a href="docs/screenshots/smith.png"><img src="docs/screenshots/smith.png" alt="Smithdiagram"></a><br><sub>Smithdiagram</sub></td></tr></table>

## Nytt i 1.7

- **Nya kalkylatorer**: HF-Yagi med 2-3 element och trimningsguide, sammanflätad dubbelbands-Yagi, flerbandsvertikal med traps, inverterad L / T för 160 m, half-sloper i masten, bredbandsdipol, flerbandsdipol med reläer, linjär belastning, tråd resonant på övertoner, gammaanpassning och stubbanpassning med Smithdiagrammet.
- **Flerbands-quad** med ledningarna för de ej matade banden och avkopplingsledningar; **magnetisk loop** rektangulär, med parallella varv, med transformator och L-nät; **Trådantenner** med trådmaterial och FT-82-43.
- **Stack** med effektiv area; **SWR** som visar på vilken sida R ligger; **Verklig terräng** med utstrålningsvinklar mot en lokator; verkningsgrad i kalkylatorerna med spolar och traps; ny flik **Tips**.
- **1.7.1**: klickbara höjder i 3D-strukturen; i Strålningsdiagram ändras avståndet i en stack i realtid.
- **1.7.2 (säkerhet)**: den automatiska uppdateringen installerar bara paket signerade av YA-NEC; filer som preparerats med avsikt stänger inte längre programmet.

Nyheterna i tidigare versioner (1.1 till 1.6) finns i [release notes](https://github.com/ic8tem/YA-NEC/releases), i [Wikin](https://github.com/ic8tem/YA-NEC/wiki) och i manualen.

## Nedladdning

Från sidan **[Releases](https://github.com/ic8tem/YA-NEC/releases)** laddar du ner zip-filen för din plattform, packar upp den i en **skrivbar mapp** (till exempel `C:\YA-NEC` eller `~/YA-NEC`) och kör `YA-NEC.exe` (Linux och macOS: `YA-NEC`). Ingen installation av .NET behövs. Inställningar och data stannar i mappen `data` bredvid programmet: ingen AppData, inget register.

| System | Paket |
|---|---|
| Windows 10/11 64-bit | `YA-NEC-<version>-windows-x64-portatile.zip` |
| Windows 10/11 32-bit | `YA-NEC-<version>-windows-x86-portatile.zip` |
| Windows på ARM (Snapdragon) | `YA-NEC-<version>-windows-arm64-portatile.zip` |
| Windows 7 SP1, 8, 8.1 (.NET 6) | `YA-NEC-<version>-windows7-x64-portatile.zip`, `-windows7-x86-portatile.zip` (uppdateringarna KB2533623 och KB2999226 krävs) |
| Linux x86_64 | `YA-NEC-<version>-linux-x64.tar.gz` |
| Linux ARM64 (Raspberry Pi OS 64-bit, andra aarch64) | `YA-NEC-<version>-linux-arm64.tar.gz` |
| Linux ARM 32-bit (Raspberry Pi OS 32-bit, armv7l) | `YA-NEC-<version>-linux-armv7l.tar.gz` |
| Alpine och andra musl-Linux | `YA-NEC-<version>-alpine-x64.tar.gz`, `-alpine-arm64.tar.gz` |
| macOS Apple Silicon (M1-M4) | `YA-NEC-<version>-mac-apple-silicon-app.zip` |
| macOS Intel | `YA-NEC-<version>-mac-intel-app.zip` |

Varje zip-fil har sin `.sha256`-kontrollsumma.

- **Linux**: efter uppackning, `chmod +x YA-NEC` vid behov; `libfontconfig1` och `libicu` krävs (finns redan i skrivbordsdistributioner).
- **macOS**: programmet är inte signerat av Apple. Efter uppackning, i Terminal: `xattr -dr com.apple.quarantine ~/YA-NEC` (den uppackade mappen), sedan `~/YA-NEC/YA-NEC`.

## Automatisk uppdatering

Programmet kontrollerar 10 sekunder efter start och därefter var tredje minut om det finns en ny version här. Finns det en, laddar det ner den och verifierar dess SHA-256-kontrollsumma och, från och med 1.7.2, **YA-NEC-signaturen** (ECDSA P-256): utan signatur, eller med fel signatur, installeras ingenting. Den nya versionen startar vid omstarten, som programmet gör av sig självt och öppnar modellen igen; den föregående versionen sparas i `data/aggiornamenti/precedente-<version>`, inställningar och modeller rörs inte. Funktionen kan stängas av under **Inställningar > Uppdatering**.

**Undantag: Debian/Ubuntu-paket (.deb) och Fedora/openSUSE-paket (.rpm).** När de finns kommer de att installeras i systemmappar med administratörsrättigheter, så programmet kan (och får) inte ändra sig självt: de uppdateras med pakethanteraren. I de paketen är automatisk uppdatering avstängd, och Inställningar säger det.

## Bygga från källkod

.NET 8 SDK krävs. Windows: `compila.bat` (programmet i `build\win-x64`), `compila.bat /distribuzione` för den fristående versionen, `compila_win7.bat` för Windows 7. Linux och macOS: `./compila.sh`. Detaljer i [LEGGIMI.txt](LEGGIMI.txt) (på italienska).

## Tack och licens

**GPL-3.0-or-later** ([LICENSE](LICENSE), [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)), liksom nec2c och xnec2c som motorn härstammar från. YA-NEC finns tack vare arbetet av radioamatörkollegor och forskare: hela listan finns i [CREDITI.txt](CREDITI.txt) och i fliken **Tack**. Tack till Luis IV3PRK för de fria publikationerna på hans webbplats. Namnet "YA-NEC", logotypen och signaturen IC8TEM är inte licensierade för kommersiellt bruk, och modifierade versioner måste distribueras under ett annat namn: ytterligare villkor (GPL avsnitt 7) i [TERMINI-AGGIUNTIVI.txt](TERMINI-AGGIUNTIVI.txt).

## Kontakt

ic8tem@gmail.com · [QRZ](https://www.qrz.com/db/ic8tem) · [Facebookgrupp](https://www.facebook.com/groups/1675310160982493) · donationer: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)
