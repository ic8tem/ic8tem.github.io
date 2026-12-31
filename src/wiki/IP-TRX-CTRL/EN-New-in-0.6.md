# New in 0.6 (0.6.0 – 0.6.5)

The 0.6.x versions are **pre-releases**: download them from the [releases page](https://github.com/ic8tem/IP-TRX-CTRL/releases); automatic update does not install them until they become a regular release. The protocol is still 3, so they work with 0.3.x, 0.4.x and 0.5.x.

## Languages (0.6.0, 0.6.1)

The interface is in **38 languages**, Slovenian included; choose it in Settings. On first start the program uses the system language. Thanks to KR4RLU Robert for checking the English.

## Contesting from the client with N1MM+ (0.6.0)

- **Kenwood CAT for logging programs.** The client shows a Kenwood radio (TS-2000, TS-480 or TS-590SG) on a virtual port: com0com on Windows, «virtual» on Linux and Mac.
  - Frequency, mode, split, PTT and CW (KY command) go to the remote radio.
  - VFO changes are refused while transmitting.
- **Emulated WinKeyer.** N1MM+, DXLog, Win-Test and other loggers send CW, which goes out of the remote radio: from the radio keyer, or from the server's DTR/RTS line.
- S55OO Goran tested the CAT and the WinKeyer with N1MM+: they work.

## Optional wideband (0.6.0)

- With a stable link the panadapter comes too; on an unstable line only commands and headphone audio remain.
- Modes: automatic, always, never.

## QSOs into the QLog database (0.6.0)

- Each QSO can go straight into `qlog.db`, with DXCC, country and zones taken from QLog itself.
- Duplicates within 30 minutes are discarded.

## Antenna tuner and filter (0.6.3, 0.6.4)

- **ATU** switches the radio's tuner on and off; **TUNE** starts tuning, with the same rules as the PTT.
- **FIL** chooses the radio filter, from 50 Hz in CW up to 9 kHz in AM.
- Since 0.6.4, tuning no longer locks remote transmission (local operator priority) and no longer trips the SWR protection.
- S55OO tested it with an IC-7600.

## Remote station antenna rotators (0.6.5)

IP-TRX-CTRL does not drive the motors: it talks to the rotator program on the radio PC (**YA-ROT**, PstRotator, Node-RED…). Forbidden sectors, overlap and safety stop stay with that program.

**On the server:** Settings › «Antenna rotators (server)». Write one rotator per line, up to 4, as `name; type; host:port; offset; colour`:

```
R1; rotctld; 127.0.0.1:4533; 0; #E8A33D
R2; rotctld; 127.0.0.1:4534; 180; #1F6FD1
```

- `rotctld`: YA-ROT in server mode (4533 for the main rotator, 4534, 4535, 4536 for the others) or Hamlib rotctld.
- `pst`: PstRotator-compatible UDP, with the reply on port+1.
- The offset is added when all are turned together (180 = rear antenna).

**On the client:**
- **«Rotators» tab:** one row per rotator with azimuth, target, «Turn» and «STOP», plus «Turn all» and «STOP all». Listen-only users can only stop them.
- **For logging programs:** Settings › «Remote rotators for logging programs (client)». The client acts as **PstRotator** (UDP 12000, reply on 12001) and as an **N1MM rotator** (UDP 12040). N1MM+, YA-CONTEST, Win-Test and the others turn the remote antenna with nothing new to install.

Thanks: IV3FSG Elvira, KR4RLU Robert, S55OO Goran.
