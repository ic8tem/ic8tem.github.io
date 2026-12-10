<!-- src: 403c441b1598 -->
[Italiano](README.md) · **English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# YA-NEC

**Simulator ng wire antenna batay sa NEC-2** para sa Windows, Linux at macOS (C#, .NET 8, Avalonia).
Gawa ni Costantino Cerrotta **IC8TEM**.

> *Ang kuwento ng programang ito ay isusulat ninyo: sa inyong mga proyekto, inyong mga ideya, inyong talino, inyong mga natuklasan at inyong mga katiyakan.*

Ang engine ay isang pagsasalin sa C# ng **nec2c** (ang NEC-2 ng Lawrence Livermore National Laboratory), na sinusuri sa bawat release laban sa nec2c at EZNEC. Nagbubukas ito ng mga model na **NEC (.nec)**, **MMANA (.maa)**, **AutoEZ (.weq)**, **EZNEC (.ez)**, **K6STI YO/AO (.yag, .ant)** at ng sarili nitong format na **.yanec**.

Mga tampok: impedance, SWR, gain, 2D at 3D na pattern, frequency sweep at Smith chart; Leeson correction para sa teleskopikong tubo (pababang diameter), gaya sa EZNEC; mga ground (perfect, reflection coefficient, Sommerfeld, radial screen); mga variable, formula at optimizer; mahigit 40 calculator (DL6WU long Yagi, Quagi, LPDA, Moxon, hexbeam, multiband na dipole at Yagi, four-square, vertical, dish at feed, bracket ng element at iba pa); mga receiving antenna at RDF; noise, G/T at stacking; coax chart, matching line at balun; pagsusuri ng input data. Bawat pagpili sa kalkulasyon at bawat checkbox ay ipinaliliwanag sa [manwal](doc/Manuale_d_uso.pdf), na makikita rin sa loob ng programa (tab na Manual). Higit pa sa [Wiki](https://github.com/ic8tem/YA-NEC/wiki).

**Wika:** ang interface ay available sa 37 wika (menu na Language, kanang itaas); pati ang Wiki. Ang manwal ay nasa Italyano.

## Mga screenshot

<table><tr><td width="50%" align="center"><a href="docs/screenshots/struttura-3d.png"><img src="docs/screenshots/struttura-3d.png" alt="3D na istruktura na may mga current at lobe"></a><br><sub>3D na istruktura na may mga current at lobe</sub></td><td width="50%" align="center"><a href="docs/screenshots/terreno-reale.png"><img src="docs/screenshots/terreno-reale.png" alt="Totoong terrain na istilong HFTA sa DEM profile"></a><br><sub>Totoong terrain na istilong HFTA sa DEM profile</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/ricezione-rdf.png"><img src="docs/screenshots/ricezione-rdf.png" alt="Pagtanggap: RDF, DMF at noise"></a><br><sub>Pagtanggap: RDF, DMF at noise</sub></td><td width="50%" align="center"><a href="docs/screenshots/tolleranze.png"><img src="docs/screenshots/tolleranze.png" alt="Mga tolerance sa paggawa (Monte Carlo)"></a><br><sub>Mga tolerance sa paggawa (Monte Carlo)</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/cavo-balun.png"><img src="docs/screenshots/cavo-balun.png" alt="Kable at balun: common-mode current"></a><br><sub>Kable at balun: common-mode current</sub></td><td width="50%" align="center"><a href="docs/screenshots/yagi-incrociate.png"><img src="docs/screenshots/yagi-incrociate.png" alt="Crossed Yagi: RHCP, LHCP, axial ratio"></a><br><sub>Crossed Yagi: RHCP, LHCP, axial ratio</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/vento.png"><img src="docs/screenshots/vento.png" alt="Mekanikal na kalkulasyon: hangin (NTC 2018)"></a><br><sub>Mekanikal na kalkulasyon: hangin (NTC 2018)</sub></td><td width="50%" align="center"><a href="docs/screenshots/divisori.png"><img src="docs/screenshots/divisori.png" alt="Mga power divider at phasing line"></a><br><sub>Mga power divider at phasing line</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/carichi-hf.png"><img src="docs/screenshots/carichi-hf.png" alt="Mga HF load: trap at coil"></a><br><sub>Mga HF load: trap at coil</sub></td><td width="50%" align="center"><a href="docs/screenshots/smith.png"><img src="docs/screenshots/smith.png" alt="Smith chart"></a><br><sub>Smith chart</sub></td></tr></table>

## Ano ang bago sa 1.7

- **Mga bagong calculator**: HF Yagi na 2-3 element na may gabay sa pag-tune, interlaced na dual-band Yagi, multiband vertical na may trap, inverted L / T para sa 160 m, half-sloper sa tore, broadband dipole, multiband dipole na may relay, linear loading, wire na resonant sa mga harmonic, gamma match at stub matching gamit ang Smith chart.
- **Multiband quad** na may mga linya ng mga band na hindi pinapakain at mga decoupling line; **magnetic loop** na parihaba, may mga ikot na naka-parallel, may transformer at L network; **Wire antenna** na may materyal ng wire at FT-82-43.
- **Stack** na may effective area; **SWR** na nagpapakita kung saang panig naroon ang R; **Totoong terrain** na may mga take-off angle patungo sa isang locator; efficiency sa mga calculator na may coil at trap; bagong tab na **Mga Tip**.
- **1.7.1**: naki-click na mga taas sa 3D na istruktura; sa Patterns, nagbabago nang live ang spacing ng isang stack.
- **1.7.2 (seguridad)**: ang awtomatikong update ay nag-i-install lamang ng mga package na pinirmahan ng YA-NEC; ang mga file na sadyang inihanda ay hindi na nagsasara sa programa.

Ang mga bago sa mga naunang bersyon (1.1 hanggang 1.6) ay nasa [release notes](https://github.com/ic8tem/YA-NEC/releases), sa [Wiki](https://github.com/ic8tem/YA-NEC/wiki) at sa manwal.

## Download

Mula sa pahinang **[Releases](https://github.com/ic8tem/YA-NEC/releases)** i-download ang zip para sa inyong platform, i-extract ito sa isang **folder na maaaring sulatan** (halimbawa `C:\YA-NEC` o `~/YA-NEC`) at patakbuhin ang `YA-NEC.exe` (Linux at macOS: `YA-NEC`). Hindi kailangang mag-install ng .NET. Ang mga setting at data ay nananatili sa folder na `data` katabi ng programa: walang AppData, walang registry.

| Sistema | Package |
|---|---|
| Windows 10/11 64-bit | `YA-NEC-<version>-windows-x64-portatile.zip` |
| Windows 10/11 32-bit | `YA-NEC-<version>-windows-x86-portatile.zip` |
| Windows sa ARM (Snapdragon) | `YA-NEC-<version>-windows-arm64-portatile.zip` |
| Windows 7 SP1, 8, 8.1 (.NET 6) | `YA-NEC-<version>-windows7-x64-portatile.zip`, `-windows7-x86-portatile.zip` (kailangan ang mga update na KB2533623 at KB2999226) |
| Linux x86_64 | `YA-NEC-<version>-linux-x64.tar.gz` |
| Linux ARM64 (Raspberry Pi OS 64-bit, iba pang aarch64) | `YA-NEC-<version>-linux-arm64.tar.gz` |
| Linux ARM 32-bit (Raspberry Pi OS 32-bit, armv7l) | `YA-NEC-<version>-linux-armv7l.tar.gz` |
| Alpine at iba pang musl Linux | `YA-NEC-<version>-alpine-x64.tar.gz`, `-alpine-arm64.tar.gz` |
| macOS Apple Silicon (M1-M4) | `YA-NEC-<version>-mac-apple-silicon-app.zip` |
| macOS Intel | `YA-NEC-<version>-mac-intel-app.zip` |

Bawat zip ay may kasamang `.sha256` checksum.

- **Linux**: pagkatapos mag-extract, `chmod +x YA-NEC` kung kailangan; kailangan ang `libfontconfig1` at `libicu` (naroon na sa mga desktop distribution).
- **macOS**: ang programa ay hindi pinirmahan ng Apple. Pagkatapos mag-extract, sa Terminal: `xattr -dr com.apple.quarantine ~/YA-NEC` (ang na-extract na folder), saka `~/YA-NEC/YA-NEC`.

## Awtomatikong update

Sumusuri ang programa 10 segundo pagkatapos magsimula at pagkatapos ay tuwing 3 minuto kung may bagong bersyon dito. Kung mayroon, dina-download ito at sinusuri ang SHA-256 checksum nito at, mula sa 1.7.2, ang **pirma ng YA-NEC** (ECDSA P-256): kung walang pirma, o mali ito, walang ii-install. Magsisimula ang bagong bersyon sa pag-restart, na kusang ginagawa ng programa, at muling binubuksan ang model; ang naunang bersyon ay itinatago sa `data/aggiornamenti/precedente-<version>`, at hindi ginagalaw ang mga setting at model. Maaari itong patayin sa **Settings > Update**.

**Eksepsiyon: mga package ng Debian/Ubuntu (.deb) at Fedora/openSUSE (.rpm).** Kapag available na, mag-i-install ang mga ito sa mga system folder na may karapatan ng administrator, kaya hindi kayang (at hindi dapat) baguhin ng programa ang sarili nito: ia-update ang mga ito gamit ang package manager. Sa mga package na iyon, nakapatay ang awtomatikong update, at sinasabi ito sa Settings.

## Pag-build mula sa source

Kailangan ang .NET 8 SDK. Windows: `compila.bat` (programa sa `build\win-x64`), `compila.bat /distribuzione` para sa self-contained na bersyon, `compila_win7.bat` para sa Windows 7. Linux at macOS: `./compila.sh`. Mga detalye sa [LEGGIMI.txt](LEGGIMI.txt) (Italyano).

## Mga kredito at lisensya

**GPL-3.0-or-later** ([LICENSE](LICENSE), [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)), gaya ng nec2c at xnec2c na pinagmulan ng engine. Umiiral ang YA-NEC salamat sa gawa ng mga kapwa radio amateur at mananaliksik: ang buong listahan ay nasa [CREDITI.txt](CREDITI.txt) at sa tab na **Credits**. Salamat kay Luis IV3PRK para sa mga libreng publikasyon sa kanyang website. Ang pangalang "YA-NEC", ang logo at ang pirma ng IC8TEM ay hindi lisensyado para sa komersyal na paggamit, at ang mga binagong bersyon ay dapat ipamahagi sa ibang pangalan: mga karagdagang termino (GPL section 7) sa [TERMINI-AGGIUNTIVI.txt](TERMINI-AGGIUNTIVI.txt).

## Mga contact

ic8tem@gmail.com · [QRZ](https://www.qrz.com/db/ic8tem) · [Facebook group](https://www.facebook.com/groups/1675310160982493) · donasyon: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)
