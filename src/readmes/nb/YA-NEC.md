<!-- src: 403c441b1598 -->
[Italiano](README.md) · **English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# YA-NEC

**NEC-2-simulator for trådantenner** for Windows, Linux og macOS (C#, .NET 8, Avalonia).
Av Costantino Cerrotta **IC8TEM**.

> *Historien om dette programmet skrives av deg: med dine prosjekter, dine ideer, din oppfinnsomhet, dine oppdagelser og dine vissheter.*

Beregningsmotoren er en C#-oversettelse av **nec2c** (NEC-2 fra Lawrence Livermore National Laboratory), kontrollert mot nec2c og EZNEC ved hver utgivelse. Den åpner modeller i **NEC (.nec)**, **MMANA (.maa)**, **AutoEZ (.weq)**, **EZNEC (.ez)**, **K6STI YO/AO (.yag, .ant)** og sitt eget **.yanec**-format.

Funksjoner: impedans, SWR, forsterkning, 2D- og 3D-strålingsdiagram, frekvenssveip og Smith-diagram; Leeson-korreksjon for teleskoprør (trinnvis diameter), som i EZNEC; jord (perfekt, refleksjonskoeffisient, Sommerfeld, radialnett); variabler, formler og optimalisering; mer enn 40 kalkulatorer (DL6WU lang Yagi, Quagi, LPDA, Moxon, hexbeam, flerbåndsdipoler og -Yagier, four-square, vertikaler, parabler og matere, elementholdere og mer); mottakerantenner og RDF; støy, G/T og stabling; koaksdiagram, tilpasningslinjer og balun-er; kontroll av inndata. Hvert beregningsvalg og hver avkrysningsboks er forklart i [manualen](doc/Manuale_d_uso.pdf), som også finnes inne i programmet (fanen Manual). Mer i [Wikien](https://github.com/ic8tem/YA-NEC/wiki).

**Språk:** grensesnittet finnes på 37 språk (menyen Language, øverst til høyre); Wikien også. Manualen er på italiensk.

## Skjermbilder

<table><tr><td width="50%" align="center"><a href="docs/screenshots/struttura-3d.png"><img src="docs/screenshots/struttura-3d.png" alt="3D-struktur med strømmer og lobe"></a><br><sub>3D-struktur med strømmer og lobe</sub></td><td width="50%" align="center"><a href="docs/screenshots/terreno-reale.png"><img src="docs/screenshots/terreno-reale.png" alt="Reelt terreng i HFTA-stil på DEM-profilen"></a><br><sub>Reelt terreng i HFTA-stil på DEM-profilen</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/ricezione-rdf.png"><img src="docs/screenshots/ricezione-rdf.png" alt="Mottak: RDF, DMF og støy"></a><br><sub>Mottak: RDF, DMF og støy</sub></td><td width="50%" align="center"><a href="docs/screenshots/tolleranze.png"><img src="docs/screenshots/tolleranze.png" alt="Byggetoleranser (Monte Carlo)"></a><br><sub>Byggetoleranser (Monte Carlo)</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/cavo-balun.png"><img src="docs/screenshots/cavo-balun.png" alt="Kabel og balun: common mode-strøm"></a><br><sub>Kabel og balun: common mode-strøm</sub></td><td width="50%" align="center"><a href="docs/screenshots/yagi-incrociate.png"><img src="docs/screenshots/yagi-incrociate.png" alt="Kryssede Yagier: RHCP, LHCP, aksialforhold"></a><br><sub>Kryssede Yagier: RHCP, LHCP, aksialforhold</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/vento.png"><img src="docs/screenshots/vento.png" alt="Mekaniske beregninger: vind (NTC 2018)"></a><br><sub>Mekaniske beregninger: vind (NTC 2018)</sub></td><td width="50%" align="center"><a href="docs/screenshots/divisori.png"><img src="docs/screenshots/divisori.png" alt="Effektdelere og faselinjer"></a><br><sub>Effektdelere og faselinjer</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/carichi-hf.png"><img src="docs/screenshots/carichi-hf.png" alt="HF-laster: traps og spoler"></a><br><sub>HF-laster: traps og spoler</sub></td><td width="50%" align="center"><a href="docs/screenshots/smith.png"><img src="docs/screenshots/smith.png" alt="Smith-diagram"></a><br><sub>Smith-diagram</sub></td></tr></table>

## Nytt i 1.7

- **Nye kalkulatorer**: 2-3 elements HF-Yagi med trimmeveiledning, sammenflettet tobånds-Yagi, flerbånds vertikal med traps, invertert L / T for 160 m, half-sloper på masten, bredbåndsdipol, flerbåndsdipol med releer, lineær belastning, tråd resonant på harmoniske, gamma match og stubbtilpasning med Smith-diagram.
- **Flerbånds quad** med linjene for de umatede båndene og avkoblingslinjer; **magnetisk loop** rektangulær, med vindinger i parallell, med transformator og L-nettverk; **Trådantenner** med trådmateriale og FT-82-43.
- **Stabling** med effektivt areal; **SWR** som viser på hvilken side R ligger; **Reelt terreng** med utstrålingsvinkler mot en lokator; virkningsgrad i kalkulatorer med spoler og traps; ny fane **Tips**.
- **1.7.1**: klikkbare høyder i 3D-strukturen; i Diagrammer endres avstanden i en stabel direkte.
- **1.7.2 (sikkerhet)**: den automatiske oppdateringen installerer bare pakker signert av YA-NEC; filer laget med vilje lukker ikke lenger programmet.

Nyheter i tidligere versjoner (1.1 til 1.6) finnes i [utgivelsesnotatene](https://github.com/ic8tem/YA-NEC/releases), i [Wikien](https://github.com/ic8tem/YA-NEC/wiki) og i manualen.

## Nedlasting

Fra siden **[Releases](https://github.com/ic8tem/YA-NEC/releases)** laster du ned zip-filen for din plattform, pakker den ut i en **skrivbar mappe** (for eksempel `C:\YA-NEC` eller `~/YA-NEC`) og starter `YA-NEC.exe` (Linux og macOS: `YA-NEC`). Ingen installasjon av .NET er nødvendig. Innstillinger og data blir liggende i mappen `data` ved siden av programmet: ingen AppData, ikke noe register.

| System | Pakke |
|---|---|
| Windows 10/11 64-bit | `YA-NEC-<version>-windows-x64-portatile.zip` |
| Windows 10/11 32-bit | `YA-NEC-<version>-windows-x86-portatile.zip` |
| Windows på ARM (Snapdragon) | `YA-NEC-<version>-windows-arm64-portatile.zip` |
| Windows 7 SP1, 8, 8.1 (.NET 6) | `YA-NEC-<version>-windows7-x64-portatile.zip`, `-windows7-x86-portatile.zip` (oppdateringene KB2533623 og KB2999226 kreves) |
| Linux x86_64 | `YA-NEC-<version>-linux-x64.tar.gz` |
| Linux ARM64 (Raspberry Pi OS 64-bit, andre aarch64) | `YA-NEC-<version>-linux-arm64.tar.gz` |
| Linux ARM 32-bit (Raspberry Pi OS 32-bit, armv7l) | `YA-NEC-<version>-linux-armv7l.tar.gz` |
| Alpine og andre musl-Linux | `YA-NEC-<version>-alpine-x64.tar.gz`, `-alpine-arm64.tar.gz` |
| macOS Apple Silicon (M1-M4) | `YA-NEC-<version>-mac-apple-silicon-app.zip` |
| macOS Intel | `YA-NEC-<version>-mac-intel-app.zip` |

Hver zip-fil leveres med sin `.sha256`-sjekksum.

- **Linux**: etter utpakking, `chmod +x YA-NEC` ved behov; `libfontconfig1` og `libicu` kreves (finnes allerede i skrivebordsdistribusjoner).
- **macOS**: programmet er ikke signert av Apple. Etter utpakking, i Terminal: `xattr -dr com.apple.quarantine ~/YA-NEC` (den utpakkede mappen), deretter `~/YA-NEC/YA-NEC`.

## Automatisk oppdatering

Programmet sjekker her etter en ny versjon 10 sekunder etter oppstart og deretter hvert 3. minutt. Finnes det en, lastes den ned og SHA-256-sjekksummen kontrolleres, og fra 1.7.2 også **YA-NEC-signaturen** (ECDSA P-256): uten signatur, eller med feil signatur, installeres ingenting. Den nye versjonen starter ved omstarten, som programmet gjør selv, og åpner modellen igjen; den forrige beholdes i `data/aggiornamenti/precedente-<version>`, innstillinger og modeller røres ikke. Funksjonen kan slås av i **Innstillinger > Oppdatering**.

**Unntak: Debian/Ubuntu- (.deb) og Fedora/openSUSE-pakker (.rpm).** Når de blir tilgjengelige, installeres de i systemmapper med administratorrettigheter, så programmet kan ikke (og skal ikke) endre seg selv: de oppdateres med pakkebehandleren. I disse pakkene er automatisk oppdatering slått av, og Innstillinger sier fra om det.

## Bygging fra kildekode

.NET 8 SDK kreves. Windows: `compila.bat` (programmet i `build\win-x64`), `compila.bat /distribuzione` for den selvstendige versjonen, `compila_win7.bat` for Windows 7. Linux og macOS: `./compila.sh`. Detaljer i [LEGGIMI.txt](LEGGIMI.txt) (italiensk).

## Takk og lisens

**GPL-3.0-or-later** ([LICENSE](LICENSE), [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)), som nec2c og xnec2c som motoren er avledet fra. YA-NEC finnes takket være arbeidet til andre radioamatører og forskere: hele listen står i [CREDITI.txt](CREDITI.txt) og i fanen **Credits**. Takk til Luis IV3PRK for de gratis publikasjonene på nettstedet hans. Navnet «YA-NEC», logoen og IC8TEM-signaturen er ikke lisensiert for kommersiell bruk, og endrede versjoner må distribueres under et annet navn: tilleggsvilkår (GPL seksjon 7) i [TERMINI-AGGIUNTIVI.txt](TERMINI-AGGIUNTIVI.txt).

## Kontakt

ic8tem@gmail.com · [QRZ](https://www.qrz.com/db/ic8tem) · [Facebook-gruppe](https://www.facebook.com/groups/1675310160982493) · donasjoner: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)
