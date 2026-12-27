[English](Sources) · [Italiano](Sources-it) · [Deutsch](Sources-de) · [Nederlands](Sources-nl) · [Français](Sources-fr) · [Español](Sources-es) · [Português](Sources-pt) · [Português (Brasil)](Sources-pt-br) · [Dansk](Sources-da) · [Norsk](Sources-nb) · [Svenska](Sources-sv) · [Íslenska](Sources-is) · [Eesti](Sources-et) · [Lietuvių](Sources-lt) · [Latviešu](Sources-lv) · [Polski](Sources-pl) · [Čeština](Sources-cs) · **Magyar** · [Română](Sources-ro) · [Ελληνικά](Sources-el) · [Русский](Sources-ru) · [Українська](Sources-uk) · [Türkçe](Sources-tr) · [Afrikaans](Sources-af) · [العربية](Sources-ar) · [עברית](Sources-he) · [اردو](Sources-ur) · [हिन्दी](Sources-hi) · [বাংলা](Sources-bn) · [ไทย](Sources-th) · [Bahasa Indonesia](Sources-id) · [Tagalog](Sources-tl) · [日本語](Sources-ja) · [한국어](Sources-ko) · [中文](Sources-zh) · [中文 (繁體)](Sources-zh-tw)

# Források

*Fül: Műszaki dokumentumok › Források.*

[![Források](https://raw.githubusercontent.com/ic8tem/YA-MS/main/docs/screenshots/en-3_1.png)](https://raw.githubusercontent.com/ic8tem/YA-MS/main/docs/screenshots/en-3_1.png)

A **Források** fül felsorolja az összes művet, amelyre a YA-MS épül, az alábbiak szerint csoportosítva (a szöveg kijelölhető, így a hivatkozások kimásolhatók). Ugyanezek a források számozva zárják a számítási kézikönyvet (`doc/YA-MS_manuale_calcoli.docx`) és a [A hatásfok számításának magyarázata](Efficiency-Explanation-hu) dokumentumot.

## FŐ FORRÁS

| Forrás | Felhasználás |
|---|---|
| Costantino Cerrotta **IC8TEM**, Gianluigi „Gigi” Sartori **IV3GTH** – *„METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese”* (Radio Rivista 12/2026, 1/2027) | Nyomok az E-rétegben kb. 90 km-en (SKiYMET radar), földsugár 6372,7955 km, elevációs képlet, Hot A / Hot B, oldalszórás 10–30°, útcsillapítás, −130 dBm minimális jel, IARU-pingidőtartamok, sporadikus csúcs 06 UTC-kor |

## HATÉKONYSÁG: SZÁMÍTÁS ÉS ELMÉLET

| Forrás | Felhasználás |
|---|---|
| Ilkka Yrjölä **OH5IY** – MS-Soft, www.kolumbus.fi/oh5iy (archív oldal) | A rajhatékonyság fogalma; 200 dB átlagos útcsillapítás |
| Wilhelm Rauh **DL5MCG** – MCG_MS, MS Efficiency Calculator v1.61, qsl.net/dl5mcg | Hatékonyság négy rögzített irányra (összehasonlítás) |
| Ingolf **SM6FHZ** – *„432 MHz Meteorscatter, Challenges and Techniques”*, 45. Nordic VUSHF, 2025. május | λ³- és λ²-szabályok, felezőpont, legjobb irány (radiáns az. ±90°) |
| D.W.R. **McKinley** – *Meteor Science and Engineering*, McGraw-Hill, 1961 | Tükrös reflexió, az alulsűrű nyom egyenlete |
| John **GM8JBJ** – Meteor scatter path loss, hamradio.engineering (Kaiser & Closs 1952 alapján) | A John Worsnop **G4BAO** által (doktori értekezésében) számított 172–190 dB-es útcsillapítás, kb. 6 dB-lel kevesebb az útvonallal egy irányba eső nyomoknál; az oldal saját 182 dB-es táblázatát nem használja (lásd: [Geometria és útcsillapítás](Geometry-and-Path-Loss-hu)) |
| Shelby **W8WN** – qsl.net/w8wn/hscw (az AMS Bulletin 203 eltérítési táblázata) | Optimális eleváció és eltérítés, hot spotok 50–150 km-re |
| **LZ2HV** – MSHV | Hot A / Hot B (összehasonlítás; a kézikönyvben) |
| Klaus von der Heide **DJ5HG** – QTFGUI és a „QTFGUI Help” kézikönyv (2007) | Kúpos szórási törvény; a Hamburg – Barcelona Quadrantidák-teszteset a modell ellenőrzéséhez |
| Jens **DF5HC** – *„Meteorscatter auf UKW”*, DARC-konferencia, 2018. január | **DH9GCD** legjobbirány-képlete; kúpos szórás és a HOT-A / HOT-B választás DJ5HG szerint; hasznos radiáns 20–70°; legjobb távolság 1300–1500 km; sporadikus meteorok KB0VUK szerint |
| L. Edwards VE7BQH - Yagi-nyereségtáblázatok 50, 144 és 432 MHz-re: dxmaps.com/VE7BQH6.html, dxmaps.com/VE7BQH.html, atlas.dxmaps.com/VE7BQH70.html (másolatok: qsl.net/dk7zb és sm2cew.com). | 50 MHz: 7,36 log(L/λ) + 11,67 · 144 MHz: 8,27 log(L/λ) + 11,31 · 432 MHz: 8,68 log(L/λ) + 11,03 (dBi) |
| G. Hoch DL6WU - "Extremely Long Yagi Antennas", VHF Communications 14, 3/1982, 130-138. o., 1. ábra (elsődleges forrás); a görbét W8IO is közli, www.w8io.com. | G(dBi) = 7,81 log(L/λ) + 11,35 (W8IO: 7,773 log + 11,43) |
| J.D. **Kraus** – *Antennas*, McGraw-Hill | G = 41253 / (θE·θH) |
| L.B. Cebik **W4RNL** – *Long-Boom Yagi Rules of Thumb: A Comparison with Modeling Data*; *Appreciating DL6WU Wide-Band Long-Boom Yagi Design*; *70-CM Yagi Stacks Part 2* (David Tanner VK3AUU-Yagijai) | NEC-szimulációk a nyereséggörbe ellenőrzéséhez és a vízszintes nyaláb korrekciójához (0,93 × Kraus) |
| John Drew **VK5DJ** – Yagi Calculator | Nyereségbecslések a VK3AUU, WA2PHW és DJ9BV változatokra |
| J. **Meeus** – *Astronomical Algorithms*, 2. kiadás, Willmann-Bell, 1998 | Julián dátum, csillagidő, napközépponti hosszúság, azimut/eleváció (a kézikönyvben) |
| National Geospatial-Intelligence Agency – *World Geodetic System 1984* (NGA.STND.0036, 2014; NIMA TR8350.2) | WGS84 ellipszoid (az állomások és a nyomok helyzete) |
| C. F. F. **Karney** – *Algorithms for geodesics*, Journal of Geodesy 87 (2013) 43–55; GeographicLib | Távolság, azimut és felezőpont a geodetikus vonalon |

## RAJADATOK

| Forrás | Felhasználás |
|---|---|
| International Meteor Organization – Meteor Shower Calendar 2026 (és 2027), www.imo.net, 5., 6. és 7. táblázat | Radiánsok, λ max, v, r, ZHR, Antihelion-forrás, a csúcsok dátuma és időpontja |
| Rossano **IZ5TEK** – www.aripisa.it/images/pdf/scattertek.pdf | Rajadatok |

## ÉLŐ RADARADATOK

| Forrás | Felhasználás |
|---|---|
| Collmi meteorradar, Lipcsei Egyetem (LIM) és IAP Kühlungsborn – wetterdaten.meteo.uni-leipzig.de/radar_flux.php | Óránkénti meteorfluxus és nyommagasságok ([Radarfluxus](Radar-Flux-hu)) |
| Sodankylä Geofizikai Obszervatórium – sgo.fi/Data/RealTime/meteorRadar.php | Meteorszám-kép |
| DL1DBC – Swan Meteor Skyview, swan.ms | Az égbolt-kupola grafikájának mintája |
| SM6FHZ – RadiantCalc | Poláris diagram a legjobb iránnyal |
| Natural Earth – 1:50 milliós partvonalak és határok, közkincs, www.naturalearthdata.com | Európa-térkép |
| RMOB, Radio Meteor Observatories On Line (Pierre Terrier) – www.rmob.org; havi közlönyök: rmob.org/rmobtext | A GRAVES-t 143,050 MHz-en figyelő megfigyelők (Velencei Planetárium, Faenza, Rovereto és mások) összehasonlításhoz |

## GRAVES-RADAR

| Forrás | Felhasználás |
|---|---|
| Rob Hardenberg **PE1ITR** – *„The 143.050 MHz Graves Radar, a VHF Beacon”* (DUBUS 4/2007) és *„Graves Radar Update April 2021”* – pe1itr.com/graves | Szektorok, lépések, 0,8 s / 3,2 s lépésidőzítés |
| Bolidozor-wiki, „Graves” | Antennarendszerek, szektorok és a nyaláb időzítése |
| Wikipédia, „GRAVES (system)” | Adó Broye-lès-Pesmes-ben (é. sz. 47,348°, k. h. 5,515°) |

Lásd: [GRAVES-radar](GRAVES-Radar-hu).

## A CIKK TOVÁBBI HIVATKOZÁSAI

G3WZT, DH8BQA, geekshed.co.uk, WSJT-X-kézikönyv, WB2FKO (pingek), IU6GIR (143,050 MHz-es aktivitás), IARU Region 1 VHF Handbook.

## Állandók a forrásukkal

A `data/regole_sperimentali.csv` felsorolja a program által használt állandókat és szabályokat, mindegyiket a forrásával (tipikus nyommagasság, magassági tartomány, földsugár, λ³ / λ² szabályok, IARU-pingidőtartamok, útcsillapítások, minimális jel, tájékoztató EIRP, sporadikus csúcs, hasznos távolságok 432 MHz-en, legjobb irány, legnagyobb hasznos radiánseleváció 432 MHz-en, oldalszórás).

> A radaradatok az illető intézmények tulajdonát képezik. Mielőtt egy terjesztett program automatikusan letöltené őket, engedélyt kell kérni.
