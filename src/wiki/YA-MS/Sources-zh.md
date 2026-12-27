[English](Sources) · [Italiano](Sources-it) · [Deutsch](Sources-de) · [Nederlands](Sources-nl) · [Français](Sources-fr) · [Español](Sources-es) · [Português](Sources-pt) · [Português (Brasil)](Sources-pt-br) · [Dansk](Sources-da) · [Norsk](Sources-nb) · [Svenska](Sources-sv) · [Íslenska](Sources-is) · [Eesti](Sources-et) · [Lietuvių](Sources-lt) · [Latviešu](Sources-lv) · [Polski](Sources-pl) · [Čeština](Sources-cs) · [Magyar](Sources-hu) · [Română](Sources-ro) · [Ελληνικά](Sources-el) · [Русский](Sources-ru) · [Українська](Sources-uk) · [Türkçe](Sources-tr) · [Afrikaans](Sources-af) · [العربية](Sources-ar) · [עברית](Sources-he) · [اردو](Sources-ur) · [हिन्दी](Sources-hi) · [বাংলা](Sources-bn) · [ไทย](Sources-th) · [Bahasa Indonesia](Sources-id) · [Tagalog](Sources-tl) · [日本語](Sources-ja) · [한국어](Sources-ko) · **中文** · [中文 (繁體)](Sources-zh-tw)

# 来源

*选项卡：技术文档 › 来源。*

[![来源](https://raw.githubusercontent.com/ic8tem/YA-MS/main/docs/screenshots/en-3_1.png)](https://raw.githubusercontent.com/ic8tem/YA-MS/main/docs/screenshots/en-3_1.png)

**来源**选项卡列出 YA-MS 所依据的全部著作，按下列分组排列（文字可选中，便于复制参考文献）。同样的来源也按编号列在计算手册（`doc/YA-MS_manuale_calcoli.docx`）和[效率计算说明](Efficiency-Explanation-zh)文档的末尾。

## 主要来源

| 来源 | 用于 |
|---|---|
| Costantino Cerrotta **IC8TEM**、Gianluigi "Gigi" Sartori **IV3GTH** – *"METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese"*（Radio Rivista 12/2026, 1/2027） | E 层中约 90 km 高度的余迹（SKiYMET 雷达）、地球半径 6372.7955 km、仰角公式、Hot A / Hot B、10–30° 侧向散射、路径损耗、最小信号 −130 dBm、IARU ping 持续时间、06 UTC 的偶发流星峰值 |

## 效率的计算与理论

| 来源 | 用于 |
|---|---|
| Ilkka Yrjölä **OH5IY** – MS-Soft，www.kolumbus.fi/oh5iy（历史网站） | 流星雨效率的概念；200 dB 平均路径损耗 |
| Wilhelm Rauh **DL5MCG** – MCG_MS，MS Efficiency Calculator v1.61，qsl.net/dl5mcg | 四个固定方向上的效率（对比） |
| Ingolf **SM6FHZ** – *"432 MHz Meteorscatter, Challenges and Techniques"*，第 45 届 Nordic VUSHF，2025 年 5 月 | λ³ 和 λ² 规则、中点、最佳方向（辐射点方位 ±90°） |
| D.W.R. **McKinley** – *Meteor Science and Engineering*，McGraw-Hill，1961 | 镜面反射、欠密余迹方程 |
| John **GM8JBJ** – Meteor scatter path loss，hamradio.engineering（引自 Kaiser & Closs 1952） | John Worsnop **G4BAO** 计算的 172–190 dB 路径损耗（博士论文），与路径同向的余迹约少 6 dB；不使用该页面自身的 182 dB 表（参见[几何与路径损耗](Geometry-and-Path-Loss-zh)） |
| Shelby **W8WN** – qsl.net/w8wn/hscw（AMS Bulletin 203 偏角表） | 最佳仰角和偏角、50–150 km 的热点 |
| **LZ2HV** – MSHV | Hot A / Hot B（对比；见手册） |
| Klaus von der Heide **DJ5HG** – QTFGUI 及其 "QTFGUI Help" 手册（2007） | 锥面散射定律；用于验证模型的汉堡 – 巴塞罗那象限仪座流星雨测试案例 |
| Jens **DF5HC** – *"Meteorscatter auf UKW"*，DARC 会议，2018 年 1 月 | **DH9GCD** 的最佳方向公式；DJ5HG 的锥面散射及 HOT-A / HOT-B 选择；有效辐射点高度 20–70°；最佳距离 1300–1500 km；KB0VUK 的偶发流星 |
| L. Edwards VE7BQH - 50、144 和 432 MHz 八木天线增益表：dxmaps.com/VE7BQH6.html、dxmaps.com/VE7BQH.html、atlas.dxmaps.com/VE7BQH70.html（副本见 qsl.net/dk7zb 和 sm2cew.com）。 | 50 MHz: 7.36 log(L/λ) + 11.67 · 144 MHz: 8.27 log(L/λ) + 11.31 · 432 MHz: 8.68 log(L/λ) + 11.03 (dBi) |
| G. Hoch DL6WU - "Extremely Long Yagi Antennas"，VHF Communications 14，3/1982，第 130-138 页，图 1（原始来源）；W8IO 也转载了该曲线，www.w8io.com。 | G(dBi) = 7.81 log(L/λ) + 11.35 (W8IO: 7.773 log + 11.43) |
| J.D. **Kraus** – *Antennas*，McGraw-Hill | G = 41253 / (θE·θH) |
| L.B. Cebik **W4RNL** – *Long-Boom Yagi Rules of Thumb: A Comparison with Modeling Data*；*Appreciating DL6WU Wide-Band Long-Boom Yagi Design*；*70-CM Yagi Stacks Part 2*（David Tanner 的 VK3AUU 八木） | 用于验证增益曲线和修正水平波瓣（0.93 × Kraus）的 NEC 仿真 |
| John Drew **VK5DJ** – Yagi Calculator | VK3AUU、WA2PHW 和 DJ9BV 型号的增益估算 |
| J. **Meeus** – *Astronomical Algorithms*，第 2 版，Willmann-Bell，1998 | 儒略日、恒星时、太阳黄经、方位角/仰角（见手册） |
| National Geospatial-Intelligence Agency – *World Geodetic System 1984* (NGA.STND.0036, 2014; NIMA TR8350.2) | WGS84 椭球（电台和流星余迹的位置） |
| C. F. F. **Karney** – *Algorithms for geodesics*, Journal of Geodesy 87 (2013) 43–55; GeographicLib | 测地线上的距离、方位角和中点 |

## 流星雨数据

| 来源 | 用于 |
|---|---|
| International Meteor Organization – Meteor Shower Calendar 2026（及 2027），www.imo.net，表 5、6 和 7 | 辐射点、λ max、v、r、ZHR、反日点源、峰值日期和时间 |
| Rossano **IZ5TEK** – www.aripisa.it/images/pdf/scattertek.pdf | 流星雨数据 |

## 实时雷达数据

| 来源 | 用于 |
|---|---|
| Collm 流星雷达，莱比锡大学（LIM）和 IAP Kühlungsborn – wetterdaten.meteo.uni-leipzig.de/radar_flux.php | 逐时流星流量和余迹高度（[雷达流量](Radar-Flux-zh)） |
| Sodankylä 地球物理观测站 – sgo.fi/Data/RealTime/meteorRadar.php | 流星计数图像 |
| DL1DBC – Swan Meteor Skyview，swan.ms | 天穹图形的参考 |
| SM6FHZ – RadiantCalc | 带最佳方向的极坐标图 |
| Natural Earth – 1:5000 万海岸线和国界，公有领域，www.naturalearthdata.com | 欧洲地图 |
| RMOB，Radio Meteor Observatories On Line（Pierre Terrier）– www.rmob.org；月度公报 rmob.org/rmobtext | 用于比较的 GRAVES 143.050 MHz 观测者（威尼斯天文馆、Faenza、Rovereto 等） |

## GRAVES 雷达

| 来源 | 用于 |
|---|---|
| Rob Hardenberg **PE1ITR** – *"The 143.050 MHz Graves Radar, a VHF Beacon"*（DUBUS 4/2007）及 *"Graves Radar Update April 2021"* – pe1itr.com/graves | 扇区、步进、0.8 s / 3.2 s 步进时序 |
| Bolidozor wiki，"Graves" | 天线阵、扇区和波束时序 |
| Wikipedia，"GRAVES (system)" | 位于 Broye-lès-Pesmes 的发射站（47.348° N 5.515° E） |

参见 [GRAVES 雷达](GRAVES-Radar-zh)。

## 文章的其他参考文献

G3WZT、DH8BQA、geekshed.co.uk、WSJT-X 手册、WB2FKO（ping）、IU6GIR（143.050 MHz 活动）、IARU 第一区 VHF Handbook。

## 常数及其来源

`data/regole_sperimentali.csv` 列出了程序使用的常数和规则，每项都注明来源（典型余迹高度、高度范围、地球半径、λ³ / λ² 规则、IARU ping 持续时间、路径损耗、最小信号、参考 EIRP、偶发流星峰值、432 MHz 的有效距离、最佳方向、432 MHz 的最大有效辐射点仰角、侧向散射）。

> 雷达数据归各自机构所有。在分发的程序中自动获取这些数据之前，必须先申请许可。
