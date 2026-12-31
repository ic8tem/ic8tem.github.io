# YA-CONTEST

Logger for HF and VHF contests, cross-platform (Windows 7–11, Linux, macOS), free software (GPL-3.0-or-later).
It covers every band from 1.8 MHz to 241 GHz, except QO-100.
A single window that adapts to the screen: compact up to 1200 px (1024×768), medium up to 1700 px (1366×768),
wide above that (1920×1080, with a fixed band map).

> Contest rules marked “da verificare” (to be checked) in [docs/CONTEST.md](https://github.com/ic8tem/YA-CONTEST/blob/v0.9.4/docs/CONTEST.md)
> must be compared with the official rules before the contest.

## What it does

- **Contests**: over 400 ready definitions (CQ WW, WPX, ARRL DX, IARU HF, ARI DX, IOTA, WAE with QTC, RTTY contests,
  IARU and ARI VHF, IAC…), listed with their Cabrillo codes in [docs/CONTEST.md](https://github.com/ic8tem/YA-CONTEST/blob/v0.9.4/docs/CONTEST.md).
  The definitions are JSON files in `data/contests/`; N1MM UDC files can be imported too.
- **Live score**: dupes, multipliers, status of every band for the callsign being typed,
  distances and azimuths (IARU method and ARI/QARTest method), rate, ODX.
- **Entry**: Enter key in ESM style like N1MM (with a button next to RUN) or in CT/QARTest style, check partial (Master.dta, MASTER.SCP),
  N+1 sorted by the typical error of the mode, call history, locators (CALL3, VHF files).
- **Skimmer and panadapter**: CW and RTTY across the whole received band shown in the band map, from SDRplay, IC-7610 (USB 3), TCI
  or ExtIO DLLs; every skimmer has its own switch.
  The panadapter opens from the menu when you need it, also from the scope of Icom, Kenwood and Yaesu radios or with an SDR on the IF output.
- **Log statistics and checking**: web pages with scores, charts, a map and a replay of the contest; cross-check of the logs
  of several stations and comparison of 2–4 logs.
- **QSO recorder**: listen again to every contact from the log (off by default).
- **Languages**: windows and manual in 38 languages.
- **Radio**: CAT with Hamlib. YA-CONTEST opens the COM port and Hamlib goes through an internal bridge, so CAT, PTT,
  CW and FSK can share the same port (IC-7300). Alternatively rigctld.
- **CW**: WinKeyer, DTR/RTS, audio tone or CAT. **RTTY**: reception with the IonoTTY engine (three decoders,
  DeepRTTY), transmission in AFSK or FSK (DTR/RTS or UART); clickable text. **SSB**: WAV messages with labels,
  callsign assembled from your own voice.
- **Network**: telnet cluster / RBN, N1MM-compatible UDP, WSJT-X / JTDX / MSHV / NBMODES (port 2237),
  online score reporting (contestonlinescore and others).
  Band openings, who hears you on the RBN and an alert when you are spotted.
- **Rotators**: Hamlib, GS-232, SPID, EasyComm, Prosistel, DCU-1, PstRotator / YA-ROT / N1MM UDP.
- **Exports**: Cabrillo 3, ADIF, EDI (REG1TEST, one file per band), CSV, summary. Cabrillo and ADIF import.
- **Log safety**: every QSO is written to disk at once (append-only `.yalog` file), undo, backup
  copy to a folder (cloud folders too).

## Download and try

From the [Releases page](https://github.com/ic8tem/YA-CONTEST/releases/latest): pick the package for your system, install or unpack it and start it.
There is no need to install .NET.

The page of each version has a table with direct links. In short (DeepCW is missing on Windows 7/8, 32-bit ARM and Alpine):

| System | Installer | Without installing |
|---|---|---|
| Windows 10/11 (64-bit, 32-bit, ARM64) | `-win-x64-setup.exe`, `-win-x86-setup.exe`, `-win-arm64-setup.exe` | `.zip` with the same name |
| Windows 7 SP1, 8, 8.1 (64 and 32-bit) | `-win7-x64-setup.exe`, `-win7-x86-setup.exe` | `.zip` with the same name |
| macOS (Apple Silicon and Intel) | `-mac-apple-silicon.dmg`, `-mac-intel.dmg` | `-mac-…-app.zip` |
| Debian, Ubuntu, Mint, Raspberry Pi OS | `_amd64.deb`, `_arm64.deb`, `_armhf.deb` | `-linux-x64`, `-linux-arm64`, `-linux-armv7l` `.tar.gz` |
| Fedora, openSUSE | `.x86_64.rpm`, `.aarch64.rpm`, `.armv7hl.rpm` | as above |
| Arch, Manjaro; Slackware (x86_64 and ARM64) | `.pkg.tar.zst`; `.txz` | as above |
| Any glibc Linux (x86_64 and ARM64) | | `.AppImage` |
| Alpine and other musl Linux systems | | `-alpine-x64.tar.gz`, `-alpine-arm64.tar.gz` |

On Windows Hamlib is included; on Linux it comes from the system (`libhamlib4` or `hamlib`), on macOS from Homebrew. The macOS app is not signed by Apple.

## Credits

- RTTY: [IonoTTY](https://github.com/ok2zaw/IonoTTY) by OK2ZAW (GPL-3); DeepRTTY by e04 (MIT); miniaudio for audio.
- CW: ideas and decoder from [CWKey](https://github.com/IZ0JNY/CWKey) by IZ0JNY (GPL-3); DeepCW by e04 ([deepcw-engine](https://github.com/e04/deepcw-engine), MIT, C# port by IZ0JNY) with [ONNX Runtime](https://onnxruntime.ai) (MIT, Microsoft), not in the Windows 7 version.
- CAT and rotators: [Hamlib](https://hamlib.github.io/) (LGPL); rotator protocols from YA-ROT by IC8TEM.
- Icom over the network (RS-BA1 UDP protocol): C# port from [wfview](https://gitlab.com/eliggett/wfview) (GPL-3), itself based on kappanhang (HA2NON, ES1AKOS, W6EL).
- Remote station with IP-TRX-CTRL: protocol, encryption, pairing, Opus and Icom scope from IP-TRX-CTRL by IC8TEM (AGPL-3.0), reused by the author in YA-CONTEST under GPL-3.0; Opus in C# with [Concentus](https://github.com/lostromb/concentus) (BSD-3-Clause, Logan Stromberg, from libopus by Xiph.Org and others).
- Kenwood and Yaesu scope: Kenwood command manuals; formats (data only) from [wfview](https://gitlab.com/eliggett/wfview) and [n1mm-scope-bridge](https://github.com/Reid-n0rc/n1mm-scope-bridge) (GPL-3), [Yaesu_ACC_Spectrum](https://github.com/mm5agm/Yaesu_ACC_Spectrum) by MM5AGM (GPL-3), open890 and ts890-n1mm-spectrum by G4IVV (MIT).
- Countries: cty.dat by AD1C (country-files.com). CQ and ITU zone borders: HB9HIL/hamradio-zones-geojson (MIT).
- Interface: Avalonia (MIT); Inter and Roboto Mono fonts (SIL Open Font License).
- Inspiration: QARTest (IK3QAR), N1MM Logger+, CT (K1EA).

## License

GPL-3.0-or-later: see [LICENSE](https://github.com/ic8tem/YA-CONTEST/blob/v0.9.4/LICENSE).
