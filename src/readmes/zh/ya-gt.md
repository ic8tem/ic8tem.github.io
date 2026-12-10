<!-- src: 66179f479ff2 -->
# YA-GT

![YA-GT](assets/screenshot-linux.jpg)

YA-GT 在世界地图上显示谁听到了你的呼号、你听到了谁，并为每个电台显示**醒目的 SNR 气泡**，同时显示你在 LoTW、QLog 和其他电台日志中的 QSO、你的 UDP 解码、晨昏线、KC2G 传播和 NOAA 极光。**每项功能都是一个可开关的地图图层。**

界面提供 **37 种语言**（与所有 IC8TEM 程序相同）：首次启动时使用系统语言，之后可在 *设置 > 语言* 中选择。

作者：**Costantino Cerrotta • IC8TEM** — ccerrotta@gmail.com · ic8tem@gmail.com · [qrz.com/db/ic8tem](https://www.qrz.com/db/ic8tem) · [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)

- **启动窗口**：呼号和 6 位网格定位（方位地图的中心，每个 spot 的距离和方位）。
- **地图**：墨卡托投影或以你的网格定位为中心的方位等距投影；滚轮缩放，拖动平移，双击显示全图；鼠标悬停在气泡上查看详情。**数据刷新**下拉菜单：1、3、5、10、15 或 30 分钟。
- **图层**：听到我的（矩形 SNR 气泡，蓝色边框）· 我听到的（紫色边框）· 我的 UDP 解码（椭圆形思考气泡，形状不同）· 大圆路径 · Maidenhead 网格 · 晨昏线 · KC2G MUF/foF2 · NOAA 极光（OVATION）· LoTW 网格 · 来自 QLog 和其他日志的 QSO。
- **数据来源**：PSKReporter MQTT（另加最近一小时的 HTTP 历史）、Reverse Beacon Network（端口 7000/7001）、DM4X telnet cluster `dm4x.ddns.net:8500`、第二个 telnet cluster DXMAPS `dxmaps.com:7300`（skimmer 网络可切换）、WSJT-X UDP 协议，带**双向 UDP 中继**到一个或多个 `host:port` 目标：数据包原样转发（包括已记录的 QSO，因此 QLog 自己记录 QSO），回复会返回到数字模式程序。
- **电台位置**：随附约 18 MB 的 **CALL3.TXT**（LIVETROPOVHF 与 MSHV-IC8TEM 网格定位数据库合并而成），一个通用文件；网上的修正会写入其中；每 6 小时自动查询（G7VRD）；最后手段使用 cty.dat 的国家位置。
- **LoTW**（来自 LoTW Grid Map v2）：橙色 = 已通联，绿色 = LoTW 已确认，蓝色 = 仅 QSL，灰色 = 在 80、40、30、20、17、15、12 和 10 m **每个**波段上都已确认（不含 60 m）；分组：全部、HF 80-10 m、VHF、UHF 和单个波段。密码从不保存。
- **QLog**：读取 `qlog.db`（表 `contacts`）的副本，从不修改 QLog 的文件。
- **UDP 检查**：读取 WSJT-X、JTDX、MSHV、MadModem、Aurora、N1MM Logger+、CQRLOG 和 QLog 的 UDP 设置，并可按要求修正（仅在这些程序关闭时，且先做备份）；启动时也会检查。
- **其他电台日志**：ADIF/ADX（WSJT-X、JTDX、MSHV、Logger32…）、Cabrillo、SQLite（Log4OM 2/1、N1MM Logger+、KLog、MacLoggerDX）、Windows 上的 Access（DXKeeper、ACLog、Swisslog、HRD）、MySQL/MariaDB（CQRLOG、HRD）、Wavelog/Cloudlog 和 QRZ Logbook API。从不修改其他程序的文件：数据库从副本读取。
- **传播（实验性）选项卡**：点击一个气泡（或输入网格定位）即可获得到该电台的 **VOACAP** 预报，使用 VE3NEA 的 DVOACAP（MIT）的 C# 移植版，并已用其测试用例校验。24 个 UTC 小时 × 160-10 m 波段（颜色 = 可靠度，数字 = 2500 Hz 带宽内的中值 SNR）、线路 MUF、每小时最佳波段；短程或长程路径，我发射或我接收，带所需 SNR 的模式，功率，本地噪声；来自 KC2G 的每日 eSSN（备选为 NOAA 预测 SSN 或手动输入）和 NOAA Kp；**预报与实际收听对比**：最近一小时的 spot 会修正当前时刻前后的小时；你的天线可从现成模型中选择（偶极子、倒 V、λ/4 和 5/8 λ 垂直天线、按互阻抗电流计算的 2-6 单元八木、Moxon、quad、delta loop），置于所选地面上，或使用 VOACAP 天线文件（类型 11、13、14），每个波段一副天线，或**基于真实地形**（YA-NEC 的 HFTA 式计算，使用朝向该电台的 Copernicus GLO-30 剖面）；**导出到 voacapl**（`voacapx.dat`）和 VOACAP for Windows（`.voa`），你的天线作为类型 14 文件（`ya-gt.ant`）。月中值模型：不含 Es、散射、极光、TEP、晨昏线增强或当前的磁暴。
- **自动更新**：每 3 分钟从 GitHub 检查（签名软件包；YA-GT.ini、CALL3.TXT 和 Dati 永远不会被改动）。
- **安装**：Windows 10/11 安装版或便携版 zip；Linux x86_64/aarch64 tar.gz 或 Flatpak 包（`flatpak install --user ./YA-GT-…-linux-x86_64.flatpak`）；Mac（macOS 14+，Apple Silicon 或 Intel）dmg/zip 或 Homebrew `brew install --cask ic8tem/tap/ya-gt`；适用于 .NET Framework 4.8 的 Windows 7 SP1/8.1 软件包。所有数据都保存在程序旁边，AppData 中没有任何内容。

致谢如上所列。
