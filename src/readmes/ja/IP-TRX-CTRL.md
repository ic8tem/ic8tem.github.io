<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

インターネット経由で HF 無線機をリモート操作します：AES-256 で暗号化した双方向オーディオ（0.3.6 から Opus、それ以前のバージョンとブラウザーでは 8 kHz PCM）、Hamlib または TCI による CAT 制御（TCI では無線機のオーディオも扱え、サウンドカードもケーブルも不要）、PTT（CAT、RTS、DTR、VOX、TCI）、SSB では WAV メッセージ、CW ではテキストマクロのキーヤー、CW ウォーターフォールとデコーダー、スプリット用の VFO B、送信出力、スマートフォン・タブレット・PC のブラウザーから何もインストールせずにアクセス（0.3.1 から）、SWR 保護（警告と送信ロック）、最大送信時間、無線機の前にいる人を優先、受信専用クライアント、無線機のコントロール（NR、NB、Notch、ATT、プリアンプ、AGC、コンプレッサー、スケルチ、ALC）、バンド、ステップ、メモリー、無線機のパンアダプター（Icom は CI-V、SDR は TCI）、サーバー側サウンドカードのミュート。クライアント側：ローカルの rigctld と仮想オーディオケーブルによるデジタルモードソフト（WSJT-X、JTDX、fldigi…）、シリアルポートに接続するフットスイッチ PTT と機械式 CW キー、USB および MIDI の CW キー（VBand、Vail）とエレキー（iambic）、ロギングソフト（GridTracker、JTAlert、Log4OM）への UDP による QSO ログ送信と ADIF エクスポート。サーバー側：1 人が運用している間に複数人が同時に受信可能、ネットワーク接続の Icom 無線機（IC-7610、IC-9700、IC-705…）を USB ケーブルなしで、wfview のように（0.3.6 から）。0.3.9 から：DeepCW ニューラルネットワークによる CW デコード（ノイズ以下でも、自動微調整付き）、SkyRoof 風（VE3NEA）の CW ウォーターフォールとコントラスト・パレット、RAM 使用量の削減、ルーター探索での CPU の無駄をなくしました。0.3.8 から：MQTT ブローカーへの暗号化（TLS）接続、セッションごとの一時鍵、コード試行回数の全体制限。0.3.7 から：音声と CW 用のニューラルノイズリダクション（HamNoise）、PTT の隣のボタンによる VOX、音声スケルチ、オペレーターと受信者間のメモ、QSO 録音、PCP による IPv6 直接接続、ウィンドウなしのサーバー（ヘッドレス Raspberry Pi、systemd サービス）、ロギングソフト向けの WinKeyer エミュレーション。ポートは UPnP で開放して外部から確認し、可能な場合はリバース接続と UDP によるオーディオを使います。

両方の PC で使う 1 つのプログラムです：**サーバー**（無線機を接続する側）と **クライアント**（オペレーター側）。役割は初回起動時に選び、入れ替えることもできます。

対応バージョン：Windows 10/11 64 ビット・32 ビット・ARM、Windows 7 SP1、8、8.1（64 ビットと 32 ビット）、Linux（Debian 系、Fedora、openSUSE、Arch、Slackware、Alpine、すべてに使える AppImage）、Raspberry Pi 64 ビットと 32 ビット、macOS Apple Silicon と Intel。

## ダウンロード

ファイルは **Releases** ページにあります。各リリースの先頭に «お使いのシステム用のバージョンをダウンロード» という表があり、各パッケージへの直接リンクがあります。

| ディストリビューション | ダウンロードするファイル | 自動更新 | 備考 |
|---|---|---|---|
| **Windows 64 ビット** | `IP-TRX-CTRL-…-win-x64-setup.exe`（ポータブル：`…-win-x64-portatile.zip`） | あり | Hamlib 同梱。セットアップではデジタルモードソフト用の仮想オーディオケーブル VB-CABLE も提案 |
| **Windows 32 ビット** | `IP-TRX-CTRL-…-win-x86-setup.exe`（ポータブル：`…-win-x86-portatile.zip`） | あり | Hamlib 同梱 |
| **Windows 7 SP1、8、8.1**（64 ビットと 32 ビット） | `IP-TRX-CTRL-…-win7-x64-setup.exe` または `…-win7-x86-setup.exe`（ポータブル：`…-win7-x64-portatile.zip`、`…-win7-x86-portatile.zip`） | あり | 0.3.5 から、.NET 6（これらの Windows で動く最後のもの）を使用。Hamlib 同梱。`-win-` パッケージには Windows 10 または 11 が必要 |
| **Windows ARM**（Snapdragon） | `IP-TRX-CTRL-…-win-arm64-setup.exe`（ポータブル：`…-win-arm64-portatile.zip`） | あり | Hamlib 同梱（x64 の rigctld を Windows 11 のエミュレーションで実行） |
| **Debian、Ubuntu、Mint**（x86_64） | `ip-trx-ctrl_…_amd64.deb` | なし、通知のみ | `sudo apt install ./<file>.deb` で Hamlib もインストール |
| **Fedora、openSUSE、RHEL** | `ip-trx-ctrl-….x86_64.rpm`（または `.aarch64.rpm`、`.armv7hl.rpm`） | なし、通知のみ | `sudo dnf install ./<file>.rpm` または `sudo zypper install ./<file>.rpm`。Hamlib を推奨（`hamlib`） |
| **Arch、Manjaro、EndeavourOS、Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst`（または `-aarch64`） | なし、通知のみ | `sudo pacman -U ./<file>.pkg.tar.zst` で Hamlib もインストール |
| **Slackware**（x86_64 と ARM64） | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz`（または `-aarch64-`） | なし、通知のみ | root で `installpkg <file>.txz`（以降のバージョン：`upgradepkg`）。Hamlib は SlackBuilds から |
| **あらゆる Linux**（x86_64 と ARM64） | `IP-TRX-CTRL-…-x86_64.AppImage`（または `-aarch64`） | あり | 単一ファイル：実行権限を付けて起動。Hamlib と ALSA はシステムのもの |
| **Linux x86_64 ポータブル** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | あり | 展開して起動。Hamlib はパッケージマネージャーから |
| **Linux i686**（32 ビット） | — | — | 提供なし：プログラムの基盤である .NET 8 は、PC 向け 32 ビット Linux には存在しない |
| **Alpine Linux**（musl、x86_64 と ARM64） | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz`（または `-linux-musl-arm64-`） | あり | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi（ARM）** | `ip-trx-ctrl_…_arm64.deb`（Raspberry Pi OS 64 ビット）または `…_armhf.deb`（32 ビット） | なし、通知のみ | `sudo apt install ./<file>.deb` で Hamlib もインストール。自動更新にはポータブル版 `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` または `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | ポータブル版はあり | Hamlib は SlackBuilds から（`hamlib`） |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`、`ip-trx-ctrl-….armv7hl.rpm` または `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | ポータブル版はあり | 32 ビット ARM。Hamlib はパッケージマネージャーから |
| **FreeBSD amd64** | — | — | 提供なし：.NET 8 には公式の FreeBSD 版がない（コミュニティビルドのみで、送信機を制御するプログラムには不適） |
| **macOS** | `…-osx-arm64.dmg`（Apple Silicon）または `…-osx-x64.dmg`（Intel）。アプリのみ：`…-app.zip` | あり（アプリが Applications または書き込み可能な別フォルダーにある場合） | Hamlib は `brew install hamlib` で。初回起動時はアプリを右クリック › 開く |

### パッケージマネージャーでインストール

**macOS — Homebrew**（Apple Silicon と Intel、[ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)）：

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget**：`winget install ic8tem.IP-TRX-CTRL`（x64、x86、ARM64）。Microsoft がパッケージを承認し次第利用可能（[リクエスト](https://github.com/microsoft/winget-pkgs/pull/494933)）。

## 自動更新

**0.3.2** からプログラムは自分で更新します。起動時とその後 6 時間ごとに、ここ GitHub で公開されている最新バージョンを確認し、新しければその PC 用のパッケージをダウンロードし、サイズと SHA-256 フィンガープリントを確認してから新しいバージョンで再起動します。これは **セッションが動作しておらず、何も送信していないときにだけ** 行われます。セッションが開いている場合、新バージョンは待機し、セッション終了後すぐにインストールされます。電源を入れたままのサーバーは、同じ設定のまま自分で更新・再起動します。設定、鍵、ペアリング、ログには手を触れません。

自動更新されるもの：Windows のインストーラーとポータブル zip、ポータブル tar.gz アーカイブ（Linux、Raspberry Pi、Alpine）、AppImage、Mac の IP-TRX-CTRL.app（Applications またはユーザーが書き込める別フォルダーに移動したもの）。

システムのパッケージマネージャー用パッケージは自動更新 **されません**：**.deb**（Debian、Ubuntu、Mint、Raspberry Pi OS）、**.rpm**（Fedora、openSUSE）、**Arch**、**Slackware**。これらは root によって `/opt` にインストールされ、パッケージマネージャーの管理下にあります。プログラムは新バージョンの通知を表示するだけで、初回と同じコマンドでインストールします。自動更新を使いたい場合は、AppImage またはポータブル tar.gz を使ってください。

自動更新は **設定 › メインウィンドウ**（«自動更新» チェックボックス）でオフにできます。通知は残り、«今すぐ更新» ボタンが表示されます。0.3.0 と 0.3.1 は自動更新しません：一度だけ手動で 0.3.2 をインストールすれば、以降のバージョンは自動で届きます。同じプロトコルの新バージョンは以前のバージョンと通信できます。いつかプロトコルが変わった場合は、最初の確認時（起動時または 6 時間以内）に 2 台の PC がそろえられます。

何もインストールせずに **ブラウザー** から使うこともできます（0.3.1 から）：[docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md) を参照してください。

## エラーとログ

プログラムはエラーを `errori.log` に、接続ログを `sessioni.log` に、データフォルダー内に書き込みます：

- Windows：`%APPDATA%\IP-TRX-CTRL`（Win+R でパスを入力して Enter）
- Linux と Raspberry Pi：`~/.config/IP-TRX-CTRL`
- macOS：`~/.config/IP-TRX-CTRL`

プログラムから：**設定 › データフォルダーを開く**。問題を報告するには **Issue** を作成し、`errori.log`（接続の問題なら `sessioni.log` も）を添付してください。詳細は `docs/Registri-e-risoluzione-problemi.md` にあります。

ドキュメントは `docs` フォルダーにあります。サードパーティーのコンポーネントのライセンス情報は `THIRD-PARTY-NOTICES.txt` と、プログラムの «情報とライセンス» ウィンドウにあります。

用途の申告：アマチュア無線活動。

## 互換バージョン

サーバーとクライアントは同じプロトコルのバージョンでなければなりません：

| バージョン | プロトコル | 互換性 |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | 0.1.x のみ |
| 0.2.0 – 0.2.8 | 2 | すべての 0.2.x（一部の機能は両方の PC に最低バージョンが必要） |
| 0.3.0 – 0.3.9 | 3 | 0.3.x のみ（10 桁の番号、固定のサーバーコード、サーバーに複数クライアント、送信の安全機能、パンアダプター。0.3.1 からブラウザーアクセス、0.3.2 から自動更新） |

詳細と自動チェック：[docs/Versioni-compatibili.md](docs/Versioni-compatibili.md)。

## プロジェクトを支援する

IP-TRX-CTRL は無料です。役に立ったと思われ、開発を支援したい場合は：[ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)。

## ライセンス

IP-TRX-CTRL はフリーソフトウェアです。Copyright (C) 2026 Costantino Cerrotta IC8TEM。**GNU Affero General Public License バージョン 3 以降**（AGPL-3.0-or-later、ファイル [`LICENSE`](LICENSE)）のもと、無保証で配布されます。これはネットワーク経由で使われるプログラム向けの条項を 1 つ加えた GPL 3 です：プログラムを改変し、その改変版をネットワーク経由で他者に使わせる人（例えば «ブラウザーアクセス» ページ）は、その人たちにもソースコードを提供しなければなりません。0.3.6 から適用。0.3.5 までのバージョンは GPL 3.0 以降のままです。2 つのライセンスは組み合わせ可能なため、他のプロジェクトの GPL 3 コード（例えば wfview）も引き続き利用できます。サードパーティーのコンポーネントのライセンスは `THIRD-PARTY-NOTICES.txt` にあります。
