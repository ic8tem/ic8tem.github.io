[English](Sources) · [Italiano](Sources-it) · [Deutsch](Sources-de) · [Nederlands](Sources-nl) · [Français](Sources-fr) · [Español](Sources-es) · [Português](Sources-pt) · [Português (Brasil)](Sources-pt-br) · [Dansk](Sources-da) · [Norsk](Sources-nb) · [Svenska](Sources-sv) · [Íslenska](Sources-is) · [Eesti](Sources-et) · [Lietuvių](Sources-lt) · [Latviešu](Sources-lv) · [Polski](Sources-pl) · [Čeština](Sources-cs) · [Magyar](Sources-hu) · [Română](Sources-ro) · [Ελληνικά](Sources-el) · [Русский](Sources-ru) · [Українська](Sources-uk) · [Türkçe](Sources-tr) · [Afrikaans](Sources-af) · [العربية](Sources-ar) · [עברית](Sources-he) · [اردو](Sources-ur) · [हिन्दी](Sources-hi) · [বাংলা](Sources-bn) · [ไทย](Sources-th) · [Bahasa Indonesia](Sources-id) · **Tagalog** · [日本語](Sources-ja) · [한국어](Sources-ko) · [中文](Sources-zh) · [中文 (繁體)](Sources-zh-tw)

# Mga sanggunian

*Tab: Mga teknikal na dokumento › Mga sanggunian.*

[![Mga sanggunian](https://raw.githubusercontent.com/ic8tem/YA-MS/main/docs/screenshots/en-3_1.png)](https://raw.githubusercontent.com/ic8tem/YA-MS/main/docs/screenshots/en-3_1.png)

Inililista ng tab na **Mga sanggunian** ang bawat akdang pinagbatayan ng YA-MS, nakapangkat gaya ng nasa ibaba (napipili ang teksto, kaya maaari mong kopyahin ang mga sanggunian). Ang parehong mga sanggunian, may bilang, ang nagtatapos sa manwal ng kalkulasyon (`doc/YA-MS_manuale_calcoli.docx`) at sa dokumentong [Paliwanag ng pagkalkula ng kahusayan](Efficiency-Explanation-tl).

## PANGUNAHING SANGGUNIAN

| Sanggunian | Ginamit para sa |
|---|---|
| Costantino Cerrotta **IC8TEM**, Gianluigi "Gigi" Sartori **IV3GTH** – *"METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese"* (Radio Rivista 12/2026, 1/2027) | Mga bakas sa E layer sa mga 90 km (SKiYMET radar), radius ng Daigdig 6372.7955 km, pormula ng elebasyon, Hot A / Hot B, side-scatter 10–30°, path loss, pinakamahinang signal −130 dBm, tagal ng ping ayon sa IARU, peak ng sporadic sa 06 UTC |

## EPISYENSYA: KALKULASYON AT TEORYA

| Sanggunian | Ginamit para sa |
|---|---|
| Ilkka Yrjölä **OH5IY** – MS-Soft, www.kolumbus.fi/oh5iy (makasaysayang site) | Konsepto ng episyensya ng shower; 200 dB na karaniwang path loss |
| Wilhelm Rauh **DL5MCG** – MCG_MS, MS Efficiency Calculator v1.61, qsl.net/dl5mcg | Episyensya sa apat na nakapirming direksiyon (paghahambing) |
| Ingolf **SM6FHZ** – *"432 MHz Meteorscatter, Challenges and Techniques"*, 45th Nordic VUSHF, Mayo 2025 | Mga tuntuning λ³ at λ², gitnang punto, pinakamahusay na direksiyon (az ng radiant ±90°) |
| D.W.R. **McKinley** – *Meteor Science and Engineering*, McGraw-Hill, 1961 | Specular na repleksiyon, ekwasyon ng underdense na bakas |
| John **GM8JBJ** – Meteor scatter path loss, hamradio.engineering (mula kina Kaiser & Closs 1952) | 172–190 dB na path loss na kinalkula ni John Worsnop **G4BAO** (PhD thesis), mga 6 dB na mas mababa para sa mga bakas na nakahanay sa landas; hindi ginagamit ang sariling talahanayan ng pahina na 182 dB (tingnan ang [Heometriya at path loss](Geometry-and-Path-Loss-tl)) |
| Shelby **W8WN** – qsl.net/w8wn/hscw (talahanayan ng offset ng AMS Bulletin 203) | Pinakamainam na elebasyon at offset, mga hot spot sa 50–150 km |
| **LZ2HV** – MSHV | Hot A / Hot B (paghahambing; nasa manwal) |
| Klaus von der Heide **DJ5HG** – QTFGUI at ang manwal na "QTFGUI Help" (2007) | Batas ng cone scattering; test case na Hamburg – Barcelona sa Quadrantids na ginamit para beripikahin ang modelo |
| Jens **DF5HC** – *"Meteorscatter auf UKW"*, kumperensiya ng DARC, Enero 2018 | Pormula ng pinakamahusay na direksiyon ni **DH9GCD**; cone scattering at pagpili ng HOT-A / HOT-B ni DJ5HG; magagamit na radiant 20–70°; pinakamahusay na distansiya 1300–1500 km; mga sporadic na meteor ni KB0VUK |
| L. Edwards VE7BQH - mga talaan ng gain ng Yagi para sa 50, 144 at 432 MHz: dxmaps.com/VE7BQH6.html, dxmaps.com/VE7BQH.html, atlas.dxmaps.com/VE7BQH70.html (may kopya sa qsl.net/dk7zb at sm2cew.com). | 50 MHz: 7.36 log(L/λ) + 11.67 · 144 MHz: 8.27 log(L/λ) + 11.31 · 432 MHz: 8.68 log(L/λ) + 11.03 (dBi) |
| G. Hoch DL6WU - "Extremely Long Yagi Antennas", VHF Communications 14, 3/1982, pp. 130-138, fig. 1 (pangunahing sanggunian); sinisipi rin ang kurba ni W8IO, www.w8io.com. | G(dBi) = 7.81 log(L/λ) + 11.35 (W8IO: 7.773 log + 11.43) |
| J.D. **Kraus** – *Antennas*, McGraw-Hill | G = 41253 / (θE·θH) |
| L.B. Cebik **W4RNL** – *Long-Boom Yagi Rules of Thumb: A Comparison with Modeling Data*; *Appreciating DL6WU Wide-Band Long-Boom Yagi Design*; *70-CM Yagi Stacks Part 2* (mga Yagi ng VK3AUU ni David Tanner) | Mga simulation sa NEC na ginamit para beripikahin ang kurba ng gain at itama ang pahalang na lobe (0.93 × Kraus) |
| John Drew **VK5DJ** – Yagi Calculator | Mga tantiya ng gain para sa mga bersyong VK3AUU, WA2PHW at DJ9BV |
| J. **Meeus** – *Astronomical Algorithms*, 2nd ed., Willmann-Bell, 1998 | Julian day, sidereal time, solar longitude, azimuth/elebasyon (nasa manwal) |
| National Geospatial-Intelligence Agency – *World Geodetic System 1984* (NGA.STND.0036, 2014; NIMA TR8350.2) | WGS84 ellipsoid (mga posisyon ng mga istasyon at bakas) |
| C. F. F. **Karney** – *Algorithms for geodesics*, Journal of Geodesy 87 (2013) 43–55; GeographicLib | Distansya, azimuth at gitnang punto sa geodesic |

## DATOS NG MGA SHOWER

| Sanggunian | Ginamit para sa |
|---|---|
| International Meteor Organization – Meteor Shower Calendar 2026 (at 2027), www.imo.net, mga talahanayan 5, 6 at 7 | Mga radiant, λ max, v, r, ZHR, Antihelion Source, petsa at oras ng mga peak |
| Rossano **IZ5TEK** – www.aripisa.it/images/pdf/scattertek.pdf | Datos ng mga shower |

## LIVE NA DATOS NG RADAR

| Sanggunian | Ginamit para sa |
|---|---|
| Collm meteor radar, Leipzig University (LIM) at IAP Kühlungsborn – wetterdaten.meteo.uni-leipzig.de/radar_flux.php | Flux ng meteor bawat oras at taas ng mga bakas ([Flux ng radar](Radar-Flux-tl)) |
| Sodankylä Geophysical Observatory – sgo.fi/Data/RealTime/meteorRadar.php | Larawan ng bilang ng meteor |
| DL1DBC – Swan Meteor Skyview, swan.ms | Sanggunian para sa grapika ng kalangitan |
| SM6FHZ – RadiantCalc | Polar plot na may pinakamahusay na direksiyon |
| Natural Earth – mga baybayin at hangganan sa 1:50 milyon, public domain, www.naturalearthdata.com | Mapa ng Europa |
| RMOB, Radio Meteor Observatories On Line (Pierre Terrier) – www.rmob.org; buwanang bulletin rmob.org/rmobtext | Mga observer ng GRAVES 143.050 MHz (Planetarium ng Venice, Faenza, Rovereto at iba pa) para sa paghahambing |

## GRAVES RADAR

| Sanggunian | Ginamit para sa |
|---|---|
| Rob Hardenberg **PE1ITR** – *"The 143.050 MHz Graves Radar, a VHF Beacon"* (DUBUS 4/2007) at *"Graves Radar Update April 2021"* – pe1itr.com/graves | Mga sektor, hakbang, tiyempo ng hakbang na 0.8 s / 3.2 s |
| Bolidozor wiki, "Graves" | Mga array, sektor at tiyempo ng beam |
| Wikipedia, "GRAVES (system)" | Transmitter sa Broye-lès-Pesmes (47.348° N 5.515° E) |

Tingnan ang [Radar GRAVES](GRAVES-Radar-tl).

## IBA PANG SANGGUNIAN NG ARTIKULO

G3WZT, DH8BQA, geekshed.co.uk, manwal ng WSJT-X, WB2FKO (mga ping), IU6GIR (aktibidad sa 143.050 MHz), IARU Region 1 VHF Handbook.

## Mga constant at ang kanilang sanggunian

Inililista ng `data/regole_sperimentali.csv` ang mga constant at tuntuning ginagamit ng programa, bawat isa ay may sanggunian (karaniwang taas ng bakas, saklaw ng taas, radius ng Daigdig, mga tuntuning λ³ / λ², tagal ng ping ayon sa IARU, mga path loss, pinakamahinang signal, pahiwatig na EIRP, peak ng sporadic, magagamit na distansiya sa 432 MHz, pinakamahusay na direksiyon, pinakamataas na magagamit na elebasyon ng radiant sa 432 MHz, side-scatter).

> Pag-aari ng kani-kanilang institusyon ang datos ng radar. Kailangang humingi ng pahintulot bago ito awtomatikong kunin sa isang ipinamamahaging programa.
