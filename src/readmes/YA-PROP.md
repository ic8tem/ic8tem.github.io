# YA-PROP

![YA-PROP](docs/screenshots/mappa.png)

[Download the latest release](https://github.com/ic8tem/YA-PROP/releases/latest): Windows 10/11, Windows 7/8.1, Linux, Mac.

YA-PROP shows the HF propagation from your station on a layered map, computed with VOACAP. It comes from [YA-GT](https://github.com/ic8tem/ya-gt), without the PSKReporter spot display (who hears me, who I hear): here spots are only used to check and correct the forecast.

**What it does:** forecast maps: propagation quality per band (reference station, 100 W and isotropic antenna), "where I get to" with your own antenna, height, power and mode, SNR, reliability, best band, MUF by world area; any UTC hour and a 24-hour animation; a tab with all bands side by side · sporadic E: foEs, Es MUF and probability at 50 MHz, from monthly statistics corrected with GIRO ionosondes · forecast to a destination (click the map, or type a locator or a callsign): 24 UTC hours, 160-10 m, reliability, SNR, MUF, best band, short and long path · your antenna (ready-made, one per band, VOACAP files, the 71 VOACAP antennas, lobes imported from YA-NEC) over flat ground or real terrain (YA-NEC's HFTA-style calculation on Copernicus GLO-30) · FT8 activity around your station by band and world area, from PSKReporter, RBN, DM4X or a DX cluster of your choice (58 listed nodes, DXMAPS, two addresses of your own) · daily eSSN and Kp, correction with the last-hour spots, yours and those of nearby FT8 stations (weighted mean, area by area) · 360° terrain horizon with mountains up to 100 km · KC2G MUF/foF2, GIRO ionosondes, greyline, NOAA aurora, LoTW and log squares, your UDP decodes · Mercator or azimuthal map, borders always on, optional WWL squares, labels for DXCC entities, call areas and IOTA groups (the IOTA list is downloaded separately from iota-world.org).

HF only, up to 50 MHz. Guide to the maps, with thresholds and limits (in Italian): [docs/PROPAGAZIONE.md](docs/PROPAGAZIONE.md).

**Being prepared:** translations of the new texts, testing, packages.

By **Costantino Cerrotta • IC8TEM**. GNU GPL version 3. Credits as listed above.
