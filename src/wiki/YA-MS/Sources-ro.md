[English](Sources) · [Italiano](Sources-it) · [Deutsch](Sources-de) · [Nederlands](Sources-nl) · [Français](Sources-fr) · [Español](Sources-es) · [Português](Sources-pt) · [Português (Brasil)](Sources-pt-br) · [Dansk](Sources-da) · [Norsk](Sources-nb) · [Svenska](Sources-sv) · [Íslenska](Sources-is) · [Eesti](Sources-et) · [Lietuvių](Sources-lt) · [Latviešu](Sources-lv) · [Polski](Sources-pl) · [Čeština](Sources-cs) · [Magyar](Sources-hu) · **Română** · [Ελληνικά](Sources-el) · [Русский](Sources-ru) · [Українська](Sources-uk) · [Türkçe](Sources-tr) · [Afrikaans](Sources-af) · [العربية](Sources-ar) · [עברית](Sources-he) · [اردو](Sources-ur) · [हिन्दी](Sources-hi) · [বাংলা](Sources-bn) · [ไทย](Sources-th) · [Bahasa Indonesia](Sources-id) · [Tagalog](Sources-tl) · [日本語](Sources-ja) · [한국어](Sources-ko) · [中文](Sources-zh) · [中文 (繁體)](Sources-zh-tw)

# Surse

*Filă: Documente tehnice › Surse.*

[![Surse](https://raw.githubusercontent.com/ic8tem/YA-MS/main/docs/screenshots/en-3_1.png)](https://raw.githubusercontent.com/ic8tem/YA-MS/main/docs/screenshots/en-3_1.png)

Fila **Surse** enumeră fiecare lucrare pe care se bazează YA-MS, grupate ca mai jos (textul este selectabil, astfel încât puteți copia referințele). Aceleași surse, numerotate, încheie manualul de calcul (`doc/YA-MS_manuale_calcoli.docx`) și documentul [Explicația calculului eficienței](Efficiency-Explanation-ro).

## SURSA PRINCIPALĂ

| Sursă | Folosită pentru |
|---|---|
| Costantino Cerrotta **IC8TEM**, Gianluigi "Gigi" Sartori **IV3GTH** – *"METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese"* (Radio Rivista 12/2026, 1/2027) | Urme în stratul E la aproximativ 90 km (radar SKiYMET), raza Pământului 6372,7955 km, formula elevației, Hot A / Hot B, side-scatter 10–30°, atenuarea pe traseu, semnalul minim −130 dBm, duratele ping IARU, maximul sporadicilor la 06 UTC |

## EFICIENȚA: CALCUL ȘI TEORIE

| Sursă | Folosită pentru |
|---|---|
| Ilkka Yrjölä **OH5IY** – MS-Soft, www.kolumbus.fi/oh5iy (site istoric) | Conceptul de eficiență a roiului; atenuarea medie pe traseu de 200 dB |
| Wilhelm Rauh **DL5MCG** – MCG_MS, MS Efficiency Calculator v1.61, qsl.net/dl5mcg | Eficiența pe patru direcții fixe (comparație) |
| Ingolf **SM6FHZ** – *"432 MHz Meteorscatter, Challenges and Techniques"*, al 45-lea Nordic VUSHF, mai 2025 | Regulile λ³ și λ², punctul median, direcția optimă (az. radiant ±90°) |
| D.W.R. **McKinley** – *Meteor Science and Engineering*, McGraw-Hill, 1961 | Reflexia speculară, ecuația urmei subdense |
| John **GM8JBJ** – Meteor scatter path loss, hamradio.engineering (după Kaiser & Closs 1952) | Atenuarea pe traseu de 172–190 dB calculată de John Worsnop **G4BAO** (teza de doctorat), cu aproximativ 6 dB mai puțin pentru urmele aliniate cu traseul; tabelul cu 182 dB al paginii nu este folosit (vedeți [Geometrie și atenuare pe traseu](Geometry-and-Path-Loss-ro)) |
| Shelby **W8WN** – qsl.net/w8wn/hscw (tabelul de decalaje din AMS Bulletin 203) | Elevația și decalajul optime, hot spot-uri la 50–150 km |
| **LZ2HV** – MSHV | Hot A / Hot B (comparație; în manual) |
| Klaus von der Heide **DJ5HG** – QTFGUI și manualul „QTFGUI Help” (2007) | Legea împrăștierii pe con; cazul de test Hamburg – Barcelona cu Quadrantidele folosit pentru verificarea modelului |
| Jens **DF5HC** – *"Meteorscatter auf UKW"*, conferința DARC, ianuarie 2018 | Formula direcției optime a lui **DH9GCD**; împrăștierea pe con și alegerea HOT-A / HOT-B de DJ5HG; radiant util 20–70°; distanța optimă 1300–1500 km; meteorii sporadici după KB0VUK |
| L. Edwards VE7BQH - tabele de câștig pentru antene Yagi la 50, 144 și 432 MHz: dxmaps.com/VE7BQH6.html, dxmaps.com/VE7BQH.html, atlas.dxmaps.com/VE7BQH70.html (copii pe qsl.net/dk7zb și sm2cew.com). | 50 MHz: 7,36 log(L/λ) + 11,67 · 144 MHz: 8,27 log(L/λ) + 11,31 · 432 MHz: 8,68 log(L/λ) + 11,03 (dBi) |
| G. Hoch DL6WU - "Extremely Long Yagi Antennas", VHF Communications 14, 3/1982, pp. 130-138, fig. 1 (sursă primară); curbă redată și de W8IO, www.w8io.com. | G(dBi) = 7,81 log(L/λ) + 11,35 (W8IO: 7,773 log + 11,43) |
| J.D. **Kraus** – *Antennas*, McGraw-Hill | G = 41253 / (θE·θH) |
| L.B. Cebik **W4RNL** – *Long-Boom Yagi Rules of Thumb: A Comparison with Modeling Data*; *Appreciating DL6WU Wide-Band Long-Boom Yagi Design*; *70-CM Yagi Stacks Part 2* (antenele Yagi VK3AUU de David Tanner) | Simulări NEC folosite pentru a verifica curba câștigului și a corecta lobul orizontal (0,93 × Kraus) |
| John Drew **VK5DJ** – Yagi Calculator | Estimări ale câștigului pentru variantele VK3AUU, WA2PHW și DJ9BV |
| J. **Meeus** – *Astronomical Algorithms*, ed. a 2-a, Willmann-Bell, 1998 | Ziua iuliană, timpul sideral, longitudinea solară, azimut/elevație (în manual) |
| National Geospatial-Intelligence Agency – *World Geodetic System 1984* (NGA.STND.0036, 2014; NIMA TR8350.2) | Elipsoidul WGS84 (pozițiile stațiilor și ale urmelor) |
| C. F. F. **Karney** – *Algorithms for geodesics*, Journal of Geodesy 87 (2013) 43–55; GeographicLib | Distanța, azimutul și punctul de mijloc pe geodezică |

## DATE DESPRE ROIURI

| Sursă | Folosită pentru |
|---|---|
| International Meteor Organization – Meteor Shower Calendar 2026 (și 2027), www.imo.net, tabelele 5, 6 și 7 | Radianți, λ max, v, r, ZHR, Sursa Antihelion, datele și orele maximelor |
| Rossano **IZ5TEK** – www.aripisa.it/images/pdf/scattertek.pdf | Date despre roiuri |

## DATE RADAR LIVE

| Sursă | Folosită pentru |
|---|---|
| Radarul de meteori din Collm, Universitatea din Leipzig (LIM) și IAP Kühlungsborn – wetterdaten.meteo.uni-leipzig.de/radar_flux.php | Fluxul orar de meteori și înălțimile urmelor ([Flux radar](Radar-Flux-ro)) |
| Observatorul Geofizic Sodankylä – sgo.fi/Data/RealTime/meteorRadar.php | Imaginea cu numărul de meteori |
| DL1DBC – Swan Meteor Skyview, swan.ms | Referință pentru grafica bolții cerești |
| SM6FHZ – RadiantCalc | Diagrama polară cu direcția optimă |
| Natural Earth – linii de coastă și granițe la 1:50 milioane, domeniu public, www.naturalearthdata.com | Harta Europei |
| RMOB, Radio Meteor Observatories On Line (Pierre Terrier) – www.rmob.org; buletine lunare rmob.org/rmobtext | Observatorii GRAVES pe 143,050 MHz (Planetariul din Veneția, Faenza, Rovereto și alții) pentru comparație |

## RADARUL GRAVES

| Sursă | Folosită pentru |
|---|---|
| Rob Hardenberg **PE1ITR** – *"The 143.050 MHz Graves Radar, a VHF Beacon"* (DUBUS 4/2007) și *"Graves Radar Update April 2021"* – pe1itr.com/graves | Sectoare, pași, durata pasului de 0,8 s / 3,2 s |
| Wiki-ul Bolidozor, „Graves” | Rețele, sectoare și sincronizarea fasciculului |
| Wikipedia, „GRAVES (system)” | Emițătorul de la Broye-lès-Pesmes (47,348° N 5,515° E) |

Vedeți [Radar GRAVES](GRAVES-Radar-ro).

## ALTE REFERINȚE DIN ARTICOL

G3WZT, DH8BQA, geekshed.co.uk, manualul WSJT-X, WB2FKO (ping-uri), IU6GIR (activitatea pe 143,050 MHz), IARU Region 1 VHF Handbook.

## Constante cu sursa lor

`data/regole_sperimentali.csv` enumeră constantele și regulile folosite de program, fiecare cu sursa sa (înălțimea tipică a urmei, intervalul de înălțimi, raza Pământului, regulile λ³ / λ², duratele ping IARU, atenuările pe traseu, semnalul minim, EIRP orientativ, maximul sporadicilor, distanțele utile la 432 MHz, direcția optimă, elevația maximă utilă a radiantului la 432 MHz, side-scatter).

> Datele radar aparțin instituțiilor lor. Trebuie cerută permisiunea înainte de a le descărca automat într-un program distribuit.
