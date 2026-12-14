# NBMODES-IC8TEM

NBMODES-IC8TEM is a program for narrow-band amateur radio digital modes (FT8, FT4, Q65, MSK144, FSK441, JT65, WSPR and more), by **Costantino Cerrotta • IC8TEM**.

> **Version 1.10.0 (13 Dec 2026).** Download it from the [Releases](https://github.com/ic8tem/NBMODES-IC8TEM/releases) page: Windows 64-bit (Windows 7 SP1 too), Windows 32-bit, macOS (Apple Silicon and Intel) and Linux (deb, AppImage, Arch). The packages other than Windows 64-bit are added as soon as they are built and still need testing.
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

Special thanks to the testers IK0NHT (Pierluigi) · IK7FPV (Giuseppe) · IW2DNI · IZ7NLJ (Fabio).

Thanks also to IU2SLB (Davide) · DK5EW · IW1DQS · IU1TKT · IZ0JNY (Ivan) · IU6PPX · IT9FTP · IZ8DSX · IU5HIU (Simona) · IQ6TC · IC8FAX · IU8RYQ · IU1DOF · IK0CHU, and to all the radio amateurs who try the test versions and send their logs.

### SDR receivers

NBMODES-IC8TEM can receive from an SDR instead of the sound card (TX stays on the radio). **SDRs controlled directly by NBMODES-IC8TEM:** SDRplay RSP family, Icom IC-7610 [USB 2] I/Q port, TCI I/Q (ExpertSDR, SunSDR), **64-bit** ExtIO DLLs, I/Q WAV files. **All other SDRs through SDRangel** (F4EXB, GPLv3), a separate program that is **not included** and that NBMODES-IC8TEM controls through its API (in preparation); SDRangel does not load ExtIO DLLs, a bridge for 32-bit ExtIO is planned. Vendor libraries and drivers are **not included** and are loaded only if installed: SDRplay API (SDRplay licence), FTDI D3XX driver from the Icom USB I/Q package, ExtIO DLLs. Device list: [docs/CENSIMENTO-RICEVITORI.md](docs/CENSIMENTO-RICEVITORI.md).
