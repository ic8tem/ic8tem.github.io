# NBMODES-IC8TEM

NBMODES-IC8TEM is a program for narrow-band amateur radio digital modes (FT8, FT4, Q65, MSK144, FSK441, JT65, WSPR and more), by **Costantino Cerrotta • IC8TEM**.

> **Version 1.13.0.** Download it from the [Releases](https://github.com/ic8tem/NBMODES-IC8TEM/releases) page: Windows 64-bit (Windows 7 SP1 too), Windows 32-bit, macOS (Apple Silicon and Intel) and Linux (deb, AppImage, Arch). The packages other than Windows 64-bit are added as soon as they are built and still need testing.
>
> **Q65 and JT65** are included but off by default, because they are not yet tested on the air: they unlock after a warning. To help, write to ic8tem@gmail.com or support the project on [Ko-fi](https://ko-fi.com/ic8tem).

### A modified version of WSJT-X

NBMODES-IC8TEM is **based on WSJT-X 3.3.0-beta8** (Joe Taylor K1JT and the WSJT Development Group) and is a **modified version** of it, developed by IC8TEM **since 26 November 2026**.

- **It is not the official WSJT-X** and is not endorsed or supported by the WSJT Development Team. Please report problems with this version to IC8TEM, **not** to the WSJT-X authors.
- WSJT-X™, MAP65™ and QMAP™ are trademarks of the WSJT Development Team (see [TRADEMARK.md](TRADEMARK.md)); the program, its executables and its installer are therefore named NBMODES-IC8TEM.
- The main changes are listed in [docs/REQUISITI-IC8TEM.md](docs/REQUISITI-IC8TEM.md) and in the notes of each release; new or changed code is marked `NBMODES-IC8TEM` (or `NBMODES`).
- The original WSJT-X README is kept in [README.WSJT-X.md](README.WSJT-X.md).
- NBMODES-IC8TEM packages are **not** signed with the WSJT-X project certificate (SignPath), which covers official WSJT-X releases only.

### License

Free software under the **GNU General Public License version 3** (see [COPYING](COPYING)), like WSJT-X. Every published version is built by GitHub Actions from the source in this repository, which stays available for every version. No warranty.

WSJT-X © 2001-2026 K1JT, G4WJS and the WSJT Development Group (GPLv3); changes and new code © 2026 Costantino Cerrotta IC8TEM (GPLv3). Third-party code and data: see the table above (JTDX, Decodium, MadModem, MSHV, UHSDR noise blanker by DL2FW (GPLv3), WSJT-Z ideas, VU2CPL ports, ic7610ftdi by DF7CB (MIT), FSK441-PLUS by GW4WND (MIT, ideas), JTSkimmer by VE3NEA (GPLv3, ideas), Club Log Universal Listener by IK2JUB (MIT, ideas), Hamlib, Qt, FFTW, Boost, QCustomPlot, QDarkStyleSheet (MIT), Inter fonts (SIL OFL 1.1); CALL3.TXT, cty.dat, state_data.bin (JTDX), LoTW, G7VRD, PSKReporter). Everything else is IC8TEM's own work (written with the help of Claude, Anthropic); the full file-by-file list, with licences and a check against the conditions on the use of the names FT8 and FT4, is in [docs/PROVENIENZA.md](docs/PROVENIENZA.md) (Italian).

### Thanks

Special thanks to the testers IK0NHT (Pierluigi, ex IU0DHV) · IK7FPV (Giuseppe) · IW2DNI (Johan) · IZ7NLJ (Fabio).

Thanks also to IU2SLB (Davide) · DK5EW (Erwin) · IW1DQS (Davide) · IU1TKT (Tamara) · IZ0JNY (Ivan) · IU6PPX (Cristian) · IT9FTP (Giuseppe) · IZ8DSX (Luigi) · IU5HIU (Simona, tests and programs on Linux) · IC8FAX (Giacobbe) · IU8RYQ (Claudio) · IU1DOF (Mario) · IK0CHU (Mauro) · IK3BNO (Ermanno) · IK5AEQ (Luca) · IZ0BTV (Simone) · IK3JLT (Angelo) · IZ7AUH (Francesco) · IT9RWB (Carmelo) · IU1MJS (Maurizio) · IV3DXW (Claudio) · IW1ACL (Paolo) · IZ1DNQ (Fabrizio) · IK0LYL (Gaetano) · IU8MHG (Gianni) · IK2JUG (Stefano) · IT9SVJ (Salvo) · IZ8EDJ (Oreste) · IZ5MMT (Luca) · I2SVA · DV6YDG (Rick) · IZ1KGY (Carlo) · I5MZY (Massimo) · CE3SX (Felipe), and to all the radio amateurs who try the test versions and send their logs.

Filters of the «Signal» row (item 467; ideas only, code written for NBMODES): **NB2**, the blanker that zeroes impulses, follows the NB2 noise blanker of WDSP by Warren Pratt, NR0V (GPLv2 or later), with the «with and without» second pass from MSHV-IC8TEM (IC8TEM, on MSHV by LZ2HV) and the optional linear prediction repair as in the UHSDR blanker by Michael Wild, DL2FW (GPLv3); **ZAP**, which removes steady carriers, follows the ZAP of the old WSJT by Joe Taylor, K1JT, and the WSJT Development Group.

Ideas for single items (ideas only, code written from scratch): Hristo, LZ2HV (Multi Answer with simultaneous slots: the same idea as MSHV), F5UKW (Hunt W&P+, with the WSJT-Z ideas), VU3EXH (TX in the free gap, fixed-carrier mask), F4NJU (open path, unconfirmed DXCC), SQ5WBW (band rotation listening), KF0OZX (station check), WA1HCO (TX interlock between instances), KK7GWY (support bundle, POTA spots), JK1VUZ (FTX-1 with two NBMODES, manual only), PA1HD (QO-100: exact RX frequency in the log, TX frequency in the Log QSO window). Details in [docs/PROVENIENZA.md](docs/PROVENIENZA.md).

Online services and data (not included): DXpedition calendar DXCAL by KK7DS (from the NG3K ADXO announcements). Read from the LIVETROPOVHF files, if present: Copernicus GLO-30 terrain heights (« produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved ») and GFS profiles (NOAA, public domain) in the Open-Meteo format (« Weather data by Open-Meteo.com », CC BY 4.0).

Who tests, reports or proposes, with role and items: [docs/COLLABORATORI.md](docs/COLLABORATORI.md).

### SDR receivers

NBMODES-IC8TEM can receive from an SDR instead of the sound card (TX stays on the radio). **SDRs controlled directly by NBMODES-IC8TEM:** SDRplay RSP family, Icom IC-7610 [USB 2] I/Q port, TCI I/Q (ExpertSDR, SunSDR), **32-bit and 64-bit** ExtIO DLLs (the 64-bit version opens the 32-bit ones with a small bridge program of its own, `nbm-extio32.exe`; the 32-bit version only the 32-bit ones), I/Q WAV files. **MAP65 and QMAP from these receivers**: *Tools › MAP65 / QMAP from the SDR…*, without Linrad. **All other SDRs through SDRangel** (F4EXB, GPLv3), a separate program that is **not included** and that NBMODES-IC8TEM controls through its API (in preparation); SDRangel does not load ExtIO DLLs. Vendor libraries and drivers are **not included** and are loaded only if installed: SDRplay API (SDRplay licence), classic 64-bit FTDI FTD3XX.dll, ExtIO DLLs. Included since 1.12.0 for the IC-7610, under their own licences: Icom USB I/Q package and FTD3XXWU.dll (Windows), libftd3xx.so (Linux x86). Device list: [docs/CENSIMENTO-RICEVITORI.md](docs/CENSIMENTO-RICEVITORI.md).
