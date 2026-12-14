<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT，洲际地图](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

带方位地图的天线旋转器控制程序，适用于 Windows（包括 Windows 7）、Linux、Raspberry Pi 和 Mac。
作者：Costantino Cerrotta IC8TEM，许可证 GPL-3.0-or-later。首个公开版本 0.1.0，**实验性**。

## 功能

- **方位等距地图**，以你的网格定位为中心，有两种总体布局：**洲际**（半径自选，鼠标滚轮缩放，网格方块）和**全球**。它显示陆地、海岸线和国界（Natural Earth）、距离圈、晨昏线、太阳和月亮、按你选择的波束宽度绘制的天线波瓣以及指令方向。单击某点可得到其网格定位、距离和方位；双击可转动天线。
- **旋转器**：Prosistel（D 和 Combi-Track）、Yaesu GS-232A/B（以及 k3ng、ERC 和类似型号）、SPID Rot1Prog/Rot2Prog、EasyComm I/II、Hy-Gain DCU-1 / Rotor-EZ，以及通过 **rotctld** 支持任何 Hamlib 旋转器。协议根据 Hamlib 驱动程序重写。
- **转动范围与重叠**：默认转动范围取自驱动程序（0–360°、0–450°、−180…540°）；使用 rotctld 时从所配置的旋转器读取。也可手动输入（450、500、540°…）。有重叠区时，程序会选择最短的转动路径，并在旋转器超过 360° 时显示 **OVERLAP** 警告。
- **禁止扇区**：天线绝不会指向或经过这些扇区。需要经过它们的指令会被拒绝并给出警告。
- **地形视界**（可选，仅供参考）。它通过 Open-Meteo 使用 Copernicus DEM GLO-90 高程数据。当你指向视界被遮挡的方向时会发出警告，但不会阻止你。
- **跟踪**月亮（YAEC 星历）、太阳、卫星和射电源（YAEC 表）。
  - 卫星使用 SGP4（SGP.NET），CelesTrak 开普勒根数自动更新，SatNOGS 频率经多普勒修正。
  - 没有仰角旋转器时，仅在方位上进行跟踪。
- **来自其他程序的指令**：
  - PstRotator UDP（端口 12000）
  - N1MM Logger+（12040）
  - Win-Test（9871）
  - AirScout（9872）：没有仰角也能进行飞机跟踪
  - 通过 UDP 的 WSJT-X/JTDX/MSHV（2237）
  - 状态文件 `wsjtx_status.txt`（WSJT-X、JTDX、NBMODES-IC8TEM）和 `mshv_status.txt`（MSHV）：当你在 FT8 程序中选中一个电台时，只要限位允许，天线就会转向它。
- **CALL3.TXT**：呼号 → 网格定位查询，与 LIVETROPOVHF 使用相同的来源更新。手动添加的条目始终排在最前面。

![YA-ROT，带月亮跟踪的全球地图](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## 手册

手册（意大利语）位于 [wiki](https://github.com/ic8tem/YA-ROT/wiki) 中：安装、首次启动、旋转器、限位与重叠、地图、跟踪、其他程序、CALL3.TXT、数据和文件。

📄 [Raspberry 指南（PDF）](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Arduino/ESP32 指南（PDF）](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## 编译

需要 [.NET 8 SDK](https://dotnet.microsoft.com/download)。

- Windows 10/11：`compila.bat`（或 `avvia.bat`，首次启动时进行编译）
- Windows 7/8：`compila_win7.bat`
- Linux、Raspberry Pi、Mac：`./compila.sh`

所有数据（设置、地图、CALL3.TXT、TLE、视界、日志）都保存在程序旁边的 `Dati` 文件夹中，绝不放在 AppData 中。

## 致谢

- 旋转器协议：[Hamlib](https://github.com/Hamlib/Hamlib)（IZ7CRX 编写的 Prosistel 驱动、gs232a、spid、easycomm、rotorez）。
- 卫星：[SGP.NET](https://github.com/parzivail/SGP.NET)（MIT）、[CelesTrak](https://celestrak.org)、[SatNOGS DB](https://db.satnogs.org)。
- 地图：[Natural Earth](https://www.naturalearthdata.com)（公有领域）。
- 高程：Copernicus DEM GLO-90（© DLR 和 Airbus，在 Copernicus 框架下提供），通过 [Open-Meteo](https://open-meteo.com)。
- Win-Test/AirScout 消息：DL2ALF 的 [AirScout](https://github.com/dl2alf/AirScout)。
- 月亮、太阳和射电源：IC8TEM 的 YAEC。

## 致谢

- IU6PPX Cristian 和 IC8FAX Giacobbe 感谢提出想法并请求开发本程序.
- IK7FPV Giuseppe (Pino) 和 IK7IMK Nicola：感谢最早期的测试和帮助。
- IU5HIU Simona：感谢在 Linux 上的测试和帮助。多亏了她，YA-ROT 有了自动刷新的串口列表、首次设置中的 rotctld 主机和端口、命令行选项（--help, --version, --view-cfg, --force-setup）、设置无法保存时的警告，以及使用真实鼠标点击的自动测试。
