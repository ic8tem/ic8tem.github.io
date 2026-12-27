[English](Settings-and-Data-Folder) · [Italiano](Settings-and-Data-Folder-it) · [Deutsch](Settings-and-Data-Folder-de) · [Nederlands](Settings-and-Data-Folder-nl) · [Français](Settings-and-Data-Folder-fr) · [Español](Settings-and-Data-Folder-es) · [Português](Settings-and-Data-Folder-pt) · [Português (Brasil)](Settings-and-Data-Folder-pt-br) · [Dansk](Settings-and-Data-Folder-da) · [Norsk](Settings-and-Data-Folder-nb) · [Svenska](Settings-and-Data-Folder-sv) · [Íslenska](Settings-and-Data-Folder-is) · [Eesti](Settings-and-Data-Folder-et) · [Lietuvių](Settings-and-Data-Folder-lt) · [Latviešu](Settings-and-Data-Folder-lv) · [Polski](Settings-and-Data-Folder-pl) · [Čeština](Settings-and-Data-Folder-cs) · [Magyar](Settings-and-Data-Folder-hu) · [Română](Settings-and-Data-Folder-ro) · [Ελληνικά](Settings-and-Data-Folder-el) · [Русский](Settings-and-Data-Folder-ru) · [Українська](Settings-and-Data-Folder-uk) · [Türkçe](Settings-and-Data-Folder-tr) · [Afrikaans](Settings-and-Data-Folder-af) · [العربية](Settings-and-Data-Folder-ar) · [עברית](Settings-and-Data-Folder-he) · [اردو](Settings-and-Data-Folder-ur) · [हिन्दी](Settings-and-Data-Folder-hi) · [বাংলা](Settings-and-Data-Folder-bn) · [ไทย](Settings-and-Data-Folder-th) · [Bahasa Indonesia](Settings-and-Data-Folder-id) · [Tagalog](Settings-and-Data-Folder-tl) · **日本語** · [한국어](Settings-and-Data-Folder-ko) · [中文](Settings-and-Data-Folder-zh) · [中文 (繁體)](Settings-and-Data-Folder-zh-tw)

# 設定とデータフォルダー

## 「設定」タブ

「設定」タブにはプログラム全般の動作がまとめられています: 外観 (文字サイズ、テーマ、言語)、プログラムの更新 (起動時と 30 分ごとの GitHub 確認、自動サイレント更新、今すぐ確認)、ライブのデータ源 (5 分ごとの自動更新)、RMOB (観測者、今すぐダウンロード、自動取得)、プログラム (コマンド行とデータフォルダー)。計算のパラメーターはタブの上のコマンド行に残ります。

**コンパクトモード**: コンパクトモードでは、起動時にコマンド行を折りたたみ、予報時点の帯を短くし、長い説明を隠します（ツールチップには残ります）。13〜15 インチのノートパソコンに便利です。

## タブバー

タブバーの右端に、右から左へ次の項目があります:

| 操作 | 機能 |
|---|---|
| **表示言語** (リスト) | 表示言語; [表示言語](#表示言語) を参照 |
| **操作 ▴ / ▾** | タブの上の 2 段の操作部を折りたたみ・展開します; [フォントと操作](#フォントと操作) を参照 |

表示言語やテーマを変えると設定が保存され、同じ位置・大きさ・同じタブで**ウィンドウが再構築されます**: 再起動は不要です。

## 表示言語

36 の表示言語があります。YAEC および E-LAYER ANALYZER と同じです (YAEC と共通の用語は同じ訳語にしています):

| 言語 | コード | ファイル |
|---|---|---|
| Italiano | `it` | なし: イタリア語が基本言語 (キー) |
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

初回起動時、YA-MS は**システムの言語**がこれらのいずれかであればその言語を、そうでなければイタリア語を使います。数値と日付は選んだ言語の形式に従います (例: 英語では小数点、イタリア語とドイツ語ではコンマ)。翻訳ファイルにない文字列はイタリア語で表示されます。Linux で中国語、日本語、韓国語、アラビア語、ヘブライ語、ウルドゥー語、ヒンディー語、ベンガル語を表示するには適切なフォント (Noto ファミリーなど) が必要です: [トラブルシューティング](Troubleshooting-FAQ-ja#linux-で日本語が四角で表示される) を参照してください。

[効率の計算の説明](Efficiency-Explanation-ja) の文書は表示言語に従います。計算マニュアルは `doc/` (イタリア語) と `doc/manuali/` (その他の 35 言語) にあります。

## 配色テーマ

**テーマ** のリストには 12 の配色があります。作者の EME プログラム YAEC と同じものに、YA-MS 本来のパレットを加えたものです:

| 配色 | 説明 |
|---|---|
| **ライト** | 既定 |
| **夜間** | 夜間用の濃い青系 |
| **ブラック** | 黒背景。暗い場所や OLED 画面向け |
| パステル水色 · パステルオレンジ · パステルアクアマリン · パステルグリーン · パステルピンク · パステルライラック · パステルインディゴ · パステルブラウン | 8 つの明るいパステル配色 |
| **流星痕** | YA-MS 本来のスタイル (バージョン 1.2.0 まで): 夜の紫に水色、紫、黄緑、黄、橙 |

配色はすべてのタブに適用され、`config.ini` (キー `tema`) に保存されます。

## フォントと操作

- **フォント** (設定): **すべての文字**を **85 % から 140 %** まで 5 % 刻みで拡大します。線、円、地図の大きさは変わりません。大きなフォントではタブが 2 行に折り返され、カードも大きくなります。
- **操作**: 大きなフォントや小さな画面では、2 段の操作部を折りたたんで地図やグラフの場所を確保してください。状態は記憶されます。

## データフォルダー

すべてのデータと設定は、**プログラムの隣**にある 1 つの **`data`** フォルダーに入っています – AppData もシステムフォルダーも使いません:

| システム | プログラム | データ |
|---|---|---|
| Windows (インストーラー) | `C:\YA-MS\YA-MS.exe` | `C:\YA-MS\data` |
| Windows (ポータブル版) | 展開した場所 | `YA-MS.exe` の隣の `data` |
| Linux | `~/YA-MS/YA-MS` | `~/YA-MS/data` |
| macOS | `~/YA-MS/YA-MS.app` | `~/Library/Application Support/YA-MS` |

起動時、プログラムは必要ならフォルダーを作成し、**欠けている**初期ファイルだけをコピーします: 変更したファイルが上書きされることはありません。`data/lingue` の翻訳ファイルはプログラムの一部であり、新しいバージョンのファイルの方が新しければ置き換えられます。

### 編集できるファイル

| ファイル | 内容 |
|---|---|
| `sciami.csv` | 流星群カタログ (IMO の値と作業値); [流星群](Showers-ja#カタログの編集) を参照 |
| `massimi_imo.csv` | IMO が公表した極大の日時 (2026、2027): **新しい年**はここに追加 |
| `ant_radiante.csv` | 反太陽源の位置 (IMO 表 6) |
| `fonti_radar.csv` | レーダーのアドレス; `attivo=1` で取得、`0` で無視 |
| `regole_sperimentali.csv` | 使用する定数と規則、それぞれの出典付き (参考用) |
| `lingue/<code>.txt` | 表示の翻訳; [貢献](Contributing-and-Contacts-ja#翻訳) を参照 |
| `config.ini` | 設定 (下記参照) |

### プログラムが作成するファイル

| ファイル / フォルダー | 内容 |
|---|---|
| `config.ini` | 設定 |
| `flusso_collm.csv` | Collm のフラックスの時間別アーカイブ |
| `quote_collm.csv` | 流星痕高度のアーカイブ |
| `radar/` | 最新のレーダー画像と RMOB ファイル |
| `mappa/` | Natural Earth の海岸線と国境 (初回起動時にダウンロード) |
| `adif_quadrati.csv` | 最後に読み込んだ ADIF のグリッド |
| `efficienza_spiegazione.txt`, `.docx` | [解説文書](Efficiency-Explanation-ja) |
| `backup/` | 更新で置き換えられたプログラムのファイルのコピー（バージョンごとに 1 フォルダー） |
| `aggiornamento/` | 更新中にダウンロードしたパッケージ（次回起動時に削除） |

## config.ini

プレーンテキストで、1 行に 1 つの `key=value` (`#` または `;` で始まる行はコメント)。プログラムは終了時にこのファイルを書き込むため、**YA-MS を閉じてから編集してください**。知っておくと便利なキー:

| キー | 既定値 | 意味 |
|---|---|---|
| `mio_locator`, `mia_quota_m` | JN70CN, 62 | 自局のロケーターと標高 (m) |
| `dx_locator`, `dx_quota_m` | JO62QM, 50 | 相手局のロケーターと標高 (m) |
| `banda_MHz` | 144 | バンド (28, 50, 70, 144, 222, 432) |
| `quota_scie_km`, `quota_da_radar` | 90, 1 | 流星痕高度 (km); 1 = Collm の最頻値を使用 |
| `elevazione_lobo_gradi` | 0 | ビーム仰角 (°) |
| `boom_m` | 4.6 | 八木アンテナのブーム長 (m) |
| `hot_spot_km` | 150 | 中間点から Hot A / Hot B までの距離 (30–400 km) |
| `lingua` | システム / `it` | 言語コード (上の 36 のコードのいずれか。例: `it`, `en`, `de`) |
| `tema` | `chiaro` | 配色: `chiaro` (ライト), `scuro` (夜間), `nero` (ブラック), `pastello-azzurro`, `pastello-arancione`, `pastello-acquamarina`, `pastello-verde`, `pastello-rosa`, `pastello-lilla`, `pastello-indaco`, `pastello-marrone`, `scia` (流星痕) |
| `carattere_pct` | 100 | フォントサイズ (85–140 %) |
| `comandi_visibili` | 1 | 1 = 操作部を表示、0 = 折りたたみ |
| `mostra_mappa`, `vista_alto` | 1, 1 | 天球図のヨーロッパ地図、上空から見た図 |
| `aggiornamento_automatico` | 1 | 5 分ごとのソースの自動確認 |
| `esponente_lambda` | 3 | レーダーフラックス タブの λ 指数 |
| `potenza_W`, `guadagno_dBi`, `sensibilita_dBm`, `densita_esponente_q` | 400, 14, −130, 14 | 回線計算の入力値 |
| `prev_frequenza_MHz`, `prev_esponente`, `prev_fattore_stazione` | 144, 3, 1 | 実験的予報: 周波数、k、K |
| `rmob_osservatore` | 空 | RMOB 観測者名 |
| `rmob_automatico` | 0 | RMOB の自動取得 (RMOB の許可がある場合のみ有効にすること) |
| `rmob_url` | `https://rmob.org/index.php/livedata/live_datas/{NOME}_{MMAAAA}rmob.TXT` | RMOB アドレスのテンプレート |
| `graves_sequenza` | 0 | GRAVES のビームのシーケンス: 0 = 0.8 s (2021), 1 = 3.2 s (2007) |
| `controlla_aggiornamenti` | 1 | 起動時に GitHub で新しいバージョンを確認（1 日 1 回）。0 = しない |
| `aggiornamenti_salta` | 空 | *このバージョンをスキップ* を選んだバージョン |

## プライバシー

YA-MS はデータを収集せず、広告も表示しません。インターネットに接続するのは公開データのダウンロードのためだけです: Collm と Sodankylä のレーダー画像、Natural Earth の地図 (初回起動時)、そして要求した場合の RMOB ファイル。
