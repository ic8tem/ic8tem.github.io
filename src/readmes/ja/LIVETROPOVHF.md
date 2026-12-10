<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**アマチュア無線家のためのリアルタイム VHF/UHF 対流圏伝搬 — IC8TEM 作**

LIVETROPOVHF は、tropo（対流圏伝搬）の予報と、144 MHz 以上で実際にバンド上で起きていることを 1 枚の地図に表示します。

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## 機能
- **予報** – Hepburn と F5LEN の tropo マップを全世界で合成。等圧線、850 hPa 等温線、気温の逆転層（Open-Meteo）。
- **ライブ** – DX クラスター（ON0DXK、RBN スキマー付きの DXMAPS、S50CLX）、RBN と DM4X、PSKReporter（MQTT）からのスポット、自局の WSJT-X / JTDX / MSHV のデコード（UDP）、RR73/73 から推定した QSO。
- **クリーンなデータ** – 144 MHz 以上のみ（GRAVES 143.050 は残す）。meteor scatter、EME、QO-100 と偽の受信報告を除外。1000 km を超えるパスは確認されるまで保留。
- **ロケーター** – 常に 6 文字：CALL3.TXT、手動登録、レイヤー化したファイル、DM4X/RBN からの自動修正、MMMonVHF の更新、最後の情報源として G7VRD。
- **独自予報（実験的、1.2.0）** – GFS の鉛直プロファイルから計算したゲインマップ（Bean & Dutton、Kerr）、Copernicus GLO-30 地形（1.3.2 より前は SRTM1）上の 2 局間の信号予測（回折、対流圏散乱、ダクト、ITU-R P.372 雑音）、オプションのゲイン等値線、等圧線、逆転層ライン。1.2.3 からは Windows 7 版にも搭載。
- **タブ（5 グループ）** – 地図；予報（独自 β、Hepburn、F5LEN）；GRAVES；データと出典；ガイド。以前のリスト：地図、Hepburn、F5LEN、予報（実験的）、GRAVES、疑わしいレポート（自己学習）、データ収集、出典付きの技術マニュアル 3 冊。
- **ポータブル** – すべてプログラムの隣に保存（LIVETROPOVHF.ini、LIVETROPOVHF.db、Dati\\）：レジストリも AppData も使いません。インターフェースは 36 言語。

## ダウンロード
最新バージョンは **[Releases](../../releases/latest)** から入手してください：
- **Windows 10/11**：`LIVETROPOVHF-…-windows-x64-setup.exe`（`C:\LIVETROPOVHF` にインストール、管理者権限不要）またはポータブル zip。x86 版と ARM64 版もあります。
- **Windows 7 SP1 / 8.1**：`LIVETROPOVHF-…-windows7-x64-setup.exe`（または x86、またはポータブル zip）：.NET Framework 4.8 ネイティブ版。
- **Linux**：`.deb`、`.rpm`、Arch `.pkg.tar.zst`、Slackware `.txz`、`AppImage`、`tar.gz`；**Raspberry Pi** 64/32 ビット；**Alpine**。
- **Mac**：Apple Silicon または Intel 用の `.dmg`。

Windows でソースからビルドするには：`build-win64.bat` をダブルクリックします（.NET 10 SDK がなければローカルにインストールします）。

## Windows 7 SP1 / 8.1
標準の Windows 版は .NET 10 を使っており、Windows 7 では起動しません（*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*）。1.0.1 の .NET 6 パッケージも、すべての Windows 7 で起動するわけではありませんでした。
- **1.0.2** から、**`-windows7-x64`** と **`-windows7-x86`** パッケージ（セットアップまたはポータブル zip）は、WinForms ウィンドウを使い **.NET Framework 4.8** 向けに書かれた別プログラムです（ソースの `Win7` フォルダー）。エンジン、地図、GRAVES ビューは標準版と同じコードで、ウィンドウと描画（GDI+）が書き直されています。タブも 36 言語も同じです。
- **Microsoft .NET Framework 4.8** が必要です（Windows 10/11 に含まれ、Windows 7 SP1 と 8.1 用は無料でダウンロード可能）。セットアップが確認し、ない場合は Microsoft のダウンロードページを開きます。
- Windows 7 版にない機能：地図の軸の OCR 読み取りと手動キャリブレーション機能（Hepburn と F5LEN の範囲は出荷時設定があるため、実際には何も変わりません）。
- Windows 7 に 1.0.0 または 1.0.1 をインストールした場合は、`windows7` セットアップを手動でダウンロードし、古いものの上にインストールしてください。設定とデータは保持され、以後の更新は自動です。詳細：[Wiki – Windows 7 e 8.1](../../wiki/Windows-7-e-8.1)。

## 自動更新
プログラムは 30 分ごとに最新の Release を確認し、新しければ自分のプラットフォーム用のポータブルパッケージをダウンロードして、自分のファイルを黙って置き換えます。新バージョンは次回の起動時に動き出します。設定、アーカイブ、`Dati\`、`CALL3.TXT` には決して手を触れません。

## ドキュメント
- [Wiki](../../wiki) – クイックスタート、除外基準、地図の色。
- [CHANGELOG.md](CHANGELOG.md) – バージョン履歴。
- プログラム内：タブ *Funzionamento*（動作）、*Costruzione della mappa*（地図の作り方）、*Come si forma la tropo*（tropo のでき方）（イタリア語、Word に書き出し可能）。

## クレジット
tropo マップ：W. R. Hepburn（DX Info Centre）、F5LEN。気象：NOAA GFS（NOMADS）と Open-Meteo；電波気候は Open-Meteo 経由の ECMWF ERA5（Copernicus Climate Change Service、CC BY 4.0）。地形：Copernicus DEM GLO-30（© DLR e.V. 2010–2014 および © Airbus Defence and Space GmbH 2014–2018、欧州連合と ESA により COPERNICUS のもとで提供）。伝搬モデル：NTIA/ITS Irregular Terrain Model（米国政府著作物）、ITU-R P.452、P.617、P.453、NBS TN101。海岸線：Natural Earth。スポット：DX クラスター、Reverse Beacon Network、DM4X、PSKReporter。コールサインデータベース：CALL3.TXT / MMMonVHF、G7VRD ロケーター API。GRAVES データ：PE1ITR と YA-MS プロジェクト。

Windows 7 と Windows 8 でのテストに協力してくれた **I5MZY Massimo Zannoni** に感謝します。

## ライセンス
LIVETROPOVHF は **GNU General Public License v3.0**（[LICENSE](LICENSE)）のフリーソフトウェアです：使用、研究、共有、改変ができます。配布する改変版は、ソースコードとともに GPL-3.0 のままでなければなりません。無保証です。

サードパーティーのコンポーネント（すべて GPL-3.0 と互換）：Avalonia（MIT）、MQTTnet（MIT）、Microsoft.Data.Sqlite と System.Text.Json（MIT）、SQLite（パブリックドメイン）、NTIA/ITS のコードからの ITM 移植（米国政府著作物）。データは実行時に各提供元からダウンロードされ、ここで再配布されることはありません（ITU-R データ、Copernicus DEM、GFS、ERA5、地図、スポットネットワークはそれぞれの条件に従います）。

---
*アマチュア無線用のソフトウェアです。予報は目安であり、保証ではありません。*
