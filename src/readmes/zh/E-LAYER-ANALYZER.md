<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – 分析涉及 E 层的 VHF 传播模式：偶发 E 层 (sporadic-E，也包括多跳和洲际)、FAI、流星散射（内置 YA-MS 程序）和无线电极光 (aurora)。
作者：Costantino Cerrotta IC8TEM。.NET 8 + Avalonia，外观与 YA-MS 相同。
不在 AppData 中存放数据：一切都保存在程序旁边的 `data` 文件夹中。

## 发行版与更新

| 系统 | 软件包（Releases 页面） | 自动更新 |
|---|---|---|
| Windows 10 和 11：64 位、32 位、ARM64（骁龙） | `-win-x64-setup.exe`、`-win-x86-`、`-win-arm64-` 或便携版 zip | 是 |
| Windows 7 SP1、8 和 8.1（64 位和 32 位，.NET 6） | `-win7-x64-setup.exe`、`-win7-x86-` 或便携版 zip `-win7-...` | 是 |
| Mac Apple Silicon 和 Intel | `-osx-arm64.dmg`、`-osx-x64.dmg` 或 `-app.zip` | 是 |
| 任意 Linux x86_64 和 aarch64 | `.AppImage` 或 `-linux-x64-portatile.tar.gz`、`-linux-arm64-portatile.tar.gz` | 是 |
| Raspberry Pi OS 64 位和 32 位、Linux armv7l | `-linux-arm64-`、`-linux-arm-`、`-linux-armv7l-portatile.tar.gz` | 是 |
| Alpine Linux（musl）x86_64 和 aarch64 | `-alpine-x64-portatile.tar.gz`、`-alpine-arm64-portatile.tar.gz` | 是 |
| Debian、Ubuntu、Mint、Raspberry Pi OS | `_amd64.deb`、`_arm64.deb`、`_armhf.deb` | **否**：安装新的 `.deb` |
| Fedora、openSUSE | `.x86_64.rpm`、`.aarch64.rpm`、`.armv7hl.rpm` | **否**：安装新的 `.rpm` |
| Arch、Manjaro、EndeavourOS、Arch Linux ARM | `-x86_64.pkg.tar.zst`、`-aarch64.pkg.tar.zst` | **否**：安装新的软件包 |
| Slackware x86_64 和 ARM64 | `-x86_64-1_ic8tem.txz`、`-aarch64-1_ic8tem.txz` | **否**：用新软件包执行 `upgradepkg` |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz`（**实验性，未经测试**） | 是，前提是程序能启动 |

自动静默更新适用于所有软件包，**系统包管理器的软件包除外**（`.deb`、`.rpm`、Arch、Slackware）：对于这些软件包，程序会提示有新版本，你需要像第一次那样用新软件包安装。
没有 Linux i686（32 位 PC）和 OpenBSD 版本，因为这些系统上没有 .NET。

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| 选项卡 | 内容 |
|---|---|
| SPORADIC-E | 方位等距地图（单跳或最大距离）或矩形地图，显示双方电台第一跳的 spot、Maidenhead 网格上的 Es 云、IK3XTV 的跳数表、144 MHz 规则 |
| BENCHMARK Es | 完整的 ADIF 日志（也可以是其他电台的）：按日和小时统计的 QSO、按扇区的跳距、foEs、多跳检查、云的移动 |
| IONOSONDES | 来自 GIRO 电离层测高仪的实时 foEs、foF2 和 MUF(D)（每 15 分钟）、24 小时图表、1000-2400 km 处的偶发 E 层 MUF 及开通的波段、与由 spot 推算的 foEs 进行比较 |
| Es CLOUDS OVER TIME | 在 1-4° 网格单元上逐步（5-15 分钟）显示 Es 云，用 Chartier 2022 方法计算最低 foEs 和 NmE，数据来自本次会话的 spot、ADIF 日志或 CSV spot |
| 50 MHz 多跳链 | 位于 SPORADIC-E 中的多跳前兆：MUF 约 50 MHz 的首跳和末跳短跳以及中间跳（IC8TEM 的条件）、从你的 QTH 出发的链路、全球的通道以及«寻找云»（仅限有电台的地方）、你自己信号的投影（粉红色点）、顶部警告、在 50 MHz BENCHMARK 中用 CSV spot 检查；约 4700 km 以内的等长双跳（«2 =» 跳，ITU-R P.534-6） |
| FAI | 一对电台的散射点散射轨迹和等反射曲线（IGRF-14） |
| METEOR SCATTER | 完整的 YA-MS（最新版本） |
| AURORA | OVATION 极光椭圆、Kp、太阳风（NOAA SWPC）、极光散射轨迹和等反射、带计算的 <AU>/<AUR> spot |
| DATA COLLECTION | 3 个 telnet 会话（自选 cluster、RBN、带 PSKReporter 的 DM4X cluster）、PSKReporter MQTT、WSJT-X UDP、已收集的 spot、CALL3 档案 |
| SETTINGS | 常规选项（电台、语言、颜色、字体、大洲、时间、更新）以及在各选项卡之间分配 spot，附过滤器和单行测试 |
| ADIF LOG | 已通联和已确认的网格，从 28 MHz 起逐波段显示 |
| SOURCES | 程序引用的资料来源 |
| SUMMARY OF CALCULATION CHOICES / USER MANUAL / TECHNICAL REPORT | 公式和计算选择、详细用户手册、关于各项选择的技术报告（可导出为 Word） |
| HOP TABLE | 50 MHz 上 500 至 12000 km（步长 100 km）所需的跳数，含每一跳的 foEs 及资料来源（可导出为 Word） |

主要参考资料：G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011)；
https://qsl.net/ic8fax/page4.html；F. Egano IK3XTV 的 Es 跳数表。

## 编译
安装包由 GitHub Actions（`.github/workflows/build.yml`）在每次更新 `release` 分支时生成
（版本号取自 `VERSION` 文件）。每次推送到 `main`：在 Linux 上进行检查编译，日志写入 `ci-log` 分支，
各选项卡的截图写入 `ci-screenshots` 分支。
本地编译：`dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`；Linux 软件包用 `installer/make-deb.sh`、`make-rpm.sh`、`make-arch.sh`、`make-txz.sh`、`make-appimage.sh` 生成。
Word 文档：`python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`。

## 致谢
感谢 Johan IW2DNI 和 Fabio IZ7NLJ 对 50 MHz 偶发 E 层功能开发的帮助。

## 许可证
E-LAYER ANALYZER 是自由软件：你可以依据 GNU 通用公共许可证第 3 版（[COPYING](COPYING)）的条款重新发布和修改它，该许可证与本程序所包含的 YA-MS 相同。本软件不提供任何担保。外部数据源的数据仍归各自机构所有，适用其自身条款（例如 GIRO 电离层测高仪数据，CC BY-NC-SA 4.0，仅限非商业用途）；列表见 SOURCES 选项卡。

### 许可证检查（2026 年 11 月 23 日）
- **代码**：GNU GPL-3.0；`COPYING` 是自由软件基金会未经改动的官方文本，GitHub 能识别该许可证。
- **包含的库**：Avalonia 11.2.3（MIT）、Inter 字体（SIL Open Font License 1.1）、.NET 运行时（MIT）：均与 GPL-3.0 兼容。
- **软件包中包含的数据**：IGRF-14 系数（IAGA，由 NOAA NCEI 作为不受版权约束的政府资料发布）；JTDX `call3.txt`（呼号 → 网格定位档案，来源 [21]）。
- **程序运行时下载的数据**（不包含在软件包中）：Natural Earth（公有领域）；NOAA SWPC（美国政府数据，公有领域）；GIRO 电离层测高仪（CC BY-NC-SA 4.0，仅限非商业用途）；APRS-IS 只读，无密码且不发送数据包；公开的 DX cluster、RBN 和 PSKReporter spot。spot 档案保存在用户自己的计算机上。

## 支持本项目
E-LAYER ANALYZER 是免费的。如果你觉得它有用，可以在 **[Ko-fi](https://ko-fi.com/ic8tem)** 上请我喝杯咖啡。
