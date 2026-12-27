[English](Sources) · [Italiano](Sources-it) · [Deutsch](Sources-de) · [Nederlands](Sources-nl) · [Français](Sources-fr) · [Español](Sources-es) · [Português](Sources-pt) · [Português (Brasil)](Sources-pt-br) · [Dansk](Sources-da) · [Norsk](Sources-nb) · [Svenska](Sources-sv) · [Íslenska](Sources-is) · [Eesti](Sources-et) · [Lietuvių](Sources-lt) · [Latviešu](Sources-lv) · [Polski](Sources-pl) · [Čeština](Sources-cs) · [Magyar](Sources-hu) · [Română](Sources-ro) · [Ελληνικά](Sources-el) · [Русский](Sources-ru) · [Українська](Sources-uk) · [Türkçe](Sources-tr) · [Afrikaans](Sources-af) · [العربية](Sources-ar) · [עברית](Sources-he) · [اردو](Sources-ur) · [हिन्दी](Sources-hi) · [বাংলা](Sources-bn) · [ไทย](Sources-th) · **Bahasa Indonesia** · [Tagalog](Sources-tl) · [日本語](Sources-ja) · [한국어](Sources-ko) · [中文](Sources-zh) · [中文 (繁體)](Sources-zh-tw)

# Sumber

*Tab: Dokumen teknis › Sumber.*

[![Sumber](https://raw.githubusercontent.com/ic8tem/YA-MS/main/docs/screenshots/en-3_1.png)](https://raw.githubusercontent.com/ic8tem/YA-MS/main/docs/screenshots/en-3_1.png)

Tab **Sumber** mencantumkan setiap karya yang menjadi dasar YA-MS, dikelompokkan seperti di bawah ini (teksnya dapat diseleksi, sehingga referensinya bisa Anda salin). Sumber yang sama, bernomor, menutup manual perhitungan (`doc/YA-MS_manuale_calcoli.docx`) dan dokumen [Penjelasan perhitungan efisiensi](Efficiency-Explanation-id).

## SUMBER UTAMA

| Sumber | Dipakai untuk |
|---|---|
| Costantino Cerrotta **IC8TEM**, Gianluigi "Gigi" Sartori **IV3GTH** – *"METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese"* (Radio Rivista 12/2026, 1/2027) | Jejak di lapisan E pada sekitar 90 km (radar SKiYMET), jari-jari Bumi 6372,7955 km, rumus elevasi, Hot A / Hot B, side scatter 10–30°, redaman lintasan, sinyal minimum −130 dBm, durasi ping IARU, puncak sporadis pada 06 UTC |

## PERHITUNGAN DAN TEORI EFISIENSI

| Sumber | Dipakai untuk |
|---|---|
| Ilkka Yrjölä **OH5IY** – MS-Soft, www.kolumbus.fi/oh5iy (situs historis) | Konsep efisiensi hujan meteor; redaman lintasan rata-rata 200 dB |
| Wilhelm Rauh **DL5MCG** – MCG_MS, MS Efficiency Calculator v1.61, qsl.net/dl5mcg | Efisiensi pada empat arah tetap (pembanding) |
| Ingolf **SM6FHZ** – *"432 MHz Meteorscatter, Challenges and Techniques"*, Nordic VUSHF ke-45, Mei 2025 | Aturan λ³ dan λ², titik tengah, arah terbaik (az radian ±90°) |
| D.W.R. **McKinley** – *Meteor Science and Engineering*, McGraw-Hill, 1961 | Pantulan spekular, persamaan jejak underdense |
| John **GM8JBJ** – Meteor scatter path loss, hamradio.engineering (dari Kaiser & Closs 1952) | Redaman lintasan 172–190 dB yang dihitung John Worsnop **G4BAO** (disertasi PhD), sekitar 6 dB lebih kecil untuk jejak yang searah lintasan; tabel 182 dB milik halaman itu sendiri tidak dipakai (lihat [Geometri dan redaman](Geometry-and-Path-Loss-id)) |
| Shelby **W8WN** – qsl.net/w8wn/hscw (tabel offset AMS Bulletin 203) | Elevasi dan offset optimal, hot spot 50–150 km |
| **LZ2HV** – MSHV | Hot A / Hot B (pembanding; dalam manual) |
| Klaus von der Heide **DJ5HG** – QTFGUI dan manual "QTFGUI Help" (2007) | Hukum hamburan kerucut; kasus uji Quadrantid Hamburg – Barcelona yang dipakai untuk memverifikasi model |
| Jens **DF5HC** – *"Meteorscatter auf UKW"*, konferensi DARC, Januari 2018 | Rumus arah terbaik dari **DH9GCD**; hamburan kerucut dan pilihan HOT-A / HOT-B dari DJ5HG; radian berguna 20–70°; jarak terbaik 1300–1500 km; meteor sporadis dari KB0VUK |
| L. Edwards VE7BQH - tabel gain Yagi untuk 50, 144 dan 432 MHz: dxmaps.com/VE7BQH6.html, dxmaps.com/VE7BQH.html, atlas.dxmaps.com/VE7BQH70.html (salinan di qsl.net/dk7zb dan sm2cew.com). | 50 MHz: 7,36 log(L/λ) + 11,67 · 144 MHz: 8,27 log(L/λ) + 11,31 · 432 MHz: 8,68 log(L/λ) + 11,03 (dBi) |
| G. Hoch DL6WU - "Extremely Long Yagi Antennas", VHF Communications 14, 3/1982, hlm. 130-138, gbr. 1 (sumber primer); kurva juga dikutip oleh W8IO, www.w8io.com. | G(dBi) = 7,81 log(L/λ) + 11,35 (W8IO: 7,773 log + 11,43) |
| J.D. **Kraus** – *Antennas*, McGraw-Hill | G = 41253 / (θE·θH) |
| L.B. Cebik **W4RNL** – *Long-Boom Yagi Rules of Thumb: A Comparison with Modeling Data*; *Appreciating DL6WU Wide-Band Long-Boom Yagi Design*; *70-CM Yagi Stacks Part 2* (Yagi VK3AUU karya David Tanner) | Simulasi NEC yang dipakai untuk memverifikasi kurva penguatan dan mengoreksi lobus horizontal (0,93 × Kraus) |
| John Drew **VK5DJ** – Yagi Calculator | Perkiraan penguatan untuk varian VK3AUU, WA2PHW dan DJ9BV |
| J. **Meeus** – *Astronomical Algorithms*, edisi ke-2, Willmann-Bell, 1998 | Hari Julian, waktu sideris, bujur matahari, azimut/elevasi (dalam manual) |
| National Geospatial-Intelligence Agency – *World Geodetic System 1984* (NGA.STND.0036, 2014; NIMA TR8350.2) | Elipsoid WGS84 (posisi stasiun dan jejak) |
| C. F. F. **Karney** – *Algorithms for geodesics*, Journal of Geodesy 87 (2013) 43–55; GeographicLib | Jarak, azimut, dan titik tengah pada geodesik |

## DATA HUJAN METEOR

| Sumber | Dipakai untuk |
|---|---|
| International Meteor Organization – Meteor Shower Calendar 2026 (dan 2027), www.imo.net, tabel 5, 6 dan 7 | Radian, λ max, v, r, ZHR, Sumber Antihelion, tanggal dan jam puncak |
| Rossano **IZ5TEK** – www.aripisa.it/images/pdf/scattertek.pdf | Data hujan meteor |

## DATA RADAR LANGSUNG

| Sumber | Dipakai untuk |
|---|---|
| Radar meteor Collm, Universitas Leipzig (LIM) dan IAP Kühlungsborn – wetterdaten.meteo.uni-leipzig.de/radar_flux.php | Fluks meteor per jam dan ketinggian jejak ([Fluks radar](Radar-Flux-id)) |
| Sodankylä Geophysical Observatory – sgo.fi/Data/RealTime/meteorRadar.php | Gambar hitungan meteor |
| DL1DBC – Swan Meteor Skyview, swan.ms | Referensi untuk grafik kubah langit |
| SM6FHZ – RadiantCalc | Plot polar dengan arah terbaik |
| Natural Earth – garis pantai dan perbatasan skala 1:50 juta, domain publik, www.naturalearthdata.com | Peta Eropa |
| RMOB, Radio Meteor Observatories On Line (Pierre Terrier) – www.rmob.org; buletin bulanan rmob.org/rmobtext | Pengamat GRAVES 143,050 MHz (Planetarium Venesia, Faenza, Rovereto dan lainnya) sebagai pembanding |

## RADAR GRAVES

| Sumber | Dipakai untuk |
|---|---|
| Rob Hardenberg **PE1ITR** – *"The 143.050 MHz Graves Radar, a VHF Beacon"* (DUBUS 4/2007) dan *"Graves Radar Update April 2021"* – pe1itr.com/graves | Sektor, langkah, pewaktuan langkah 0,8 s / 3,2 s |
| Wiki Bolidozor, "Graves" | Larik, sektor dan pewaktuan berkas |
| Wikipedia, "GRAVES (system)" | Pemancar di Broye-lès-Pesmes (47,348° LU 5,515° BT) |

Lihat [Radar GRAVES](GRAVES-Radar-id).

## REFERENSI LAIN DARI ARTIKEL

G3WZT, DH8BQA, geekshed.co.uk, manual WSJT-X, WB2FKO (ping), IU6GIR (aktivitas 143,050 MHz), IARU Region 1 VHF Handbook.

## Konstanta beserta sumbernya

`data/regole_sperimentali.csv` mencantumkan konstanta dan aturan yang dipakai program, masing-masing dengan sumbernya (ketinggian jejak khas, rentang ketinggian, jari-jari Bumi, aturan λ³ / λ², durasi ping IARU, redaman lintasan, sinyal minimum, EIRP indikatif, puncak sporadis, jarak berguna di 432 MHz, arah terbaik, elevasi radian berguna maksimum di 432 MHz, side scatter).

> Data radar adalah milik lembaga masing-masing. Izin harus diminta sebelum mengambilnya secara otomatis dalam program yang didistribusikan.
