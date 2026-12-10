<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – 分析與 E 層相關的 VHF 傳播模式：偶發 E 層（Es，含多跳與洲際）、FAI、流星散射（內建 YA-MS 程式）以及極光反射。
作者 Costantino Cerrotta IC8TEM。.NET 8 + Avalonia，外觀與 YA-MS 相同。
不在 AppData 中存放任何資料：一切都保存在程式旁的 `data` 資料夾。

## 發行套件與更新

| 系統 | 套件（Releases 頁面） | 自動更新 |
|---|---|---|
| Windows 10 與 11：64 位元、32 位元、ARM64（Snapdragon） | `-win-x64-setup.exe`、`-win-x86-`、`-win-arm64-` 或可攜版 zip | 是 |
| Windows 7 SP1、8 與 8.1（64 與 32 位元，.NET 6） | `-win7-x64-setup.exe`、`-win7-x86-` 或可攜版 zip `-win7-...` | 是 |
| Mac Apple Silicon 與 Intel | `-osx-arm64.dmg`、`-osx-x64.dmg` 或 `-app.zip` | 是 |
| 任何 Linux x86_64 與 aarch64 | `.AppImage` 或 `-linux-x64-portatile.tar.gz`、`-linux-arm64-portatile.tar.gz` | 是 |
| Raspberry Pi OS 64 與 32 位元、Linux armv7l | `-linux-arm64-`、`-linux-arm-`、`-linux-armv7l-portatile.tar.gz` | 是 |
| Alpine Linux（musl）x86_64 與 aarch64 | `-alpine-x64-portatile.tar.gz`、`-alpine-arm64-portatile.tar.gz` | 是 |
| Debian、Ubuntu、Mint、Raspberry Pi OS | `_amd64.deb`、`_arm64.deb`、`_armhf.deb` | **否**：安裝新的 `.deb` |
| Fedora、openSUSE | `.x86_64.rpm`、`.aarch64.rpm`、`.armv7hl.rpm` | **否**：安裝新的 `.rpm` |
| Arch、Manjaro、EndeavourOS、Arch Linux ARM | `-x86_64.pkg.tar.zst`、`-aarch64.pkg.tar.zst` | **否**：安裝新套件 |
| Slackware x86_64 與 ARM64 | `-x86_64-1_ic8tem.txz`、`-aarch64-1_ic8tem.txz` | **否**：以新套件執行 `upgradepkg` |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz`（**實驗性，未經測試**） | 是，前提是程式能啟動 |

自動、靜默更新適用於所有套件，**系統套件管理員的套件除外**（`.deb`、`.rpm`、Arch、Slackware）：這些情況下程式會通知有新版本，請像第一次安裝時一樣以新套件安裝。
沒有 Linux i686（32 位元 PC）與 OpenBSD 版本，因為這些系統沒有 .NET。

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| 分頁 | 內容 |
|---|---|
| SPORADIC-E | 方位等距地圖（單跳或最大距離）或矩形地圖、顯示雙方電台第一跳的 spot、Maidenhead 網格上的 Es 雲、IK3XTV 的跳數表、144 MHz 規則 |
| BENCHMARK Es | 完整的 ADIF 日誌（也可是其他電台的）：依日期與小時的 QSO、各扇區的跳距、foEs、多跳檢查、Es 雲的移動 |
| IONOSONDES | 來自 GIRO 電離層探測儀的即時 foEs、foF2 與 MUF(D)（每 15 分鐘）、24 小時圖表、1000-2400 km 的偶發 E 層 MUF 與開通的頻段、與由 spot 推得的 foEs 比較 |
| Es CLOUDS OVER TIME | 逐步顯示 Es 雲（5-15 分鐘）於 1-4° 網格上，以 Chartier 2022 方法計算最小 foEs 與 NmE，資料來自本次 spot、ADIF 日誌或 CSV spot |
| 50 MHz 多跳鏈 | 位於 SPORADIC-E 內的多跳前兆：首尾短跳的 MUF 約 50 MHz，加上中間各跳（IC8TEM 的條件）、從你的 QTH 出發的跳躍鏈、全球的走廊與「找出 Es 雲」（僅限有電台之處）、你自己訊號的投影（粉紅色點）、頂部警示、在 50 MHz BENCHMARK 中以 CSV spot 檢查；等距雙跳最遠約 4700 km（「2 =」跳，ITU-R P.534-6） |
| FAI | 一對電台的散射點散射軌跡與等反射曲線（IGRF-14） |
| METEOR SCATTER | 完整的 YA-MS（最新版本） |
| AURORA | OVATION 極光橢圓、Kp、太陽風（NOAA SWPC）、極光散射軌跡與等反射、<AU>/<AUR> spot 及其計算 |
| DATA COLLECTION | 3 個 telnet 連線（自選 cluster、RBN、含 PSKReporter 的 DM4X cluster）、PSKReporter MQTT、WSJT-X UDP、已收集的 spot、CALL3 資料庫 |
| SETTINGS | 一般選項（電台、語言、顏色、字型、洲別、時間、更新）以及 spot 在各分頁間的分類，含篩選條件與單行測試 |
| ADIF LOG | 已通聯與已確認的網格，自 28 MHz 起逐頻段顯示 |
| SOURCES | 程式引用的資料來源 |
| SUMMARY OF CALCULATION CHOICES / USER MANUAL / TECHNICAL REPORT | 公式與計算選擇、詳細使用手冊、關於這些選擇的技術報告（可匯出為 Word） |
| HOP TABLE | 50 MHz 在 500 至 12000 km（每 100 km 一級）所需的跳數，含每一跳的 foEs 及資料來源（可匯出為 Word） |

主要資料來源：G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011);
https://qsl.net/ic8fax/page4.html；F. Egano IK3XTV 的 Es 跳數表。

## 建置
安裝檔由 GitHub Actions（`.github/workflows/build.yml`）在每次更新 `release` 分支時產生
（版本號取自 `VERSION` 檔案）。每次推送到 `main`：在 Linux 上進行檢查建置，日誌存於 `ci-log` 分支，
各分頁的螢幕截圖存於 `ci-screenshots` 分支。
本機建置：`dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`；Linux 套件使用 `installer/make-deb.sh`、`make-rpm.sh`、`make-arch.sh`、`make-txz.sh`、`make-appimage.sh`。
Word 文件：`python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`。

## 致謝
50 MHz 偶發 E 層功能的開發：感謝 Johan IW2DNI 與 Fabio IZ7NLJ。

## 授權
E-LAYER ANALYZER 是自由軟體：你可以依 GNU General Public License 第 3 版（[COPYING](COPYING)）的條款重新散布與修改，與本程式所包含的 YA-MS 相同。本軟體不提供任何擔保。外部來源的資料仍屬各自機構所有，並適用其各自條款（例如 GIRO 電離層探測資料為 CC BY-NC-SA 4.0，僅限非商業用途）；清單請見 SOURCES 分頁。

### 授權檢查（2026/11/23）
- **程式碼**：GNU GPL-3.0；`COPYING` 是自由軟體基金會未經修改的官方文本，GitHub 可辨識此授權。
- **內含函式庫**：Avalonia 11.2.3（MIT）、Inter 字型（SIL Open Font License 1.1）、.NET runtime（MIT）：皆與 GPL-3.0 相容。
- **套件內含資料**：IGRF-14 係數（IAGA，由 NOAA NCEI 以不受著作權保護的政府資料發布）；JTDX `call3.txt`（呼號 → 網格定位資料庫，來源 [21]）。
- **程式執行時下載的資料**（不包含在套件中）：Natural Earth（公有領域）；NOAA SWPC（美國政府資料，公有領域）；GIRO 電離層探測儀（CC BY-NC-SA 4.0，僅限非商業用途）；APRS-IS 唯讀，不使用密碼、不傳送封包；公開的 DX cluster、RBN 與 PSKReporter spot。spot 資料庫保存在使用者的電腦上。

## 支持本專案
E-LAYER ANALYZER 是免費的。如果你覺得它有用，可以在 **[Ko-fi](https://ko-fi.com/ic8tem)** 請我喝杯咖啡。
