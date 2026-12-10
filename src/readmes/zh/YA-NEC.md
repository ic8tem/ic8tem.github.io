<!-- src: 403c441b1598 -->
[Italiano](README.md) · **English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# YA-NEC

**NEC-2 线天线仿真软件**，适用于 Windows、Linux 和 macOS（C#、.NET 8、Avalonia）。
作者：Costantino Cerrotta **IC8TEM**。

> *这个程序的故事将由你来书写：用你的项目、你的想法、你的巧思、你的发现和你的把握。*

计算引擎是 **nec2c**（劳伦斯利弗莫尔国家实验室的 NEC-2）的 C# 翻译版本，每次发布都会与 nec2c 和 EZNEC 进行比对校验。它可以打开 **NEC (.nec)**、**MMANA (.maa)**、**AutoEZ (.weq)**、**EZNEC (.ez)**、**K6STI YO/AO (.yag, .ant)** 模型以及其自有的 **.yanec** 格式。

功能：阻抗、驻波比 (SWR)、增益、2D 和 3D 方向图、频率扫描和史密斯圆图；与 EZNEC 一样，对伸缩式（阶梯直径）管材进行 Leeson 修正；地面（理想地、反射系数、Sommerfeld、径向地网）；变量、公式和优化器；40 多种计算器（DL6WU 长八木、Quagi、LPDA、Moxon、hexbeam、多波段偶极子和八木、four-square、垂直天线、抛物面及馈源、振子支架等）；接收天线和 RDF；噪声、G/T 和天线堆叠；同轴电缆图表、匹配线和巴伦；输入数据检查。每一项计算选择和每一个复选框都在[手册](doc/Manuale_d_uso.pdf)中有说明，手册也可在程序内查看（“手册”选项卡）。更多内容见 [Wiki](https://github.com/ic8tem/YA-NEC/wiki)。

**语言：**界面提供 37 种语言（右上角“语言”菜单）；Wiki 也是如此。手册为意大利语。

## 截图

<table><tr><td width="50%" align="center"><a href="docs/screenshots/struttura-3d.png"><img src="docs/screenshots/struttura-3d.png" alt="带电流和波瓣的 3D 结构"></a><br><sub>带电流和波瓣的 3D 结构</sub></td><td width="50%" align="center"><a href="docs/screenshots/terreno-reale.png"><img src="docs/screenshots/terreno-reale.png" alt="基于 DEM 剖面的 HFTA 式真实地形"></a><br><sub>基于 DEM 剖面的 HFTA 式真实地形</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/ricezione-rdf.png"><img src="docs/screenshots/ricezione-rdf.png" alt="接收：RDF、DMF 和噪声"></a><br><sub>接收：RDF、DMF 和噪声</sub></td><td width="50%" align="center"><a href="docs/screenshots/tolleranze.png"><img src="docs/screenshots/tolleranze.png" alt="制作公差（蒙特卡洛）"></a><br><sub>制作公差（蒙特卡洛）</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/cavo-balun.png"><img src="docs/screenshots/cavo-balun.png" alt="电缆和巴伦：共模电流"></a><br><sub>电缆和巴伦：共模电流</sub></td><td width="50%" align="center"><a href="docs/screenshots/yagi-incrociate.png"><img src="docs/screenshots/yagi-incrociate.png" alt="交叉八木：RHCP、LHCP、轴比"></a><br><sub>交叉八木：RHCP、LHCP、轴比</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/vento.png"><img src="docs/screenshots/vento.png" alt="机械计算：风载（NTC 2018）"></a><br><sub>机械计算：风载（NTC 2018）</sub></td><td width="50%" align="center"><a href="docs/screenshots/divisori.png"><img src="docs/screenshots/divisori.png" alt="功分器和相位线"></a><br><sub>功分器和相位线</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/carichi-hf.png"><img src="docs/screenshots/carichi-hf.png" alt="HF 加载：陷波器和线圈"></a><br><sub>HF 加载：陷波器和线圈</sub></td><td width="50%" align="center"><a href="docs/screenshots/smith.png"><img src="docs/screenshots/smith.png" alt="史密斯圆图"></a><br><sub>史密斯圆图</sub></td></tr></table>

## 1.7 版新功能

- **新计算器**：带调试指南的 2-3 单元 HF 八木、交错式双波段八木、陷波器多波段垂直天线、160 m 倒 L / T 型天线、铁塔上的半斜拉天线 (half-sloper)、宽带偶极子、继电器切换多波段偶极子、线性加载、谐波谐振的线天线、gamma 匹配以及借助史密斯圆图的短截线匹配。
- **多波段方框天线 (quad)**，含未馈电波段的线和去耦线；**磁环天线**：矩形、多匝并联、带变压器以及 L 型网络；**线天线**，含导线材料和 FT-82-43。
- **堆叠**含有效面积；**驻波比**显示 R 位于哪一侧；**真实地形**含朝向某个网格定位的仰角 (take-off angle)；带线圈和陷波器的计算器中显示效率；新增 **技巧** 选项卡。
- **1.7.1**：3D 结构中的高度可点击；在“方向图”中堆叠的间距实时变化。
- **1.7.2（安全）**：自动更新只安装由 YA-NEC 签名的软件包；特意构造的文件不再导致程序关闭。

早期版本（1.1 至 1.6）的新功能见[发布说明](https://github.com/ic8tem/YA-NEC/releases)、[Wiki](https://github.com/ic8tem/YA-NEC/wiki) 和手册。

## 下载

从 **[Releases](https://github.com/ic8tem/YA-NEC/releases)** 页面下载适合你平台的 zip，解压到一个**可写的文件夹**（例如 `C:\YA-NEC` 或 `~/YA-NEC`），然后运行 `YA-NEC.exe`（Linux 和 macOS：`YA-NEC`）。无需安装 .NET。设置和数据保存在程序旁边的 `data` 文件夹中：不使用 AppData，不写注册表。

| 系统 | 软件包 |
|---|---|
| Windows 10/11 64 位 | `YA-NEC-<version>-windows-x64-portatile.zip` |
| Windows 10/11 32 位 | `YA-NEC-<version>-windows-x86-portatile.zip` |
| Windows on ARM（骁龙） | `YA-NEC-<version>-windows-arm64-portatile.zip` |
| Windows 7 SP1、8、8.1（.NET 6） | `YA-NEC-<version>-windows7-x64-portatile.zip`、`-windows7-x86-portatile.zip`（需要 KB2533623 和 KB2999226 更新） |
| Linux x86_64 | `YA-NEC-<version>-linux-x64.tar.gz` |
| Linux ARM64（Raspberry Pi OS 64 位，其他 aarch64） | `YA-NEC-<version>-linux-arm64.tar.gz` |
| Linux ARM 32 位（Raspberry Pi OS 32 位，armv7l） | `YA-NEC-<version>-linux-armv7l.tar.gz` |
| Alpine 及其他 musl Linux | `YA-NEC-<version>-alpine-x64.tar.gz`、`-alpine-arm64.tar.gz` |
| macOS Apple Silicon（M1-M4） | `YA-NEC-<version>-mac-apple-silicon-app.zip` |
| macOS Intel | `YA-NEC-<version>-mac-intel-app.zip` |

每个 zip 都附带其 `.sha256` 校验和。

- **Linux**：解压后，如有需要执行 `chmod +x YA-NEC`；需要 `libfontconfig1` 和 `libicu`（桌面发行版已自带）。
- **macOS**：程序未经 Apple 签名。解压后在终端中执行：`xattr -dr com.apple.quarantine ~/YA-NEC`（解压出的文件夹），然后执行 `~/YA-NEC/YA-NEC`。

## 自动更新

程序在启动 10 秒后检查一次，之后每 3 分钟在此处检查是否有新版本。如果有，它会下载新版本并校验其 SHA-256 校验和，从 1.7.2 起还会校验 **YA-NEC 签名**（ECDSA P-256）：没有签名或签名错误时，不会安装任何内容。新版本在重启后生效，重启由程序自动完成并重新打开模型；旧版本保存在 `data/aggiornamenti/precedente-<version>` 中，设置和模型不受影响。可在 **设置 > 更新** 中关闭。

**例外：Debian/Ubuntu (.deb) 和 Fedora/openSUSE (.rpm) 软件包。** 提供这些软件包时，它们将以管理员权限安装到系统文件夹中，因此程序不能（也不应）自行修改：它们将通过包管理器更新。在这些软件包中自动更新是关闭的，“设置”中会注明这一点。

## 从源代码编译

需要 .NET 8 SDK。Windows：`compila.bat`（程序位于 `build\win-x64`），`compila.bat /distribuzione` 生成自包含版本，`compila_win7.bat` 用于 Windows 7。Linux 和 macOS：`./compila.sh`。详情见 [LEGGIMI.txt](LEGGIMI.txt)（意大利语）。

## 致谢与许可证

**GPL-3.0-or-later**（[LICENSE](LICENSE)、[THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)），与引擎所源自的 nec2c 和 xnec2c 相同。YA-NEC 的诞生得益于业余无线电同好和研究人员的工作：完整名单见 [CREDITI.txt](CREDITI.txt) 和 **致谢** 选项卡。感谢 Luis IV3PRK 在其网站上免费发布的资料。“YA-NEC”名称、标志和 IC8TEM 署名不授权用于商业用途，修改后的版本必须以其他名称发布：附加条款（GPL 第 7 条）见 [TERMINI-AGGIUNTIVI.txt](TERMINI-AGGIUNTIVI.txt)。

## 联系方式

ic8tem@gmail.com · [QRZ](https://www.qrz.com/db/ic8tem) · [Facebook 群组](https://www.facebook.com/groups/1675310160982493) · 捐赠：[ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)
