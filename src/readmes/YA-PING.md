# YA-PING

![YA-PING, MSHV view](docs/ya-ping/foto/vista-mshv-1024x768.png)

**Meteor scatter** program for radio amateurs, 28-432 MHz: it decodes **MSK144, FSK441, JTMS, ISCAT, JT6M**
and, in the same window, shows the **YA-MS** forecasts (Hot A/B, recommended side, radiant, 24-hour strip).
By Costantino Cerrotta **IC8TEM**. Licence **GNU GPL v3 or later**.

Runs on Windows 10/11 and Windows 7 SP1 (4 GB, 2 cores), Linux x86_64 and ARM (Raspberry Pi), Alpine, macOS.

## Where it comes from
- all of **YA-MS 1.8.35** (calculations and complete graphics, behind the "YA-MS" pill);
- the MSK144, FSK441, JT6M, JTMS and ISCAT part of **NBMODES-IC8TEM**: the MSHV (LZ2HV) decoders ported to C#, ZAP and NB2;
- at start-up the **MSHV view** of NBMODES 1.10.0: meteor scatter display with current and previous period, Band activity and Rx frequency, Tx1-Tx6.

![YA-PING, the YA-MS pill](docs/ya-ping/foto/vista-yams-1024x768.png)

## Version 0.3
Receive: audio from the radio, meteor scatter display, decoding at the end of the period (15/30 s) or by clicking on a ping, WAV files, YA-MS forecasts.
Transmit in all five modes with the MSHV generators: PTT via VOX, RTS/DTR or CAT (Hamlib rigctld), Auto Seq, watchdog, ADIF log.
Transmission never starts by itself: "Enable TX" must be pressed by the operator.

## Download
[Releases](https://github.com/ic8tem/YA-PING/releases) page: installers and archives for every system.
