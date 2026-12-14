<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT、大陸地図](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

正距方位図付きのアンテナローテーター制御ソフト。Windows（7 も）、Linux、Raspberry Pi、Mac に対応。
作者は Costantino Cerrotta IC8TEM、ライセンスは GPL-3.0-or-later。最初の公開バージョン 0.1.0、**実験的**。

## 機能

- **正距方位図**：自局ロケーターを中心に、2 種類の基本レイアウト：**大陸**（半径を選択可能、マウスホイールでズーム、グリッド）と **全世界**。陸地、海岸線、国境（Natural Earth）、距離円、グレイライン、太陽と月、選んだビーム幅でのアンテナのローブ、指令した方向を表示します。地点をクリックするとロケーター、距離、方位がわかり、ダブルクリックでアンテナを回します。
- **ローテーター**：Prosistel（D と Combi-Track）、Yaesu GS-232A/B（k3ng、ERC などの互換品も）、SPID Rot1Prog/Rot2Prog、EasyComm I/II、Hy-Gain DCU-1 / Rotor-EZ、および **rotctld** 経由のあらゆる Hamlib ローテーター。プロトコルは Hamlib のドライバーから書き直したものです。
- **回転範囲とオーバーラップ**：デフォルトの回転範囲はドライバーのもの（0–360°、0–450°、−180…540°）。rotctld の場合は設定されたローテーターから読み取ります。手入力も可能です（450、500、540°…）。オーバーラップがある場合、プログラムは最短の回転を選び、ローテーターが 360° を超えているときは **OVERLAP** 警告を表示します。
- **禁止セクター**：アンテナはそこへ向くことも、そこを通過することもありません。それを必要とする指令は警告とともに拒否されます。
- **地形による水平線**（オプション、参考情報のみ）。Open-Meteo 経由で Copernicus DEM GLO-90 の標高を使います。水平線が遮られている方向に向けると警告しますが、止めはしません。
- **追尾**：月（YAEC の天体暦）、太陽、衛星、電波源（YAEC の表）。
  - 衛星は SGP4（SGP.NET）を使い、CelesTrak のケプラー要素を自動更新し、SatNOGS の周波数をドップラー補正します。
  - 仰角ローテーターがない場合、追尾は方位角のみで行います。
- **他のプログラムからの指令**：
  - PstRotator UDP（ポート 12000）
  - N1MM Logger+（12040）
  - Win-Test（9871）
  - AirScout（9872）：航空機追尾は仰角なしでも動作します
  - UDP 経由の WSJT-X/JTDX/MSHV（2237）
  - ステータスファイル `wsjtx_status.txt`（WSJT-X、JTDX、NBMODES-IC8TEM）と `mshv_status.txt`（MSHV）：FT8 ソフトで局を選ぶと、制限が許す範囲でアンテナがその局の方向へ回ります。
- **CALL3.TXT**：コールサイン → ロケーターの検索。LIVETROPOVHF と同じ情報源から更新されます。手動で作成したエントリーは先頭に残ります。

![YA-ROT、月追尾中の全世界地図](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## マニュアル

マニュアル（イタリア語）は [Wiki](https://github.com/ic8tem/YA-ROT/wiki) にあります：インストール、初回起動、ローテーター、制限とオーバーラップ、地図、追尾、他のプログラム、CALL3.TXT、データとファイル。

📄 [Raspberry ガイド（PDF）](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Arduino/ESP32 ガイド（PDF）](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## ビルド

[.NET 8 SDK](https://dotnet.microsoft.com/download) が必要です。

- Windows 10/11：`compila.bat`（または初回起動時にビルドする `avvia.bat`）
- Windows 7/8：`compila_win7.bat`
- Linux、Raspberry Pi、Mac：`./compila.sh`

すべてのデータ（設定、地図、CALL3.TXT、TLE、水平線、ログ）はプログラムの隣の `Dati` フォルダーに保存され、AppData には決して置きません。

## クレジット

- ローテーターのプロトコル：[Hamlib](https://github.com/Hamlib/Hamlib)（IZ7CRX による Prosistel ドライバー、gs232a、spid、easycomm、rotorez）。
- 衛星：[SGP.NET](https://github.com/parzivail/SGP.NET)（MIT）、[CelesTrak](https://celestrak.org)、[SatNOGS DB](https://db.satnogs.org)。
- 地図：[Natural Earth](https://www.naturalearthdata.com)（パブリックドメイン）。
- 標高：[Open-Meteo](https://open-meteo.com) 経由の Copernicus DEM GLO-90（© DLR および Airbus、Copernicus のもとで提供）。
- Win-Test/AirScout のメッセージ：DL2ALF による [AirScout](https://github.com/dl2alf/AirScout)。
- 月、太陽、電波源：IC8TEM による YAEC。

## 謝辞

- IU6PPX Cristian と IC8FAX Giacobbe アイデアとプログラムの要望に.
- IK7FPV Giuseppe (Pino) と IK7IMK Nicola：最初期のテストと協力に感謝します。
- IU5HIU Simona：Linux でのテストと協力に感謝します。彼女のおかげで YA-ROT には自動更新されるシリアルポート一覧、初回設定での rotctld ホストとポート、コマンドラインオプション（--help, --version, --view-cfg, --force-setup）、設定を保存できないときの警告、実際のマウスクリックによる自動テストが加わりました。
