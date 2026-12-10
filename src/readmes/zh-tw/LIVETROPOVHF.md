<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**業餘無線電即時 VHF/UHF 對流層傳播 — IC8TEM 製作**

LIVETROPOVHF 把對流層 (tropo) 傳播預報與 144 MHz 以上空中實際發生的情況放在同一張地圖上。

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## 功能
- **預報** – Hepburn 與 F5LEN 的 tropo 地圖，合併為全球範圍；等壓線、850 hPa 等溫線與逆溫層（Open-Meteo）。
- **即時** – 來自 DX cluster（ON0DXK、含 RBN skimmer 的 DXMAPS、S50CLX）、RBN 與 DM4X、PSKReporter（MQTT）的 spot，你自己的 WSJT-X / JTDX / MSHV 解碼（UDP），以及由 RR73/73 推斷的 QSO。
- **乾淨的資料** – 只收 144 MHz 以上（保留 GRAVES 143.050）；過濾掉流星散射、EME、QO-100 與假收聽者；超過 1000 km 的路徑在確認前暫緩。
- **網格定位** – 一律 6 個字元：CALL3.TXT、手動輸入、分層檔案、來自 DM4X/RBN 的自動修正、MMMonVHF 更新，最後以 G7VRD 作為來源。
- **自有預報（實驗性，1.2.0）** – 由 GFS 垂直剖面計算的增益地圖（Bean & Dutton、Kerr），在 Copernicus GLO-30 地形（1.3.2 之前為 SRTM1）上預測兩電台間的訊號（繞射、對流層散射、波導 (duct)、ITU-R P.372 雜訊），可選增益等值線、等壓線與逆溫線。自 1.2.3 起 Windows 7 版本也有。
- **分頁（五組）** – Map；Forecasts（自有 β、Hepburn、F5LEN）；GRAVES；Data & sources；Guides。舊版清單：Map、Hepburn、F5LEN、Forecast（實驗性）、GRAVES、Suspicious reports（自我學習）、Data collection、三份附資料來源的技術手冊。
- **可攜** – 一切都在程式旁（LIVETROPOVHF.ini、LIVETROPOVHF.db、Dati\\）：不使用登錄檔，也不使用 AppData。介面提供 36 種語言。

## 下載
從 **[Releases](../../releases/latest)** 取得最新版本：
- **Windows 10/11**：`LIVETROPOVHF-…-windows-x64-setup.exe`（安裝到 `C:\LIVETROPOVHF`，不需管理員權限）或可攜版 zip；也有 x86 與 ARM64 版本。
- **Windows 7 SP1 / 8.1**：`LIVETROPOVHF-…-windows7-x64-setup.exe`（或 x86，或可攜版 zip）：原生 .NET Framework 4.8 版本。
- **Linux**：`.deb`、`.rpm`、Arch `.pkg.tar.zst`、Slackware `.txz`、`AppImage`、`tar.gz`；**Raspberry Pi** 64/32 位元；**Alpine**。
- **Mac**：適用 Apple Silicon 或 Intel 的 `.dmg`。

在 Windows 上從原始碼建置：雙擊 `build-win64.bat`（若缺少 .NET 10 SDK，會在本機安裝）。

## Windows 7 SP1 / 8.1
標準 Windows 版本使用 .NET 10，無法在 Windows 7 上啟動（*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*）；1.0.1 的 .NET 6 套件也並非在每台 Windows 7 上都能啟動。
- 自 **1.0.2** 起，**`-windows7-x64`** 與 **`-windows7-x86`** 套件（安裝版或可攜版 zip）是以 **.NET Framework 4.8** 撰寫、採用 WinForms 視窗的獨立程式（原始碼中的 `Win7` 資料夾）。引擎、地圖與 GRAVES 視圖與標準版本共用同一份程式碼；視窗與繪圖（GDI+）則重新撰寫。分頁相同，同樣 36 種語言。
- 需要 **Microsoft .NET Framework 4.8**（Windows 10/11 已內建，Windows 7 SP1 與 8.1 可免費下載）：安裝程式會檢查，若缺少則開啟 Microsoft 下載頁面。
- Windows 7 版缺少：地圖座標軸的 OCR 判讀與手動校準工具（Hepburn 與 F5LEN 區域已有出廠範圍，實際上沒有差別）。
- 如果你曾在 Windows 7 上安裝 1.0.0 或 1.0.1，請手動下載 `windows7` 安裝程式並覆蓋安裝在舊版上。設定與資料會保留；之後的更新便會自動進行。詳情：[Wiki – Windows 7 e 8.1](../../wiki/Windows-7-e-8.1)。

## 自動更新
程式每 30 分鐘檢查最新的 Release，若較新，便下載適合其平台的可攜版套件，並靜默替換自身檔案；新版本在下次啟動時生效。設定、資料庫、`Dati\` 與 `CALL3.TXT` 永遠不會被更動。

## 說明文件
- [Wiki](../../wiki) – 快速入門、捨棄準則、地圖顏色。
- [CHANGELOG.md](CHANGELOG.md) – 版本歷史。
- 程式內：*Funzionamento*、*Costruzione della mappa*、*Come si forma la tropo* 分頁（義大利文，可匯出為 Word）。

## 致謝
Tropo 地圖：W. R. Hepburn (DX Info Centre)、F5LEN。氣象：NOAA GFS (NOMADS) 與 Open-Meteo；無線電氣候資料來自經 Open-Meteo 取得的 ECMWF ERA5（Copernicus Climate Change Service, CC BY 4.0）。地形：Copernicus DEM GLO-30（© DLR e.V. 2010–2014 與 © Airbus Defence and Space GmbH 2014–2018，由歐盟與 ESA 依 COPERNICUS 計畫提供）。傳播模型：NTIA/ITS Irregular Terrain Model（美國政府著作）、ITU-R P.452、P.617、P.453、NBS TN101。海岸線：Natural Earth。Spot：DX cluster、Reverse Beacon Network、DM4X、PSKReporter。呼號資料庫：CALL3.TXT / MMMonVHF、G7VRD 網格定位 API。GRAVES 資料：PE1ITR 與 YA-MS 專案。

感謝 **I5MZY Massimo Zannoni** 在 Windows 7 與 Windows 8 上的測試。

## 授權
LIVETROPOVHF 是依 **GNU General Public License v3.0**（[LICENSE](LICENSE)）授權的自由軟體：你可以使用、研究、分享與修改；你散布的修改版本必須維持 GPL-3.0 並附上原始碼。不提供任何擔保。

第三方元件（皆與 GPL-3.0 相容）：Avalonia（MIT）、MQTTnet（MIT）、Microsoft.Data.Sqlite 與 System.Text.Json（MIT）、SQLite（公有領域）、源自 NTIA/ITS 程式碼的 ITM 移植（美國政府著作）。資料在執行時從其提供者下載，不在此重新散布（ITU-R 資料、Copernicus DEM、GFS、ERA5、地圖與 spot 網路各自保有其條款）。

---
*供業餘無線電使用的軟體。預報僅供參考，不作保證。*
