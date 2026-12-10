<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**面向业余无线电爱好者的实时 VHF/UHF 对流层传播 — IC8TEM 出品**

LIVETROPOVHF 将对流层 (tropo) 传播预报和 144 MHz 及以上频段空中实际发生的情况放在同一张地图上。

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## 功能
- **预报** – Hepburn 和 F5LEN 对流层地图，合并为全球范围；等压线、850 hPa 等温线和逆温（Open-Meteo）。
- **实时** – 来自 DX cluster（ON0DXK、带 RBN skimmer 的 DXMAPS、S50CLX）、RBN 和 DM4X、PSKReporter（MQTT）的 spot，你自己的 WSJT-X / JTDX / MSHV 解码（UDP），由 RR73/73 推断的 QSO。
- **干净的数据** – 只保留 144 MHz 及以上（保留 GRAVES 143.050）；过滤掉流星散射、EME、QO-100 和虚假收听者；超过 1000 km 的路径在确认之前暂时保留。
- **网格定位** – 始终为 6 位：CALL3.TXT、手动条目、分层文件、来自 DM4X/RBN 的自动修正、MMMonVHF 更新，G7VRD 作为最后来源。
- **自有预报（实验性，1.2.0）** – 由 GFS 垂直廓线计算的增益图（Bean & Dutton、Kerr），基于 Copernicus GLO-30 地形（1.3.2 之前为 SRTM1）的两站间信号预测（绕射、对流层散射、波导、ITU-R P.372 噪声），可选的增益等值线、等压线和逆温线。从 1.2.3 起 Windows 7 版本也包含此功能。
- **选项卡（五组）** – 地图；预报（自有 β、Hepburn、F5LEN）；GRAVES；数据与来源；指南。旧版列表：地图、Hepburn、F5LEN、预报（实验性）、GRAVES、可疑报告（自学习）、数据收集、三本附资料来源的技术手册。
- **便携** – 一切都放在程序旁边（LIVETROPOVHF.ini、LIVETROPOVHF.db、Dati\\）：不写注册表，不使用 AppData。界面提供 36 种语言。

## 下载
从 **[Releases](../../releases/latest)** 获取最新版本：
- **Windows 10/11**：`LIVETROPOVHF-…-windows-x64-setup.exe`（安装到 `C:\LIVETROPOVHF`，无需管理员权限）或便携版 zip；也有 x86 和 ARM64 版本。
- **Windows 7 SP1 / 8.1**：`LIVETROPOVHF-…-windows7-x64-setup.exe`（或 x86，或便携版 zip）：原生 .NET Framework 4.8 版本。
- **Linux**：`.deb`、`.rpm`、Arch `.pkg.tar.zst`、Slackware `.txz`、`AppImage`、`tar.gz`；**Raspberry Pi** 64/32 位；**Alpine**。
- **Mac**：适用于 Apple Silicon 或 Intel 的 `.dmg`。

在 Windows 上从源代码编译：双击 `build-win64.bat`（如缺少 .NET 10 SDK，会在本地自动安装）。

## Windows 7 SP1 / 8.1
标准 Windows 版本使用 .NET 10，无法在 Windows 7 上启动（*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*）；1.0.1 的 .NET 6 软件包也并非在所有 Windows 7 上都能启动。
- 从 **1.0.2** 起，**`-windows7-x64`** 和 **`-windows7-x86`** 软件包（安装版或便携版 zip）是一个为 **.NET Framework 4.8** 编写的独立程序，使用 WinForms 窗口（源代码中的 `Win7` 文件夹）。引擎、地图和 GRAVES 视图与标准版本是同一套代码；窗口和绘图（GDI+）是重写的。选项卡相同，同样支持 36 种语言。
- 需要 **Microsoft .NET Framework 4.8**（Windows 10/11 已自带，Windows 7 SP1 和 8.1 可免费下载）：安装程序会进行检查，如缺失会打开 Microsoft 下载页面。
- Windows 7 上缺少的功能：地图坐标轴的 OCR 识别和手动校准台（Hepburn 和 F5LEN 区域有出厂范围，因此实际上没有任何变化）。
- 如果你在 Windows 7 上安装了 1.0.0 或 1.0.1，请手动下载 `windows7` 安装程序并覆盖安装旧版本。设置和数据会保留；此后更新将自动进行。详情：[Wiki – Windows 7 e 8.1](../../wiki/Windows-7-e-8.1)。

## 自动更新
程序每 30 分钟检查一次最新的 Release，如果有更新版本，就下载适合其平台的便携版软件包并静默替换自身文件；新版本在下次启动时生效。设置、档案、`Dati\` 和 `CALL3.TXT` 永远不会被改动。

## 文档
- [Wiki](../../wiki) – 快速入门、剔除标准、地图颜色。
- [CHANGELOG.md](CHANGELOG.md) – 版本历史。
- 程序内：*Funzionamento*、*Costruzione della mappa*、*Come si forma la tropo* 选项卡（意大利语，可导出为 Word）。

## 致谢
对流层地图：W. R. Hepburn（DX Info Centre）、F5LEN。气象：NOAA GFS（NOMADS）和 Open-Meteo；无线电气候数据来自经 Open-Meteo 提供的 ECMWF ERA5（Copernicus Climate Change Service，CC BY 4.0）。地形：Copernicus DEM GLO-30（© DLR e.V. 2010–2014 和 © Airbus Defence and Space GmbH 2014–2018，由欧盟和 ESA 在 COPERNICUS 框架下提供）。传播模型：NTIA/ITS Irregular Terrain Model（美国政府作品）、ITU-R P.452、P.617、P.453、NBS TN101。海岸线：Natural Earth。Spot：DX cluster、Reverse Beacon Network、DM4X、PSKReporter。呼号数据库：CALL3.TXT / MMMonVHF、G7VRD 网格定位 API。GRAVES 数据：PE1ITR 和 YA-MS 项目。

感谢 **I5MZY Massimo Zannoni** 在 Windows 7 和 Windows 8 上进行测试。

## 许可证
LIVETROPOVHF 是依据 **GNU General Public License v3.0**（[LICENSE](LICENSE)）发布的自由软件：你可以使用、研究、分享和修改它；你发布的修改版本必须仍采用 GPL-3.0 并附带源代码。不提供任何担保。

第三方组件（均与 GPL-3.0 兼容）：Avalonia（MIT）、MQTTnet（MIT）、Microsoft.Data.Sqlite 和 System.Text.Json（MIT）、SQLite（公有领域）、移植自 NTIA/ITS 代码的 ITM（美国政府作品）。数据在运行时从各提供方下载，不在此重新分发（ITU-R 数据、Copernicus DEM、GFS、ERA5、地图和 spot 网络保留其各自的条款）。

---
*供业余无线电使用的软件。预报仅供参考，不作保证。*
