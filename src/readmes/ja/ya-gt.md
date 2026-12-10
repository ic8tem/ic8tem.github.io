<!-- src: 66179f479ff2 -->
# YA-GT

![YA-GT](assets/screenshot-linux.jpg)

YA-GT は、あなたのコールサインを誰が受信しているか、あなたが誰を受信しているかを世界地図上に表示します。各局には **見やすい SNR の吹き出し** が付き、LoTW、QLog、その他の局ログの QSO、UDP のデコード、グレイライン、KC2G の伝搬情報、NOAA のオーロラもあわせて表示します。**すべての機能は地図のレイヤー** で、オン・オフを切り替えられます。

インターフェースは **37 言語**（IC8TEM のすべてのプログラムと同じ）：初回起動時はシステムの言語、その後は *設定 > 言語* で選べます。

作者 **Costantino Cerrotta • IC8TEM** — ccerrotta@gmail.com · ic8tem@gmail.com · [qrz.com/db/ic8tem](https://www.qrz.com/db/ic8tem) · [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)

- **開始ウィンドウ**：コールサインと 6 文字のロケーター（正距方位図の中心、各スポットの距離と方位）。
- **地図**：メルカトル図法、または自局ロケーターを中心とする正距方位図法。ホイールでズーム、ドラッグで移動、ダブルクリックで全体表示。吹き出しにマウスを乗せると詳細を表示。**データ更新** ドロップダウン：1、3、5、10、15、30 分。
- **レイヤー**：自局を受信した局（矩形の SNR 吹き出し、青枠）· 自局が受信した局（紫枠）· 自局の UDP デコード（楕円の思考吹き出し、別の形）· 大圏パス · Maidenhead グリッド · グレイライン · KC2G MUF/foF2 · NOAA オーロラ（OVATION）· LoTW のグリッド · QLog とその他のログからの QSO。
- **情報源**：PSKReporter MQTT（および直近 1 時間の HTTP 履歴）、Reverse Beacon Network（ポート 7000/7001）、DM4X telnet クラスター `dm4x.ddns.net:8500`、スキマーネットワークを切り替えられる 2 つ目の telnet クラスター DXMAPS `dxmaps.com:7300`、1 つまたは複数の `host:port` 宛ての **双方向 UDP リレー** 付き WSJT-X UDP プロトコル：パケットはそのまま通過し（ログ済み QSO も含むので QLog 自身が QSO を記録）、返信はデジタルモードのソフトに戻ります。
- **局の位置**：同梱の約 18 MB の **CALL3.TXT**（LIVETROPOVHF と MSHV-IC8TEM のロケーターデータベースを統合）、1 つの共通ファイルで、ウェブからの修正はここに書き込まれます。自動検索（G7VRD）は 6 時間ごと。最後の手段として cty.dat の国の位置。
- **LoTW**（LoTW Grid Map v2 から）：オレンジ = 交信済み、緑 = LoTW で確認済み、青 = QSL のみ、灰色 = 80、40、30、20、17、15、12、10 m の **それぞれで** 確認済み（60 m は除く）。グループは全バンド、HF 80-10 m、VHF、UHF、および各バンド。パスワードは保存しません。
- **QLog**：`qlog.db`（テーブル `contacts`）のコピーを読み込み、QLog のファイルは決して変更しません。
- **UDP チェック**：WSJT-X、JTDX、MSHV、MadModem、Aurora、N1MM Logger+、CQRLOG、QLog の UDP 設定を読み込み、要求に応じて修正します（それらが閉じているときだけ、バックアップを取ってから）。起動時にも行います。
- **その他の局ログ**：ADIF/ADX（WSJT-X、JTDX、MSHV、Logger32…）、Cabrillo、SQLite（Log4OM 2/1、N1MM Logger+、KLog、MacLoggerDX）、Windows の Access（DXKeeper、ACLog、Swisslog、HRD）、MySQL/MariaDB（CQRLOG、HRD）、Wavelog/Cloudlog と QRZ Logbook の API。他のプログラムのファイルは決して変更しません：データベースはコピーから読み込みます。
- **伝搬（実験的）タブ**：吹き出しをクリック（またはロケーターを入力）すると、その局への **VOACAP** 予報を表示します。VE3NEA の DVOACAP（MIT）の C# 移植を使い、そのテストケースで検証済み。24 UTC 時間 × 160-10 m バンド（色 = 信頼度、数値 = 2500 Hz での SNR 中央値）、回線 MUF、時間ごとの最適バンド。ショートパスまたはロングパス、送信側または受信側、必要 SNR 付きのモード、出力、ローカルノイズ。KC2G からの日ごとの eSSN（予備として NOAA の予測 SSN または手動）と NOAA Kp。**予報と受信実績の比較**：直近 1 時間のスポットで現在前後の時間を補正。アンテナは既製モデル（ダイポール、逆 V、λ/4 と 5/8 λ のバーチカル、相互インピーダンスによる電流計算付きの 2～6 エレ八木、Moxon、クワッド、デルタループ）から選び、選んだ大地の上に置くか、VOACAP アンテナファイル（タイプ 11、13、14）、バンドごとに 1 本のアンテナ、または **実際の地形上**（その局方向の Copernicus GLO-30 プロファイルで YA-NEC の HFTA 風計算）。**voacapl 用エクスポート**（`voacapx.dat`）と VOACAP for Windows（`.voa`）、自局アンテナはタイプ 14 ファイル（`ya-gt.ant`）として。月間中央値モデル：Es、散乱、オーロラ、TEP、グレイラインによる強化、現在の磁気嵐は含みません。
- **自動更新**：GitHub から 3 分ごと（署名付きパッケージ。YA-GT.ini、CALL3.TXT、Dati には決して手を触れません）。
- **インストール**：Windows 10/11 のセットアップまたはポータブル zip；Linux x86_64/aarch64 の tar.gz または Flatpak バンドル（`flatpak install --user ./YA-GT-…-linux-x86_64.flatpak`）；Mac（macOS 14 以降、Apple Silicon または Intel）の dmg/zip または Homebrew `brew install --cask ic8tem/tap/ya-gt`；.NET Framework 4.8 用の Windows 7 SP1/8.1 パッケージ。すべてのデータはプログラムの隣に保存され、AppData には何も置きません。

クレジットは上記のとおりです。
