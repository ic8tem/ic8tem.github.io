[English](Sources) · [Italiano](Sources-it) · [Deutsch](Sources-de) · [Nederlands](Sources-nl) · [Français](Sources-fr) · [Español](Sources-es) · [Português](Sources-pt) · [Português (Brasil)](Sources-pt-br) · **Dansk** · [Norsk](Sources-nb) · [Svenska](Sources-sv) · [Íslenska](Sources-is) · [Eesti](Sources-et) · [Lietuvių](Sources-lt) · [Latviešu](Sources-lv) · [Polski](Sources-pl) · [Čeština](Sources-cs) · [Magyar](Sources-hu) · [Română](Sources-ro) · [Ελληνικά](Sources-el) · [Русский](Sources-ru) · [Українська](Sources-uk) · [Türkçe](Sources-tr) · [Afrikaans](Sources-af) · [العربية](Sources-ar) · [עברית](Sources-he) · [اردو](Sources-ur) · [हिन्दी](Sources-hi) · [বাংলা](Sources-bn) · [ไทย](Sources-th) · [Bahasa Indonesia](Sources-id) · [Tagalog](Sources-tl) · [日本語](Sources-ja) · [한국어](Sources-ko) · [中文](Sources-zh) · [中文 (繁體)](Sources-zh-tw)

# Kilder

*Fane: Tekniske dokumenter › Kilder.*

[![Kilder](https://raw.githubusercontent.com/ic8tem/YA-MS/main/docs/screenshots/en-3_1.png)](https://raw.githubusercontent.com/ic8tem/YA-MS/main/docs/screenshots/en-3_1.png)

Fanen **Kilder** opregner alle de værker, YA-MS bygger på, grupperet som nedenfor (teksten kan markeres, så du kan kopiere referencerne). De samme kilder, nummereret, afslutter beregningsmanualen (`doc/YA-MS_manuale_calcoli.docx`) og dokumentet [Forklaring af effektivitetsberegningen](Efficiency-Explanation-da).

## HOVEDKILDE

| Kilde | Brugt til |
|---|---|
| Costantino Cerrotta **IC8TEM**, Gianluigi "Gigi" Sartori **IV3GTH** – *"METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese"* (Radio Rivista 12/2026, 1/2027) | Spor i E-laget i ca. 90 km højde (SKiYMET-radar), jordradius 6372,7955 km, elevationsformlen, Hot A / Hot B, side-scatter 10–30°, strækningsdæmpning, mindste signal −130 dBm, IARU-pingvarigheder, sporadisk maksimum kl. 06 UTC |

## EFFEKTIVITET: BEREGNING OG TEORI

| Kilde | Brugt til |
|---|---|
| Ilkka Yrjölä **OH5IY** – MS-Soft, www.kolumbus.fi/oh5iy (historisk websted) | Begrebet sværmeffektivitet; gennemsnitlig strækningsdæmpning 200 dB |
| Wilhelm Rauh **DL5MCG** – MCG_MS, MS Efficiency Calculator v1.61, qsl.net/dl5mcg | Effektivitet på fire faste retninger (sammenligning) |
| Ingolf **SM6FHZ** – *"432 MHz Meteorscatter, Challenges and Techniques"*, 45th Nordic VUSHF, maj 2025 | λ³- og λ²-reglerne, midtpunkt, bedste retning (radiantens az ±90°) |
| D.W.R. **McKinley** – *Meteor Science and Engineering*, McGraw-Hill, 1961 | Spejlende refleksion, ligningen for underdense spor |
| John **GM8JBJ** – Meteor scatter path loss, hamradio.engineering (efter Kaiser & Closs 1952) | 172–190 dB strækningsdæmpning beregnet af John Worsnop **G4BAO** (ph.d.-afhandling), ca. 6 dB mindre for spor på linje med strækningen; sidens egen tabel med 182 dB bruges ikke (se [Geometri og dæmpning](Geometry-and-Path-Loss-da)) |
| Shelby **W8WN** – qsl.net/w8wn/hscw (forskydningstabellen fra AMS Bulletin 203) | Optimal elevation og forskydning, hot spots 50–150 km |
| **LZ2HV** – MSHV | Hot A / Hot B (sammenligning; i manualen) |
| Klaus von der Heide **DJ5HG** – QTFGUI og manualen "QTFGUI Help" (2007) | Loven om keglespredning; testtilfældet Hamborg – Barcelona under Quadrantiderne, brugt til at verificere modellen |
| Jens **DF5HC** – *"Meteorscatter auf UKW"*, DARC-konference, januar 2018 | Formlen for bedste retning af **DH9GCD**; keglespredning og valg af HOT-A / HOT-B af DJ5HG; nyttig radiant 20–70°; bedste afstand 1300–1500 km; sporadiske meteorer af KB0VUK |
| L. Edwards VE7BQH - Yagi-forstærkningstabeller for 50, 144 og 432 MHz: dxmaps.com/VE7BQH6.html, dxmaps.com/VE7BQH.html, atlas.dxmaps.com/VE7BQH70.html (kopier på qsl.net/dk7zb og sm2cew.com). | 50 MHz: 7,36 log(L/λ) + 11,67 · 144 MHz: 8,27 log(L/λ) + 11,31 · 432 MHz: 8,68 log(L/λ) + 11,03 (dBi) |
| G. Hoch DL6WU - "Extremely Long Yagi Antennas", VHF Communications 14, 3/1982, s. 130-138, fig. 1 (primær kilde); kurven gengives også af W8IO, www.w8io.com. | G(dBi) = 7,81 log(L/λ) + 11,35 (W8IO: 7,773 log + 11,43) |
| J.D. **Kraus** – *Antennas*, McGraw-Hill | G = 41253 / (θE·θH) |
| L.B. Cebik **W4RNL** – *Long-Boom Yagi Rules of Thumb: A Comparison with Modeling Data*; *Appreciating DL6WU Wide-Band Long-Boom Yagi Design*; *70-CM Yagi Stacks Part 2* (VK3AUU-Yagi'er af David Tanner) | NEC-simuleringer brugt til at verificere forstærkningskurven og korrigere den vandrette lap (0,93 × Kraus) |
| John Drew **VK5DJ** – Yagi Calculator | Forstærkningsestimater for varianterne VK3AUU, WA2PHW og DJ9BV |
| J. **Meeus** – *Astronomical Algorithms*, 2. udg., Willmann-Bell, 1998 | Juliansk dag, stjernetid, solens længde, azimut/elevation (i manualen) |
| National Geospatial-Intelligence Agency – *World Geodetic System 1984* (NGA.STND.0036, 2014; NIMA TR8350.2) | WGS84-ellipsoiden (stationernes og sporenes positioner) |
| C. F. F. **Karney** – *Algorithms for geodesics*, Journal of Geodesy 87 (2013) 43–55; GeographicLib | Afstand, azimut og midtpunkt på geodæten |

## SVÆRMDATA

| Kilde | Brugt til |
|---|---|
| International Meteor Organization – Meteor Shower Calendar 2026 (og 2027), www.imo.net, tabel 5, 6 og 7 | Radianter, λ max, v, r, ZHR, Antihelion-kilden, datoer og tidspunkter for maksima |
| Rossano **IZ5TEK** – www.aripisa.it/images/pdf/scattertek.pdf | Sværmdata |

## LIVE RADARDATA

| Kilde | Brugt til |
|---|---|
| Collm-meteorradaren, Leipzig Universitet (LIM) og IAP Kühlungsborn – wetterdaten.meteo.uni-leipzig.de/radar_flux.php | Meteorflux pr. time og sporhøjder ([Radarflux](Radar-Flux-da)) |
| Sodankylä Geophysical Observatory – sgo.fi/Data/RealTime/meteorRadar.php | Billede med meteortællinger |
| DL1DBC – Swan Meteor Skyview, swan.ms | Forbillede for himmelkuplens grafik |
| SM6FHZ – RadiantCalc | Polardiagram med den bedste retning |
| Natural Earth – kystlinjer og grænser 1:50 millioner, offentligt domæne, www.naturalearthdata.com | Europakort |
| RMOB, Radio Meteor Observatories On Line (Pierre Terrier) – www.rmob.org; månedlige bulletiner rmob.org/rmobtext | GRAVES-observatører på 143,050 MHz (Venedigs planetarium, Faenza, Rovereto m.fl.) til sammenligning |

## GRAVES-RADAR

| Kilde | Brugt til |
|---|---|
| Rob Hardenberg **PE1ITR** – *"The 143.050 MHz Graves Radar, a VHF Beacon"* (DUBUS 4/2007) og *"Graves Radar Update April 2021"* – pe1itr.com/graves | Sektorer, trin, trintiming 0,8 s / 3,2 s |
| Bolidozor wiki, "Graves" | Antennegrupper, sektorer og strålens timing |
| Wikipedia, "GRAVES (system)" | Sender i Broye-lès-Pesmes (47,348° N 5,515° Ø) |

Se [GRAVES-radar](GRAVES-Radar-da).

## ANDRE REFERENCER FRA ARTIKLEN

G3WZT, DH8BQA, geekshed.co.uk, WSJT-X-manualen, WB2FKO (pings), IU6GIR (aktivitet på 143,050 MHz), IARU Region 1 VHF Handbook.

## Konstanter med kilde

`data/regole_sperimentali.csv` opregner de konstanter og regler, programmet bruger, hver med sin kilde (typisk sporhøjde, højdeinterval, jordradius, λ³- / λ²-reglerne, IARU-pingvarigheder, strækningsdæmpninger, mindste signal, vejledende EIRP, sporadisk maksimum, nyttige afstande på 432 MHz, bedste retning, maksimal nyttig radiantelevation på 432 MHz, side-scatter).

> Radardata tilhører de respektive institutioner. Der skal bedes om tilladelse, før de hentes automatisk i et distribueret program.
