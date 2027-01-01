<!-- orig -->
# YAEC – Yet Another EME Calc 1.9.6
作者：Costantino IC8TEM

面向在 50 MHz 至 23 cm（1296 MHz）進行 EME（地–月–地）通訊的業餘無線電愛好者的計算器：根據自己天線的限制計算月球位置和指向時窗，規劃 Dgrd 最佳的日期，使用八木天線或拋物面天線的 EME 鏈路預算，天空雜訊和太陽雜訊，同軸電纜資料庫以及 EME 手冊。適用於 Windows、Linux 和 macOS，提供 38 種語言。432 MHz 以上的頻段仍在完善中，但 DGRD 在每個頻率上都已正確計算。
原始碼和下載：<https://github.com/ic8tem/YAEC/releases>

## 安裝 – WINDOWS

1. 從 Releases 頁面下載 YAEC-1.9.6-windows-x64-setup.exe 並執行。它會將 YAEC 安裝到文件\YAEC，無需系統管理員權限，並在「開始」選單和桌面上建立捷徑，同時安裝解除安裝程式。
2. 如果出現 SmartScreen 警告：「更多資訊」 → 「仍要執行」。
3. 免安裝：將 YAEC-1.9.6-windows-x64-portatile.zip 解壓縮到一個有寫入權限的資料夾，然後啟動 YAEC.exe。

## 安裝 – LINUX

YAEC 在 Mono（自由的 .NET 執行環境）上執行。

- Debian、Ubuntu、Mint：下載 yaec_1.9.6_amd64.deb，並用以下命令安裝

    sudo apt install ./yaec_1.9.6_amd64.deb

  （同時會安裝 Mono）。可從應用程式選單或用命令“yaec”啟動 YAEC。

- 其他發行版：安裝 Mono（Fedora：sudo dnf install mono-complete；Arch：sudo pacman -S mono；openSUSE：sudo zypper install mono-complete），解壓縮 YAEC-1.9.6-linux-x64.tar.gz (ARM: YAEC-1.9.6-linux-arm64.tar.gz, YAEC-1.9.6-linux-armv7l.tar.gz; Linux i686: YAEC-1.9.6-linux-x86.tar.gz; FreeBSD amd64: YAEC-1.9.6-freebsd-x64.tar.gz; OpenBSD amd64: YAEC-1.9.6-openbsd-x64.tar.gz; Alpine Linux: YAEC-1.9.6-alpine-x64.tar.gz, YAEC-1.9.6-alpine-arm64.tar.gz) 並執行 ./install.sh。
- Fedora, openSUSE: yaec-1.9.6.x86_64.rpm · Arch Linux, Manjaro: yaec-1.9.6-1-x86_64.pkg.tar.zst · Slackware: yaec-1.9.6-x86_64-1_ic8tem.txz · AppImage: YAEC-1.9.6-x86_64.AppImage, YAEC-1.9.6-aarch64.AppImage · Raspberry Pi OS 32 bit: yaec_1.9.6_armhf.deb · Windows ARM64: YAEC-1.9.6-windows-arm64-setup.exe, YAEC-1.9.6-windows-arm64-portatile.zip

## 安裝 – macOS（實驗性）

1. 安裝 macOS 版 Mono（<https://www.mono-project.com/download/stable/>）和 XQuartz（<https://www.xquartz.org>）。
2. 開啟 YAEC-1.9.6-mac-apple-silicon.dmg (Apple Silicon) / YAEC-1.9.6-mac-intel.dmg (Intel)，將 YAEC 拖到「應用程式」中。首次執行：按右鍵 YAEC → 開啟（該應用未經 Apple 簽名）。
3. 搭載 Apple 晶片的 Mac（M1–M4）：Mono 需透過 Rosetta 2 執行。若 YAEC 無法啟動（「Bad CPU type in executable」），請打開「終端機」並輸入：sudo softwareupdate --install-rosetta --agree-to-license（會要求輸入 Mac 密碼，輸入時不會顯示），然後重新啟動 YAEC。

## 自動更新

YAEC 啟動時會在 GitHub 上檢查是否有新版本，並自動更新（Windows、可攜式 .tar.gz 封存檔、AppImage、macOS 應用程式），同時核對 SHA-256 指紋。.deb, .rpm, Arch, Slackware 套件則透過系統的套件管理員更新：YAEC 會提示新版本並開啟 GitHub 頁面。

## 驗證下載的檔案（SHA-256）

每個 release 都包含 SHA256SUMS.txt，其中列出每個套件的 SHA-256 雜湊值。請將其與下載檔案的雜湊值進行比較：

- Windows (PowerShell): Get-FileHash .\YAEC-1.9.6-windows-x64-setup.exe -Algorithm SHA256
- Linux: sha256sum -c --ignore-missing SHA256SUMS.txt
- macOS: shasum -a 256 -c --ignore-missing SHA256SUMS.txt
如果兩個值不同，請不要安裝該檔案，而應重新下載。

## 語言和資料

語言在主視窗頂部選擇。程式的所有資料都儲存在“data”資料夾中：Windows 上位於 YAEC.exe 旁邊，Linux 上位於 ~/.local/share/YAEC/data，macOS 上位於 ~/Library/Application Support/YAEC/data。

## 授權條款

YAEC 是免費的；授權條款文字見檔案 LICENSE_zh-TW.txt 以及程式中的「授權條款」分頁。如有疑義，以義大利文版本（LICENZA.txt）為準。

## 聯絡方式

錯誤報告、更好的資料、翻譯：ccerrotta@gmail.com · ic8tem@gmail.com · www.qrz.com/db/ic8tem

## 版本歷史

1.0 之前的版本稱為 beta 版。

- 1.9.25 - macOS：YAEC 啟動時因 «ControlCollection does not have that many controls»（天穹計時器）而停止；現已安全讀取目前分頁。感謝 Selwyn ZL2BJO 的回報。
- 1.9.24 - EME 預算：由實測太陽雜訊得出實際效率。輸入太陽 Y（如有，再輸入地面 Y），YAEC 以當天的 NOAA 通量算出 G/T、Tsys、增益與碟形天線實際效率。
- 1.9.23 - 手冊也提供斯洛維尼亞語（38 種語言完整）；視窗會記住大小、位置、最大化狀態和顯示器，若超出螢幕則自動縮小並移回螢幕內；「劣化」方框的最小值和最大值始終可見，說明中的名稱已更新；技術手冊中關於程式內建手冊的說明已更新。
- 1.9.22 - 頂端列新增 GitHub 和 Ko-fi 按鈕。
- 1.9.21 - 新增斯洛維尼亞語（共 38 種）。
- 1.9.20 - 主畫面：Dgrd 方框的標題改為「劣化」，字體更大並加粗，取代「天空與幾何」。
- 1.9.19 - macOS：YAEC 也可以用 Homebrew 安裝（brew install --cask ic8tem/tap/yaec，同時安裝 Mono 和 XQuartz）；使用 Apple Silicon 原生 Mono（例如 Homebrew 提供的）時，YAEC 在視窗出現時立即關閉（Mono 在 XGetIMValues 中出錯）：啟動器現在會關閉 XIM 輸入法，拉丁字母語言不需要它。
- 1.9.18 - macOS：只要在「終端機」執行一條指令即可安裝（同時安裝 Mono、XQuartz，必要時安裝 Rosetta）；YAEC.app 的啟動器會在啟動 Mono 之前尋找並安裝更新，即使已安裝的版本無法啟動；如果 YAEC 在啟動時停止，按一下即可向作者傳送錯誤報告（透過 GitHub 或電子郵件），傳送前可先閱讀，報告中不含使用者名稱。
- 1.9.17 - 在「作者聯絡方式與致謝」分頁中感謝 Randolf DL6KAI 協助開發 macOS 版本。
- 1.9.16 - macOS：YAEC 會立即因「GdipCreateFromXDrawable_linux」而停止，因為 Mono 為 Mac 提供的 libgdiplus 無法在 XQuartz 視窗中繪圖：YAEC.app 現在自帶支援 X11 的 libgdiplus，適用於 Intel 和 Apple Silicon（包括在 Rosetta 下執行的 Mono），啟動器會用它取代 Mono 內附的版本。
- 1.9.15 - 沿黃道的 Tsky 現取自 Haslam (1982) 408 MHz 天圖，在 15° 波束上平均，並加上 Lawson (1987) 的河外背景，取代 WSJT-X 的表格；Dgrd 以最小近地點（356 400 km）和黃道上最冷的天空為參考：與 WSJT-X 的平均差約 0.2 dB，銀河中心附近最多約 1 dB；極化角取自 Meeus 的視差角（數值相同）。YAEC 不再包含 WSJT-X 的程式碼。
- 1.9.14 - macOS：YAEC 因找不到「libX11.dylib」而無法啟動（Mono 6.12 搭配 XQuartz，Apple Silicon 上也一樣）：啟動器現在告訴 Mono XQuartz 函式庫的位置（/opt/X11/lib），並直接啟動 Mono 程式；若 XQuartz 不完整會顯示提示。
- 1.9.13 - 值得嘗試的電台：432 MHz 以下，Dpol 不再依法拉第旋轉為零的假設從信噪比扣除損耗（實際上法拉第旋轉未知），只當作極化風險計入，避免對指數重複扣分；1296 MHz 維持不變，因為那裡法拉第旋轉可忽略。PA0PLY 名單：網站回應不完整頁面時會重試，並改從其 API 讀取。 全球極化圖：可選擇頻段（144、432 或 1296 MHz，與「值得嘗試的電台」相同）；432 MHz 以下顏色表示兩個方向之一失敗的風險（MNR，Dpol 為 45° 時最差），1296 MHz 表示直接損耗（90° 時最差）；圓點是帶有當天分數的電台：滑鼠停留時提示框顯示呼號、分數、最佳窗口與信噪比，點擊即可將該電台設為 DX。
- 1.9.12 - 計算不變，CPU 與記憶體用量更少：即時頁面頂部的卡片與大面板僅在可見數值變化時重繪（UTC 時鐘每秒一次），記憶體中只載入目前使用的語言；在 Windows 上，即時頁面的 CPU 用量下降約 60%，啟動時的記憶體峰值從約 350 MB 降至約 155 MB。
- 1.9.11 - 與 YA-NEC 相同的靜默自動更新：YAEC 在啟動時及每 30 分鐘檢查 GitHub，在背景下載套件並驗證 SHA-256 指紋；Windows 上於關閉程式時自動安裝，Linux、BSD 與 macOS 上新版本於下次啟動時執行，並提示是從哪個版本更新的（.deb、.rpm、Arch 與 Slackware 套件仍由套件管理員更新）。我的地平線：可指向區域的紫色框下限依方位逐度呈階梯狀（取天線下限與地形中較高者），適用於你的電台與 DX。
- 1.9.10 - 規劃中新增「全球極化圖」分頁：世界地圖依你的電台與每個能看到月亮的地點之間的空間極化偏差 (Dpol) 著色，附 45° (3 dB) 虛線；滑鼠停留與 DX 標籤上顯示 Dpol 與損耗。
- 1.9.9 - 我的地平線：月亮依真實月相和傾斜繪製，新的「兩個電台看到的月亮」框顯示你和 DX 看到的月亮，並給出空間極化偏移 Dpol 和損耗；關閉視窗和提示框：按鈕在灰色欄上不再出現淺色邊角。
- 1.9.8 - 我的地平線：月亮依真實大小繪製（約 0.5°），並以虛線圓作為標記；自動更新僅在 SHA-256 指紋驗證通過後進行（若指紋清單缺少或不含該安裝包則取消更新）；連結只開啟網頁和電子郵件地址；macOS：啟動器會檢查 Mono（架構、Rosetta、隔離屬性）並說明錯誤 126 和 127。
- 1.9.7 - 完成孟加拉語、阿拉伯語和土耳其語翻譯（補齊 62 條文字：RX/TX 鏈路的損耗與增益、Friis 公式、主畫面、分頁說明）；程式清單中宣告支援 Windows 7、8 和 8.1。
- 1.9.6 - 極化風險：在兩個電臺的框中選擇天線極化（H、V、H 和 V (XPOL)、圓極化；DX 還可選“按頻段”）；缺少第二種極化而使通聯有風險時（432 MHz 及以下看 MNR，更高頻段看空間偏移），YAEC 會在“共同時窗”中顯示色條，在 DX 卡片上顯示一行，在日曆中顯示 ⇄ 符號，並在“值得嘗試的電台”中顯示標籤；只有風險為紅色時才彈出警告；手冊新增一段；PA0PLY 的 EME 名錄（432 和 1296 MHz）每天更新：“值得嘗試的電台”也支援 432 和 1296 MHz，使用該頻段 EME 鏈路預算中的電臺；新增“EME 電臺名錄”標籤頁（N0UK 聊天室和 PA0PLY 名錄，附來源、致謝和感謝）；寫入 DX 呼號時從名錄取其裝置。
- 1.9.5 - EME 預算（八木與碟形天線）：前置放大器之前每多 0.1 dB 損耗的代價（PA3CSG），新增“臺站測試”一節，給出冷空 G/T 以及太陽、月球、Cas A 和地面的預計 Y 因子（G3LTF，VK3UM 的 EMECalc）；碟形天線 EME 預算：邊緣照射下降與碟面金屬網，由天空、溢位和金屬網估算 Tant，並與 G3LTF 實測的 G/T 對比；手冊新增一段；DX 地形：在“我的地平線”選項卡中按其定位符計算 SRTM1 地平線，共同視窗、24 小時條、天穹和“值得嘗試的電臺”均會計入（定位符至少 6 位）；臺站測試中的天線駐波比（AEH 式 41-19）；太陽直徑隨日地距離在 0.524° 至 0.542° 之間變化；資料和建議中註明“YAEC 只做計算，不設計裝置”。
- 1.9.3 - 軟體包名稱與 YA-MS 相同（-windows-x64/-x86/-arm64, -windows7-x64/-x86, -mac-apple-silicon, -mac-intel, -linux-x64/-arm64/-armv7l/-x86, -raspberry-pi-64bit/-32bit, -alpine-x64/-arm64）；.rpm、Arch 和 Slackware 軟體包也提供 ARM 版本；釋出說明中有一張表格，列出每個系統每個軟體包的連結。此版本還包含舊名稱的檔案，僅用於從 1.9.1 和 1.9.2 自動更新。
- 1.9.2 - 規劃中新增標籤頁天空噪聲（Skynoise）：用 G8ONH 和 G4SWX 的方法，由完整天線方向圖（NEC .out 檔案、YA-NEC 或高斯波束）和天空圖（Remazeilles、Haslam、GSM 2008 或 LFmap）計算 50、144、432 MHz 和 23 cm 的天線溫度，顯示本月月球路徑、你和 DX 在過境期間的溫度、對EME 鏈路預算 八木的影響以及與 DJ9BV 的比較；compila.bat 中的自動測試；EME 理論與建議手冊新增：天空噪聲及資料來源比較、拋物面增益（PE1RKI 或分項計算、Ruze）、2320 MHz 以上的主焦點、饋源旋轉以及被波束照亮的月面（BWF）。
- 1.9.1 - 從 GitHub 自動更新並核對 SHA-256 指紋，適用於 Windows、可攜式封存檔（Linux、FreeBSD、OpenBSD、Alpine）、AppImage 和 macOS 應用程式（.deb, .rpm, Arch, Slackware 套件以套件管理員更新），並提示缺少的檔案；新增套件：Windows ARM64, Fedora/openSUSE (.rpm), Arch Linux, Slackware, Raspberry Pi OS 32 bit, Alpine, FreeBSD, OpenBSD, Linux i686, AppImage；更正 按鈕，用於修正 CALL3.TXT 中某電台的定位碼；距離與 Dgrd 使用 144 MHz 的傳統 Dgrd，按波段的 Dgrd 保留在 按頻率 DGRD；我的地平線 加入 天穹 的紫色框，並從規劃表取得計算時刻；值得嘗試的電台 採用表格中的時刻，增加捲軸，可排除本國電台（cty.dat）；八木天線增益取自 DL6WU 表（G3SEK），僅在少於 10 元件時使用歸於 W8IO 的公式；下拉清單和數字框採用 YA-MS 風格；手冊加入 144 MHz 轉頻器。
- 1.9 - 新分頁 我的地平線（即時）：根據 SRTM1 資料計算的地形地平線，考慮地球曲率與折射，背景為三種配色之一的天穹，顯示月球軌跡、附 OpenStreetMap 名稱的主要障礙物以及損失的月球分鐘數；可勾選在整個程式中把地形當作最低仰角；依 NJ9R 方法的本地雜訊地圖，月球位於雜訊方向的時段標 ⚠；新分頁 值得嘗試的電台（規劃），構想來自 Matteo IW5DHN：N0UK 聊天室中的活躍電台依 0 到 100 的指數排序；數字框箭頭並排、藥丸形分頁，以及取自 IP-TRX-CTRL 的三種新配色方案。
- 1.8 - 新增斯洛伐克語（共 37 種），含手冊、README 和授權；全程式統一波束寬度：八木天線用 0.93·√(41253/G)（依 W4RNL 的 NEC 模擬修正的 Kraus 規則，與 YA-MS 相同），拋物面用 70·λ/D（IZ0JNY），取代「依頻率的 DGRD」中無出處的 √(32000/G)；手冊已依新公式與指向範例更新；在 macOS 上啟動器會自動開啟 XQuartz、將 Mono 版本寫入記錄檔，並在 YAEC 無法啟動時提出警告；README 介紹新增葡萄牙語、土耳其語、捷克語、斯洛伐克語、中文、日語和韓語版本；修正了泰語、羅馬尼亞語、希臘語、巴西葡萄牙語、波蘭語、捷克語和匈牙利語的翻譯。
- 1.7 - 新增八種語言：巴西葡萄牙語、泰語、繁體中文、波蘭語、捷克語、羅馬尼亞語、希臘語和匈牙利語（共 36 種），含手冊和 README；「EME 鏈路預算 八木」和「EME 鏈路預算 拋物面」中新增本台回波計算（「我發射並接收自己的回波」）；主焦點或偏饋拋物面（W2IMU）；1296 MHz 使用拋物面時計入實際饋源的圓極化損耗（KA1GT）；「計算核查」中可在「EME 鏈路預算 八木」和「EME 鏈路預算 拋物面」之間選擇；「按頻率 DGRD」的公式以方程式編輯器的樣式書寫；手冊：依據 ITU-R P.531 的 1296 MHz 法拉第旋轉、23 cm 的去極化（Hagfors）以及 23 cm 的圓極化。
- 1.6 - 整個程式新增 902 MHz 和 23 cm（1296 和 1298 MHz）頻段，MHz 下拉式清單中包含所有頻段；「EME 鏈路預算」分頁更名為「EME 鏈路預算八木」，並新增「EME 鏈路預算拋物面」分頁（主焦點拋物面天線，用 PE1RKI 公式計算增益，前置放大器也可為兩級，轉頻器和 PA 激勵）；新增「按頻率 DGRD」分頁，使用電台的真實雜訊和在波束內平均的天空，並在整個程式中使用；同軸電纜根據規格書資料用公式 α = k1·√f + k2·f 計算，也包括 902 和 1296 MHz；所有分頁採用新的控制項樣式；「即時位置與 +- 24h」中紅色游標上顯示提示，並顯示游標時刻 DX 的紅線；對照各資料來源修訂手冊（逐頻段路徑損耗、Q65-60B 和 Q65-60C 的門限、依據 IK1UWL 實測的地面增益、連接器、其他程式的 Dgrd、432 MHz 以上的拋物面天線）；提供各種架構的安裝套件（Windows x64 和 x86，Linux x64、arm64 和 arm，macOS Apple Silicon 和 Intel）；感謝 Robert HA5OLA。432 MHz 以上的頻段仍在完善中。
- 1.5 - 「通聯」組新增「GRAVES 雷達」分頁：月球是否在雷達波束內（扇區與波位）、與你的共同時窗、回波的都卜勒和延遲、波束下一次掃過月球的時間、從 GRAVES 看到的天空、24 小時 UTC 重建及未來 10 秒的細節、收聽回波的建議和資料來源；活躍電台清單另提供 JSON 和文字格式，供 LunaCalc Mobile 使用；新增兩種語言：丹麥語和他加祿語（共 28 種），含手冊。
- 1.4 - 活躍電台：如果該電台在過去 90 天內在 N0UK 的 EME 聊天室發過言，DX 呼號框會顯示橙色邊框，提示中顯示最後一條訊息的日期；「字型類型」提供適用於 Windows、Linux 和 macOS 的 10 種推薦字型，已逐個分頁測試；提供 32 位元 Windows 和 Raspberry Pi（arm64）安裝套件；天空檢視用紫色虛線框標出可指向的區域；「距離與 Dgrd」增加第四個可用日，也可在圖中按一下選擇日期；數字輸入框採用圓角邊框，箭頭上下排列；對話方塊按鈕位於兩側（左、中、右）；致謝框佔滿整個寬度；視窗較窄時「深入計算」分兩行顯示，文字不再被按鈕遮擋。
- 1.3 - 新增九種語言：荷蘭語、愛沙尼亞語、拉脫維亞語、立陶宛語、瑞典語、挪威語、冰島語、希伯來語和烏爾都語（共 26 種），並附手冊；授權條款和 README 提供所有語言版本，授權條款以安裝程式的語言顯示；新增 GRAVES 按鈕；EME 鏈路預算中新增 TX 連接器和 RX 連接器（NJ9R 的建議）；左欄與 EME 鏈路預算示意圖之間新增可拖曳的分隔條；我的障礙物勘察中新增灰色遮罩核取方塊；公式除錯更名為計算核查，ABOUT & CREDITS 更名為關於與鳴謝；使用者手冊的技術章節新增孟加拉語、阿拉伯語和土耳其語版本；修正粉彩配色方案；CALL3.TXT 視窗在更新後自動關閉；對話方塊按鈕間距加大。
- 1.2.1 - 作者聯絡方式與致謝頁面在 Linux 和 macOS 上恢復正常開啟；轉頻器的參考章節改為 § 1.7.1。
- 1.2 - EME 鏈路預算新增指標：我的 EIRP、DX 的 EIRP、路徑損耗以及雙向 S/N（含太陽）；Word 文件中的公式統一為一種大小並保持在頁邊距內；所有配色方案中的按鈕改為填充樣式，下拉式清單改為扁平圓角樣式；八種粉彩配色方案；數值框的上下箭頭並排顯示；三個最佳日期按日期排序；天空背景模糊；公式除錯已翻譯；《EME 理論與建議》手冊加入 Relu NJ9R 的建議（GRAVES、指向、連接器、天線增益、JT65B 與 MAP65、極化繼電器）、關於首次接收和網路聊天室的新章節，並在序言中加入 VE7BQH 天線表；致謝 NJ9R，緬懷 IK1UWL，感謝文章、硬體和軟體的作者，並以提示框介紹他們的作品。
- 1.1 - 即時位置與 +- 24h（原「追蹤」）也可查看過去和未來：用日曆選擇日期，拖曳紅線選擇時間，頻率移到「回波與頻率」框；DX 呼號框，CALL3.TXT 從 W7GJ 和 WSJT-X Improved 下載並合併，自動建議定位並可複製到 WSJT-X 資料夾；距離與 Dgrd 去掉排名，疊加赤緯曲線，表格列顏色與圖表一致，可選綠色可用時段；核取方塊採用程式風格；下拉式清單中電纜按直徑排序，表格可按名稱、製造商和類型排序，來源已翻譯；EME 鏈路預算只保留 60 s 模式（JT65、Q65-60A、Q65-60B、Q65-60C），設備示意圖隨文字自動調整；使用手冊逐一介紹所有介面；EME 理論與建議加入作者序言、編號從 1 開始並給出太陽雜訊公式；Linux 和 macOS 上使用系統憑證進行 HTTPS。
- 1.0.1 - GitHub 發布頁面新增 SHA256SUMS.txt 檔案，列出所有安裝套件的 SHA-256 指紋，可用來確認下載的檔案是原始檔案（說明見 README）。
- 1.0 - 首個穩定版本，適用於 Windows、Linux 和 macOS（Linux 和 macOS 透過 Mono 執行；資料位於 ~/.local/share/YAEC/data 或 ~/Library/Application Support/YAEC/data）；Windows 安裝程式以及 Linux 和 macOS 安裝套件在 GitHub 上生成；之前的版本稱為 beta。新增「月照全球」頁（全球陸地上空的月球仰角、一鍵選擇 DX 電台、你的天線狀態）；手冊拆分為「詳細使用手冊」和「EME 理論與建議」；新增「幫助與工具」和“Credits and thanks”組；新增「計算結果匯出到 Excel」頁；不再使用模式餘量：改為 2500 Hz 內的 S/N，以典型門限為參考，JT65 的限制寫入手冊；手冊還新增 TX1 – TX6 的 Q65 表格、Faraday 旋轉以及 SM5BSZ 文章摘要；電纜表可按損耗排序，新增 Messi & Paoloni、SSB（用於海洋環境的 SeaTex、Aircom Premium）、Belden 和 Tasker 電纜；帶單位的輸入框不再殘留文字。
- beta 30 - 在「距離和 Dgrd」圖表下方新增月球赤緯曲線，標出北向和南向極值以及對你所在半球有利的區域；手冊新增赤緯段落（月週期、最大仰角與地平線上時數、跨半球通聯、18.6 年週期、雜訊）；I2FAK 關於人馬座的資料改為針對義大利北部及 5° 以上仰角。
- beta 29 - 手冊已完整翻譯為全部 17 種語言；第 3.4、3.5、3.5.1 和 3.6 節的公式採用公式編輯器樣式；新增第 3.7.3 節 TX/RX 時序器（IK1UWL）；手冊新增“Salva in Word (.docx)”按鈕，含目錄、頁碼和 Word 公式；目錄與正文分隔條位於 25%；24 小時內 Dpol 超過 60° 時發出提示（來源：Franco I2FAK 的影片訪談）。
- beta 28d - 修復 beta 28c 啟動時自動關閉的問題（帶單位的輸入框）；意外錯誤會顯示訊息並寫入 data\errori.txt；主螢幕 DGRD 框顯示圖表的最小值、最大值和目前值。
- beta 28c - 啟動畫面的進度列在 6 秒內填滿；「作者聯絡方式與致謝」帶有月亮、彩虹天空和致謝；藥丸形按鈕與圓角下拉式清單；EME 預算按樣稿（電台卡片、指標、繪製的表格、隨字型大小調整的系統圖、框內單位、轉頻器清單）；月球位置帶卡片、即時標籤、鎖形圖示和新的欄位視窗；太陽雜訊增加 Learmonth（BoM）來源，座標 100 – 20 000 MHz；同軸電纜帶藥丸篩選、繪製的表格和 1 – 20 dB 圖表。
- beta 28b - 手冊：刪除「各頁面」一章，重新編號各章及所有引用；MNR、T(f)、Dgrd 和 EME 鏈路預算的公式採用公式編輯器樣式；標題、並排表格、條形、突出顯示的列、顏色和示例定位符與草圖一致；前置放大器部分加入 IC-746PRO（ARRL）和 FT-897（RadCom）的測試；轉頻器部分加入大圖，Kuhne TR 144 H +40 增益為 25 dB；致謝從 ABOUT & CREDITS 頁移至「來源、資料與致謝」一章；沒有定位符時，「我的障礙物勘察」地圖以 JJ00AA 為中心。
- beta 28a - 關閉視窗的「是」和「否」按鈕始終可見；天空檢視中的黃色限制線加粗；放大字型時文字不再重疊；八種新電纜（H1000、H100、RT5020、XT2400、LLF195、RG-142、RG-393、RG-115），電纜提示採用程式樣式；許可頁的行距和字距與草圖一致；「作者聯絡方式與致謝」頁；在「我的障礙物勘察」中點選圓圈外部即可選擇新的定位符；更改語言、字型和字型大小無需重新啟動程式。
- beta 27 - 波段僅到 432 MHz；啟動畫面帶 ARI Valle del Liri 分會的徽標與贊助；關閉視窗中的致謝語；新增孟加拉語、阿拉伯語和土耳其語 (共 17 種語言)；主畫面四張彩色卡片、「前往計算」和「前往天穹」按鈕、定位符最多 14 個字元、字型選擇和深色提示；我的障礙物勘察增加灰色不透明度與色調；距離與 Dgrd 中可突出顯示某天；月球位置中的「列」按鈕；EME 鏈路預算帶收發設備框圖；太陽雜訊帶來源、指示和頻譜；公式除錯採用 Word 樣式並可儲存為 .docx；新頁面：同軸電纜、作者聯絡方式和授權條款；程式內手冊 (詳細使用手冊)。
- beta 26 - 新的兩級分頁選擇（組與分頁）；黑色配色方案以及藍色調的夜間方案；兩條 Dgrd 曲線的顏色和粗細可調，並標出太陽靠近月球的日子；為兩個電台提示可能的極蓋吸收（PCA）和極光吸收；指向地圖中的模糊開關；天穹中超出限制區域的灰色斜線，文字不再重疊；新的公式除錯分頁；月亮圖示；全部 14 種語言的 PDF 手冊。
- beta 25 - 全新的距離和 Dgrd 分頁：三個最佳日期、帶月相的日曆、Dgrd 圖（零在下方）並疊加平均距離、新月和滿月、簡短排名；新增指向地圖分頁，含航拍或地形圖、月球、軌跡、月出月落以及可用滑鼠移動的天線限制。
- beta 24 - 天空檢視文字放大一倍；新增俄語、烏克蘭語和南非荷蘭語；compila.bat 不再生成 PDF 手冊。
- beta 23 - 新主畫面：UTC 時間、當地時間和 DX 當地時間，帶倒數計時的狀態列，帶天線限制的方位羅盤和仰角弧，月相及月出月落，Dgrd 和訊雜比條，未來 24 小時條；所有分頁的夜間主題；天空檢視三種色階並帶描邊文字。
- beta 22 - 所有資料都放在執行檔旁的 data 子資料夾中（從 AppData 和程式資料夾移入），啟動時檢查並重新下載；帶截圖的 PDF 手冊（義大利語、英語、法語、德語、西班牙語和葡萄牙語）；核取方塊和「波段選擇」移到視窗右上方，訊雜比回到右下方。
- beta 21 - 主畫面：「深入計算」核取方塊，本站方位角和仰角，日期位於標題旁，「波段選擇」下方的訊雜比框；可為整個程式選擇字型。新增 70 MHz 和 222 MHz 波段。
- beta 20 - 定位符為 10 個字元時，自動從網路獲取地面海拔（Open Topo Data、Open-Meteo）。
- beta 19 - 標題中顯示使用者呼號；不再有預設定位符或呼號；設定儲存在程式資料夾；新的分頁順序；使用說明包含全部參數、MNR 和 CFOM；「實驗性-EXCEL」分頁；從 LoTW 下載日誌；ABOUT & CREDITS；新增印地語、韓語和印尼語。
- beta 18 - EME 鏈路預算：頻寬最高 3000 Hz，雜訊指數置於增益旁，增益為 0 時轉頻器不計入，天線溫度 Tant（VE7BQH 表）；一般設定移至追蹤分頁；主畫面背景為模糊的蛾眉月。
- beta 17 - 追蹤中的「深入計算」核取方塊（Dpol 及其後的欄、EME 鏈路預算的中間列、太陽雜訊分頁）；主畫面顯示估算訊雜比；「波段選擇」按鈕，波段從 50 MHz 到 122 GHz。
- beta 14 - 新名稱 YAEC - Yet Another EME Calc；8 種介面語言（英語、義大利語、德語、法語、西班牙語、葡萄牙語、中文、日語），預設啟動語言為英語；視窗標題中顯示呼號。
- beta 13 - 修正編譯錯誤 CS0051（Friis 函數的存取性）。
- beta 12 - 電台雜訊指數由其 MDS 及使用者所選頻寬（與訊雜比計算相同）求得。
- beta 11 - 重做追蹤主畫面（我的與 DX 的定位符、頻率、日期和時間、我的與 DX 的方位和仰角、其他有用資料）；定位符和頻率自動同步到所有分頁；Friis 公式計算接收機雜訊指數；距離與 Dgrd 最多 61 天；一般設定中的呼號；說明中關於 ALC 的建議。
- beta 10 - 追蹤分頁；kHz 000 至 999；星期；預算中的頻寬與含太陽訊雜比；BETA 地面增益；轉頻器-電台電纜損耗；深色主題與字型；含新月的一個月 Dgrd；LoTW 綠色；說明分頁；啟動視窗與關閉確認。
- beta 9 - 方位/仰角天穹，平坦地平線，雜訊顏色由藍到紅；距離與 Dgrd 分頁；ABOUT 分頁。
- beta 6 - 帶梅登黑德網格的 WWL 與 ADIF 地圖分頁。
- beta 5 - 狀態欄改為顏色顯示；標題「作者 Costantino IC8TEM」；CFOM 頻率的 kHz 清單。
- beta 4 - 由位置得出 DX 本地時間；以天為單位的時長；欄提示；都卜勒與 CFOM 頻率；天穹分頁。
- beta 3 - 預算中的估算訊雜比；太陽雜訊分頁，含網路 SFU 資料及 RSTN 站選擇。
- beta 2 - EME 鏈路預算分頁：EIRP、路徑損耗、接收訊號及 MDS 餘量。
- beta 1 - 第二電台 (DX)、共同時窗、Dpol、MNR、Tsky 和 Dgrd（同 WSJT-X）。
