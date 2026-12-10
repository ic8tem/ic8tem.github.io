<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

通过互联网远程控制 HF 电台：采用 AES-256 加密的双向音频（从 0.3.6 起使用 Opus，早期版本和浏览器使用 8 kHz PCM），通过 Hamlib 或 TCI 进行 CAT 控制（也可通过 TCI 传输电台音频，无需声卡或连接线），PTT（CAT、RTS、DTR、VOX、TCI），SSB 下播放 WAV 消息、CW 下发送文本宏的电子键，CW 瀑布图和解码器，带异频 (split) 的 VFO B，发射功率，也可在手机、平板或 PC 的浏览器中访问而无需安装任何软件（从 0.3.1 起），驻波比保护（警告和发射锁定），最长发射时间，电台旁操作者优先，仅收听客户端，电台控制（NR、NB、Notch、ATT、前置放大、AGC、压缩器、静噪、ALC），波段、步进和存储，电台的全景频谱 (panadapter)（Icom 通过 CI-V，SDR 通过 TCI），服务器声卡静音。客户端：数字模式程序（WSJT-X、JTDX、fldigi…）配合本地 rigctld 和虚拟音频线，串口上的 PTT 脚踏开关和机械 CW 电键，USB 和 MIDI CW 电键（VBand、Vail）配合 iambic 电子键，QSO 日志通过 UDP 发送到日志程序（GridTracker、JTAlert、Log4OM）以及 ADIF 导出。服务器端：一人操作时可多人同时收听，并像 wfview 一样支持无需 USB 线的联网 Icom 电台（IC-7610、IC-9700、IC-705…）（从 0.3.6 起）。从 0.3.9 起：使用 DeepCW 神经网络进行 CW 解码（也能解出噪声以下的信号，并自动微调），SkyRoof 风格的 CW 瀑布图（VE3NEA），带对比度和调色板，占用更少内存，不再浪费 CPU 搜索路由器。从 0.3.8 起：与 MQTT 代理之间的加密 (TLS) 连接、每次会话使用临时密钥以及对代码尝试次数的全局限制。从 0.3.7 起：用于语音和 CW 的神经网络降噪 (HamNoise)、PTT 旁的 VOX 按钮、语音静噪、操作者与收听者之间的留言、QSO 录音、通过 PCP 直接进行 IPv6 连接、无窗口服务器（无头 Raspberry Pi、systemd 服务）以及为日志程序提供 WinKeyer 仿真。通过 UPnP 打开端口并从外部检查，可能时使用反向连接和 UDP 音频。

同一个程序用于两台 PC：**服务器**（电台连接在此）和**客户端**（操作者）。角色在首次启动时选择，之后可以互换。

版本：Windows 10/11 64 位、32 位和 ARM，Windows 7 SP1、8 和 8.1（64 位和 32 位），Linux（Debian 及其衍生版、Fedora、openSUSE、Arch、Slackware、Alpine，以及适用于所有发行版的 AppImage），Raspberry Pi 64 位和 32 位，macOS Apple Silicon 和 Intel。

## 下载

文件位于 **Releases** 页面；每个发布版本顶部都有«下载适合你系统的版本»表格，其中有每个软件包的直接链接。

| 发行版 | 要下载的文件 | 自动更新 | 备注 |
|---|---|---|---|
| **Windows 64 位** | `IP-TRX-CTRL-…-win-x64-setup.exe`（便携版：`…-win-x64-portatile.zip`） | 是 | 已含 Hamlib；安装程序还提供用于数字模式程序的 VB-CABLE 虚拟音频线 |
| **Windows 32 位** | `IP-TRX-CTRL-…-win-x86-setup.exe`（便携版：`…-win-x86-portatile.zip`） | 是 | 已含 Hamlib |
| **Windows 7 SP1、8、8.1**（64 位和 32 位） | `IP-TRX-CTRL-…-win7-x64-setup.exe` 或 `…-win7-x86-setup.exe`（便携版：`…-win7-x64-portatile.zip`、`…-win7-x86-portatile.zip`） | 是 | 从 0.3.5 起，使用 .NET 6（能在这些 Windows 版本上运行的最后一个版本）；已含 Hamlib。`-win-` 软件包需要 Windows 10 或 11 |
| **Windows ARM**（骁龙） | `IP-TRX-CTRL-…-win-arm64-setup.exe`（便携版：`…-win-arm64-portatile.zip`） | 是 | 已含 Hamlib（x64 rigctld，由 Windows 11 仿真运行） |
| **Debian、Ubuntu、Mint**（x86_64） | `ip-trx-ctrl_…_amd64.deb` | 否，会提示 | `sudo apt install ./<file>.deb` 同时安装 Hamlib |
| **Fedora、openSUSE、RHEL** | `ip-trx-ctrl-….x86_64.rpm`（或 `.aarch64.rpm`、`.armv7hl.rpm`） | 否，会提示 | `sudo dnf install ./<file>.rpm` 或 `sudo zypper install ./<file>.rpm`；建议安装 Hamlib（`hamlib`） |
| **Arch、Manjaro、EndeavourOS、Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst`（或 `-aarch64`） | 否，会提示 | `sudo pacman -U ./<file>.pkg.tar.zst` 同时安装 Hamlib |
| **Slackware**（x86_64 和 ARM64） | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz`（或 `-aarch64-`） | 否，会提示 | 以 root 身份执行 `installpkg <file>.txz`（后续版本：`upgradepkg`）；Hamlib 来自 SlackBuilds |
| **任意 Linux**（x86_64 和 ARM64） | `IP-TRX-CTRL-…-x86_64.AppImage`（或 `-aarch64`） | 是 | 单个文件：赋予可执行权限后运行；Hamlib 和 ALSA 使用系统自带的 |
| **Linux x86_64 便携版** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | 是 | 解压后运行；Hamlib 通过包管理器安装 |
| **Linux i686**（32 位） | — | — | 不提供：程序所基于的 .NET 8 没有适用于 PC 上 32 位 Linux 的版本 |
| **Alpine Linux**（musl，x86_64 和 ARM64） | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz`（或 `-linux-musl-arm64-`） | 是 | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi（ARM）** | `ip-trx-ctrl_…_arm64.deb`（Raspberry Pi OS 64 位）或 `…_armhf.deb`（32 位） | 否，会提示 | `sudo apt install ./<file>.deb` 同时安装 Hamlib；如需自动更新，可使用便携版 `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` 或 `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | 便携版可以 | Hamlib 来自 SlackBuilds（`hamlib`） |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`、`ip-trx-ctrl-….armv7hl.rpm` 或 `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | 便携版可以 | 32 位 ARM；Hamlib 通过包管理器安装 |
| **FreeBSD amd64** | — | — | 不提供：.NET 8 没有官方 FreeBSD 版本（只有社区构建版，不适合用于控制发射机的程序） |
| **macOS** | `…-osx-arm64.dmg`（Apple Silicon）或 `…-osx-x64.dmg`（Intel）；仅应用：`…-app.zip` | 是，前提是应用位于“应用程序”或其他可写文件夹中 | Hamlib 通过 `brew install hamlib` 安装；首次启动时右键点击应用 › 打开 |

### 使用包管理器安装

**macOS — Homebrew**（Apple Silicon 和 Intel，[ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)）：

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget**：`winget install ic8tem.IP-TRX-CTRL`（x64、x86 和 ARM64），待 Microsoft 接受该软件包后即可使用（[请求](https://github.com/microsoft/winget-pkgs/pull/494933)）。

## 自动更新

从 **0.3.2** 起程序会自动更新。启动时以及之后每 6 小时，它会检查 GitHub 上此处发布的最新版本；如果更新，它会下载适合该 PC 的软件包，检查其大小和 SHA-256 指纹，然后以新版本重新启动。它**只在没有会话进行且没有发射时**才这样做：如果有会话打开，新版本会等待，并在会话结束后立即安装。一直开着的服务器会自动更新和重启，保持相同的设置。设置、密钥、配对和日志不受影响。

以下版本会自动更新：Windows 安装版和便携版 zip、便携版 tar.gz 归档（Linux、Raspberry Pi、Alpine）、AppImage、Mac 上的 IP-TRX-CTRL.app（需移至“应用程序”或用户可写的其他文件夹）。

系统包管理器的软件包**不会**自动更新：**.deb**（Debian、Ubuntu、Mint、Raspberry Pi OS）、**.rpm**（Fedora、openSUSE）、**Arch** 和 **Slackware**。它们由 root 安装在 `/opt` 中并归包管理器管理：程序只显示新版本提示，你需要用与第一次相同的命令安装。如果想要自动更新，请使用 AppImage 或便携版 tar.gz。

可在 **设置 › 主窗口** 中关闭自动更新（«自动更新» 复选框）：提示仍会保留，并带有 «立即更新» 按钮。0.3.0 和 0.3.1 不会自动更新：请手动安装一次 0.3.2，之后的版本会自动到来。同一协议的新版本可以与旧版本通信；如果将来协议发生变化，两台 PC 会在第一次检查时（启动时或 6 小时内）自动对齐。

你也可以使用**浏览器**而无需安装任何软件（从 0.3.1 起）：见 [docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md)。

## 错误与日志

程序将错误写入 `errori.log`，将连接日志写入 `sessioni.log`，均位于数据文件夹中：

- Windows：`%APPDATA%\IP-TRX-CTRL`（Win+R，输入路径并按回车）
- Linux 和 Raspberry Pi：`~/.config/IP-TRX-CTRL`
- macOS：`~/.config/IP-TRX-CTRL`

在程序中：**设置 › 打开数据文件夹**。如需报告问题，请提交 **Issue** 并附上 `errori.log`（连接问题还需附上 `sessioni.log`）。详情见 `docs/Registri-e-risoluzione-problemi.md`。

文档位于 `docs` 文件夹中。第三方组件的许可证说明见 `THIRD-PARTY-NOTICES.txt` 和程序的 «关于和许可证» 窗口。

声明用途：业余无线电活动。

## 兼容版本

服务器和客户端的版本必须使用相同的协议：

| 版本 | 协议 | 兼容 |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | 仅 0.1.x |
| 0.2.0 – 0.2.8 | 2 | 所有 0.2.x（某些功能要求两台 PC 都达到最低版本） |
| 0.3.0 – 0.3.9 | 3 | 仅 0.3.x（10 位数字、固定的服务器代码、服务器上可连接多个客户端、发射安全、全景频谱；从 0.3.1 起支持浏览器访问；从 0.3.2 起支持自动更新） |

详情和自动检查：[docs/Versioni-compatibili.md](docs/Versioni-compatibili.md)。

## 支持本项目

IP-TRX-CTRL 是免费的。如果你觉得它有用并想支持其开发：[ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)。

## 许可证

IP-TRX-CTRL 是自由软件，Copyright (C) 2026 Costantino Cerrotta IC8TEM，依据 **GNU Affero 通用公共许可证第 3 版或更高版本**（AGPL-3.0-or-later，文件 [`LICENSE`](LICENSE)）发布，不提供任何担保。它是在 GPL 3 基础上为通过网络使用的程序增加了一项条款：任何人修改本程序并让他人通过网络使用其版本（例如 «浏览器访问» 页面），都必须同时向他们提供源代码。自 0.3.6 起生效；0.3.5 及以前的版本仍适用 GPL 3.0 或更高版本。其他项目的 GPL 3 代码（例如 wfview）仍可使用，因为这两种许可证可以结合。第三方组件的许可证见 `THIRD-PARTY-NOTICES.txt`。
