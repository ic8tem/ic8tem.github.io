<!-- src: 403c441b1598 -->
[Italiano](README.md) · **English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# YA-NEC

**NEC-2 線天線模擬軟體**，適用於 Windows、Linux 與 macOS（C#、.NET 8、Avalonia）。
作者 Costantino Cerrotta **IC8TEM**。

> *這個程式的故事將由你來書寫：用你的設計、你的點子、你的巧思、你的發現與你的把握。*

運算引擎是 **nec2c**（Lawrence Livermore National Laboratory 的 NEC-2）的 C# 翻譯版本，每次發行都與 nec2c 及 EZNEC 進行比對驗證。可開啟 **NEC (.nec)**、**MMANA (.maa)**、**AutoEZ (.weq)**、**EZNEC (.ez)**、**K6STI YO/AO (.yag, .ant)** 模型，以及自有的 **.yanec** 格式。

功能：阻抗、駐波比 (SWR)、增益、2D 與 3D 輻射場型、頻率掃描與史密斯圖；如同 EZNEC，對伸縮式（階梯管徑）管材進行 Leeson 修正；地面模型（理想地面、反射係數、Sommerfeld、地網輻射線）；變數、公式與最佳化器；超過 40 種計算器（DL6WU 長八木、Quagi、LPDA、Moxon、hexbeam、多頻段雙極與八木、four-square、垂直天線、碟形天線與饋源、振子固定座等）；接收天線與 RDF；雜訊、G/T 與天線堆疊；同軸電纜圖表、匹配線與巴倫；輸入資料檢查。每一項計算選擇與每一個核取方塊都在[使用手冊](doc/Manuale_d_uso.pdf)中有說明，手冊也可在程式內（Manual 分頁）閱讀。更多內容請見 [Wiki](https://github.com/ic8tem/YA-NEC/wiki)。

**語言：**介面提供 37 種語言（右上角的 Language 選單）；Wiki 亦同。使用手冊為義大利文。

## 螢幕截圖

<table><tr><td width="50%" align="center"><a href="docs/screenshots/struttura-3d.png"><img src="docs/screenshots/struttura-3d.png" alt="含電流與波瓣的 3D 結構"></a><br><sub>含電流與波瓣的 3D 結構</sub></td><td width="50%" align="center"><a href="docs/screenshots/terreno-reale.png"><img src="docs/screenshots/terreno-reale.png" alt="DEM 剖面上的 HFTA 式真實地形"></a><br><sub>DEM 剖面上的 HFTA 式真實地形</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/ricezione-rdf.png"><img src="docs/screenshots/ricezione-rdf.png" alt="接收：RDF、DMF 與雜訊"></a><br><sub>接收：RDF、DMF 與雜訊</sub></td><td width="50%" align="center"><a href="docs/screenshots/tolleranze.png"><img src="docs/screenshots/tolleranze.png" alt="製作公差（Monte Carlo）"></a><br><sub>製作公差（Monte Carlo）</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/cavo-balun.png"><img src="docs/screenshots/cavo-balun.png" alt="電纜與巴倫：共模電流"></a><br><sub>電纜與巴倫：共模電流</sub></td><td width="50%" align="center"><a href="docs/screenshots/yagi-incrociate.png"><img src="docs/screenshots/yagi-incrociate.png" alt="交叉八木：RHCP、LHCP、軸比"></a><br><sub>交叉八木：RHCP、LHCP、軸比</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/vento.png"><img src="docs/screenshots/vento.png" alt="機械計算：風力（NTC 2018）"></a><br><sub>機械計算：風力（NTC 2018）</sub></td><td width="50%" align="center"><a href="docs/screenshots/divisori.png"><img src="docs/screenshots/divisori.png" alt="功率分配器與相位線"></a><br><sub>功率分配器與相位線</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/carichi-hf.png"><img src="docs/screenshots/carichi-hf.png" alt="HF 負載：陷波器與線圈"></a><br><sub>HF 負載：陷波器與線圈</sub></td><td width="50%" align="center"><a href="docs/screenshots/smith.png"><img src="docs/screenshots/smith.png" alt="史密斯圖"></a><br><sub>史密斯圖</sub></td></tr></table>

## 1.7 版新功能

- **新計算器**：附調整指南的 2-3 單元 HF 八木、交錯式雙頻八木、陷波式多頻段垂直天線、160 m 用倒 L / T 型天線、鐵塔上的半斜拉 (half-sloper)、寬頻雙極、繼電器切換多頻段雙極、線性加載、諧波諧振線天線、以史密斯圖進行 gamma 匹配與短截線 (stub) 匹配。
- **多頻段方框天線 (quad)**，含未饋電頻段的線與去耦線；**磁環天線**：矩形、並聯匝、附變壓器與 L 型網路；**線天線**，含導線材質與 FT-82-43。
- **天線堆疊**含有效面積；**SWR** 顯示 R 位於哪一側；**真實地形**含朝向某網格定位的仰角；含線圈與陷波器的計算器顯示效率；新增 **Tips** 分頁。
- **1.7.1**：3D 結構中的高度可點擊；在 Patterns 中，堆疊間距可即時變更。
- **1.7.2（安全性）**：自動更新只安裝由 YA-NEC 簽署的套件；刻意製作的檔案不再能使程式關閉。

先前版本（1.1 至 1.6）的新功能請見[發行說明](https://github.com/ic8tem/YA-NEC/releases)、[Wiki](https://github.com/ic8tem/YA-NEC/wiki) 及使用手冊。

## 下載

從 **[Releases](https://github.com/ic8tem/YA-NEC/releases)** 頁面下載適合你平台的 zip，解壓縮到**可寫入的資料夾**（例如 `C:\YA-NEC` 或 `~/YA-NEC`），然後執行 `YA-NEC.exe`（Linux 與 macOS：`YA-NEC`）。不需要安裝 .NET。設定與資料都保存在程式旁的 `data` 資料夾：不使用 AppData，也不寫入登錄檔。

| 系統 | 套件 |
|---|---|
| Windows 10/11 64 位元 | `YA-NEC-<version>-windows-x64-portatile.zip` |
| Windows 10/11 32 位元 | `YA-NEC-<version>-windows-x86-portatile.zip` |
| Windows on ARM（Snapdragon） | `YA-NEC-<version>-windows-arm64-portatile.zip` |
| Windows 7 SP1、8、8.1（.NET 6） | `YA-NEC-<version>-windows7-x64-portatile.zip`、`-windows7-x86-portatile.zip`（需安裝更新 KB2533623 與 KB2999226） |
| Linux x86_64 | `YA-NEC-<version>-linux-x64.tar.gz` |
| Linux ARM64（Raspberry Pi OS 64 位元、其他 aarch64） | `YA-NEC-<version>-linux-arm64.tar.gz` |
| Linux ARM 32 位元（Raspberry Pi OS 32 位元、armv7l） | `YA-NEC-<version>-linux-armv7l.tar.gz` |
| Alpine 及其他 musl Linux | `YA-NEC-<version>-alpine-x64.tar.gz`、`-alpine-arm64.tar.gz` |
| macOS Apple Silicon（M1-M4） | `YA-NEC-<version>-mac-apple-silicon-app.zip` |
| macOS Intel | `YA-NEC-<version>-mac-intel-app.zip` |

每個 zip 都附有對應的 `.sha256` 校驗碼。

- **Linux**：解壓縮後，如有需要執行 `chmod +x YA-NEC`；需要 `libfontconfig1` 與 `libicu`（桌面版發行版通常已內建）。
- **macOS**：本程式未經 Apple 簽署。解壓縮後，在終端機執行：`xattr -dr com.apple.quarantine ~/YA-NEC`（解壓縮出的資料夾），接著執行 `~/YA-NEC/YA-NEC`。

## 自動更新

程式在啟動 10 秒後檢查一次，之後每 3 分鐘到這裡檢查是否有新版本。若有，便會下載並驗證其 SHA-256 校驗碼，並自 1.7.2 起驗證 **YA-NEC 簽章**（ECDSA P-256）：沒有簽章或簽章錯誤時，不會安裝任何東西。新版本會在重新啟動時生效，程式會自行重新啟動並重新開啟模型；舊版本保留在 `data/aggiornamenti/precedente-<version>`，設定與模型不受影響。可在 **Settings > Update** 中關閉。

**例外：Debian/Ubuntu (.deb) 與 Fedora/openSUSE (.rpm) 套件。**這些套件推出後，將以系統管理員權限安裝到系統資料夾，因此程式無法（也不應該）自行修改：它們將透過套件管理員更新。在這些套件中自動更新是關閉的，Settings 中也會註明。

## 從原始碼建置

需要 .NET 8 SDK。Windows：`compila.bat`（程式位於 `build\win-x64`），`compila.bat /distribuzione` 建置自含式版本，`compila_win7.bat` 用於 Windows 7。Linux 與 macOS：`./compila.sh`。詳見 [LEGGIMI.txt](LEGGIMI.txt)（義大利文）。

## 致謝與授權

**GPL-3.0-or-later**（[LICENSE](LICENSE)、[THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)），與引擎所源自的 nec2c 和 xnec2c 相同。YA-NEC 得以存在，要感謝許多業餘無線電同好與研究者的貢獻：完整名單請見 [CREDITI.txt](CREDITI.txt) 及 **Credits** 分頁。感謝 Luis IV3PRK 在其網站上免費提供的出版品。「YA-NEC」名稱、標誌與 IC8TEM 署名不授權作商業用途，修改版本必須以其他名稱發布：附加條款（GPL 第 7 條）請見 [TERMINI-AGGIUNTIVI.txt](TERMINI-AGGIUNTIVI.txt)。

## 聯絡方式

ic8tem@gmail.com · [QRZ](https://www.qrz.com/db/ic8tem) · [Facebook 社團](https://www.facebook.com/groups/1675310160982493) · 贊助：[ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)
