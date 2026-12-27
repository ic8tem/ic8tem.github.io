[English](Sources) · [Italiano](Sources-it) · [Deutsch](Sources-de) · [Nederlands](Sources-nl) · [Français](Sources-fr) · [Español](Sources-es) · [Português](Sources-pt) · [Português (Brasil)](Sources-pt-br) · [Dansk](Sources-da) · [Norsk](Sources-nb) · [Svenska](Sources-sv) · [Íslenska](Sources-is) · [Eesti](Sources-et) · [Lietuvių](Sources-lt) · [Latviešu](Sources-lv) · [Polski](Sources-pl) · [Čeština](Sources-cs) · [Magyar](Sources-hu) · [Română](Sources-ro) · [Ελληνικά](Sources-el) · [Русский](Sources-ru) · **Українська** · [Türkçe](Sources-tr) · [Afrikaans](Sources-af) · [العربية](Sources-ar) · [עברית](Sources-he) · [اردو](Sources-ur) · [हिन्दी](Sources-hi) · [বাংলা](Sources-bn) · [ไทย](Sources-th) · [Bahasa Indonesia](Sources-id) · [Tagalog](Sources-tl) · [日本語](Sources-ja) · [한국어](Sources-ko) · [中文](Sources-zh) · [中文 (繁體)](Sources-zh-tw)

# Джерела

*Вкладка: Технічні документи › Джерела.*

[![Джерела](https://raw.githubusercontent.com/ic8tem/YA-MS/main/docs/screenshots/en-3_1.png)](https://raw.githubusercontent.com/ic8tem/YA-MS/main/docs/screenshots/en-3_1.png)

Вкладка **Джерела** перелічує всі праці, на яких побудовано YA-MS, згруповані, як показано нижче (текст можна виділити й скопіювати посилання). Ті самі джерела, пронумеровані, завершують посібник із розрахунків (`doc/YA-MS_manuale_calcoli.docx`) і документ [Пояснення розрахунку ефективності](Efficiency-Explanation-uk).

## ОСНОВНЕ ДЖЕРЕЛО

| Джерело | Для чого використано |
|---|---|
| Costantino Cerrotta **IC8TEM**, Gianluigi "Gigi" Sartori **IV3GTH** – *"METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese"* (Radio Rivista 12/2026, 1/2027) | Сліди в шарі E на висоті близько 90 km (радар SKiYMET), радіус Землі 6372,7955 km, формула кута місця, Hot A / Hot B, side-scatter 10–30°, загасання на трасі, мінімальний сигнал −130 dBm, тривалості пінгів за IARU, максимум спорадичних о 06 UTC |

## ЕФЕКТИВНІСТЬ: РОЗРАХУНОК І ТЕОРІЯ

| Джерело | Для чого використано |
|---|---|
| Ilkka Yrjölä **OH5IY** – MS-Soft, www.kolumbus.fi/oh5iy (історичний сайт) | Концепція ефективності потоку; середнє загасання на трасі 200 dB |
| Wilhelm Rauh **DL5MCG** – MCG_MS, MS Efficiency Calculator v1.61, qsl.net/dl5mcg | Ефективність для чотирьох фіксованих напрямків (порівняння) |
| Ingolf **SM6FHZ** – *"432 MHz Meteorscatter, Challenges and Techniques"*, 45th Nordic VUSHF, травень 2025 | Правила λ³ і λ², середня точка, найкращий напрямок (азимут радіанта ±90°) |
| D.W.R. **McKinley** – *Meteor Science and Engineering*, McGraw-Hill, 1961 | Дзеркальне відбиття, рівняння недощільного сліду |
| John **GM8JBJ** – Meteor scatter path loss, hamradio.engineering (за Kaiser & Closs 1952) | Загасання на трасі 172–190 dB, розраховане John Worsnop **G4BAO** (дисертація PhD), приблизно на 6 dB менше для слідів уздовж траси; власна таблиця сторінки з 182 dB не використовується (див. [Геометрія і загасання](Geometry-and-Path-Loss-uk)) |
| Shelby **W8WN** – qsl.net/w8wn/hscw (таблиця зміщень з AMS Bulletin 203) | Оптимальні кут місця і зміщення, hot spot 50–150 km |
| **LZ2HV** – MSHV | Hot A / Hot B (порівняння; у посібнику) |
| Klaus von der Heide **DJ5HG** – QTFGUI і посібник "QTFGUI Help" (2007) | Закон конусного розсіювання; тестовий випадок Гамбург – Барселона на Квадрантидах для перевірки моделі |
| Jens **DF5HC** – *"Meteorscatter auf UKW"*, конференція DARC, січень 2018 | Формула найкращого напрямку від **DH9GCD**; конусне розсіювання і вибір HOT-A / HOT-B від DJ5HG; корисний радіант 20–70°; найкраща відстань 1300–1500 km; спорадичні метеори за KB0VUK |
| L. Edwards VE7BQH - таблиці підсилення антен Yagi для 50, 144 і 432 MHz: dxmaps.com/VE7BQH6.html, dxmaps.com/VE7BQH.html, atlas.dxmaps.com/VE7BQH70.html (копії на qsl.net/dk7zb і sm2cew.com). | 50 MHz: 7,36 log(L/λ) + 11,67 · 144 MHz: 8,27 log(L/λ) + 11,31 · 432 MHz: 8,68 log(L/λ) + 11,03 (dBi) |
| G. Hoch DL6WU - "Extremely Long Yagi Antennas", VHF Communications 14, 3/1982, с. 130-138, рис. 1 (першоджерело); криву наводить також W8IO, www.w8io.com. | G(dBi) = 7,81 log(L/λ) + 11,35 (W8IO: 7,773 log + 11,43) |
| J.D. **Kraus** – *Antennas*, McGraw-Hill | G = 41253 / (θE·θH) |
| L.B. Cebik **W4RNL** – *Long-Boom Yagi Rules of Thumb: A Comparison with Modeling Data*; *Appreciating DL6WU Wide-Band Long-Boom Yagi Design*; *70-CM Yagi Stacks Part 2* (Yagi VK3AUU від David Tanner) | NEC-моделювання для перевірки кривої підсилення й корекції горизонтальної пелюстки (0,93 × Kraus) |
| John Drew **VK5DJ** – Yagi Calculator | Оцінки підсилення для варіантів VK3AUU, WA2PHW і DJ9BV |
| J. **Meeus** – *Astronomical Algorithms*, 2nd ed., Willmann-Bell, 1998 | Юліанська дата, зоряний час, сонячна довгота, азимут/кут місця (у посібнику) |
| National Geospatial-Intelligence Agency – *World Geodetic System 1984* (NGA.STND.0036, 2014; NIMA TR8350.2) | Еліпсоїд WGS84 (положення станцій і слідів) |
| C. F. F. **Karney** – *Algorithms for geodesics*, Journal of Geodesy 87 (2013) 43–55; GeographicLib | Відстань, азимут і середина траси по геодезичній |

## ДАНІ ПОТОКІВ

| Джерело | Для чого використано |
|---|---|
| International Meteor Organization – Meteor Shower Calendar 2026 (і 2027), www.imo.net, таблиці 5, 6 і 7 | Радіанти, λ max, v, r, ZHR, Антигеліонне джерело, дати й час максимумів |
| Rossano **IZ5TEK** – www.aripisa.it/images/pdf/scattertek.pdf | Дані потоків |

## ДАНІ РАДАРІВ У РЕАЛЬНОМУ ЧАСІ

| Джерело | Для чого використано |
|---|---|
| Метеорний радар Collm, Лейпцизький університет (LIM) і IAP Kühlungsborn – wetterdaten.meteo.uni-leipzig.de/radar_flux.php | Погодинний потік метеорів і висоти слідів ([Потік за радаром](Radar-Flux-uk)) |
| Sodankylä Geophysical Observatory – sgo.fi/Data/RealTime/meteorRadar.php | Зображення кількості метеорів |
| DL1DBC – Swan Meteor Skyview, swan.ms | Зразок для графіки небесного склепіння |
| SM6FHZ – RadiantCalc | Полярна діаграма з найкращим напрямком |
| Natural Earth – берегові лінії та кордони в масштабі 1:50 млн, суспільне надбання, www.naturalearthdata.com | Мапа Європи |
| RMOB, Radio Meteor Observatories On Line (Pierre Terrier) – www.rmob.org; місячні бюлетені rmob.org/rmobtext | Спостерігачі GRAVES на 143,050 MHz (Венеційський планетарій, Фаенца, Роверето та інші) для порівняння |

## РАДАР GRAVES

| Джерело | Для чого використано |
|---|---|
| Rob Hardenberg **PE1ITR** – *"The 143.050 MHz Graves Radar, a VHF Beacon"* (DUBUS 4/2007) і *"Graves Radar Update April 2021"* – pe1itr.com/graves | Сектори, кроки, таймінг кроків 0,8 с / 3,2 с |
| Вікі Bolidozor, "Graves" | Ґратки, сектори й таймінг променя |
| Wikipedia, "GRAVES (system)" | Передавач у Broye-lès-Pesmes (47,348° N 5,515° E) |

Див. [Радар GRAVES](GRAVES-Radar-uk).

## ІНШІ ДЖЕРЕЛА СТАТТІ

G3WZT, DH8BQA, geekshed.co.uk, посібник WSJT-X, WB2FKO (пінги), IU6GIR (активність на 143,050 MHz), IARU Region 1 VHF Handbook.

## Константи з їхніми джерелами

`data/regole_sperimentali.csv` перелічує константи й правила, які використовує програма, кожне з джерелом (типова висота слідів, діапазон висот, радіус Землі, правила λ³ / λ², тривалості пінгів за IARU, загасання на трасі, мінімальний сигнал, орієнтовна EIRP, максимум спорадичних, корисні відстані на 432 MHz, найкращий напрямок, максимальний корисний кут місця радіанта на 432 MHz, side-scatter).

> Дані радарів належать їхнім установам. Перш ніж автоматично завантажувати їх у програмі, що поширюється, потрібно попросити дозволу.
