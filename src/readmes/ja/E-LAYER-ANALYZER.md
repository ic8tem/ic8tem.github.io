<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – E 層が関わる VHF 伝搬モードの解析：スポラディック E（マルチホップや大陸間も含む）、FAI、meteor scatter（YA-MS プログラムを内蔵）、そしてオーロラ伝搬。
作者は Costantino Cerrotta IC8TEM。.NET 8 + Avalonia、YA-MS と同じ外観です。
AppData にはデータを置きません。すべてプログラムの隣の `data` フォルダーに保存されます。

## 配布パッケージと更新

| システム | パッケージ（Releases ページ） | 自動更新 |
|---|---|---|
| Windows 10 および 11：64 ビット、32 ビット、ARM64（Snapdragon） | `-win-x64-setup.exe`、`-win-x86-`、`-win-arm64-` またはポータブル zip | あり |
| Windows 7 SP1、8 および 8.1（64 ビットと 32 ビット、.NET 6） | `-win7-x64-setup.exe`、`-win7-x86-` またはポータブル zip `-win7-...` | あり |
| Mac Apple Silicon および Intel | `-osx-arm64.dmg`、`-osx-x64.dmg` または `-app.zip` | あり |
| あらゆる Linux x86_64 および aarch64 | `.AppImage` または `-linux-x64-portatile.tar.gz`、`-linux-arm64-portatile.tar.gz` | あり |
| Raspberry Pi OS 64 ビットと 32 ビット、Linux armv7l | `-linux-arm64-`、`-linux-arm-`、`-linux-armv7l-portatile.tar.gz` | あり |
| Alpine Linux（musl）x86_64 および aarch64 | `-alpine-x64-portatile.tar.gz`、`-alpine-arm64-portatile.tar.gz` | あり |
| Debian、Ubuntu、Mint、Raspberry Pi OS | `_amd64.deb`、`_arm64.deb`、`_armhf.deb` | **なし**：新しい `.deb` をインストール |
| Fedora、openSUSE | `.x86_64.rpm`、`.aarch64.rpm`、`.armv7hl.rpm` | **なし**：新しい `.rpm` をインストール |
| Arch、Manjaro、EndeavourOS、Arch Linux ARM | `-x86_64.pkg.tar.zst`、`-aarch64.pkg.tar.zst` | **なし**：新しいパッケージをインストール |
| Slackware x86_64 および ARM64 | `-x86_64-1_ic8tem.txz`、`-aarch64-1_ic8tem.txz` | **なし**：新しいパッケージで `upgradepkg` |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz`（**実験的、未テスト**） | あり（プログラムが起動すれば） |

自動・サイレント更新は、**システムのパッケージマネージャー用パッケージを除く**（`.deb`、`.rpm`、Arch、Slackware）すべてのパッケージで動作します。これらの場合、プログラムは新バージョンを知らせるだけで、初回と同じように新しいパッケージでインストールします。
Linux i686（32 ビット PC）と OpenBSD 用のバージョンはありません。これらのシステム向けの .NET が存在しないためです。

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| タブ | 内容 |
|---|---|
| SPORADIC-E | 正距方位図（シングルホップまたは最大距離）または矩形地図、両局の最初のホップを示すスポット、Maidenhead グリッド上の Es 雲、IK3XTV のホップ表、144 MHz ルール |
| BENCHMARK Es | ADIF ログ全体（他局のログも可）：日別・時間別の QSO、セクター別のスキップ、foEs、マルチホップのチェック、雲の移動 |
| IONOSONDES | GIRO イオノゾンデからのリアルタイムの foEs、foF2、MUF(D)（15 分ごと）、24 時間チャート、1000～2400 km でのスポラディック E の MUF と開けるバンド、スポットから導いた foEs との比較 |
| Es CLOUDS OVER TIME | セッションのスポット、ADIF ログまたは CSV スポットから、1～4° のセル上に Es 雲を段階的に（5～15 分）表示、Chartier 2022 法による最小 foEs と NmE |
| 50 MHz マルチホップチェーン | SPORADIC-E 内の「マルチホップの前兆」：MUF が約 50 MHz の最初と最後の短いホップと中間ホップ（IC8TEM の条件）、自局 QTH からのチェーン、世界中の伝搬回廊と «雲を探す»（局がある場所のみ）、自局信号の投影（ピンクの点）、上部の警告、50 MHz BENCHMARK で CSV スポットによる確認。約 4700 km までの等しいダブルホップ（«2 =» ホップ、ITU-R P.534-6） |
| FAI | 2 局間の散乱点の散乱トレイルと等反射曲線（IGRF-14） |
| METEOR SCATTER | YA-MS の完全版（最新バージョン） |
| AURORA | OVATION オーバル、Kp、太陽風（NOAA SWPC）、オーロラ散乱トレイルと等反射、計算付きの <AU>/<AUR> スポット |
| DATA COLLECTION | telnet セッション 3 つ（任意のクラスター、RBN、PSKReporter 付き DM4X クラスター）、PSKReporter MQTT、WSJT-X UDP、収集したスポット、CALL3 アーカイブ |
| SETTINGS | 一般設定（局、言語、色、フォント、大陸、時刻、更新）と、フィルターおよび 1 行テストによるタブ間のスポット振り分け |
| ADIF LOG | 交信済み・確認済みのグリッド、28 MHz 以上のバンドごと |
| SOURCES | プログラムで引用している出典 |
| SUMMARY OF CALCULATION CHOICES / USER MANUAL / TECHNICAL REPORT | 式と計算上の選択、詳細なユーザーマニュアル、選択についての技術レポート（Word に書き出し可能） |
| HOP TABLE | 500～12000 km（100 km 刻み）で 50 MHz に必要なホップ数、各ホップの foEs と出典（Word に書き出し可能） |

主な出典：G. Cerrotta IC8FAX、C. Cerrotta IC8TEM、"IL F.A.I., quello strano fenomeno del dopo E-sporadico"（2011）；
https://qsl.net/ic8fax/page4.html；F. Egano IK3XTV による Es ホップ表。

## ビルド
インストーラーは `release` ブランチが更新されるたびに GitHub Actions（`.github/workflows/build.yml`）で作成されます
（バージョンは `VERSION` ファイルから）。`main` への push のたびに：Linux でのビルドチェック、ログは `ci-log` ブランチへ、
タブのスクリーンショットは `ci-screenshots` ブランチへ。
ローカルでは：`dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`。Linux パッケージは `installer/make-deb.sh`、`make-rpm.sh`、`make-arch.sh`、`make-txz.sh`、`make-appimage.sh` で作成します。
Word 文書：`python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`。

## 謝辞
50 MHz スポラディック E の開発にあたって：Johan IW2DNI と Fabio IZ7NLJ。

## ライセンス
E-LAYER ANALYZER はフリーソフトウェアです。GNU General Public License バージョン 3（[COPYING](COPYING)）の条件のもとで再配布・改変できます。これはプログラムに含まれる YA-MS と同じライセンスです。無保証で配布されます。外部ソースのデータは、それぞれの機関の所有物であり、各機関の条件に従います（例：GIRO イオノゾンデのデータは CC BY-NC-SA 4.0、非商用利用のみ）。一覧は SOURCES タブにあります。

### ライセンスの確認（2026/11/23）
- **コード**：GNU GPL-3.0。`COPYING` は Free Software Foundation の公式・無改変のテキストで、GitHub もライセンスを認識しています。
- **同梱ライブラリ**：Avalonia 11.2.3（MIT）、Inter フォント（SIL Open Font License 1.1）、.NET ランタイム（MIT）：いずれも GPL-3.0 と互換。
- **パッケージに含まれるデータ**：IGRF-14 係数（IAGA、著作権の対象とならない政府資料として NOAA NCEI が配布）；JTDX `call3.txt`（コールサイン → ロケーターのアーカイブ、出典 [21]）。
- **プログラム実行中にダウンロードされるデータ**（パッケージには含まれない）：Natural Earth（パブリックドメイン）；NOAA SWPC（米国政府データ、パブリックドメイン）；GIRO イオノゾンデ（CC BY-NC-SA 4.0、非商用利用のみ）；APRS-IS は読み取り専用で、パスワードなし・パケット送信なし；公開 DX クラスター、RBN、PSKReporter のスポット。スポットのアーカイブはユーザーのコンピューター上に保存されます。

## プロジェクトを支援する
E-LAYER ANALYZER は無料です。役に立ったと思われたら、**[Ko-fi](https://ko-fi.com/ic8tem)** でコーヒーを一杯ごちそうしてください。
