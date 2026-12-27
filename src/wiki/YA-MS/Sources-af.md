[English](Sources) · [Italiano](Sources-it) · [Deutsch](Sources-de) · [Nederlands](Sources-nl) · [Français](Sources-fr) · [Español](Sources-es) · [Português](Sources-pt) · [Português (Brasil)](Sources-pt-br) · [Dansk](Sources-da) · [Norsk](Sources-nb) · [Svenska](Sources-sv) · [Íslenska](Sources-is) · [Eesti](Sources-et) · [Lietuvių](Sources-lt) · [Latviešu](Sources-lv) · [Polski](Sources-pl) · [Čeština](Sources-cs) · [Magyar](Sources-hu) · [Română](Sources-ro) · [Ελληνικά](Sources-el) · [Русский](Sources-ru) · [Українська](Sources-uk) · [Türkçe](Sources-tr) · **Afrikaans** · [العربية](Sources-ar) · [עברית](Sources-he) · [اردو](Sources-ur) · [हिन्दी](Sources-hi) · [বাংলা](Sources-bn) · [ไทย](Sources-th) · [Bahasa Indonesia](Sources-id) · [Tagalog](Sources-tl) · [日本語](Sources-ja) · [한국어](Sources-ko) · [中文](Sources-zh) · [中文 (繁體)](Sources-zh-tw)

# Bronne

*Oortjie: Tegniese dokumente › Bronne.*

[![Bronne](https://raw.githubusercontent.com/ic8tem/YA-MS/main/docs/screenshots/en-3_1.png)](https://raw.githubusercontent.com/ic8tem/YA-MS/main/docs/screenshots/en-3_1.png)

Die oortjie **Bronne** lys elke werk waarop YA-MS gebou is, gegroepeer soos hieronder (die teks is kiesbaar, sodat jy die verwysings kan kopieer). Dieselfde bronne, genommer, sluit die berekeningshandleiding (`doc/YA-MS_manuale_calcoli.docx`) en die dokument [Verduideliking van die doeltreffendheidsberekening](Efficiency-Explanation-af) af.

## HOOFBRON

| Bron | Gebruik vir |
|---|---|
| Costantino Cerrotta **IC8TEM**, Gianluigi "Gigi" Sartori **IV3GTH** – *"METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese"* (Radio Rivista 12/2026, 1/2027) | Spore in die E-laag op ongeveer 90 km (SKiYMET-radar), aardradius 6372,7955 km, elevasieformule, Hot A / Hot B, side-scatter 10–30°, padverlies, minimum sein −130 dBm, IARU-pingduurtes, sporadiese maksimum om 06 UTC |

## DOELTREFFENDHEID: BEREKENING EN TEORIE

| Bron | Gebruik vir |
|---|---|
| Ilkka Yrjölä **OH5IY** – MS-Soft, www.kolumbus.fi/oh5iy (historiese webwerf) | Konsep van swermdoeltreffendheid; gemiddelde padverlies van 200 dB |
| Wilhelm Rauh **DL5MCG** – MCG_MS, MS Efficiency Calculator v1.61, qsl.net/dl5mcg | Doeltreffendheid op vier vaste rigtings (vergelyking) |
| Ingolf **SM6FHZ** – *"432 MHz Meteorscatter, Challenges and Techniques"*, 45ste Nordic VUSHF, Mei 2025 | λ³- en λ²-reëls, middelpunt, beste rigting (radiant-az ±90°) |
| D.W.R. **McKinley** – *Meteor Science and Engineering*, McGraw-Hill, 1961 | Spekulêre refleksie, vergelyking vir onderdigte spore |
| John **GM8JBJ** – Meteor scatter path loss, hamradio.engineering (volgens Kaiser & Closs 1952) | 172–190 dB padverlies bereken deur John Worsnop **G4BAO** (PhD-proefskrif), sowat 6 dB minder vir spore in lyn met die pad; die bladsy se eie 182 dB-tabel word nie gebruik nie (sien [Geometrie en padverlies](Geometry-and-Path-Loss-af)) |
| Shelby **W8WN** – qsl.net/w8wn/hscw (verskuiwingstabel van AMS Bulletin 203) | Optimale elevasie en verskuiwing, hot spots op 50–150 km |
| **LZ2HV** – MSHV | Hot A / Hot B (vergelyking; in die handleiding) |
| Klaus von der Heide **DJ5HG** – QTFGUI en die handleiding "QTFGUI Help" (2007) | Keëlverstrooiingswet; toetsgeval Hamburg – Barcelona in die Kwadrantiede, gebruik om die model te verifieer |
| Jens **DF5HC** – *"Meteorscatter auf UKW"*, DARC-konferensie, Januarie 2018 | Formule vir die beste rigting deur **DH9GCD**; keëlverstrooiing en HOT-A / HOT-B-keuse deur DJ5HG; bruikbare radiant 20–70°; beste afstand 1300–1500 km; sporadiese meteore volgens KB0VUK |
| L. Edwards VE7BQH - Yagi-winstabelle vir 50, 144 en 432 MHz: dxmaps.com/VE7BQH6.html, dxmaps.com/VE7BQH.html, atlas.dxmaps.com/VE7BQH70.html (kopieë op qsl.net/dk7zb en sm2cew.com). | 50 MHz: 7,36 log(L/λ) + 11,67 · 144 MHz: 8,27 log(L/λ) + 11,31 · 432 MHz: 8,68 log(L/λ) + 11,03 (dBi) |
| G. Hoch DL6WU - "Extremely Long Yagi Antennas", VHF Communications 14, 3/1982, bl. 130-138, fig. 1 (primêre bron); kurwe ook deur W8IO aangehaal, www.w8io.com. | G(dBi) = 7,81 log(L/λ) + 11,35 (W8IO: 7,773 log + 11,43) |
| J.D. **Kraus** – *Antennas*, McGraw-Hill | G = 41253 / (θE·θH) |
| L.B. Cebik **W4RNL** – *Long-Boom Yagi Rules of Thumb: A Comparison with Modeling Data*; *Appreciating DL6WU Wide-Band Long-Boom Yagi Design*; *70-CM Yagi Stacks Part 2* (VK3AUU-Yagi's deur David Tanner) | NEC-simulasies gebruik om die winskurwe te verifieer en die horisontale lob te korrigeer (0,93 × Kraus) |
| John Drew **VK5DJ** – Yagi Calculator | Winsskattings vir die VK3AUU-, WA2PHW- en DJ9BV-variante |
| J. **Meeus** – *Astronomical Algorithms*, 2de uitg., Willmann-Bell, 1998 | Juliaanse dag, sterretyd, sonlengte, azimut/elevasie (in die handleiding) |
| National Geospatial-Intelligence Agency – *World Geodetic System 1984* (NGA.STND.0036, 2014; NIMA TR8350.2) | WGS84-ellipsoïed (posisies van stasies en spore) |
| C. F. F. **Karney** – *Algorithms for geodesics*, Journal of Geodesy 87 (2013) 43–55; GeographicLib | Afstand, azimut en middelpunt op die geodeet |

## SWERMDATA

| Bron | Gebruik vir |
|---|---|
| International Meteor Organization – Meteor Shower Calendar 2026 (en 2027), www.imo.net, tabelle 5, 6 en 7 | Radiante, λ max, v, r, ZHR, Antihelion-bron, datums en tye van die maksimums |
| Rossano **IZ5TEK** – www.aripisa.it/images/pdf/scattertek.pdf | Swermdata |

## LEWENDE RADARDATA

| Bron | Gebruik vir |
|---|---|
| Collm-meteoorradar, Universiteit van Leipzig (LIM) en IAP Kühlungsborn – wetterdaten.meteo.uni-leipzig.de/radar_flux.php | Uurlikse meteoorvloed en spoorhoogtes ([Radarvloed](Radar-Flux-af)) |
| Sodankylä Geophysical Observatory – sgo.fi/Data/RealTime/meteorRadar.php | Meteoortellingsbeeld |
| DL1DBC – Swan Meteor Skyview, swan.ms | Verwysing vir die grafika van die hemelkoepel |
| SM6FHZ – RadiantCalc | Poolgrafiek met die beste rigting |
| Natural Earth – kuslyne en grense 1:50 miljoen, publieke domein, www.naturalearthdata.com | Kaart van Europa |
| RMOB, Radio Meteor Observatories On Line (Pierre Terrier) – www.rmob.org; maandelikse bulletins rmob.org/rmobtext | GRAVES-waarnemers op 143,050 MHz (Planetarium van Venesië, Faenza, Rovereto en ander) vir vergelyking |

## GRAVES-RADAR

| Bron | Gebruik vir |
|---|---|
| Rob Hardenberg **PE1ITR** – *"The 143.050 MHz Graves Radar, a VHF Beacon"* (DUBUS 4/2007) en *"Graves Radar Update April 2021"* – pe1itr.com/graves | Sektore, stappe, stapduur van 0,8 s / 3,2 s |
| Bolidozor-wiki, "Graves" | Skikkings, sektore en bundeltydsberekening |
| Wikipedia, "GRAVES (system)" | Sender by Broye-lès-Pesmes (47,348° N 5,515° O) |

Sien [GRAVES-radar](GRAVES-Radar-af).

## ANDER VERWYSINGS UIT DIE ARTIKEL

G3WZT, DH8BQA, geekshed.co.uk, WSJT-X-handleiding, WB2FKO (pings), IU6GIR (aktiwiteit op 143,050 MHz), IARU Streek 1 VHF Handbook.

## Konstantes met hul bron

`data/regole_sperimentali.csv` lys die konstantes en reëls wat die program gebruik, elkeen met sy bron (tipiese spoorhoogte, hoogtebereik, aardradius, λ³- / λ²-reëls, IARU-pingduurtes, padverliese, minimum sein, aanduidende EIRP, sporadiese maksimum, bruikbare afstande op 432 MHz, beste rigting, maksimum bruikbare radiantelevasie op 432 MHz, side-scatter).

> Radardata behoort aan hul instellings. Toestemming moet gevra word voordat dit outomaties in 'n verspreide program afgelaai word.
