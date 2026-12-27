**English** · [Italiano](Credits-and-Thanks-it) · [Deutsch](Credits-and-Thanks-de) · [Nederlands](Credits-and-Thanks-nl) · [Français](Credits-and-Thanks-fr) · [Español](Credits-and-Thanks-es) · [Português](Credits-and-Thanks-pt) · [Português (Brasil)](Credits-and-Thanks-pt-br) · [Dansk](Credits-and-Thanks-da) · [Norsk](Credits-and-Thanks-nb) · [Svenska](Credits-and-Thanks-sv) · [Íslenska](Credits-and-Thanks-is) · [Eesti](Credits-and-Thanks-et) · [Lietuvių](Credits-and-Thanks-lt) · [Latviešu](Credits-and-Thanks-lv) · [Polski](Credits-and-Thanks-pl) · [Čeština](Credits-and-Thanks-cs) · [Magyar](Credits-and-Thanks-hu) · [Română](Credits-and-Thanks-ro) · [Ελληνικά](Credits-and-Thanks-el) · [Русский](Credits-and-Thanks-ru) · [Українська](Credits-and-Thanks-uk) · [Türkçe](Credits-and-Thanks-tr) · [Afrikaans](Credits-and-Thanks-af) · [العربية](Credits-and-Thanks-ar) · [עברית](Credits-and-Thanks-he) · [اردو](Credits-and-Thanks-ur) · [हिन्दी](Credits-and-Thanks-hi) · [বাংলা](Credits-and-Thanks-bn) · [ไทย](Credits-and-Thanks-th) · [Bahasa Indonesia](Credits-and-Thanks-id) · [Tagalog](Credits-and-Thanks-tl) · [日本語](Credits-and-Thanks-ja) · [한국어](Credits-and-Thanks-ko) · [中文](Credits-and-Thanks-zh) · [中文 (繁體)](Credits-and-Thanks-zh-tw)

# Credits and thanks

YA-MS stands on the work of many radio amateurs, scientists and institutions. Data, tables, articles and measurements belong to those who produced them; the full references are in the [Sources](Sources) tab and at the end of the calculation manual.

## License: PolyForm Noncommercial 1.0.0

YA-MS is free of charge for any noncommercial use (personal, amateur radio, study and research, also by schools, associations and public bodies) under the PolyForm Noncommercial License 1.0.0 (file [LICENSE.md](https://github.com/ic8tem/YA-MS/blob/main/LICENSE.md); the English text is authoritative). Commercial use is not allowed without the author's permission. It is distributed without any warranty. Versions up to 1.8.27 remain under the GNU GPL-3.0.

## Thanks

- **IV3GTH** Gigi — for the ongoing exchange of views on meteor scatter
- **IC8FAX** Giacobbe — for the idea of the forecasting software and for the requests along the way

## Main source

**Costantino Cerrotta IC8TEM** and **Gianluigi "Gigi" Sartori IV3GTH** – *"METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese"* (Radio Rivista 12/2026, 1/2027). From it: trail height about 90 km, Earth radius, the elevation formula, the common zone, Hot A / Hot B and side-scatter, path-loss references, minimum signal and IARU ping durations.

## Radio amateurs

| Who | Contribution used in YA-MS |
|---|---|
| **OH5IY** Ilkka Yrjölä | MS-Soft: the concept of shower efficiency; 200 dB average path loss |
| **DL5MCG** Wilhelm Rauh | MCG_MS, MS Efficiency Calculator (comparison) |
| **SM6FHZ** Ingolf | λ³ / λ² rules between bands, best direction (radiant az ±90°), midpoint, useful distances on 432 MHz (VUSHF 2025); RadiantCalc |
| **DJ5HG** Klaus von der Heide | QTFGUI and its manual: cone scattering law, HOT-A / HOT-B choice, Hamburg – Barcelona test case |
| **DH9GCD** and **DF5HC** Jens | Best-direction formula sin El · cos El · sin(P − Az), useful radiant 20–70°, best distance 1300–1500 km ("Meteorscatter auf UKW", DARC 2018) |
| **KB0VUK** | Sporadic meteors (reported by DF5HC) |
| **VE7BQH** Lionel Edwards | Yagi gain tables for 50, 144 and 432 MHz: the mean line per band gives the gain used by the program |
| **DL6WU** Günter Hoch | Gain vs boom-length curve of long Yagis (reported by **W8IO**) |
| **W4RNL** L.B. Cebik | NEC models of DL6WU and VK3AUU Yagis used to verify the gain curve and correct the horizontal lobe |
| **VK3AUU** David Tanner | Yagi designs used in the check |
| **VK5DJ** John Drew | Yagi Calculator |
| **W8WN** Shelby | Optimum elevation and antenna offsets (AMS Bulletin 203 table) |
| **LZ2HV** | MSHV: Hot A / Hot B reference |
| **GM8JBJ** John | Meteor-scatter path loss; reports the 172–190 dB computed by **G4BAO** John Worsnop |
| **PE1ITR** Rob Hardenberg | GRAVES radar: sectors, steps and beam timing (DUBUS 4/2007, update 2021) |
| **DL1DBC** | Swan Meteor Skyview, reference for the sky dome graphics |
| **IZ5TEK** Rossano | Shower data (scattertek) |
| G3WZT, DH8BQA, WB2FKO, IU6GIR | Other references from the article |

## Institutions and data

| Who | Data |
|---|---|
| **International Meteor Organization (IMO)** | Meteor Shower Calendars 2026 and 2027: radiants, ZHR, peaks, Antihelion Source |
| **Leipzig University (LIM) and IAP Kühlungsborn** | Collm SKiYMET meteor radar: live flux and trail heights |
| **Sodankylä Geophysical Observatory (SGO)** | Sodankylä meteor radar image |
| **RMOB** – Radio Meteor Observatories On Line (Pierre Terrier) and its observers | Hourly radio meteor counts, GRAVES observers on 143.050 MHz |
| **Bolidozor** | GRAVES arrays, sectors and timing |
| **Natural Earth** | Coastlines and borders (public domain) |
| **IARU Region 1** | VHF Handbook: maximum ping durations |
| D.W.R. McKinley; J.D. Kraus; J. Meeus | *Meteor Science and Engineering* (1961); *Antennas*; *Astronomical Algorithms* (1998) |

Radar data belong to their institutions; permission is asked before fetching them automatically in a distributed program.

## Related program

**YAEC – Yet Another EME Calc** by IC8TEM: its GRAVES Radar tab is the mock-up of the [GRAVES radar](GRAVES-Radar) tab, and its colour schemes are reused in YA-MS.
