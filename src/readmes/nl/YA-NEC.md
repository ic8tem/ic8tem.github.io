<!-- src: 403c441b1598 -->
[Italiano](README.md) · **English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# YA-NEC

**NEC-2-simulator voor draadantennes** voor Windows, Linux en macOS (C#, .NET 8, Avalonia).
Door Costantino Cerrotta **IC8TEM**.

> *Het verhaal van dit programma schrijft u zelf: met uw projecten, uw ideeën, uw vindingrijkheid, uw ontdekkingen en uw zekerheden.*

De rekenkern is een C#-vertaling van **nec2c** (de NEC-2 van het Lawrence Livermore National Laboratory) en wordt bij elke release gecontroleerd tegen nec2c en EZNEC. Het programma opent modellen in **NEC (.nec)**, **MMANA (.maa)**, **AutoEZ (.weq)**, **EZNEC (.ez)**, **K6STI YO/AO (.yag, .ant)** en het eigen **.yanec**-formaat.

Functies: impedantie, SWR, gain, 2D- en 3D-stralingsdiagrammen, frequentiesweep en Smith-kaart; Leeson-correctie voor telescopische buizen (getrapte diameters), zoals in EZNEC; grondtypen (perfect, reflectiecoëfficiënt, Sommerfeld, radialenscherm); variabelen, formules en optimizer; meer dan 40 rekenmodules (lange DL6WU-Yagi, Quagi, LPDA, Moxon, hexbeam, multiband-dipolen en -Yagi's, four-square, verticals, schotels en feeds, elementhouders en meer); ontvangstantennes en RDF; ruis, G/T en stacking; coaxkaart, aanpassingslijnen en baluns; controle van de invoergegevens. Elke rekenkeuze en elk selectievakje wordt uitgelegd in de [handleiding](doc/Manuale_d_uso.pdf), die ook in het programma zelf beschikbaar is (tabblad Handleiding). Meer in de [Wiki](https://github.com/ic8tem/YA-NEC/wiki).

**Taal:** de interface is beschikbaar in 37 talen (menu Taal, rechtsboven); de Wiki ook. De handleiding is in het Italiaans.

## Schermafbeeldingen

<table><tr><td width="50%" align="center"><a href="docs/screenshots/struttura-3d.png"><img src="docs/screenshots/struttura-3d.png" alt="3D-structuur met stromen en lob"></a><br><sub>3D-structuur met stromen en lob</sub></td><td width="50%" align="center"><a href="docs/screenshots/terreno-reale.png"><img src="docs/screenshots/terreno-reale.png" alt="Echt terrein in HFTA-stijl op het DEM-profiel"></a><br><sub>Echt terrein in HFTA-stijl op het DEM-profiel</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/ricezione-rdf.png"><img src="docs/screenshots/ricezione-rdf.png" alt="Ontvangst: RDF, DMF en ruis"></a><br><sub>Ontvangst: RDF, DMF en ruis</sub></td><td width="50%" align="center"><a href="docs/screenshots/tolleranze.png"><img src="docs/screenshots/tolleranze.png" alt="Bouwtoleranties (Monte Carlo)"></a><br><sub>Bouwtoleranties (Monte Carlo)</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/cavo-balun.png"><img src="docs/screenshots/cavo-balun.png" alt="Kabel en balun: common-mode-stroom"></a><br><sub>Kabel en balun: common-mode-stroom</sub></td><td width="50%" align="center"><a href="docs/screenshots/yagi-incrociate.png"><img src="docs/screenshots/yagi-incrociate.png" alt="Gekruiste Yagi's: RHCP, LHCP, axiale verhouding"></a><br><sub>Gekruiste Yagi's: RHCP, LHCP, axiale verhouding</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/vento.png"><img src="docs/screenshots/vento.png" alt="Mechanische berekeningen: wind (NTC 2018)"></a><br><sub>Mechanische berekeningen: wind (NTC 2018)</sub></td><td width="50%" align="center"><a href="docs/screenshots/divisori.png"><img src="docs/screenshots/divisori.png" alt="Vermogensdelers en fasekabels"></a><br><sub>Vermogensdelers en fasekabels</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/carichi-hf.png"><img src="docs/screenshots/carichi-hf.png" alt="HF-belastingen: traps en spoelen"></a><br><sub>HF-belastingen: traps en spoelen</sub></td><td width="50%" align="center"><a href="docs/screenshots/smith.png"><img src="docs/screenshots/smith.png" alt="Smith-kaart"></a><br><sub>Smith-kaart</sub></td></tr></table>

## Nieuw in 1.7

- **Nieuwe rekenmodules**: HF-Yagi met 2-3 elementen met afstemhandleiding, interlaced dualband-Yagi, multiband-vertical met traps, inverted L / T voor 160 m, half-sloper aan de mast, breedbanddipool, multiband-dipool met relais, lineaire belasting, draad resonant op harmonischen, gamma match en stub-aanpassing met de Smith-kaart.
- **Multiband-quad** met de lijnen van de niet-gevoede banden en ontkoppellijnen; **magnetische loop** rechthoekig, met parallelle windingen, met transformator en L-netwerk; **Draadantennes** met draadmateriaal en FT-82-43.
- **Stack** met het effectieve oppervlak; **SWR** dat toont aan welke kant R ligt; **Echt terrein** met afstraalhoeken richting een locator; rendement in de rekenmodules met spoelen en traps; nieuw tabblad **Tips**.
- **1.7.1**: aanklikbare hoogtes in de 3D-structuur; in Diagrammen verandert de afstand van een stack live.
- **1.7.2 (beveiliging)**: de automatische update installeert alleen pakketten die door YA-NEC zijn ondertekend; opzettelijk gemanipuleerde bestanden laten het programma niet meer afsluiten.

Wat er nieuw was in eerdere versies (1.1 tot 1.6) staat in de [release notes](https://github.com/ic8tem/YA-NEC/releases), in de [Wiki](https://github.com/ic8tem/YA-NEC/wiki) en in de handleiding.

## Download

Download op de pagina **[Releases](https://github.com/ic8tem/YA-NEC/releases)** de zip voor uw platform, pak hem uit in een **map met schrijfrechten** (bijvoorbeeld `C:\YA-NEC` of `~/YA-NEC`) en start `YA-NEC.exe` (Linux en macOS: `YA-NEC`). Er hoeft geen .NET geïnstalleerd te worden. Instellingen en gegevens blijven in de map `data` naast het programma: geen AppData, geen register.

| Systeem | Pakket |
|---|---|
| Windows 10/11 64-bit | `YA-NEC-<version>-windows-x64-portatile.zip` |
| Windows 10/11 32-bit | `YA-NEC-<version>-windows-x86-portatile.zip` |
| Windows on ARM (Snapdragon) | `YA-NEC-<version>-windows-arm64-portatile.zip` |
| Windows 7 SP1, 8, 8.1 (.NET 6) | `YA-NEC-<version>-windows7-x64-portatile.zip`, `-windows7-x86-portatile.zip` (updates KB2533623 en KB2999226 vereist) |
| Linux x86_64 | `YA-NEC-<version>-linux-x64.tar.gz` |
| Linux ARM64 (Raspberry Pi OS 64-bit, andere aarch64) | `YA-NEC-<version>-linux-arm64.tar.gz` |
| Linux ARM 32-bit (Raspberry Pi OS 32-bit, armv7l) | `YA-NEC-<version>-linux-armv7l.tar.gz` |
| Alpine en andere musl-Linux | `YA-NEC-<version>-alpine-x64.tar.gz`, `-alpine-arm64.tar.gz` |
| macOS Apple Silicon (M1-M4) | `YA-NEC-<version>-mac-apple-silicon-app.zip` |
| macOS Intel | `YA-NEC-<version>-mac-intel-app.zip` |

Bij elke zip hoort een `.sha256`-controlesom.

- **Linux**: na het uitpakken zo nodig `chmod +x YA-NEC`; `libfontconfig1` en `libicu` zijn vereist (al aanwezig op desktopdistributies).
- **macOS**: het programma is niet door Apple ondertekend. Na het uitpakken in Terminal: `xattr -dr com.apple.quarantine ~/YA-NEC` (de uitgepakte map), daarna `~/YA-NEC/YA-NEC`.

## Automatische update

Het programma controleert 10 seconden na het opstarten en daarna elke 3 minuten of hier een nieuwe versie staat. Is dat zo, dan downloadt het die en controleert het de SHA-256-controlesom en, vanaf 1.7.2, de **YA-NEC-handtekening** (ECDSA P-256): zonder handtekening, of met een verkeerde, wordt niets geïnstalleerd. De nieuwe versie start bij de herstart, die het programma zelf uitvoert en waarbij het model opnieuw wordt geopend; de vorige versie wordt bewaard in `data/aggiornamenti/precedente-<version>`, instellingen en modellen blijven onaangeroerd. De functie kan worden uitgeschakeld in **Instellingen > Update**.

**Uitzondering: Debian/Ubuntu (.deb)- en Fedora/openSUSE (.rpm)-pakketten.** Wanneer ze beschikbaar zijn, installeren ze in systeemmappen met beheerdersrechten, dus het programma kan (en mag) zichzelf niet wijzigen: ze worden bijgewerkt met de pakketbeheerder. In die pakketten staat de automatische update uit, en Instellingen vermeldt dat.

## Compileren vanuit de broncode

.NET 8 SDK vereist. Windows: `compila.bat` (programma in `build\win-x64`), `compila.bat /distribuzione` voor de self-contained versie, `compila_win7.bat` voor Windows 7. Linux en macOS: `./compila.sh`. Details in [LEGGIMI.txt](LEGGIMI.txt) (Italiaans).

## Dankbetuigingen en licentie

**GPL-3.0-or-later** ([LICENSE](LICENSE), [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)), net als nec2c en xnec2c waarvan de rekenkern is afgeleid. YA-NEC bestaat dankzij het werk van mede-zendamateurs en onderzoekers: de volledige lijst staat in [CREDITI.txt](CREDITI.txt) en in het tabblad **Dankbetuigingen**. Dank aan Luis IV3PRK voor de gratis publicaties op zijn website. De naam "YA-NEC", het logo en de IC8TEM-signatuur zijn niet in licentie gegeven voor commercieel gebruik, en gewijzigde versies moeten onder een andere naam worden verspreid: aanvullende voorwaarden (GPL sectie 7) in [TERMINI-AGGIUNTIVI.txt](TERMINI-AGGIUNTIVI.txt).

## Contact

ic8tem@gmail.com · [QRZ](https://www.qrz.com/db/ic8tem) · [Facebookgroep](https://www.facebook.com/groups/1675310160982493) · donaties: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)
