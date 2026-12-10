<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

透過網際網路遠端控制 HF 電台：以 AES-256 加密的雙向音訊（自 0.3.6 起使用 Opus，較早版本與瀏覽器使用 8 kHz PCM）、以 Hamlib 或 TCI 進行 CAT 控制（也可透過 TCI 傳輸電台音訊，不需音效卡或連接線）、PTT（CAT、RTS、DTR、VOX、TCI）、SSB 的 WAV 訊息與 CW 文字巨集的電鍵器 (keyer)、CW 瀑布圖與解碼器、含異頻 (split) 的 VFO B、發射功率、也可從手機、平板或 PC 的瀏覽器存取而無需安裝任何東西（自 0.3.1 起）、SWR 保護（警告與發射鎖定）、最長發射時間、電台旁操作者優先、僅收聽用戶端、電台控制（NR、NB、Notch、ATT、前置放大、AGC、壓縮器、靜噪、ALC）、頻段、步進與記憶頻道、電台的全景頻譜 (panadapter)（Icom 經由 CI-V，SDR 經由 TCI）、伺服器音效卡靜音。用戶端：數位模式程式（WSJT-X、JTDX、fldigi…）搭配本機 rigctld 與虛擬音訊線、序列埠上的 PTT 腳踏開關與機械式 CW 電鍵、USB 與 MIDI CW 電鍵（VBand、Vail）搭配 iambic 電鍵器、透過 UDP 將 QSO 日誌傳送到日誌程式（GridTracker、JTAlert、Log4OM）以及 ADIF 匯出。伺服器端：可在一人操作時同時有多位收聽者，並支援網路連線的 Icom 電台（IC-7610、IC-9700、IC-705…）而無需 USB 線，類似 wfview（自 0.3.6 起）。自 0.3.9 起：以 DeepCW 神經網路進行 CW 解碼（也能解雜訊以下的訊號，並自動微調）、SkyRoof 風格的 CW 瀑布圖（VE3NEA）含對比度與色盤、更少的 RAM，且不再浪費 CPU 搜尋路由器。自 0.3.8 起：與 MQTT broker 的連線以 TLS 加密、每次連線使用臨時金鑰，並對代碼嘗試次數設全域上限。自 0.3.7 起：語音與 CW 的神經網路降噪（HamNoise）、PTT 旁的 VOX 按鈕、語音靜噪、操作者與收聽者之間的留言、QSO 錄音、以 PCP 直接進行 IPv6 連線、無視窗伺服器（無螢幕 Raspberry Pi、systemd 服務），以及供日誌程式使用的 WinKeyer 模擬。以 UPnP 開啟連接埠並從外部檢查，可能時使用反向連線與 UDP 音訊。

兩台 PC 使用同一個程式：**伺服器**（電台接在這裡）與**用戶端**（操作者）。角色在首次啟動時選擇，之後可以互換。

版本：Windows 10/11 64 與 32 位元及 ARM、Windows 7 SP1、8 與 8.1（64 與 32 位元）、Linux（Debian 及其衍生版、Fedora、openSUSE、Arch、Slackware、Alpine，以及適用所有發行版的 AppImage）、Raspberry Pi 64 與 32 位元、macOS Apple Silicon 與 Intel。

## 下載

檔案位於 **Releases** 頁面；每個版本的頂部都有「下載適合你系統的版本」表格，直接連結到每個套件。

| 發行版 | 下載檔案 | 自動更新 | 備註 |
|---|---|---|---|
| **Windows 64 位元** | `IP-TRX-CTRL-…-win-x64-setup.exe`（可攜版：`…-win-x64-portatile.zip`） | 是 | 內含 Hamlib；安裝程式也提供 VB-CABLE 虛擬音訊線供數位模式程式使用 |
| **Windows 32 位元** | `IP-TRX-CTRL-…-win-x86-setup.exe`（可攜版：`…-win-x86-portatile.zip`） | 是 | 內含 Hamlib |
| **Windows 7 SP1、8、8.1**（64 與 32 位元） | `IP-TRX-CTRL-…-win7-x64-setup.exe` 或 `…-win7-x86-setup.exe`（可攜版：`…-win7-x64-portatile.zip`、`…-win7-x86-portatile.zip`） | 是 | 自 0.3.5 起，使用 .NET 6（能在這些 Windows 版本上執行的最後一版）；內含 Hamlib。`-win-` 套件需要 Windows 10 或 11 |
| **Windows ARM**（Snapdragon） | `IP-TRX-CTRL-…-win-arm64-setup.exe`（可攜版：`…-win-arm64-portatile.zip`） | 是 | 內含 Hamlib（x64 rigctld，由 Windows 11 模擬執行） |
| **Debian、Ubuntu、Mint**（x86_64） | `ip-trx-ctrl_…_amd64.deb` | 否，會通知 | `sudo apt install ./<file>.deb` 也會安裝 Hamlib |
| **Fedora、openSUSE、RHEL** | `ip-trx-ctrl-….x86_64.rpm`（或 `.aarch64.rpm`、`.armv7hl.rpm`） | 否，會通知 | `sudo dnf install ./<file>.rpm` 或 `sudo zypper install ./<file>.rpm`；建議安裝 Hamlib（`hamlib`） |
| **Arch、Manjaro、EndeavourOS、Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst`（或 `-aarch64`） | 否，會通知 | `sudo pacman -U ./<file>.pkg.tar.zst` 也會安裝 Hamlib |
| **Slackware**（x86_64 與 ARM64） | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz`（或 `-aarch64-`） | 否，會通知 | 以 root 執行 `installpkg <file>.txz`（後續版本：`upgradepkg`）；Hamlib 取自 SlackBuilds |
| **任何 Linux**（x86_64 與 ARM64） | `IP-TRX-CTRL-…-x86_64.AppImage`（或 `-aarch64`） | 是 | 單一檔案：設為可執行後執行；Hamlib 與 ALSA 使用系統提供的 |
| **Linux x86_64 可攜版** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | 是 | 解壓後執行；Hamlib 由套件管理員安裝 |
| **Linux i686**（32 位元） | — | — | 不提供：本程式所使用的 .NET 8 沒有 PC 用 32 位元 Linux 版本 |
| **Alpine Linux**（musl，x86_64 與 ARM64） | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz`（或 `-linux-musl-arm64-`） | 是 | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi（ARM）** | `ip-trx-ctrl_…_arm64.deb`（Raspberry Pi OS 64 位元）或 `…_armhf.deb`（32 位元） | 否，會通知 | `sudo apt install ./<file>.deb` 也會安裝 Hamlib；若要自動更新，可使用可攜版 `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` 或 `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | 可攜版會 | Hamlib 取自 SlackBuilds（`hamlib`） |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`、`ip-trx-ctrl-….armv7hl.rpm` 或 `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | 可攜版會 | 32 位元 ARM；Hamlib 由套件管理員安裝 |
| **FreeBSD amd64** | — | — | 不提供：.NET 8 沒有官方 FreeBSD 版本（只有社群建置，不適合用於控制發射機的程式） |
| **macOS** | `…-osx-arm64.dmg`（Apple Silicon）或 `…-osx-x64.dmg`（Intel）；僅 app：`…-app.zip` | 是，前提是 app 位於「應用程式」或其他可寫入的資料夾 | Hamlib 以 `brew install hamlib` 安裝；首次啟動時在 app 上按右鍵 › 打開 |

### 以套件管理員安裝

**macOS — Homebrew**（Apple Silicon 與 Intel，[ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)）：

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget**：`winget install ic8tem.IP-TRX-CTRL`（x64、x86 與 ARM64），待 Microsoft 接受套件後即可使用（[申請](https://github.com/microsoft/winget-pkgs/pull/494933)）。

## 自動更新

自 **0.3.2** 起程式會自行更新。啟動時及之後每 6 小時，它會檢查在 GitHub 這裡發布的最新版本；若較新，便下載適合該 PC 的套件，檢查其大小與 SHA-256 指紋，然後以新版本重新啟動。它**只在沒有連線進行中且沒有在發射時**才會這樣做：若有連線開啟，新版本會等待，並在連線結束後立即安裝。持續開著的伺服器會自行更新並重新啟動，設定保持不變。設定、金鑰、配對與日誌都不受影響。

以下會自行更新：Windows 安裝版與可攜版 zip、可攜版 tar.gz 壓縮檔（Linux、Raspberry Pi、Alpine）、AppImage、Mac 上的 IP-TRX-CTRL.app（移到「應用程式」或其他使用者可寫入的資料夾）。

系統套件管理員的套件**不會**自行更新：**.deb**（Debian、Ubuntu、Mint、Raspberry Pi OS）、**.rpm**（Fedora、openSUSE）、**Arch** 與 **Slackware**。它們由 root 安裝在 `/opt`，屬於套件管理員管理：程式只會顯示新版本通知，你需以與第一次相同的指令安裝。如果想要自動更新，請使用 AppImage 或可攜版 tar.gz。

可在 **Settings › Main window**（「Automatic updates」核取方塊）中關閉：通知仍會出現，並附「Update now」按鈕。0.3.0 與 0.3.1 不會自行更新：請手動安裝一次 0.3.2，之後的版本便會自動送達。同一協定的新版本可與較早版本互通；若有一天協定變更，兩台 PC 會在第一次檢查時（啟動時或 6 小時內）自行同步。

你也可以使用**瀏覽器**而無需安裝任何東西（自 0.3.1 起）：見 [docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md)。

## 錯誤與日誌

程式會將錯誤寫入 `errori.log`，連線日誌寫入 `sessioni.log`，兩者都位於資料夾：

- Windows：`%APPDATA%\IP-TRX-CTRL`（Win+R，輸入路徑後按 Enter）
- Linux 與 Raspberry Pi：`~/.config/IP-TRX-CTRL`
- macOS：`~/.config/IP-TRX-CTRL`

在程式中：**Settings › Open data folder**。要回報問題，請開一個 **Issue** 並附上 `errori.log`（連線問題請一併附上 `sessioni.log`）。詳情見 `docs/Registri-e-risoluzione-problemi.md`。

說明文件位於 `docs` 資料夾。第三方元件的授權說明位於 `THIRD-PARTY-NOTICES.txt` 及程式的「About and licenses」視窗。

聲明用途：業餘無線電活動。

## 相容版本

伺服器與用戶端必須使用相同協定的版本：

| 版本 | 協定 | 相容於 |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | 僅 0.1.x |
| 0.2.0 – 0.2.8 | 2 | 所有 0.2.x（部分功能需兩台 PC 皆達最低版本） |
| 0.3.0 – 0.3.9 | 3 | 僅 0.3.x（10 位數號碼、固定伺服器代碼、伺服器可接多個用戶端、發射安全、全景頻譜；自 0.3.1 起可用瀏覽器存取；自 0.3.2 起自動更新） |

詳情與自動檢查：[docs/Versioni-compatibili.md](docs/Versioni-compatibili.md)。

## 支持本專案

IP-TRX-CTRL 是免費的。如果你覺得它有用並想支持其開發：[ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)。

## 授權

IP-TRX-CTRL 是自由軟體，Copyright (C) 2026 Costantino Cerrotta IC8TEM，依 **GNU Affero General Public License 第 3 版或更新版本**（AGPL-3.0-or-later，檔案 [`LICENSE`](LICENSE)）散布，不提供任何擔保。它是 GPL 3 再加上一條針對網路使用程式的條款：凡修改本程式並讓他人透過網路使用其修改版本者（例如「Browser access」頁面），也必須向這些使用者提供原始碼。自 0.3.6 起適用；0.3.5 及以前的版本仍維持 GPL 3.0 或更新版本。其他專案的 GPL 3 程式碼（例如 wfview）仍可使用，因為這兩種授權可以結合。第三方元件的授權位於 `THIRD-PARTY-NOTICES.txt`。
