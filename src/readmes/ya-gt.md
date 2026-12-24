# YA-GT

![YA-GT](assets/screenshot-linux.jpg)

YA-GT shows on a world map who hears your callsign and who you hear, with a **clearly visible SNR bubble** for every station, together with your LoTW, QLog and other station-log QSOs, your UDP decodes, the greyline, KC2G propagation and NOAA aurora. **Every feature is a map layer** that can be switched on or off.

Interface in **38 languages** (the same as all IC8TEM programs): the system language on first start, then choose it in *Settings > Language*.

By **Costantino Cerrotta • IC8TEM** — ccerrotta@gmail.com · ic8tem@gmail.com · [qrz.com/db/ic8tem](https://www.qrz.com/db/ic8tem) · [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)

- **Start window**: callsign and 6-character locator (centre of the azimuthal map, distance and bearing of every spot).
- **Map**: Mercator or azimuthal equidistant centred on your locator; wheel zoom, drag to pan, double click for the whole view; hover a bubble for details. **Data refresh** drop-down: 1, 3, 5, 10, 15 or 30 minutes.
- **Layers**: heard me (rectangular SNR bubbles, blue border) · I heard (purple border) · my UDP decodes (oval thought bubble, a different shape) · great-circle paths · Maidenhead grid · greyline · KC2G MUF/foF2 · NOAA aurora (OVATION) · LoTW squares · QSOs from QLog and other logs.
- **Sources**: PSKReporter MQTT (plus last-hour HTTP history), Reverse Beacon Network (ports 7000/7001), DM4X telnet cluster `dm4x.ddns.net:8500`, second telnet cluster DXMAPS `dxmaps.com:7300` with switchable skimmer network, WSJT-X UDP protocol with **two-way UDP relay** to one or more `host:port` targets: packets pass unchanged (logged QSOs included, so QLog logs the QSO itself) and replies go back to the digital-mode program.
- **Station positions**: the bundled ~18 MB **CALL3.TXT** (LIVETROPOVHF merged with the MSHV-IC8TEM locator databases), one universal file; web corrections are written into it; automatic look-ups (G7VRD) every 6 hours; cty.dat country position as a last resort.
- **LoTW** (from LoTW Grid Map v2): orange = worked, green = LoTW confirmed, blue = QSL only, grey = confirmed on **each** of 80, 40, 30, 20, 17, 15, 12 and 10 m (60 m excluded); groups All, HF 80-10 m, VHF, UHF and single bands. The password is never stored.
- **QLog**: reads a copy of `qlog.db` (table `contacts`), never modifies QLog's file.
- **UDP check**: reads and, on request, fixes the UDP settings of WSJT-X, JTDX, MSHV, MadModem, Aurora, N1MM Logger+, CQRLOG and QLog (only when they are closed, after a backup copy); also at start-up.
- **Other station logs**: ADIF/ADX (WSJT-X, JTDX, MSHV, Logger32…), Cabrillo, SQLite (Log4OM 2/1, N1MM Logger+, KLog, MacLoggerDX), Access on Windows (DXKeeper, ACLog, Swisslog, HRD), MySQL/MariaDB (CQRLOG, HRD), Wavelog/Cloudlog and QRZ Logbook APIs. Other programs' files are never modified: databases are read from a copy.
- **Propagation (experimental) tab**: click a bubble (or type a locator) for a **VOACAP** forecast to that station, using a C# port of VE3NEA's DVOACAP (MIT), checked against its test cases. 24 UTC hours × 160-10 m bands (colour = reliability, number = median SNR in 2500 Hz), circuit MUF, best band per hour; short or long path, I transmit or I receive, mode with required SNR, power, local noise; daily eSSN from KC2G (NOAA predicted SSN or manual as fallback) and NOAA Kp; **forecast vs heard**: last-hour spots correct the hours around now; your antenna from ready-made models (dipole, inverted V, λ/4 and 5/8 λ verticals, 2-6 element Yagis with mutual-impedance currents, Moxon, quad, delta loop) over the chosen ground, VOACAP antenna files (types 11, 13, 14), one antenna per band, or **on the real terrain** (YA-NEC's HFTA-style calculation on a Copernicus GLO-30 profile toward the station); **export for voacapl** (`voacapx.dat`) and VOACAP for Windows (`.voa`), with your antenna as a type 14 file (`ya-gt.ant`). Monthly median model: no Es, scatter, aurora, TEP, greyline enhancement or current storms.
- **Automatic updates** from GitHub every 3 minutes (signed packages; YA-GT.ini, CALL3.TXT and Dati are never touched).
- **Install**: Windows 10/11 setup or portable zip; Linux x86_64/aarch64 tar.gz, `.deb` for Debian/Ubuntu/Mint/Raspberry Pi OS 64-bit (`sudo apt install ./ya-gt_…_amd64.deb`), Arch Linux package (`sudo pacman -U ya-gt-…-1-x86_64.pkg.tar.zst`) or Flatpak bundle (`flatpak install --user ./YA-GT-…-linux-x86_64.flatpak`); Mac (macOS 14+, Apple Silicon or Intel) dmg/zip or Homebrew `brew install --cask ic8tem/tap/ya-gt`; Windows 7 SP1/8.1 packages for .NET Framework 4.8. All data stays next to the program, nothing in AppData.

Credits as listed above.
