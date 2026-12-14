<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT，洲際地圖](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

附方位等距地圖的天線旋轉器控制程式，適用於 Windows（含 7）、Linux、Raspberry Pi 與 Mac。
作者 Costantino Cerrotta IC8TEM，授權為 GPL-3.0-or-later。首個公開版本 0.1.0，**實驗性**。

## 功能

- **方位等距地圖**，以你的網格定位為中心，有兩種整體版面：**洲際**（半徑自選、滑鼠滾輪縮放、網格方塊）與**全球**。顯示陸地、海岸線與國界（Natural Earth）、距離圈、晨昏線、太陽與月亮、依你所選波束寬度繪製的天線波瓣，以及指令方向。點擊某一點可得到其網格定位、距離與方位；雙擊則轉動天線。
- **旋轉器**：Prosistel（D 與 Combi-Track）、Yaesu GS-232A/B（以及 k3ng、ERC 等類似產品）、SPID Rot1Prog/Rot2Prog、EasyComm I/II、Hy-Gain DCU-1 / Rotor-EZ，以及透過 **rotctld** 的任何 Hamlib 旋轉器。這些協定是依 Hamlib 驅動程式重新撰寫的。
- **轉動範圍與重疊 (overlap)**：預設轉動範圍取自驅動程式（0–360°、0–450°、−180…540°）；使用 rotctld 時則從設定的旋轉器讀取。也可以手動輸入（450、500、540°…）。有重疊區時，程式會選擇最短的轉動路徑，當旋轉器超過 360° 時，會顯示 **OVERLAP** 警告。
- **禁止扇區**：天線永遠不會指向或穿越這些扇區。需要經過它們的指令會被拒絕並顯示警告。
- **地形地平線**（選用，僅供參考）。使用透過 Open-Meteo 取得的 Copernicus DEM GLO-90 高程。當你指向地平線被遮蔽的方向時會發出警告，但不會阻止你。
- **追蹤**月亮（YAEC 星曆）、太陽、衛星與電波源（YAEC 表）。
  - 衛星使用 SGP4（SGP.NET），CelesTrak 克卜勒軌道根數自動更新，SatNOGS 頻率經都卜勒修正。
  - 沒有仰角旋轉器時，只進行方位角追蹤。
- **來自其他程式的指令**：
  - PstRotator UDP（連接埠 12000）
  - N1MM Logger+（12040）
  - Win-Test（9871）
  - AirScout（9872）：飛機追蹤在沒有仰角時也能運作
  - WSJT-X/JTDX/MSHV 透過 UDP（2237）
  - 狀態檔 `wsjtx_status.txt`（WSJT-X、JTDX、NBMODES-IC8TEM）與 `mshv_status.txt`（MSHV）：當你在 FT8 程式中選取某電台時，只要限制允許，天線就會轉向它。
- **CALL3.TXT**：呼號 → 網格定位查詢，從與 LIVETROPOVHF 相同的來源更新。手動輸入的項目保持在最上方。

![YA-ROT，含月亮追蹤的全球地圖](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## 使用手冊

使用手冊（義大利文）位於 [wiki](https://github.com/ic8tem/YA-ROT/wiki)：安裝、首次啟動、旋轉器、限制與重疊、地圖、追蹤、其他程式、CALL3.TXT、資料與檔案。

📄 [Raspberry 指南（PDF）](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Arduino/ESP32 指南（PDF）](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## 建置

需要 [.NET 8 SDK](https://dotnet.microsoft.com/download)。

- Windows 10/11：`compila.bat`（或 `avvia.bat`，會在首次啟動時建置）
- Windows 7/8：`compila_win7.bat`
- Linux、Raspberry Pi、Mac：`./compila.sh`

所有資料（設定、地圖、CALL3.TXT、TLE、地平線、日誌）都存放在程式旁的 `Dati` 資料夾，從不使用 AppData。

## 致謝

- 旋轉器協定：[Hamlib](https://github.com/Hamlib/Hamlib)（Prosistel 驅動程式由 IZ7CRX 撰寫，gs232a、spid、easycomm、rotorez）。
- 衛星：[SGP.NET](https://github.com/parzivail/SGP.NET)（MIT）、[CelesTrak](https://celestrak.org)、[SatNOGS DB](https://db.satnogs.org)。
- 地圖：[Natural Earth](https://www.naturalearthdata.com)（公有領域）。
- 高程：Copernicus DEM GLO-90（© DLR 與 Airbus，依 Copernicus 計畫提供），經由 [Open-Meteo](https://open-meteo.com)。
- Win-Test/AirScout 訊息：DL2ALF 的 [AirScout](https://github.com/dl2alf/AirScout)。
- 月亮、太陽與電波源：IC8TEM 的 YAEC。

## 致謝

- IU6PPX Cristian 和 IC8FAX Giacobbe 感謝提出想法並請求開發本程式.
- IK7FPV Giuseppe (Pino) 和 IK7IMK Nicola：感謝最早期的測試和幫助。
- IU5HIU Simona：感謝在 Linux 上的測試和幫助。多虧了她，YA-ROT 有了自動更新的序列埠清單、首次設定中的 rotctld 主機和連接埠、命令列選項（--help, --version, --view-cfg, --force-setup）、設定無法儲存時的警告，以及使用真實滑鼠點擊的自動測試。
