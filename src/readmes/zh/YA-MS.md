<!-- src: 48edb74d944c -->
# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

**YA-MS** 实时计算并预测流星雨对业余无线电**流星散射 (meteor scatter)** 通联（50–432 MHz）的效率：辐射点在哪里、该使用哪些热点 (hot spot)、路径何时效果最佳以及能收到多强的信号。
作者：Costantino Cerrotta IC8TEM。免费，适用于 Windows、Linux、Raspberry Pi 和 Mac。界面提供 37 种语言（2026 年 11 月 27 日新增斯洛伐克语），wiki 和手册提供 36 种语言。

![预测计算：天空视图、路径地图和热点](docs/screenshots/readme/en-1.png)

## 功能
- **预测计算**：带辐射点的天空视图、带 Hot A / Hot B 的路径地图、天线波瓣、PREV 区域和最佳方位；摘要栏显示所选时刻的效率（日期及 −12 至 +36 小时）。
- **效率计算**：逐小时计算每个流星雨的效率，并与 DH9GCD 公式比较，提供现成设置 *谨慎*（默认）和 *按 DJ5HG*。
- **几何与路径损耗**：路径损耗（McKinley、ITU-R P.843）和采用保守取值的链路预算。
- **实时数据**：SKiYMET 流星雷达（Collm、Sodankylä）的通量及在 50/144/432 MHz 的估算、GRAVES 雷达、从 DX cluster、Reverse Beacon Network 和 PSKReporter（也支持 MQTT）收集 MS spot、地图上的实时通联情况。
- **技术文档**：附对比的资料来源、计算手册以及包含全部公式的效率说明。

![逐小时效率计算](docs/screenshots/readme/en-2.png)

![流星雷达通量](docs/screenshots/readme/en-3.png)

## 安装
从 **[Releases](https://github.com/ic8tem/YA-MS/releases/latest)** 页面下载：
- **Windows**：`...-windows-x64-setup.exe`（32 位：`...-windows-x86-setup.exe`，ARM/骁龙：`...-windows-arm64-setup.exe`）或便携版 zip；
- **Linux**：`ya-ms_..._amd64.deb` 或 `...-linux-x64.tar.gz`；
- **Fedora、openSUSE**：`ya-ms-....x86_64.rpm` 或 `.aarch64.rpm` / `.armv7hl.rpm`（`sudo dnf install` / `sudo zypper install`）；
- **Arch、Manjaro、Arch Linux ARM**：`ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst`（`sudo pacman -U`）；
- **Slackware64、Slackware ARM64**：`ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz`（`installpkg`）；
- **AppImage**：`YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`；
- **Flatpak**（Linux x86_64）：`YA-MS-...-linux-x86_64.flatpak`（`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`；安装新软件包即可更新）；
- **FreeBSD amd64**（实验性，未经测试）：`YA-MS-...-freebsd-amd64-sperimentale.tar.gz`（见 `LEGGIMI-FREEBSD.txt`）；
- **Alpine Linux**（musl）：`YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`；
- **Raspberry Pi**：`ya-ms_..._arm64.deb` / `_armhf.deb` 或 64 位和 32 位 tar.gz；
- **Linux ARM**（例如 Slackware ARM64、armv7l 开发板）：`...-linux-arm64.tar.gz` 或 `...-linux-armv7l.tar.gz`；
- **Mac**：`...-mac-apple-silicon.dmg` 或 `...-mac-intel.dmg`（或 app.zip）。如果 macOS 阻止首次启动：系统设置 > 隐私与安全性 > **仍要打开**。在 macOS 11-13 上：使用 `...-mac-legacy-...` 软件包（.NET 8）。
- **Mac 使用 Homebrew**：`brew tap ic8tem/tap`、`brew trust --cask ic8tem/tap/ya-ms`、`brew install --cask ic8tem/tap/ya-ms`（安装到“应用程序/YA-MS”）；

数据保存在程序旁边的 `data` 文件夹中。完整说明见 **[wiki](https://github.com/ic8tem/YA-MS/wiki)** 和 `LEGGIMI.txt`。

从 1.8.0 起，YA-MS 会自动在 GitHub 上检查新版本，并一键更新（底部的 **更新** 按钮），同时保留 `data` 文件夹；如果缺少程序文件，它会提示重新下载。

## 主要参考资料
C. Cerrotta IC8TEM, G. Sartori IV3GTH, «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026（流星散射：如何不靠大设备全年在 VHF 上联通整个欧洲）。其他资料来源列在程序和 wiki 中。

## 编译
安装包由 GitHub Actions（`.github/workflows/build.yml`）在每次更新 `release` 分支时生成（版本号取自 `VERSION` 文件）。本地编译：`dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`。所有语言的文档通过 `tools/build_documenti.sh` 重新生成。

雷达数据归其所有者所有（莱比锡大学 / IAP Kühlungsborn、Sodankylä 地球物理观测站）。

## 许可证
YA-MS 依据 PolyForm Noncommercial License 1.0.0（文件 [LICENSE.md](LICENSE.md)；以英文文本为准），可免费用于任何非商业用途（个人、业余无线电、学习和研究，学校、协会和公共机构亦可）。未经作者许可，不得用于商业用途。本软件不提供任何担保。1.8.27 及以前的版本仍适用 GNU GPL-3.0。声明及第三方部分：[NOTICE.md](NOTICE.md)。

## 支持本项目
YA-MS 是免费的。如果你觉得它有用，可以在 **[Ko-fi](https://ko-fi.com/ic8tem)** 上请我喝杯咖啡。
