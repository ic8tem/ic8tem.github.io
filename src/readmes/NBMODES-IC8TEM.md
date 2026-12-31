# NBMODES-IC8TEM

NBMODES-IC8TEM is a program for narrow-band amateur radio digital modes (FT8, FT4, Q65, MSK144, FSK441, JT65, WSPR and more), by **Costantino Cerrotta • IC8TEM**.

> **Version 1.18.0.** Download it from the [Releases](https://github.com/ic8tem/NBMODES-IC8TEM/releases) page: Windows 64-bit (Windows 7 SP1 too), Windows 32-bit, macOS (Apple Silicon and Intel) and Linux (deb, AppImage, Arch). The packages other than Windows 64-bit are added as soon as they are built and still need testing.
>
> **Q65 and JT65** are always enabled since 1.15.0, like the other modes. On-air reports are welcome: write to ic8tem@gmail.com or support the project on [Ko-fi](https://ko-fi.com/ic8tem).
>
> **News (25 December 2026): what the Bessel metric is in Q65.** A document with pictures explains how NBMODES reads weak, narrow signals, what you gain and what it costs: PDF in [Italian](docs/Q65-BESSEL-it.pdf), [English](docs/Q65-BESSEL-en.pdf) and [German](docs/Q65-BESSEL-de.pdf). The numbers come from simulated signals: on-air tests are still to come.

### Download the version for your system

Since 1.18.0 every version comes out for these systems. The files are on the [Releases](https://github.com/ic8tem/NBMODES-IC8TEM/releases) page (`x.y.z` stands for the version number); if a package is missing, the release notes say so.

| System | Installer | Archive (no installation) |
|---|---|---|
| Windows 10 and 11, 64-bit | `NBMODES-IC8TEM-x.y.z-windows-x64-setup.exe` | `NBMODES-IC8TEM-x.y.z-windows-x64-portatile.zip` |
| Windows 10, 32-bit | `NBMODES-IC8TEM-x.y.z-windows-x86-setup.exe` | `NBMODES-IC8TEM-x.y.z-windows-x86-portatile.zip` |
| Windows 11 on ARM (Snapdragon): the 64-bit one, emulated | `NBMODES-IC8TEM-x.y.z-windows-x64-setup.exe` | `NBMODES-IC8TEM-x.y.z-windows-x64-portatile.zip` |
| Windows 7 SP1, 8, 8.1, 64-bit: the same file | `NBMODES-IC8TEM-x.y.z-windows-x64-setup.exe` | `NBMODES-IC8TEM-x.y.z-windows-x64-portatile.zip` |
| Windows 7 SP1, 8, 8.1, 32-bit: the same file | `NBMODES-IC8TEM-x.y.z-windows-x86-setup.exe` | `NBMODES-IC8TEM-x.y.z-windows-x86-portatile.zip` |
| macOS Apple Silicon (M1 and later) | `NBMODES-IC8TEM-x.y.z-macos-arm64.dmg` | `NBMODES-IC8TEM-x.y.z-macos-arm64-app.zip` |
| macOS Intel | `NBMODES-IC8TEM-x.y.z-macos-x86_64.dmg` | `NBMODES-IC8TEM-x.y.z-macos-x86_64-app.zip` |
| Debian, Ubuntu, Mint (x86_64) | `nbmodes-ic8tem_x.y.z_amd64.deb` | `NBMODES-IC8TEM-x.y.z-linux-x64.tar.gz` |
| Fedora, openSUSE (x86_64) | `nbmodes-ic8tem-x.y.z-1.x86_64.rpm` | `NBMODES-IC8TEM-x.y.z-linux-x64.tar.gz` |
| Arch, Manjaro, EndeavourOS (x86_64) | `nbmodes-ic8tem-x.y.z-1-x86_64.pkg.tar.zst` | `nbmodes-ic8tem-x.y.z-x86_64-portatile.tar.gz` |
| Slackware-current (x86_64) | `nbmodes-ic8tem-x.y.z-x86_64-1_ic8tem.txz` | `NBMODES-IC8TEM-x.y.z-linux-x64.tar.gz` |
| Any x86_64 Linux (AppImage) | `NBMODES-IC8TEM-x.y.z-x86_64.AppImage` | `NBMODES-IC8TEM-x.y.z-linux-x64.tar.gz` |
| Raspberry Pi OS 64-bit and other ARM64 Debian | `nbmodes-ic8tem_x.y.z_arm64.deb` | `NBMODES-IC8TEM-x.y.z-linux-arm64.tar.gz` |
| Fedora and openSUSE ARM64 | `nbmodes-ic8tem-x.y.z-1.aarch64.rpm` | `NBMODES-IC8TEM-x.y.z-linux-arm64.tar.gz` |
| Arch Linux ARM (aarch64) | `nbmodes-ic8tem-x.y.z-1-aarch64.pkg.tar.zst` | `nbmodes-ic8tem-x.y.z-aarch64-portatile.tar.gz` |
| Slackware ARM64 (current) | `nbmodes-ic8tem-x.y.z-aarch64-1_ic8tem.txz` | `NBMODES-IC8TEM-x.y.z-linux-arm64.tar.gz` |
| Any ARM64 Linux (AppImage) | `NBMODES-IC8TEM-x.y.z-aarch64.AppImage` | `NBMODES-IC8TEM-x.y.z-linux-arm64.tar.gz` |

- **Archive, no installation:** extract it into a folder and open `NBMODES.cmd` (Windows), the app (Mac) or `nbmodes.sh` (Linux). Settings and log stay in your user folder, the same ones as the installed version.
- **Windows 7 SP1 64-bit** needs Microsoft update KB2999226.
- **Linux:** glibc 2.35 or later is required (Ubuntu 22.04, Debian 12, Fedora 36). Slackware 15.0 is too old: use -current.
- **Automatic updates:** Windows only. On Mac and Linux download the new package; the APT repository is for x86_64 only.

### A modified version of WSJT-X

NBMODES-IC8TEM is **based on WSJT-X 3.3.0-beta8** (Joe Taylor K1JT and the WSJT Development Group) and is a **modified version** of it, developed by IC8TEM **since 26 November 2026**.

- **It is not the official WSJT-X** and is not endorsed or supported by the WSJT Development Team. Please report problems with this version to IC8TEM, **not** to the WSJT-X authors.
- WSJT-X™, MAP65™ and QMAP™ are trademarks of the WSJT Development Team (see [TRADEMARK.md](TRADEMARK.md)); the program, its executables and its installer are therefore named NBMODES-IC8TEM.
- The main changes are listed in [docs/REQUISITI-IC8TEM.md](docs/REQUISITI-IC8TEM.md) and in the notes of each release; new or changed code is marked `NBMODES-IC8TEM` (or `NBMODES`).
- The original WSJT-X README is kept in [README.WSJT-X.md](README.WSJT-X.md).
- NBMODES-IC8TEM packages are **not** signed with the WSJT-X project certificate (SignPath), which covers official WSJT-X releases only.

### License

Free software under the **GNU General Public License version 3** (see [COPYING](COPYING)), like WSJT-X. Every published version is built by GitHub Actions from the source in this repository, which stays available for every version. No warranty.

WSJT-X © 2001-2026 K1JT, G4WJS and the WSJT Development Group (GPLv3); changes and new code © 2026 Costantino Cerrotta IC8TEM (GPLv3). Third-party code and data: see the table above (JTDX, Decodium (ideas only), MadModem, MSHV, UHSDR noise blanker by DL2FW (GPLv3), WSJT-Z ideas, VU2CPL ports, ic7610ftdi by DF7CB (MIT), FSK441-PLUS by GW4WND (MIT, ideas), JTSkimmer by VE3NEA (GPLv3, ideas), Club Log Universal Listener by IK2JUB (MIT, ideas), Hamlib, Qt, FFTW, Boost, QCustomPlot, QDarkStyleSheet (MIT), Inter fonts (SIL OFL 1.1); CALL3.TXT, cty.dat, state_data.bin (JTDX), LoTW, G7VRD, PSKReporter). Everything else is IC8TEM's own work (written with the help of Claude, Anthropic); the full file-by-file list, with licences and a check against the conditions on the use of the names FT8 and FT4, is in [docs/PROVENIENZA.md](docs/PROVENIENZA.md) (Italian).

### CPU, GPU and RAM optimizations

NBMODES-IC8TEM is designed for old PCs too: Windows 7, 4 GB of RAM, 2 cores. These are the optimizations measured from 1.9.0 to 1.14.0.

#### CPU

| Version | What | Before → after |
|---|---|---|
| 1.9.0 | MSK144 idle with the MS display | 20.8 → 7.9% of one core |
| 1.9.0 | JT6M with real audio | 111 → 9.7% of one core |
| 1.10.0 | Window idle | 1.9 → 1.65% of one core |
| 1.10.0 | Window in FT8 with audio | 8.3 → 8.0% of one core |
| 1.11.0 | Start-up with a CALL3.TXT of 1.3 million lines | 18.4 → 5.2 s of CPU |
| 1.12.0 | Decoder files, rewritten only when they change | −88% of the time |
| 1.12.0 | Decoder timer | −93% per call |
| 1.13.0 | MSHV engine in FT8, same lines found | 55.0 → 38.2 s (−31%) |
| 1.13.0 | Decodium turned off by itself when it adds nothing | −95% of its time, 0.2% of lines lost |
| 1.13.0 | New line with a full Band Activity panel | 8.8 → 0.9 ms |
| 1.13.0 | Program start-up | 20.4 → 15.6 s of CPU |
| 1.14.0 | FT8 decoder with 2 threads, same lines found | 4.78 → 1.88 s (−61%) |

#### GPU and waterfall

| Version | What | Before → after |
|---|---|---|
| 1.9.0 | Below 6 GB of RAM the processor draws the waterfall | the graphics card is no longer needed |
| 1.11.0 | Graphics card detected at start-up | 0.7-0.9 s → 12-14 ms |
| 1.11.0 | Graphics driver that leaks memory (case study) | the processor takes over the waterfall by itself |
| 1.12.0 | Mouse over a waterfall drawn by the processor | about 1.5 → 0.04 ms (−97%) |
| 1.13.0 | Full redraw of the waterfall | 440-960 → 63 ms |

#### RAM

| Version | What | Before → after |
|---|---|---|
| 1.9.0 | MSK144 and JT6M | about −63 MB |
| 1.10.0 | Callsigns of the late decode pass | about −120 MB |
| 1.10.0 | Callsign information with 50,000 QSOs | 26 → less than 1 MB |
| 1.11.0 | Window in FT8 (committed) | 336 → 257 MB |
| 1.11.0 | Lines in the panels on 4 GB PCs | 5000 → 2000 lines |
| 1.13.0 | Decoder waiting (committed) | 139 → 47 MB |
| 1.13.0 | Decoder working in FT8 (committed) | 257 → 163 MB |
| 1.13.0 | Window after the first TX (committed) | 221.7 → 170.4 MB |
| 1.13.0 | CALL3.TXT update, peak | 611 → 187 MB |

**Case study.** Windows PC with a 4-core processor, 8 GB of RAM and Intel UHD Graphics, running FT8. With the waterfall drawn by the graphics card, the driver leaked about 35 MB of memory per period, up to 5.8 GB committed. The same drawing stays stable on a PC with Intel HD 630. Since 1.11.0 NBMODES measures how fast memory grows: if it grows too fast, the processor takes over the waterfall and, in Automatic, NBMODES remembers it for 7 days.

**How to read the table**

- **The rows do not add up.** Each one is a separate test, in different conditions.
- **Committed memory** is what the system reserves for the program. Where the table says "committed", the RAM actually in use stayed almost the same.
- **Test PC.** Measured on an Intel i7-7700, often limited to 2 cores and busy with other work: the ratio between before and after matters, not the number itself. They have not yet been repeated on a real Windows 7 PC with 4 GB.
- **One extra cost.** Since 1.11.0 decoding goes up to 4000 Hz, with about 11% more CPU in FT8. If the PC cannot keep up, NBMODES goes back to 3000 Hz by itself.

The same text on its own page: [docs/OPTIMIZATIONS.md](docs/OPTIMIZATIONS.md).

### Thanks

Special thanks to the testers IK0NHT (Pierluigi, ex IU0DHV) · IK7FPV (Giuseppe) · IW2DNI (Johan) · IZ7NLJ (Fabio).

Thanks also to IU2SLB (Davide) · DK5EW (Erwin) · IW1DQS (Davide) · IU1TKT (Tamara) · IZ0JNY (Ivan) · IU6PPX (Cristian) · IT9FTP (Giuseppe) · IZ8DSX (Luigi) · IU5HIU (Simona, tests and programs on Linux) · IC8FAX (Giacobbe) · IU8RYQ (Claudio) · IU1DOF (Mario) · IK0CHU (Mauro) · IK3BNO (Emiliano) · IK5AEQ (Luca) · IZ0BTV (Simone) · IK3JLT (Angelo) · IZ7AUH (Francesco) · IT9RWB (Carmelo) · IU1MJS (Maurizio) · IV3DXW (Claudio) · IW1ACL (Paolo) · IZ1DNQ (Fabrizio) · IK0LYL (Gaetano) · IU8MHG (Gianni) · IK2JUG (Stefano) · IT9SVJ (Salvo) · IZ8EDJ (Oreste) · IZ5MMT (Luca) · I2SVA · DV6YDG (Rick) · IZ1KGY (Carlo) · I5MZY (Massimo) · CE3SX (Felipe) · IK6BFH (Paolino) · IK4ICZ · DD0VF (Steffen) · IZ8ESX (Davide) · IK0XBX (Francesco) · IW0QOX (Andrea) · IC8AIK (Mario), and to all the radio amateurs who try the test versions and send their logs.

Filters of the «Signal» row (item 467; ideas only, code written for NBMODES): **NB2**, the blanker that zeroes impulses, follows the NB2 noise blanker of WDSP by Warren Pratt, NR0V (GPLv2 or later), with the «with and without» second pass from MSHV-IC8TEM (IC8TEM, on MSHV by LZ2HV) and the optional linear prediction repair as in the UHSDR blanker by Michael Wild, DL2FW (GPLv3); **ZAP**, which removes steady carriers, follows the ZAP of the old WSJT by Joe Taylor, K1JT, and the WSJT Development Group.

Ideas for single items (ideas only, code written from scratch): Signal DX by K9CJS (Club Log token, automatic LoTW upload, full copy, callsign behind `<...>`, asterisks in the ignore list), Hristo, LZ2HV (Multi Answer with simultaneous slots: the same idea as MSHV), F5UKW (Hunt W&P+, with the WSJT-Z ideas), VU3EXH (TX in the free gap, fixed-carrier mask), F4NJU (open path, unconfirmed DXCC), SQ5WBW (band rotation listening), KF0OZX (station check), WA1HCO (TX interlock between instances), KK7GWY (support bundle, POTA spots), JK1VUZ (FTX-1 with two NBMODES, manual only), PA1HD (QO-100: exact RX frequency in the log, TX frequency in the Log QSO window; QSO and grid counter by mode), OZ9AAR (Carsten, from Q65Live, a program of his: Q65-120F with the widths of wide signals). Details in [docs/PROVENIENZA.md](docs/PROVENIENZA.md).

Online services and data (not included): DXpedition calendar DXCAL by KK7DS (from the NG3K ADXO announcements). Read from the LIVETROPOVHF files, if present: Copernicus GLO-30 terrain heights (« produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved ») and GFS profiles (NOAA, public domain) in the Open-Meteo format (« Weather data by Open-Meteo.com », CC BY 4.0).

Who tests, reports or proposes, with role and items: [docs/COLLABORATORI.md](docs/COLLABORATORI.md).

### SDR receivers

NBMODES-IC8TEM can receive from an SDR instead of the sound card (TX stays on the radio). **SDRs controlled directly by NBMODES-IC8TEM:** SDRplay RSP family, Icom IC-7610 [USB 2] I/Q port, TCI I/Q (ExpertSDR, SunSDR), **32-bit and 64-bit** ExtIO DLLs (each in a small bridge program, `nbm-extio32.exe` or `nbm-extio64.exe`, so that a DLL that fails does not close NBMODES; the 32-bit version opens only the 32-bit ones), I/Q WAV files. **MAP65 and QMAP from these receivers**: *Tools › MAP65 / QMAP from the SDR…*, without Linrad. **All other SDRs through SDRangel** (F4EXB, GPLv3), a separate program that is **not included** and that NBMODES-IC8TEM controls through its API (in preparation); SDRangel does not load ExtIO DLLs. Vendor libraries and drivers are **not included** and are loaded only if installed: SDRplay API (SDRplay licence), classic 64-bit FTDI FTD3XX.dll, ExtIO DLLs. Included since 1.12.0 for the IC-7610, under their own licences: Icom USB I/Q package and FTD3XXWU.dll (Windows), libftd3xx.so (Linux x86). Device list: [docs/CENSIMENTO-RICEVITORI.md](docs/CENSIMENTO-RICEVITORI.md).
