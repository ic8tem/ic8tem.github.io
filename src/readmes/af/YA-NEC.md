<!-- src: 403c441b1598 -->
[Italiano](README.md) · **English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# YA-NEC

**NEC-2-simulator vir draadantennes** vir Windows, Linux en macOS (C#, .NET 8, Avalonia).
Deur Costantino Cerrotta **IC8TEM**.

> *Die verhaal van hierdie program sal deur jou geskryf word: met jou projekte, jou idees, jou vindingrykheid, jou ontdekkings en jou sekerhede.*

Die enjin is 'n C#-vertaling van **nec2c** (die NEC-2 van Lawrence Livermore National Laboratory), wat by elke vrystelling teen nec2c en EZNEC nagegaan word. Dit maak **NEC (.nec)**-, **MMANA (.maa)**-, **AutoEZ (.weq)**-, **EZNEC (.ez)**- en **K6STI YO/AO (.yag, .ant)**-modelle oop, asook sy eie **.yanec**-formaat.

Funksies: impedansie, SWR, wins, 2D- en 3D-stralingspatrone, frekwensiesweep en Smith-kaart; Leeson-korreksie vir teleskopiese buise (met getrapte deursnee), soos in EZNEC; grond (perfek, refleksiekoëffisiënt, Sommerfeld, radiale skerm); veranderlikes, formules en optimeerder; meer as 40 sakrekenaars (DL6WU lang Yagi, Quagi, LPDA, Moxon, hexbeam, multiband-dipole en -Yagi's, four-square, vertikale antennes, skottels en voere, elementhouers en meer); ontvangsantennes en RDF; ruis, G/T en stapeling; koaksiaalkabelkaart, aanpassingslyne en baluns; kontrole van insetdata. Elke berekeningskeuse en elke merkblokkie word in die [handleiding](doc/Manuale_d_uso.pdf) verduidelik, wat ook in die program beskikbaar is (oortjie Handleiding). Meer in die [Wiki](https://github.com/ic8tem/YA-NEC/wiki).

**Taal:** die koppelvlak is in 37 tale beskikbaar (Taal-kieslys, regs bo); die Wiki ook. Die handleiding is in Italiaans.

## Skermkiekies

<table><tr><td width="50%" align="center"><a href="docs/screenshots/struttura-3d.png"><img src="docs/screenshots/struttura-3d.png" alt="3D-struktuur met strome en lob"></a><br><sub>3D-struktuur met strome en lob</sub></td><td width="50%" align="center"><a href="docs/screenshots/terreno-reale.png"><img src="docs/screenshots/terreno-reale.png" alt="Werklike terrein in HFTA-styl op die DEM-profiel"></a><br><sub>Werklike terrein in HFTA-styl op die DEM-profiel</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/ricezione-rdf.png"><img src="docs/screenshots/ricezione-rdf.png" alt="Ontvangs: RDF, DMF en ruis"></a><br><sub>Ontvangs: RDF, DMF en ruis</sub></td><td width="50%" align="center"><a href="docs/screenshots/tolleranze.png"><img src="docs/screenshots/tolleranze.png" alt="Boutoleransies (Monte Carlo)"></a><br><sub>Boutoleransies (Monte Carlo)</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/cavo-balun.png"><img src="docs/screenshots/cavo-balun.png" alt="Kabel en balun: gemeenskaplike-modus-stroom"></a><br><sub>Kabel en balun: gemeenskaplike-modus-stroom</sub></td><td width="50%" align="center"><a href="docs/screenshots/yagi-incrociate.png"><img src="docs/screenshots/yagi-incrociate.png" alt="Gekruiste Yagi's: RHCP, LHCP, aksiale verhouding"></a><br><sub>Gekruiste Yagi's: RHCP, LHCP, aksiale verhouding</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/vento.png"><img src="docs/screenshots/vento.png" alt="Meganiese berekeninge: wind (NTC 2018)"></a><br><sub>Meganiese berekeninge: wind (NTC 2018)</sub></td><td width="50%" align="center"><a href="docs/screenshots/divisori.png"><img src="docs/screenshots/divisori.png" alt="Kragverdelers en fasering-lyne"></a><br><sub>Kragverdelers en fasering-lyne</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/carichi-hf.png"><img src="docs/screenshots/carichi-hf.png" alt="HF-ladings: traps en spoele"></a><br><sub>HF-ladings: traps en spoele</sub></td><td width="50%" align="center"><a href="docs/screenshots/smith.png"><img src="docs/screenshots/smith.png" alt="Smith-kaart"></a><br><sub>Smith-kaart</sub></td></tr></table>

## Nuut in 1.7

- **Nuwe sakrekenaars**: HF-Yagi met 2-3 elemente met 'n instelgids, ineengevlegte dubbelband-Yagi, multiband-vertikaal met traps, omgekeerde L / T vir 160 m, half-sloper aan die toring, breëband-dipool, multiband-dipool met relais, lineêre belasting, draad resonant op harmonieke, gamma match en stub-aanpassing met die Smith-kaart.
- **Multiband-quad** met die lyne van die ongevoerde bande en ontkoppelingslyne; **magnetiese lus** reghoekig, met windings in parallel, met transformator en L-netwerk; **Draadantennes** met draadmateriaal en FT-82-43.
- **Stapeling** met die effektiewe oppervlakte; **SWR** wat wys aan watter kant R lê; **Werklike terrein** met opstraalhoeke na 'n lokator; doeltreffendheid in sakrekenaars met spoele en traps; nuwe **Wenke**-oortjie.
- **1.7.1**: klikbare hoogtes in die 3D-struktuur; in Stralingspatrone verander die spasiëring van 'n stapeling regstreeks.
- **1.7.2 (sekuriteit)**: die outomatiese opdatering installeer slegs pakkette wat deur YA-NEC onderteken is; doelbewus voorbereide lêers laat die program nie meer sluit nie.

Wat nuut was in vroeër weergawes (1.1 tot 1.6) is in die [vrystellingsnotas](https://github.com/ic8tem/YA-NEC/releases), in die [Wiki](https://github.com/ic8tem/YA-NEC/wiki) en in die handleiding.

## Aflaai

Laai op die **[Releases](https://github.com/ic8tem/YA-NEC/releases)**-bladsy die zip vir jou platform af, pak dit uit in 'n **skryfbare gids** (byvoorbeeld `C:\YA-NEC` of `~/YA-NEC`) en begin `YA-NEC.exe` (Linux en macOS: `YA-NEC`). Geen .NET-installasie is nodig nie. Instellings en data bly in die `data`-gids langs die program: geen AppData, geen register nie.

| Stelsel | Pakket |
|---|---|
| Windows 10/11 64-bis | `YA-NEC-<version>-windows-x64-portatile.zip` |
| Windows 10/11 32-bis | `YA-NEC-<version>-windows-x86-portatile.zip` |
| Windows op ARM (Snapdragon) | `YA-NEC-<version>-windows-arm64-portatile.zip` |
| Windows 7 SP1, 8, 8.1 (.NET 6) | `YA-NEC-<version>-windows7-x64-portatile.zip`, `-windows7-x86-portatile.zip` (opdaterings KB2533623 en KB2999226 vereis) |
| Linux x86_64 | `YA-NEC-<version>-linux-x64.tar.gz` |
| Linux ARM64 (Raspberry Pi OS 64-bis, ander aarch64) | `YA-NEC-<version>-linux-arm64.tar.gz` |
| Linux ARM 32-bis (Raspberry Pi OS 32-bis, armv7l) | `YA-NEC-<version>-linux-armv7l.tar.gz` |
| Alpine en ander musl-Linux | `YA-NEC-<version>-alpine-x64.tar.gz`, `-alpine-arm64.tar.gz` |
| macOS Apple Silicon (M1-M4) | `YA-NEC-<version>-mac-apple-silicon-app.zip` |
| macOS Intel | `YA-NEC-<version>-mac-intel-app.zip` |

Elke zip kom met sy `.sha256`-kontrolesom.

- **Linux**: na uitpak, `chmod +x YA-NEC` indien nodig; `libfontconfig1` en `libicu` word vereis (reeds teenwoordig op werkskermdistribusies).
- **macOS**: die program is nie deur Apple onderteken nie. Na uitpak, in Terminal: `xattr -dr com.apple.quarantine ~/YA-NEC` (die uitgepakte gids), dan `~/YA-NEC/YA-NEC`.

## Outomatiese opdatering

Die program kyk 10 sekondes na opstart en daarna elke 3 minute hier vir 'n nuwe weergawe. As daar een is, laai dit dit af en verifieer sy SHA-256-kontrolesom en, vanaf 1.7.2, die **YA-NEC-handtekening** (ECDSA P-256): sonder 'n handtekening, of met 'n verkeerde een, word niks geïnstalleer nie. Die nuwe weergawe begin by die herbegin, wat die program self doen en die model weer oopmaak; die vorige weergawe word in `data/aggiornamenti/precedente-<version>` bewaar, instellings en modelle word nie aangeraak nie. Dit kan afgeskakel word in **Instellings > Opdatering**.

**Uitsondering: Debian/Ubuntu (.deb)- en Fedora/openSUSE (.rpm)-pakkette.** Wanneer beskikbaar, sal hulle met administrateurregte in stelselgidse installeer, so die program kan (en mag) homself nie verander nie: hulle sal met die pakketbestuurder opgedateer word. In daardie pakkette is outomatiese opdatering af, en Instellings sê so.

## Bou vanaf bronkode

.NET 8 SDK vereis. Windows: `compila.bat` (program in `build\win-x64`), `compila.bat /distribuzione` vir die selfstandige weergawe, `compila_win7.bat` vir Windows 7. Linux en macOS: `./compila.sh`. Besonderhede in [LEGGIMI.txt](LEGGIMI.txt) (Italiaans).

## Erkennings en lisensie

**GPL-3.0-or-later** ([LICENSE](LICENSE), [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)), soos nec2c en xnec2c waarvan die enjin afgelei is. YA-NEC bestaan danksy die werk van mede-radioamateurs en navorsers: die volledige lys is in [CREDITI.txt](CREDITI.txt) en in die **Erkennings**-oortjie. Dank aan Luis IV3PRK vir die gratis publikasies op sy webwerf. Die naam "YA-NEC", die logo en die IC8TEM-handtekening is nie vir kommersiële gebruik gelisensieer nie, en gewysigde weergawes moet onder 'n ander naam versprei word: bykomende bepalings (GPL-artikel 7) in [TERMINI-AGGIUNTIVI.txt](TERMINI-AGGIUNTIVI.txt).

## Kontak

ic8tem@gmail.com · [QRZ](https://www.qrz.com/db/ic8tem) · [Facebook-groep](https://www.facebook.com/groups/1675310160982493) · donasies: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)
