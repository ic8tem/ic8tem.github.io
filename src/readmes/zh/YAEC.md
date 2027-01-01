<!-- orig -->
# YAEC – Yet Another EME Calc 1.9.6
作者：Costantino IC8TEM

面向在 50 MHz 至 23 cm（1296 MHz）进行 EME（地–月–地）通信的业余无线电爱好者的计算器：根据自己天线的限制计算月球位置和指向时间窗口，规划 Dgrd 最佳的日期，使用八木天线或抛物面天线的 EME 链路预算，天空噪声和太阳噪声，同轴电缆数据库以及 EME 手册。适用于 Windows、Linux 和 macOS，提供 38 种语言。432 MHz 以上的频段仍在完善中，但 DGRD 在每个频率上都已正确计算。
源代码和下载：<https://github.com/ic8tem/YAEC/releases>

## 安装 – WINDOWS

1. 从 Releases 页面下载 YAEC-1.9.6-windows-x64-setup.exe 并运行。它会将 YAEC 安装到 文档\YAEC，无需管理员权限，并在“开始”菜单和桌面上创建快捷方式，同时安装卸载程序。
2. 如果出现 SmartScreen 警告：“更多信息” → “仍要运行”。
3. 免安装：将 YAEC-1.9.6-windows-x64-portatile.zip 解压到一个有写入权限的文件夹，然后启动 YAEC.exe。

## 安装 – LINUX

YAEC 在 Mono（自由的 .NET 运行时）上运行。

- Debian、Ubuntu、Mint：下载 yaec_1.9.6_amd64.deb，并用以下命令安装

    sudo apt install ./yaec_1.9.6_amd64.deb

  （同时会安装 Mono）。可从应用程序菜单或用命令“yaec”启动 YAEC。

- 其他发行版：安装 Mono（Fedora：sudo dnf install mono-complete；Arch：sudo pacman -S mono；openSUSE：sudo zypper install mono-complete），解压 YAEC-1.9.6-linux-x64.tar.gz (ARM: YAEC-1.9.6-linux-arm64.tar.gz, YAEC-1.9.6-linux-armv7l.tar.gz; Linux i686: YAEC-1.9.6-linux-x86.tar.gz; FreeBSD amd64: YAEC-1.9.6-freebsd-x64.tar.gz; OpenBSD amd64: YAEC-1.9.6-openbsd-x64.tar.gz; Alpine Linux: YAEC-1.9.6-alpine-x64.tar.gz, YAEC-1.9.6-alpine-arm64.tar.gz) 并运行 ./install.sh。
- Fedora, openSUSE: yaec-1.9.6.x86_64.rpm · Arch Linux, Manjaro: yaec-1.9.6-1-x86_64.pkg.tar.zst · Slackware: yaec-1.9.6-x86_64-1_ic8tem.txz · AppImage: YAEC-1.9.6-x86_64.AppImage, YAEC-1.9.6-aarch64.AppImage · Raspberry Pi OS 32 bit: yaec_1.9.6_armhf.deb · Windows ARM64: YAEC-1.9.6-windows-arm64-setup.exe, YAEC-1.9.6-windows-arm64-portatile.zip

## 安装 – macOS（实验性）

1. 安装 macOS 版 Mono（<https://www.mono-project.com/download/stable/>）和 XQuartz（<https://www.xquartz.org>）。
2. 打开 YAEC-1.9.6-mac-apple-silicon.dmg (Apple Silicon) / YAEC-1.9.6-mac-intel.dmg (Intel)，将 YAEC 拖到“应用程序”中。首次运行：右键点按 YAEC → 打开（该应用未经 Apple 签名）。
3. 搭载 Apple 芯片的 Mac（M1–M4）：Mono 需通过 Rosetta 2 运行。如果 YAEC 无法启动（“Bad CPU type in executable”），请打开“终端”并输入：sudo softwareupdate --install-rosetta --agree-to-license（会要求输入 Mac 密码，输入时不显示），然后重新启动 YAEC。

## 自动更新

YAEC 启动时会在 GitHub 上检查是否有新版本，并自动更新（Windows、便携 .tar.gz 归档、AppImage、macOS 应用），同时校验 SHA-256 指纹。.deb, .rpm, Arch, Slackware 软件包则通过系统的软件包管理器更新：YAEC 会提示新版本并打开 GitHub 页面。

## 校验下载的文件（SHA-256）

每个 release 都包含 SHA256SUMS.txt，其中列出每个软件包的 SHA-256 校验值。请将其与下载文件的校验值进行比较：

- Windows (PowerShell): Get-FileHash .\YAEC-1.9.6-windows-x64-setup.exe -Algorithm SHA256
- Linux: sha256sum -c --ignore-missing SHA256SUMS.txt
- macOS: shasum -a 256 -c --ignore-missing SHA256SUMS.txt
如果两个值不同，请不要安装该文件，而应重新下载。

## 语言和数据

语言在主窗口顶部选择。程序的所有数据都保存在“data”文件夹中：Windows 上位于 YAEC.exe 旁边，Linux 上位于 ~/.local/share/YAEC/data，macOS 上位于 ~/Library/Application Support/YAEC/data。

## 许可证

YAEC 是免费的；许可证文本见文件 LICENSE_zh.txt 以及程序中的“许可证”选项卡。如有疑义，以意大利文版本（LICENZA.txt）为准。

## 联系方式

错误报告、更好的数据、翻译：ccerrotta@gmail.com · ic8tem@gmail.com · www.qrz.com/db/ic8tem

## 版本历史

1.0 之前的版本称为 beta 版。

- 1.9.25 - macOS：YAEC 启动时因 «ControlCollection does not have that many controls»（天穹计时器）而停止；现已安全读取当前选项卡。感谢 Selwyn ZL2BJO 的报告。
- 1.9.24 - EME 预算：由实测太阳噪声得出实际效率。输入太阳 Y（如有，再输入地面 Y），YAEC 用当天的 NOAA 通量算出 G/T、Tsys、增益和抛物面实际效率。
- 1.9.23 - 手册也提供斯洛文尼亚语（38 种语言完整）；窗口会记住大小、位置、最大化状态和显示器，若超出屏幕则自动缩小并移回屏幕内；“劣化”方框的最小值和最大值始终可见，帮助中的名称已更新；技术手册中关于程序内置手册的说明已更新。
- 1.9.22 - 顶部栏新增 GitHub 和 Ko-fi 按钮。
- 1.9.21 - 新增斯洛文尼亚语（共 38 种）。
- 1.9.20 - 主界面：Dgrd 方框的标题改为“劣化”，字体更大并加粗，取代“天空与几何”。
- 1.9.19 - macOS：YAEC 也可以用 Homebrew 安装（brew install --cask ic8tem/tap/yaec，同时安装 Mono 和 XQuartz）；使用 Apple Silicon 原生 Mono（例如 Homebrew 提供的）时，YAEC 在窗口出现时立即关闭（Mono 在 XGetIMValues 中出错）：启动器现在会关闭 XIM 输入法，拉丁字母语言不需要它。
- 1.9.18 - macOS：只需在“终端”中运行一条命令即可安装（同时安装 Mono、XQuartz，必要时安装 Rosetta）；YAEC.app 的启动器会在启动 Mono 之前查找并安装更新，即使已安装的版本无法启动；如果 YAEC 在启动时停止，点击一下即可向作者发送错误报告（通过 GitHub 或电子邮件），发送前可先阅读，报告中不含用户名。
- 1.9.17 - 在“作者联系方式与致谢”标签页中感谢 Randolf DL6KAI 协助开发 macOS 版本。
- 1.9.16 - macOS：YAEC 会立即因「GdipCreateFromXDrawable_linux」而停止，因为 Mono 为 Mac 提供的 libgdiplus 无法在 XQuartz 窗口中绘图：YAEC.app 现在自带支持 X11 的 libgdiplus，适用于 Intel 和 Apple Silicon（包括在 Rosetta 下运行的 Mono），启动器会用它代替 Mono 自带的版本。
- 1.9.15 - 沿黄道的 Tsky 现取自 Haslam (1982) 408 MHz 天图，在 15° 波束上平均，并加上 Lawson (1987) 的河外背景，取代 WSJT-X 的表格；Dgrd 以最小近地点（356 400 km）和黄道上最冷的天空为参考：与 WSJT-X 的平均差约 0.2 dB，银河中心附近最多约 1 dB；极化角取自 Meeus 的视差角（数值相同）。YAEC 不再包含 WSJT-X 的代码。
- 1.9.14 - macOS：YAEC 因找不到“libX11.dylib”而无法启动（Mono 6.12 配合 XQuartz，Apple Silicon 上也一样）：启动器现在告诉 Mono XQuartz 库的位置（/opt/X11/lib），并直接启动 Mono 程序；如果 XQuartz 不完整会给出提示。
- 1.9.13 - 值得尝试的电台：432 MHz 及以下，Dpol 不再按法拉第旋转为零的假设从信噪比中扣除损耗（实际上法拉第旋转未知），只作为极化风险计入，避免对指数重复扣分；1296 MHz 保持不变，因为那里法拉第旋转可忽略。PA0PLY 名单：网站返回不完整页面时会重试，并改从其 API 读取。 全球极化图：可选择频段（144、432 或 1296 MHz，与“值得尝试的电台”相同）；432 MHz 及以下颜色表示两个方向之一失败的风险（MNR，Dpol 为 45° 时最差），1296 MHz 表示直接损耗（90° 时最差）；圆点是带有当天得分的电台：鼠标悬停时提示框显示呼号、得分、最佳窗口和信噪比，点击即可将该电台设为 DX。
- 1.9.12 - 计算不变，CPU 和内存占用更少：实时页面顶部的卡片和大面板仅在可见数值变化时重绘（UTC 时钟每秒一次），内存中只加载当前使用的语言；在 Windows 上，实时页面的 CPU 占用下降约 60%，启动时的内存峰值从约 350 MB 降至约 155 MB。
- 1.9.11 - 与 YA-NEC 相同的静默自动更新：YAEC 在启动时及每 30 分钟检查 GitHub，在后台下载软件包并校验 SHA-256 指纹；Windows 上在关闭程序时自动安装，Linux、BSD 和 macOS 上新版本在下次启动时运行，并提示是从哪个版本更新的（.deb、.rpm、Arch 和 Slackware 软件包仍由包管理器更新）。我的地平线：可指向区域的紫色框下限按方位逐度呈阶梯状（取天线下限与地形中较高者），适用于你的电台和 DX。
- 1.9.10 - 规划中新增“全球极化图”标签页：世界地图按你的电台与每个能看到月亮的地点之间的空间极化偏差 (Dpol) 着色，带 45° (3 dB) 虚线；鼠标悬停和 DX 标签上显示 Dpol 与损耗。
- 1.9.9 - 我的地平线：月亮按真实月相和倾斜绘制，新的“两个电台看到的月亮”框显示你和 DX 看到的月亮，并给出空间极化偏移 Dpol 和损耗；关闭窗口和提示框：按钮在灰色栏上不再出现浅色边角。
- 1.9.8 - 我的地平线：月亮按真实大小绘制（约 0.5°），并以虚线圆作为标记；自动更新仅在 SHA-256 指纹校验通过后进行（若指纹列表缺失或不含该安装包则取消更新）；链接只打开网页和电子邮件地址；macOS：启动器会检查 Mono（架构、Rosetta、隔离属性）并说明错误 126 和 127。
- 1.9.7 - 完成孟加拉语、阿拉伯语和土耳其语翻译（补齐 62 条文字：RX/TX 链路的损耗与增益、Friis 公式、主界面、标签页说明）；程序清单中声明支持 Windows 7、8 和 8.1。
- 1.9.6 - 极化风险：在两个电台的框中选择天线极化（H、V、H 和 V (XPOL)、圆极化；DX 还可选“按频段”）；缺少第二种极化而使通联有风险时（432 MHz 及以下看 MNR，更高频段看空间偏移），YAEC 会在“共同窗口”中显示色条，在 DX 卡片上显示一行，在日历中显示 ⇄ 符号，并在“值得尝试的电台”中显示标签；只有风险为红色时才弹出警告；手册新增一段；PA0PLY 的 EME 名录（432 和 1296 MHz）每天更新：“值得尝试的电台”也支持 432 和 1296 MHz，使用该频段 EME 链路预算中的电台；新增“EME 电台名录”标签页（N0UK 聊天室和 PA0PLY 名录，附来源、致谢和感谢）；写入 DX 呼号时从名录取其设备。
- 1.9.5 - EME 预算（八木与碟形天线）：前置放大器之前每多 0.1 dB 损耗的代价（PA3CSG），新增“台站测试”一节，给出冷空 G/T 以及太阳、月球、Cas A 和地面的预计 Y 因子（G3LTF，VK3UM 的 EMECalc）；碟形天线 EME 预算：边缘照射下降与碟面金属网，由天空、溢出和金属网估算 Tant，并与 G3LTF 实测的 G/T 对比；手册新增一段；DX 地形：在“我的地平线”选项卡中按其定位符计算 SRTM1 地平线，共同窗口、24 小时条、天穹和“值得尝试的电台”均会计入（定位符至少 6 位）；台站测试中的天线驻波比（AEH 式 41-19）；太阳直径随日地距离在 0.524° 至 0.542° 之间变化；资料和建议中注明“YAEC 只做计算，不设计设备”。
- 1.9.3 - 软件包名称与 YA-MS 相同（-windows-x64/-x86/-arm64, -windows7-x64/-x86, -mac-apple-silicon, -mac-intel, -linux-x64/-arm64/-armv7l/-x86, -raspberry-pi-64bit/-32bit, -alpine-x64/-arm64）；.rpm、Arch 和 Slackware 软件包也提供 ARM 版本；发布说明中有一张表格，列出每个系统每个软件包的链接。此版本还包含旧名称的文件，仅用于从 1.9.1 和 1.9.2 自动更新。
- 1.9.2 - 规划中新增标签页天空噪声（Skynoise）：用 G8ONH 和 G4SWX 的方法，由完整天线方向图（NEC .out 文件、YA-NEC 或高斯波束）和天空图（Remazeilles、Haslam、GSM 2008 或 LFmap）计算 50、144、432 MHz 和 23 cm 的天线温度，显示本月月球路径、你和 DX 在过境期间的温度、对EME 链路预算 八木的影响以及与 DJ9BV 的比较；compila.bat 中的自动测试；EME 理论与建议手册新增：天空噪声及资料来源比较、抛物面增益（PE1RKI 或分项计算、Ruze）、2320 MHz 以上的主焦点、馈源旋转以及被波束照亮的月面（BWF）。
- 1.9.1 - 从 GitHub 自动更新并校验 SHA-256 指纹，适用于 Windows、便携归档（Linux、FreeBSD、OpenBSD、Alpine）、AppImage 和 macOS 应用（.deb, .rpm, Arch, Slackware 软件包通过软件包管理器更新），并提示缺失的文件；新增软件包：Windows ARM64, Fedora/openSUSE (.rpm), Arch Linux, Slackware, Raspberry Pi OS 32 bit, Alpine, FreeBSD, OpenBSD, Linux i686, AppImage；更正 按钮，用于修正 CALL3.TXT 中某电台的定位符；距离与 Dgrd 使用 144 MHz 的经典 Dgrd，按波段的 Dgrd 保留在 按频率 DGRD；我的地平线 加入 天穹 的紫色框，并从计划表获取计算时刻；值得尝试的电台 采用表格中的时刻，增加滚动条，可排除本国电台（cty.dat）；八木天线增益取自 DL6WU 表（G3SEK），仅在少于 10 单元时使用归于 W8IO 的公式；下拉列表和数字框采用 YA-MS 风格；手册加入 144 MHz 变频器。
- 1.9 - 新标签页 我的地平线（实时）：根据 SRTM1 数据计算的地形地平线，考虑地球曲率和折射，背景为三种配色之一的天穹，显示月球轨迹、带 OpenStreetMap 名称的主要障碍物以及损失的月球分钟数；可勾选在整个程序中把地形用作最低仰角；按 NJ9R 方法的本地噪声地图，月球处于噪声方向的时段标 ⚠；新标签页 值得尝试的电台（规划），创意来自 Matteo IW5DHN：N0UK 聊天中的活跃电台按 0 到 100 的指数排序；数字框箭头并排、药丸形标签页，以及取自 IP-TRX-CTRL 的三种新配色方案。
- 1.8 - 新增斯洛伐克语（共 37 种），含手册、README 和许可证；全程序统一波束宽度：八木天线用 0.93·√(41253/G)（按 W4RNL 的 NEC 仿真修正的 Kraus 规则，与 YA-MS 相同），抛物面用 70·λ/D（IZ0JNY），取代“按频率的 DGRD”中无出处的 √(32000/G)；手册已按新公式和指向示例更新；在 macOS 上启动器会自动打开 XQuartz、把 Mono 版本写入日志，并在 YAEC 无法启动时发出提示；README 介绍新增葡萄牙语、土耳其语、捷克语、斯洛伐克语、中文、日语和韩语版本；修正了泰语、罗马尼亚语、希腊语、巴西葡萄牙语、波兰语、捷克语和匈牙利语的翻译。
- 1.7 - 新增八种语言：巴西葡萄牙语、泰语、繁体中文、波兰语、捷克语、罗马尼亚语、希腊语和匈牙利语（共 36 种），含手册和 README；“EME 链路预算 八木”和“EME 链路预算 抛物面”中新增本台回波计算（“我发射并接收自己的回波”）；主焦点或偏馈抛物面（W2IMU）；1296 MHz 使用抛物面时计入实际馈源的圆极化损耗（KA1GT）；“计算核查”中可在“EME 链路预算 八木”和“EME 链路预算 抛物面”之间选择；“按频率 DGRD”的公式以公式编辑器的样式书写；手册：依据 ITU-R P.531 的 1296 MHz 法拉第旋转、23 cm 的去极化（Hagfors）以及 23 cm 的圆极化。
- 1.6 - 整个程序新增 902 MHz 和 23 cm（1296 和 1298 MHz）频段，MHz 下拉列表中包含所有频段；“EME 链路预算”标签页更名为“EME 链路预算 八木”，并新增“EME 链路预算 抛物面”标签页（主焦点抛物面天线，用 PE1RKI 公式计算增益，前置放大器也可为两级，变频器和 PA 激励）；新增“按频率 DGRD”标签页，使用电台的真实噪声和在波束内平均的天空，并在整个程序中使用；同轴电缆根据规格书数据用公式 α = k1·√f + k2·f 计算，也包括 902 和 1296 MHz；所有标签页采用新的控件样式；“实时位置与 +- 24h”中红色光标上显示提示，并显示光标时刻 DX 的红线；对照各资料来源修订手册（逐频段路径损耗、Q65-60B 和 Q65-60C 的门限、依据 IK1UWL 实测的地面增益、连接器、其他程序的 Dgrd、432 MHz 以上的抛物面天线）；提供各种架构的安装包（Windows x64 和 x86，Linux x64、arm64 和 arm，macOS Apple Silicon 和 Intel）；感谢 Robert HA5OLA。432 MHz 以上的频段仍在完善中。
- 1.5 - “通联”组新增“GRAVES 雷达”标签页：月球是否在雷达波束内（扇区与波位）、与你的共同窗口、回波的多普勒和延迟、波束下一次扫过月球的时间、从 GRAVES 看到的天空、24 小时 UTC 重建及未来 10 秒的细节、收听回波的建议和资料来源；活跃电台列表另提供 JSON 和文本格式，供 LunaCalc Mobile 使用；新增两种语言：丹麦语和他加禄语（共 28 种），含手册。
- 1.4 - 活跃电台：如果该电台在过去 90 天内在 N0UK 的 EME 聊天室发过言，DX 呼号框会显示橙色边框，提示中显示最后一条消息的日期；“字体类型”提供适用于 Windows、Linux 和 macOS 的 10 种推荐字体，已逐个标签页测试；提供 32 位 Windows 和 Raspberry Pi（arm64）安装包；天空视图用紫色虚线框标出可指向的区域；“距离与 Dgrd”增加第四个可用日，也可在图中单击选择日期；数字输入框采用圆角边框，箭头上下排列；对话框按钮位于两侧（左、中、右）；致谢框占满整个宽度；窗口较窄时“深入计算”分两行显示，文字不再被按钮遮挡。
- 1.3 - 新增九种语言：荷兰语、爱沙尼亚语、拉脱维亚语、立陶宛语、瑞典语、挪威语、冰岛语、希伯来语和乌尔都语（共 26 种），并附手册；许可协议和 README 提供所有语言版本，许可协议以安装程序的语言显示；新增 GRAVES 按钮；EME 链路预算中新增 TX 连接器和 RX 连接器（NJ9R 的建议）；左栏与 EME 链路预算示意图之间新增可拖动的分隔条；我的障碍物勘察中新增灰色遮罩复选框；公式调试更名为计算核查，ABOUT & CREDITS 更名为关于与鸣谢；用户手册的技术章节新增孟加拉语、阿拉伯语和土耳其语版本；修正粉彩配色方案；CALL3.TXT 窗口在更新后自动关闭；对话框按钮间距加大。
- 1.2.1 - 作者联系方式与致谢页面在 Linux 和 macOS 上恢复正常打开；变频器的参考章节改为 § 1.7.1。
- 1.2 - EME 链路预算新增指标：我的 EIRP、DX 的 EIRP、路径损耗以及双向 S/N（含太阳）；Word 文档中的公式统一为一种大小并保持在页边距内；所有配色方案中的按钮改为填充样式，下拉列表改为扁平圆角样式；八种粉彩配色方案；数值框的上下箭头并排显示；三个最佳日期按日期排序；天空背景模糊；公式调试已翻译；《EME 理论与建议》手册加入 Relu NJ9R 的建议（GRAVES、指向、连接器、天线增益、JT65B 与 MAP65、极化继电器）、关于首次接收和网络聊天室的新章节，并在序言中加入 VE7BQH 天线表；致谢 NJ9R，缅怀 IK1UWL，感谢文章、硬件和软件的作者，并以提示框介绍他们的作品。
- 1.1 - 实时位置与 +- 24h（原“跟踪”）也可查看过去和未来：用日历选择日期，拖动红线选择时间，频率移到“回波与频率”框；DX 呼号框，CALL3.TXT 从 W7GJ 和 WSJT-X Improved 下载并合并，自动建议定位并可复制到 WSJT-X 文件夹；距离与 Dgrd 去掉排名，叠加赤纬曲线，表格行颜色与图表一致，可选绿色可用时段；复选框采用程序风格；下拉列表中电缆按直径排序，表格可按名称、制造商和类型排序，来源已翻译；EME 链路预算只保留 60 s 模式（JT65、Q65-60A、Q65-60B、Q65-60C），设备示意图随文字自动调整；使用手册逐一介绍所有界面；EME 理论与建议加入作者序言、编号从 1 开始并给出太阳噪声公式；Linux 和 macOS 上使用系统证书进行 HTTPS。
- 1.0.1 - GitHub 发布页面新增 SHA256SUMS.txt 文件，列出所有安装包的 SHA-256 指纹，可用来确认下载的文件是原始文件（说明见 README）。
- 1.0 - 首个稳定版本，适用于 Windows、Linux 和 macOS（Linux 和 macOS 通过 Mono 运行；数据位于 ~/.local/share/YAEC/data 或 ~/Library/Application Support/YAEC/data）；Windows 安装程序以及 Linux 和 macOS 安装包在 GitHub 上生成；之前的版本称为 beta。新增“月照全球”页（全球陆地上空的月球仰角、一键选择 DX 电台、你的天线状态）；手册拆分为“详细使用手册”和“EME 理论与建议”；新增“帮助与工具”和“Credits and thanks”组；新增“计算结果导出到 Excel”页；不再使用模式余量：改为 2500 Hz 内的 S/N，以典型门限为参考，JT65 的限制写入手册；手册还新增 TX1 – TX6 的 Q65 表格、Faraday 旋转以及 SM5BSZ 文章摘要；电缆表可按损耗排序，新增 Messi & Paoloni、SSB（用于海洋环境的 SeaTex、Aircom Premium）、Belden 和 Tasker 电缆；带单位的输入框不再残留文字。
- beta 30 - 在“距离和 Dgrd”图表下方新增月球赤纬曲线，标出北向和南向极值以及对你所在半球有利的区域；手册新增赤纬段落（月周期、最大仰角与地平线上时数、跨半球通联、18.6 年周期、噪声）；I2FAK 关于人马座的数据改为针对意大利北部及 5° 以上仰角。
- beta 29 - 手册已完整翻译为全部 17 种语言；第 3.4、3.5、3.5.1 和 3.6 节的公式采用公式编辑器样式；新增第 3.7.3 节 TX/RX 时序器（IK1UWL）；手册新增“Salva in Word (.docx)”按钮，含目录、页码和 Word 公式；目录与正文分隔条位于 25%；24 小时内 Dpol 超过 60° 时发出提示（来源：Franco I2FAK 的视频访谈）。
- beta 28d - 修复 beta 28c 启动时自动关闭的问题（带单位的输入框）；意外错误会显示消息并写入 data\errori.txt；主屏幕 DGRD 框显示图表的最小值、最大值和当前值。
- beta 28c - 启动画面的进度条在 6 秒内填满；“作者联系方式与致谢”带有月亮、彩虹天空和致谢；药丸形按钮与圆角下拉框；EME 预算按样稿（电台卡片、指标、绘制的表格、随字号调整的系统图、框内单位、变频器列表）；月球位置带卡片、实时标签、锁形图标和新的列窗口；太阳噪声增加 Learmonth（BoM）来源，坐标 100 – 20 000 MHz；同轴电缆带药丸筛选、绘制的表格和 1 – 20 dB 图表。
- beta 28b - 手册：删除“各页面”一章，重新编号各章及所有引用；MNR、T(f)、Dgrd 和 EME 链路预算的公式采用公式编辑器样式；标题、并排表格、条形、突出显示的行、颜色和示例定位符与草图一致；前置放大器部分加入 IC-746PRO（ARRL）和 FT-897（RadCom）的测试；变频器部分加入大图，Kuhne TR 144 H +40 增益为 25 dB；致谢从 ABOUT & CREDITS 页移至「来源、数据与致谢」一章；没有定位符时，“我的障碍物勘察”地图以 JJ00AA 为中心。
- beta 28a - 关闭窗口的“是”和“否”按钮始终可见；天空视图中的黄色限制线加粗；放大字体时文字不再重叠；八种新电缆（H1000、H100、RT5020、XT2400、LLF195、RG-142、RG-393、RG-115），电缆提示采用程序样式；许可页的行距和字距与草图一致；“作者联系方式与致谢”页；在“我的障碍物勘察”中点击圆圈外部即可选择新的定位符；更改语言、字体和字号无需重启程序。
- beta 27 - 波段仅到 432 MHz；启动画面带 ARI Valle del Liri 分会的徽标与赞助；关闭窗口中的致谢语；新增孟加拉语、阿拉伯语和土耳其语 (共 17 种语言)；主界面四张彩色卡片、“前往计算”和“前往天穹”按钮、定位符最多 14 个字符、字体选择和深色提示；我的障碍物勘察增加灰色不透明度与色调；距离与 Dgrd 中可突出显示某天；月球位置中的“列”按钮；EME 链路预算带收发设备框图；太阳噪声带来源、指示和频谱；公式调试 采用 Word 样式并可保存为 .docx；新页面：同轴电缆、作者联系方式和许可证；程序内手册 (详细使用手册)。
- beta 26 - 新的两级选项卡选择（组与选项卡）；黑色配色方案以及蓝色调的夜间方案；两条 Dgrd 曲线的颜色和粗细可调，并标出太阳靠近月球的日子；为两个台站提示可能的极盖吸收（PCA）和极光吸收；指向地图中的模糊开关；天穹中超出限制区域的灰色斜线，文字不再重叠；新的 公式调试 选项卡；月亮图标；全部 14 种语言的 PDF 手册。
- beta 25 - 全新的距离和 Dgrd 标签页：三个最佳日期、带月相的日历、Dgrd 图（零在下方）并叠加平均距离、新月和满月、简短排名；新增指向地图标签页，含航拍或地形图、月球、轨迹、月出月落以及可用鼠标移动的天线限制。
- beta 24 - 天空视图文字放大一倍；新增俄语、乌克兰语和南非荷兰语；compila.bat 不再生成 PDF 手册。
- beta 23 - 新主界面：UTC 时间、当地时间和 DX 当地时间，带倒计时的状态栏，带天线限制的方位罗盘和仰角弧，月相及月出月落，Dgrd 和信噪比条，未来 24 小时条；所有标签页的夜间主题；天空视图三种色阶并带描边文字。
- beta 22 - 所有数据都放在可执行文件旁的 data 子文件夹中（从 AppData 和程序文件夹移入），启动时检查并重新下载；带截图的 PDF 手册（意大利语、英语、法语、德语、西班牙语和葡萄牙语）；复选框和“波段选择”移到窗口右上方，信噪比回到右下方。
- beta 21 - 主界面：“深入计算”复选框，本站方位角和仰角，日期位于标题旁，“波段选择”下方的信噪比框；可为整个程序选择字体。新增 70 MHz 和 222 MHz 波段。
- beta 20 - 定位符为 10 个字符时，自动从网络获取地面海拔（Open Topo Data、Open-Meteo）。
- beta 19 - 标题中显示用户呼号；不再有预设定位符或呼号；设置保存在程序文件夹；新的标签页顺序；使用说明包含全部参数、MNR 和 CFOM；“实验性-EXCEL”标签页；从 LoTW 下载日志；ABOUT & CREDITS；新增印地语、韩语和印尼语。
- beta 18 - EME 链路预算：带宽最高 3000 Hz，噪声系数置于增益旁，增益为 0 时变频器不计入，天线温度 Tant（VE7BQH 表）；常规设置移至跟踪标签页；主界面背景为模糊的蛾眉月。
- beta 17 - 跟踪中的“深入计算”复选框（Dpol 及其后的列、EME 链路预算的中间行、太阳噪声标签页）；主界面显示估算信噪比；“波段选择”按钮，波段从 50 MHz 到 122 GHz。
- beta 14 - 新名称 YAEC - Yet Another EME Calc；8 种界面语言（英语、意大利语、德语、法语、西班牙语、葡萄牙语、中文、日语），默认启动语言为英语；窗口标题中显示呼号。
- beta 13 - 修正编译错误 CS0051（Friis 函数的可访问性）。
- beta 12 - 电台噪声系数由其 MDS 及用户所选带宽（与信噪比计算相同）求得。
- beta 11 - 重做跟踪主界面（我的与 DX 的定位符、频率、日期和时间、我的与 DX 的方位和仰角、其他有用数据）；定位符和频率自动同步到所有标签页；Friis 公式计算接收机噪声系数；距离与 Dgrd 最多 61 天；常规设置中的呼号；说明中关于 ALC 的建议。
- beta 10 - 跟踪标签页；kHz 000 至 999；星期；预算中的带宽与含太阳信噪比；BETA 地面增益；变频器-电台电缆损耗；深色主题与字体；含新月的一个月 Dgrd；LoTW 绿色；说明标签页；启动窗口与关闭确认。
- beta 9 - 方位/仰角天穹，平坦地平线，噪声颜色由蓝到红；距离与 Dgrd 标签页；ABOUT 标签页。
- beta 6 - 带梅登黑德网格的 WWL 与 ADIF 地图标签页。
- beta 5 - 状态列改为颜色显示；标题“作者 Costantino IC8TEM”；CFOM 频率的 kHz 列表。
- beta 4 - 由位置得出 DX 本地时间；以天为单位的时长；列提示；多普勒与 CFOM 频率；天穹标签页。
- beta 3 - 预算中的估算信噪比；太阳噪声标签页，含网络 SFU 数据及 RSTN 站选择。
- beta 2 - EME 链路预算标签页：EIRP、路径损耗、接收信号及 MDS 余量。
- beta 1 - 第二电台 (DX)、共同窗口、Dpol、MNR、Tsky 和 Dgrd（同 WSJT-X）。
