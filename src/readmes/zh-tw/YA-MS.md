<!-- src: 48edb74d944c -->
# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

**YA-MS** 以即時與預報兩種方式，計算流星雨對業餘無線電**流星散射 (meteor scatter)** 通聯（50–432 MHz）的效率：輻射點在哪裡、該使用哪些熱點 (hot spot)、路徑何時表現最好，以及能收到多少訊號。
作者 Costantino Cerrotta IC8TEM。免費，適用於 Windows、Linux、Raspberry Pi 與 Mac。介面提供 37 種語言（2026/11/27 新增斯洛伐克語），wiki 與手冊提供 36 種語言。

![預報計算：天空視圖、路徑地圖與熱點](docs/screenshots/readme/en-1.png)

## 功能
- **預報計算**：顯示輻射點的天空視圖、含 Hot A / Hot B 的路徑地圖、天線波瓣、PREV 區域與最佳方位；摘要列顯示所選時刻的效率（日期與時間範圍為 −12 至 +36 h）。
- **效率計算**：逐時計算每個流星雨的效率，並與 DH9GCD 公式比較，提供預設組合 *Cautious*（預設）與 *As DJ5HG*。
- **幾何與路徑損耗**：路徑損耗（McKinley、ITU-R P.843）與以保守數值計算的鏈路預算。
- **即時資料**：SKiYMET 流星雷達（Collm、Sodankylä）的通量，並推估 50/144/432 MHz 的情形；GRAVES 雷達；從 DX cluster、Reverse Beacon Network 與 PSKReporter（亦支援 MQTT）收集 MS spot；地圖上的即時通聯動態。
- **技術文件**：附比較的資料來源、計算手冊，以及包含所有方程式的效率說明。

![逐時效率計算](docs/screenshots/readme/en-2.png)

![流星雷達通量](docs/screenshots/readme/en-3.png)

## 安裝
從 **[Releases](https://github.com/ic8tem/YA-MS/releases/latest)** 頁面：
- **Windows**：`...-windows-x64-setup.exe`（32 位元：`...-windows-x86-setup.exe`，ARM/Snapdragon：`...-windows-arm64-setup.exe`）或可攜版 zip；
- **Linux**：`ya-ms_..._amd64.deb` 或 `...-linux-x64.tar.gz`；
- **Fedora、openSUSE**：`ya-ms-....x86_64.rpm` 或 `.aarch64.rpm` / `.armv7hl.rpm`（`sudo dnf install` / `sudo zypper install`）；
- **Arch、Manjaro、Arch Linux ARM**：`ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst`（`sudo pacman -U`）；
- **Slackware64、Slackware ARM64**：`ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz`（`installpkg`）；
- **AppImage**：`YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`；
- **Flatpak**（Linux x86_64）：`YA-MS-...-linux-x86_64.flatpak`（`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`；安裝新套件即可更新）；
- **FreeBSD amd64**（實驗性，未經測試）：`YA-MS-...-freebsd-amd64-sperimentale.tar.gz`（見 `LEGGIMI-FREEBSD.txt`）；
- **Alpine Linux**（musl）：`YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`；
- **Raspberry Pi**：`ya-ms_..._arm64.deb` / `_armhf.deb` 或 64 位元與 32 位元的 tar.gz；
- **Linux ARM**（例如 Slackware ARM64、armv7l 開發板）：`...-linux-arm64.tar.gz` 或 `...-linux-armv7l.tar.gz`；
- **Mac**：`...-mac-apple-silicon.dmg` 或 `...-mac-intel.dmg`（或 app.zip）。若 macOS 阻擋首次啟動：系統設定 > 隱私權與安全性 > **強制打開**。macOS 11-13：使用 `...-mac-legacy-...` 套件（.NET 8）。
- **Mac 使用 Homebrew**：`brew tap ic8tem/tap`、`brew trust --cask ic8tem/tap/ya-ms`、`brew install --cask ic8tem/tap/ya-ms`（安裝到 Applications/YA-MS）；

資料保存在程式旁的 `data` 資料夾。完整說明請見 **[wiki](https://github.com/ic8tem/YA-MS/wiki)** 及 `LEGGIMI.txt`。

自 1.8.0 起，YA-MS 會自行到 GitHub 檢查新版本，按一下即可更新（底部的 **Updates** 按鈕），並保留 `data` 資料夾；若程式檔案缺失，會提示重新下載。

## 主要資料來源
C. Cerrotta IC8TEM, G. Sartori IV3GTH, «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026（流星散射：如何不需龐大設備，全年在 VHF 通聯全歐洲）。其他資料來源列於程式及 wiki 中。

## 建置
安裝檔由 GitHub Actions（`.github/workflows/build.yml`）在每次更新 `release` 分支時產生（版本號取自 `VERSION` 檔案）。本機建置：`dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`。各語言的文件以 `tools/build_documenti.sh` 重新產生。

雷達資料屬於其所有者（University of Leipzig / IAP Kühlungsborn、Sodankylä Geophysical Observatory）。

## 授權
YA-MS 依 PolyForm Noncommercial License 1.0.0（檔案 [LICENSE.md](LICENSE.md)；以英文版本為準），可免費用於任何非商業用途（個人、業餘無線電、學習與研究，也包括學校、社團與公部門）。未經作者許可不得用於商業用途。本軟體不提供任何擔保。1.8.27 及以前的版本仍維持 GNU GPL-3.0 授權。聲明與第三方元件：[NOTICE.md](NOTICE.md)。

## 支持本專案
YA-MS 是免費的。如果你覺得它有用，可以在 **[Ko-fi](https://ko-fi.com/ic8tem)** 請我喝杯咖啡。
