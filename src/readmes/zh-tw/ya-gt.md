<!-- src: 66179f479ff2 -->
# YA-GT

![YA-GT](assets/screenshot-linux.jpg)

YA-GT 在世界地圖上顯示誰聽到你的呼號、你聽到了誰，每個電台都有**清楚可見的 SNR 氣泡**，並同時顯示你的 LoTW、QLog 及其他電台日誌的 QSO、你的 UDP 解碼、晨昏線 (greyline)、KC2G 傳播資訊與 NOAA 極光。**每項功能都是一個地圖圖層**，可以開啟或關閉。

介面提供 **37 種語言**（與所有 IC8TEM 程式相同）：首次啟動時使用系統語言，之後可在 *Settings > Language* 中選擇。

作者 **Costantino Cerrotta • IC8TEM** — ccerrotta@gmail.com · ic8tem@gmail.com · [qrz.com/db/ic8tem](https://www.qrz.com/db/ic8tem) · [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)

- **起始視窗**：呼號與 6 字元網格定位（方位等距地圖的中心，以及每個 spot 的距離與方位）。
- **地圖**：麥卡托投影或以你的網格為中心的方位等距投影；滾輪縮放、拖曳平移、雙擊顯示全圖；滑鼠移到氣泡上顯示詳細資料。**資料更新**下拉選單：1、3、5、10、15 或 30 分鐘。
- **圖層**：聽到我的（矩形 SNR 氣泡，藍色邊框）· 我聽到的（紫色邊框）· 我的 UDP 解碼（橢圓形思考泡泡，形狀不同）· 大圓路徑 · Maidenhead 網格 · 晨昏線 · KC2G MUF/foF2 · NOAA 極光（OVATION）· LoTW 網格 · 來自 QLog 及其他日誌的 QSO。
- **資料來源**：PSKReporter MQTT（加上最近一小時的 HTTP 歷史）、Reverse Beacon Network（連接埠 7000/7001）、DM4X telnet cluster `dm4x.ddns.net:8500`、第二個 telnet cluster DXMAPS `dxmaps.com:7300`（可切換 skimmer 網路）、WSJT-X UDP 協定，並可**雙向 UDP 轉送**到一個或多個 `host:port` 目標：封包原樣傳遞（包含已記錄的 QSO，因此由 QLog 自行記錄該 QSO），回覆則傳回數位模式程式。
- **電台位置**：內附約 18 MB 的 **CALL3.TXT**（LIVETROPOVHF 與 MSHV-IC8TEM 網格定位資料庫合併而成），單一通用檔案；網路上的修正會寫入其中；每 6 小時自動查詢（G7VRD）；最後以 cty.dat 的國家位置作為備援。
- **LoTW**（源自 LoTW Grid Map v2）：橘色 = 已通聯，綠色 = LoTW 已確認，藍色 = 僅 QSL，灰色 = 在 80、40、30、20、17、15、12 與 10 m **每個**頻段都已確認（不含 60 m）；群組有 All、HF 80-10 m、VHF、UHF 及單一頻段。密碼永遠不會被儲存。
- **QLog**：讀取 `qlog.db`（`contacts` 資料表）的副本，從不修改 QLog 的檔案。
- **UDP 檢查**：讀取並在要求時修正 WSJT-X、JTDX、MSHV、MadModem、Aurora、N1MM Logger+、CQRLOG 與 QLog 的 UDP 設定（僅在這些程式關閉時進行，並先做備份）；啟動時也會檢查。
- **其他電台日誌**：ADIF/ADX（WSJT-X、JTDX、MSHV、Logger32…）、Cabrillo、SQLite（Log4OM 2/1、N1MM Logger+、KLog、MacLoggerDX）、Windows 上的 Access（DXKeeper、ACLog、Swisslog、HRD）、MySQL/MariaDB（CQRLOG、HRD）、Wavelog/Cloudlog 與 QRZ Logbook API。其他程式的檔案從不修改：資料庫一律從副本讀取。
- **Propagation（實驗性）分頁**：點擊氣泡（或輸入網格定位）即可得到到該電台的 **VOACAP** 預報，使用 VE3NEA 的 DVOACAP（MIT）的 C# 移植，並已用其測試案例驗證。24 個 UTC 小時 × 160-10 m 頻段（顏色 = 可靠度，數字 = 2500 Hz 頻寬下的 SNR 中位數）、電路 MUF、每小時最佳頻段；短路徑或長路徑、我發射或我接收、模式與所需 SNR、功率、本地雜訊；來自 KC2G 的每日 eSSN（備援為 NOAA 預測 SSN 或手動輸入）與 NOAA Kp；**預報 vs 實際收聽**：最近一小時的 spot 會修正目前前後幾小時的預報；你的天線可選用現成模型（雙極、倒 V、λ/4 與 5/8 λ 垂直天線、以互阻抗計算電流的 2-6 單元八木、Moxon、方框天線 (quad)、三角環 (delta loop)）並置於所選地面上，或使用 VOACAP 天線檔（類型 11、13、14）、每個頻段一支天線，或**置於真實地形上**（在朝向該電台的 Copernicus GLO-30 剖面上進行 YA-NEC 的 HFTA 式計算）；**匯出給 voacapl**（`voacapx.dat`）與 VOACAP for Windows（`.voa`），你的天線則匯出為類型 14 檔案（`ya-gt.ant`）。月中位數模型：不含 Es、散射、極光、TEP、晨昏線增強或當前磁暴。
- **自動更新**：每 3 分鐘從 GitHub 檢查（簽署套件；YA-GT.ini、CALL3.TXT 與 Dati 永遠不會被更動）。
- **安裝**：Windows 10/11 安裝版或可攜版 zip；Linux x86_64/aarch64 tar.gz 或 Flatpak 套件（`flatpak install --user ./YA-GT-…-linux-x86_64.flatpak`）；Mac（macOS 14+，Apple Silicon 或 Intel）dmg/zip 或 Homebrew `brew install --cask ic8tem/tap/ya-gt`；適用 .NET Framework 4.8 的 Windows 7 SP1/8.1 套件。所有資料都保存在程式旁，不在 AppData 中存放任何東西。

致謝如上所列。
