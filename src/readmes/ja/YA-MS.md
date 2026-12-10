<!-- src: 48edb74d944c -->
# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

**YA-MS** は、アマチュア無線の **meteor scatter**（流星散乱）交信（50～432 MHz）における流星群の効率を、リアルタイムおよび予測として計算します。輻射点の位置、使うべきホットスポット、パスが最もよく開く時間帯、そして届く信号の強さがわかります。
作者は Costantino Cerrotta IC8TEM。無料で、Windows、Linux、Raspberry Pi、Mac に対応。インターフェースは 37 言語（2026/11/27 にスロバキア語を追加）、Wiki とマニュアルは 36 言語。

![予測計算：天空図、パスマップ、ホットスポット](docs/screenshots/readme/en-1.png)

## 機能
- **予測計算**：輻射点を表示する天空図、Hot A / Hot B を示すパスマップ、アンテナのローブ、PREV ゾーンと最適なビーム方向。選んだ時刻（日付と −12～+36 時間）の効率を示すサマリー帯。
- **効率計算**：すべての流星群について 1 時間ごとに計算し、DH9GCD の式と比較。設定プリセット *慎重*（デフォルト）と *DJ5HG 方式* を用意。
- **ジオメトリとパスロス**：パスロス（McKinley、ITU-R P.843）と、慎重な値によるリンクバジェット。
- **ライブデータ**：SKiYMET 流星レーダー（Collm、Sodankylä）のフラックスと 50/144/432 MHz での推定値、GRAVES レーダー、DX クラスター・Reverse Beacon Network・PSKReporter（MQTT も）からの MS スポット収集、地図上のライブトラフィック。
- **技術資料**：比較付きの出典、計算マニュアル、すべての式を含む効率の解説。

![1 時間ごとの効率計算](docs/screenshots/readme/en-2.png)

![流星レーダーのフラックス](docs/screenshots/readme/en-3.png)

## インストール
**[Releases](https://github.com/ic8tem/YA-MS/releases/latest)** ページから：
- **Windows**：`...-windows-x64-setup.exe`（32 ビット：`...-windows-x86-setup.exe`、ARM/Snapdragon：`...-windows-arm64-setup.exe`）またはポータブル zip。
- **Linux**：`ya-ms_..._amd64.deb` または `...-linux-x64.tar.gz`。
- **Fedora、openSUSE**：`ya-ms-....x86_64.rpm` または `.aarch64.rpm` / `.armv7hl.rpm`（`sudo dnf install` / `sudo zypper install`）。
- **Arch、Manjaro、Arch Linux ARM**：`ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst`（`sudo pacman -U`）。
- **Slackware64、Slackware ARM64**：`ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz`（`installpkg`）。
- **AppImage**：`YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`。
- **Flatpak**（Linux x86_64）：`YA-MS-...-linux-x86_64.flatpak`（`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`。更新は新しいパッケージをインストール）。
- **FreeBSD amd64**（実験的、未テスト）：`YA-MS-...-freebsd-amd64-sperimentale.tar.gz`（`LEGGIMI-FREEBSD.txt` を参照）。
- **Alpine Linux**（musl）：`YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`。
- **Raspberry Pi**：`ya-ms_..._arm64.deb` / `_armhf.deb` または 64 ビット・32 ビットの tar.gz。
- **Linux ARM**（例：Slackware ARM64、armv7l ボード）：`...-linux-arm64.tar.gz` または `...-linux-armv7l.tar.gz`。
- **Mac**：`...-mac-apple-silicon.dmg` または `...-mac-intel.dmg`（または app.zip）。macOS が初回起動をブロックした場合：システム設定 > プライバシーとセキュリティ > **このまま開く**。macOS 11～13 では `...-mac-legacy-...` パッケージ（.NET 8）。
- **Homebrew を使う Mac**：`brew tap ic8tem/tap`、`brew trust --cask ic8tem/tap/ya-ms`、`brew install --cask ic8tem/tap/ya-ms`（Applications/YA-MS にインストール）。

データはプログラムの隣の `data` フォルダーに保存されます。詳しい手順は **[Wiki](https://github.com/ic8tem/YA-MS/wiki)** と `LEGGIMI.txt` にあります。

1.8.0 から YA-MS は GitHub で新しいバージョンを自動的に確認し、ワンクリックで更新します（下部の **アップデート** ボタン）。`data` フォルダーはそのまま残ります。プログラムのファイルが欠けている場合は、再ダウンロードを提案します。

## 主な出典
C. Cerrotta IC8TEM、G. Sartori IV3GTH、«METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026（Meteor scatter：大がかりな設備なしで一年中 VHF でヨーロッパ全域と交信する方法）。その他の出典はプログラム内と Wiki に記載しています。

## ビルド
インストーラーは `release` ブランチが更新されるたびに GitHub Actions（`.github/workflows/build.yml`）で作成されます（バージョンは `VERSION` ファイルから）。ローカルでは：`dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`。全言語の資料は `tools/build_documenti.sh` で再生成します。

レーダーデータはそれぞれの所有者に帰属します（ライプツィヒ大学 / IAP Kühlungsborn、Sodankylä Geophysical Observatory）。

## ライセンス
YA-MS は、PolyForm Noncommercial License 1.0.0（ファイル [LICENSE.md](LICENSE.md)。英語の本文が正本）のもと、あらゆる非商用利用（個人、アマチュア無線、学習・研究。学校、団体、公的機関による利用も含む）に無料で使えます。作者の許可なく商用利用することはできません。無保証で配布されます。1.8.27 までのバージョンは引き続き GNU GPL-3.0 です。告知とサードパーティー部分：[NOTICE.md](NOTICE.md)。

## プロジェクトを支援する
YA-MS は無料です。役に立ったと思われたら、**[Ko-fi](https://ko-fi.com/ic8tem)** でコーヒーを一杯ごちそうしてください。
