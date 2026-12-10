<!-- src: 66179f479ff2 -->
# YA-GT

![YA-GT](assets/screenshot-linux.jpg)

YA-GT는 누가 내 호출부호를 듣고 내가 누구를 듣는지를 세계 지도 위에 보여주며, 각 국마다 **잘 보이는 SNR 말풍선**을 표시합니다. 여기에 LoTW, QLog 및 기타 국 로그의 QSO, UDP 디코드, 그레이라인, KC2G 전파 예보, NOAA 오로라도 함께 표시됩니다. **모든 기능은 켜고 끌 수 있는 지도 레이어입니다**.

인터페이스는 **37개 언어**(모든 IC8TEM 프로그램과 동일): 처음 시작할 때는 시스템 언어이며, 이후 *Settings > Language*에서 선택합니다.

제작: **Costantino Cerrotta • IC8TEM** — ccerrotta@gmail.com · ic8tem@gmail.com · [qrz.com/db/ic8tem](https://www.qrz.com/db/ic8tem) · [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)

- **시작 창**: 호출부호와 6자리 로케이터(방위 등거리 지도의 중심, 각 스팟의 거리와 방위).
- **지도**: 메르카토르 또는 내 로케이터를 중심으로 한 방위 등거리 도법; 휠로 확대/축소, 드래그로 이동, 더블클릭으로 전체 보기; 말풍선 위에 마우스를 올리면 상세 정보. **데이터 새로고침** 드롭다운: 1, 3, 5, 10, 15 또는 30분.
- **레이어**: 나를 들은 국(직사각형 SNR 말풍선, 파란 테두리) · 내가 들은 국(보라색 테두리) · 내 UDP 디코드(타원형 생각 말풍선, 다른 모양) · 대권 경로 · Maidenhead 그리드 · 그레이라인 · KC2G MUF/foF2 · NOAA 오로라(OVATION) · LoTW 그리드 · QLog 및 기타 로그의 QSO.
- **출처**: PSKReporter MQTT(최근 1시간 HTTP 기록 포함), Reverse Beacon Network(포트 7000/7001), DM4X 텔넷 클러스터 `dm4x.ddns.net:8500`, 스키머 네트워크를 전환할 수 있는 두 번째 텔넷 클러스터 DXMAPS `dxmaps.com:7300`, 하나 이상의 `host:port` 대상으로 보내는 **양방향 UDP 릴레이**를 갖춘 WSJT-X UDP 프로토콜: 패킷은 변경 없이 전달되며(기록된 QSO 포함, 따라서 QSO는 QLog가 직접 기록) 응답은 디지털 모드 프로그램으로 되돌아갑니다.
- **국 위치**: 함께 제공되는 약 18 MB의 **CALL3.TXT**(LIVETROPOVHF와 MSHV-IC8TEM 로케이터 데이터베이스를 병합), 하나의 범용 파일; 웹에서 얻은 수정 사항이 여기에 기록됨; 6시간마다 자동 조회(G7VRD); 최후 수단으로 cty.dat의 국가 위치.
- **LoTW**(LoTW Grid Map v2에서): 주황 = 교신함, 초록 = LoTW 확인, 파랑 = QSL만, 회색 = 80, 40, 30, 20, 17, 15, 12, 10 m **각각에서** 확인됨(60 m 제외); 그룹: All, HF 80-10 m, VHF, UHF 및 개별 밴드. 비밀번호는 절대 저장되지 않습니다.
- **QLog**: `qlog.db`(테이블 `contacts`)의 사본을 읽으며, QLog의 파일은 절대 수정하지 않습니다.
- **UDP 점검**: WSJT-X, JTDX, MSHV, MadModem, Aurora, N1MM Logger+, CQRLOG, QLog의 UDP 설정을 읽고, 요청 시 수정합니다(해당 프로그램이 닫혀 있을 때만, 백업 사본을 만든 후); 시작할 때도 수행.
- **기타 국 로그**: ADIF/ADX (WSJT-X, JTDX, MSHV, Logger32…), Cabrillo, SQLite (Log4OM 2/1, N1MM Logger+, KLog, MacLoggerDX), Windows의 Access (DXKeeper, ACLog, Swisslog, HRD), MySQL/MariaDB (CQRLOG, HRD), Wavelog/Cloudlog 및 QRZ Logbook API. 다른 프로그램의 파일은 절대 수정하지 않습니다: 데이터베이스는 사본에서 읽습니다.
- **전파 예측(실험적) 탭**: 말풍선을 클릭하거나 로케이터를 입력하면 해당 국까지의 **VOACAP** 예보를 보여주며, VE3NEA의 DVOACAP(MIT)를 C#으로 이식한 것을 사용하고 그 테스트 케이스로 검증했습니다. 24 UTC 시간 × 160-10 m 밴드(색상 = 신뢰도, 숫자 = 2500 Hz 대역의 중앙값 SNR), 회선 MUF, 시간별 최적 밴드; 단경로 또는 장경로, 내가 송신 또는 내가 수신, 필요 SNR을 갖춘 모드, 출력, 로컬 잡음; KC2G의 일일 eSSN(대체 수단으로 NOAA 예측 SSN 또는 수동 입력)과 NOAA Kp; **예보 vs 수신**: 최근 1시간 스팟으로 현재 전후 시간대를 보정; 기성 모델에서 고른 내 안테나(다이폴, 인버티드 V, λ/4 및 5/8 λ 버티컬, 상호 임피던스 전류를 계산한 2-6 엘리먼트 Yagi, Moxon, 쿼드, 델타 루프)를 선택한 대지 위에, VOACAP 안테나 파일(타입 11, 13, 14), 밴드별 안테나 하나, 또는 **실제 지형 위에서**(상대 국 방향의 Copernicus GLO-30 프로파일에 대한 YA-NEC의 HFTA 방식 계산); **voacapl용 내보내기**(`voacapx.dat`)와 VOACAP for Windows(`.voa`), 내 안테나는 타입 14 파일(`ya-gt.ant`)로. 월간 중앙값 모델: Es, 산란, 오로라, TEP, 그레이라인 증강, 현재의 자기 폭풍은 반영하지 않음.
- **자동 업데이트**: 3분마다 GitHub에서(서명된 패키지; YA-GT.ini, CALL3.TXT, Dati는 절대 건드리지 않음).
- **설치**: Windows 10/11 설치 프로그램 또는 포터블 zip; Linux x86_64/aarch64 tar.gz 또는 Flatpak 번들(`flatpak install --user ./YA-GT-…-linux-x86_64.flatpak`); Mac(macOS 14+, Apple Silicon 또는 Intel) dmg/zip 또는 Homebrew `brew install --cask ic8tem/tap/ya-gt`; .NET Framework 4.8용 Windows 7 SP1/8.1 패키지. 모든 데이터는 프로그램 옆에 저장되며, AppData에는 아무것도 없습니다.

크레딧은 위에 나열한 대로입니다.
