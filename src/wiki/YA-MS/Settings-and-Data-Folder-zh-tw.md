[English](Settings-and-Data-Folder) · [Italiano](Settings-and-Data-Folder-it) · [Deutsch](Settings-and-Data-Folder-de) · [Nederlands](Settings-and-Data-Folder-nl) · [Français](Settings-and-Data-Folder-fr) · [Español](Settings-and-Data-Folder-es) · [Português](Settings-and-Data-Folder-pt) · [Português (Brasil)](Settings-and-Data-Folder-pt-br) · [Dansk](Settings-and-Data-Folder-da) · [Norsk](Settings-and-Data-Folder-nb) · [Svenska](Settings-and-Data-Folder-sv) · [Íslenska](Settings-and-Data-Folder-is) · [Eesti](Settings-and-Data-Folder-et) · [Lietuvių](Settings-and-Data-Folder-lt) · [Latviešu](Settings-and-Data-Folder-lv) · [Polski](Settings-and-Data-Folder-pl) · [Čeština](Settings-and-Data-Folder-cs) · [Magyar](Settings-and-Data-Folder-hu) · [Română](Settings-and-Data-Folder-ro) · [Ελληνικά](Settings-and-Data-Folder-el) · [Русский](Settings-and-Data-Folder-ru) · [Українська](Settings-and-Data-Folder-uk) · [Türkçe](Settings-and-Data-Folder-tr) · [Afrikaans](Settings-and-Data-Folder-af) · [العربية](Settings-and-Data-Folder-ar) · [עברית](Settings-and-Data-Folder-he) · [اردو](Settings-and-Data-Folder-ur) · [हिन्दी](Settings-and-Data-Folder-hi) · [বাংলা](Settings-and-Data-Folder-bn) · [ไทย](Settings-and-Data-Folder-th) · [Bahasa Indonesia](Settings-and-Data-Folder-id) · [Tagalog](Settings-and-Data-Folder-tl) · [日本語](Settings-and-Data-Folder-ja) · [한국어](Settings-and-Data-Folder-ko) · [中文](Settings-and-Data-Folder-zh) · **中文 (繁體)**

# 設定與資料資料夾

## 「設定」分頁

「設定」分頁彙整了程式的一般運作設定：外觀（字型、主題和語言）、程式更新（啟動時及每 30 分鐘在 GitHub 上檢查、自動靜默更新、立即檢查）、即時資料來源（每 5 分鐘自動更新）、RMOB（觀測者、立即下載和自動取得）以及程式（命令列和資料夾）。計算參數仍保留在分頁上方的命令列中。

**精簡模式**: 精簡模式在啟動時收合命令列，縮短時間點橫欄，並隱藏較長的說明（仍可在提示中查看）：適合 13-15 吋筆記型電腦。

## 分頁列

在分頁列的右端，從右到左依序為：

| 控制項 | 作用 |
|---|---|
| **介面語言**（清單） | 介面語言；請參閱[介面語言](#介面語言) |
| **控制 ▴ / ▾** | 收合或展開分頁上方的兩列控制項；請參閱[字型與控制](#字型與控制) |

變更語言或主題時會儲存設定，並以相同的位置和大小、在同一個分頁上**重建視窗**：無需重新啟動。

## 介面語言

36 種介面語言，與 YAEC 和 E-LAYER ANALYZER 相同（與 YAEC 共有的術語採用相同譯法）：

| 語言 | 代碼 | 檔案 |
|---|---|---|
| Italiano | `it` | 無：義大利文是基礎語言（即鍵） |
| English | `en` | `data/lingue/en.txt` |
| Deutsch | `de` | `data/lingue/de.txt` |
| Français | `fr` | `data/lingue/fr.txt` |
| Español | `es` | `data/lingue/es.txt` |
| Português (Portugal) | `pt` | `data/lingue/pt.txt` |
| Português (Brasil) | `pt-br` | `data/lingue/pt-br.txt` |
| Nederlands | `nl` | `data/lingue/nl.txt` |
| Svenska | `sv` | `data/lingue/sv.txt` |
| Norsk (bokmål) | `nb` | `data/lingue/nb.txt` |
| Dansk | `da` | `data/lingue/da.txt` |
| Íslenska | `is` | `data/lingue/is.txt` |
| Eesti | `et` | `data/lingue/et.txt` |
| Latviešu | `lv` | `data/lingue/lv.txt` |
| Lietuvių | `lt` | `data/lingue/lt.txt` |
| Polski | `pl` | `data/lingue/pl.txt` |
| Čeština | `cs` | `data/lingue/cs.txt` |
| Magyar | `hu` | `data/lingue/hu.txt` |
| Română | `ro` | `data/lingue/ro.txt` |
| Ελληνικά | `el` | `data/lingue/el.txt` |
| Русский | `ru` | `data/lingue/ru.txt` |
| Українська | `uk` | `data/lingue/uk.txt` |
| Türkçe | `tr` | `data/lingue/tr.txt` |
| Afrikaans | `af` | `data/lingue/af.txt` |
| العربية | `ar` | `data/lingue/ar.txt` |
| עברית | `he` | `data/lingue/he.txt` |
| اردو | `ur` | `data/lingue/ur.txt` |
| हिन्दी | `hi` | `data/lingue/hi.txt` |
| বাংলা | `bn` | `data/lingue/bn.txt` |
| ไทย | `th` | `data/lingue/th.txt` |
| Bahasa Indonesia | `id` | `data/lingue/id.txt` |
| Tagalog | `tl` | `data/lingue/tl.txt` |
| 中文 (简体) | `zh` | `data/lingue/zh.txt` |
| 中文 (繁體) | `zh-tw` | `data/lingue/zh-tw.txt` |
| 日本語 | `ja` | `data/lingue/ja.txt` |
| 한국어 | `ko` | `data/lingue/ko.txt` |

首次啟動時，如果**系統語言**是其中之一，YA-MS 就使用系統語言，否則使用義大利文。數字和日期遵循所選語言的格式（例如英文用小數點，義大利文和德文用逗號）。翻譯檔中缺少的文字以義大利文顯示。在 Linux 上，中文、日文、韓文、阿拉伯文、希伯來文、烏爾都文、印地文和孟加拉文需要合適的字型（例如 Noto 系列）：請參閱[疑難排解](Troubleshooting-FAQ-zh-tw#linux-下日文顯示為方框)。

[效率計算說明](Efficiency-Explanation-zh-tw)文件跟隨介面語言；計算手冊位於 `doc/`（義大利文）和 `doc/manuali/`（其他 35 種語言）。

## 配色方案

**主題**清單提供 12 種方案，與作者的 EME 程式 YAEC 相同，另加 YA-MS 原有的配色：

| 方案 | 說明 |
|---|---|
| **淺色** | 預設 |
| **夜間** | 深藍色調，適合夜間使用 |
| **黑色** | 黑色背景，適合暗處和 OLED 螢幕 |
| 粉彩淺藍 · 粉彩橘 · 粉彩海藍 · 粉彩綠 · 粉彩粉紅 · 粉彩淡紫 · 粉彩靛藍 · 粉彩棕 | 八種淺色粉彩方案 |
| **流星餘跡** | YA-MS 原有風格（至 1.2.0 版）：夜紫色，搭配淺藍、紫、淺綠、黃和橘色 |

方案適用於所有分頁，並儲存在 `config.ini` 中（鍵 `tema`）。

## 字型與控制

- **字型**（設定）：將**所有文字**從 **85 % 放大到 140 %**，步長 5 %；線條、圓和地圖保持原有大小。使用大字型時，分頁會換到第二列，卡片也會變大。
- **控制**：在使用大字型或螢幕較小時，收合兩列控制項，為地圖和圖表騰出空間。該狀態會被記住。

## 資料資料夾

所有資料和設定都在**程式旁**的一個 **`data`** 資料夾中——不使用 AppData，不使用系統資料夾：

| 系統 | 程式 | 資料 |
|---|---|---|
| Windows（安裝程式） | `C:\YA-MS\YA-MS.exe` | `C:\YA-MS\data` |
| Windows（可攜版） | 解壓縮到的位置 | `YA-MS.exe` 旁的 `data` |
| Linux | `~/YA-MS/YA-MS` | `~/YA-MS/data` |
| macOS | `~/YA-MS/YA-MS.app` | `~/Library/Application Support/YA-MS` |

啟動時，程式會在需要時建立該資料夾，並只複製**缺少的**初始檔案：您修改過的檔案永遠不會被覆寫。`data/lingue` 中的翻譯檔屬於程式檔案，如果新版本的檔案較新，則會被取代。

### 可以編輯的檔案

| 檔案 | 內容 |
|---|---|
| `sciami.csv` | 流星雨目錄（IMO 數值和工作值）；請參閱[流星雨](Showers-zh-tw#編輯目錄) |
| `massimi_imo.csv` | IMO 公布的峰值日期和時間（2026、2027）：在此**新增新的年份** |
| `ant_radiante.csv` | 反日點源的位置（IMO 表 6） |
| `fonti_radar.csv` | 雷達網址；`attivo=1` 下載，`0` 忽略 |
| `regole_sperimentali.csv` | 所用的常數和規則，每項註明來源（參考用） |
| `lingue/<code>.txt` | 介面翻譯；請參閱[參與貢獻](Contributing-and-Contacts-zh-tw#翻譯) |
| `config.ini` | 設定（見下文） |

### 程式建立的檔案

| 檔案 / 資料夾 | 內容 |
|---|---|
| `config.ini` | 設定 |
| `flusso_collm.csv` | Collm 流量的逐時檔案庫 |
| `quote_collm.csv` | 餘跡高度檔案庫 |
| `radar/` | 最新的雷達影像和 RMOB 檔案 |
| `mappa/` | Natural Earth 海岸線和國界（首次啟動時下載） |
| `adif_quadrati.csv` | 最近一次載入的 ADIF 中的方格 |
| `efficienza_spiegazione.txt`、`.docx` | [說明文件](Efficiency-Explanation-zh-tw) |
| `backup/` | 被更新取代的程式檔案副本（每個版本一個資料夾） |
| `aggiornamento/` | 更新期間下載的套件（下次啟動時刪除） |

## config.ini

純文字檔，每行一個 `key=value`（以 `#` 或 `;` 開頭的行為註解）。程式在關閉時寫入該檔案，因此**請在 YA-MS 關閉時編輯它**。您可能需要了解的鍵：

| 鍵 | 預設 | 含義 |
|---|---|---|
| `mio_locator`、`mia_quota_m` | JN70CN, 62 | 本台網格座標和高度（m） |
| `dx_locator`、`dx_quota_m` | JO62QM, 50 | 對方電台網格座標和高度（m） |
| `banda_MHz` | 144 | 頻段（28、50、70、144、222、432） |
| `quota_scie_km`、`quota_da_radar` | 90, 1 | 餘跡高度（km）；1 = 使用 Collm 眾數 |
| `elevazione_lobo_gradi` | 0 | 波瓣仰角（°） |
| `boom_m` | 4.6 | 八木天線橫桿長度（m） |
| `hot_spot_km` | 150 | Hot A / Hot B 到中點的距離（30–400 km） |
| `lingua` | 系統 / `it` | 語言代碼（上表 36 個代碼之一，例如 `it`、`en`、`de`） |
| `tema` | `chiaro` | 配色方案：`chiaro`（淺色）、`scuro`（夜間）、`nero`（黑色）、`pastello-azzurro`、`pastello-arancione`、`pastello-acquamarina`、`pastello-verde`、`pastello-rosa`、`pastello-lilla`、`pastello-indaco`、`pastello-marrone`、`scia`（流星餘跡） |
| `carattere_pct` | 100 | 字型大小（85–140 %） |
| `comandi_visibili` | 1 | 1 = 顯示控制項列，0 = 收合 |
| `mostra_mappa`、`vista_alto` | 1, 1 | 天穹中的歐洲地圖、俯視圖 |
| `aggiornamento_automatico` | 1 | 每 5 分鐘自動檢查資料來源 |
| `esponente_lambda` | 3 | 雷達流量分頁中的 λ 指數 |
| `potenza_W`、`guadagno_dBi`、`sensibilita_dBm`、`densita_esponente_q` | 400, 14, −130, 14 | 鏈路預算輸入 |
| `prev_frequenza_MHz`、`prev_esponente`、`prev_fattore_stazione` | 144, 3, 1 | 試驗性預報：頻率、k、K |
| `rmob_osservatore` | 空白 | RMOB 觀測者名稱 |
| `rmob_automatico` | 0 | 自動下載 RMOB（僅在獲得 RMOB 許可後啟用） |
| `rmob_url` | `https://rmob.org/index.php/livedata/live_datas/{NOME}_{MMAAAA}rmob.TXT` | RMOB 網址範本 |
| `graves_sequenza` | 0 | GRAVES 波束序列：0 = 0.8 s（2021），1 = 3.2 s（2007） |
| `controlla_aggiornamenti` | 1 | 啟動時在 GitHub 上檢查新版本（每天一次）；0 = 否 |
| `aggiornamenti_salta` | 空白 | 您選擇了「略過此版本」的版本 |

## 隱私

YA-MS 不收集任何資料，也不顯示廣告。它只在下載公開資料時連線到網際網路：Collm 和 Sodankylä 雷達影像、Natural Earth 地圖（首次啟動時），以及在您要求時下載的 RMOB 檔案。
