<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**아마추어 무선사를 위한 실시간 VHF/UHF 대류권 전파 — IC8TEM 제작**

LIVETROPOVHF는 대류권(tropo) 전파 예보와 144 MHz 이상에서 실제로 전파에 일어나고 있는 일을 하나의 지도에 보여줍니다.

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## 기능
- **예보** – Hepburn과 F5LEN의 tropo 지도를 전 세계적으로 합성; 등압선, 850 hPa 등온선과 기온 역전층(Open-Meteo).
- **실시간** – DX 클러스터(ON0DXK, RBN 스키머가 있는 DXMAPS, S50CLX), RBN과 DM4X, PSKReporter(MQTT)의 스팟, 자신의 WSJT-X / JTDX / MSHV 디코드(UDP), RR73/73에서 추정한 QSO.
- **정제된 데이터** – 144 MHz 이상만(GRAVES 143.050은 유지); meteor scatter, EME, QO-100 및 가짜 청취자는 걸러냄; 1000 km를 넘는 경로는 확인될 때까지 보류.
- **로케이터** – 항상 6자리: CALL3.TXT, 수동 입력, 계층형 파일, DM4X/RBN의 자동 수정, MMMonVHF 업데이트, 마지막 출처로 G7VRD.
- **자체 예보(실험적, 1.2.0)** – GFS 연직 프로파일로 계산한 이득 지도(Bean & Dutton, Kerr), Copernicus GLO-30 지형(1.3.2 이전에는 SRTM1) 위 두 국 사이의 신호 예측(회절, 대류권 산란, 덕트, ITU-R P.372 잡음), 선택적 이득 등고선, 등압선과 역전층 선. 1.2.3부터 Windows 7 빌드에도 포함.
- **탭(다섯 그룹)** – 지도; 예보(자체 β, Hepburn, F5LEN); GRAVES; 데이터 및 출처; 가이드. 이전 목록: 지도, Hepburn, F5LEN, 예보(실험적), GRAVES, 의심스러운 리포트(자기 학습), 데이터 수집, 출처가 포함된 기술 매뉴얼 3종.
- **포터블** – 모든 것이 프로그램 옆에 있음(LIVETROPOVHF.ini, LIVETROPOVHF.db, Dati\\): 레지스트리 없음, AppData 없음. 인터페이스는 36개 언어.

## 다운로드
최신 버전은 **[Releases](../../releases/latest)** 페이지에서 받으세요:
- **Windows 10/11**: `LIVETROPOVHF-…-windows-x64-setup.exe` (`C:\LIVETROPOVHF`에 설치, 관리자 권한 불필요) 또는 포터블 zip; x86 및 ARM64 빌드도 있음.
- **Windows 7 SP1 / 8.1**: `LIVETROPOVHF-…-windows7-x64-setup.exe` (또는 x86, 또는 포터블 zip): 네이티브 .NET Framework 4.8 빌드.
- **Linux**: `.deb`, `.rpm`, Arch `.pkg.tar.zst`, Slackware `.txz`, `AppImage`, `tar.gz`; **Raspberry Pi** 64/32비트; **Alpine**.
- **Mac**: Apple Silicon 또는 Intel용 `.dmg`.

Windows에서 소스로 빌드하려면: `build-win64.bat`를 더블클릭하세요(.NET 10 SDK가 없으면 로컬에 설치합니다).

## Windows 7 SP1 / 8.1
표준 Windows 빌드는 .NET 10을 사용하는데, 이는 Windows 7에서 시작되지 않습니다(*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*). 1.0.1의 .NET 6 패키지도 모든 Windows 7에서 시작되지는 않았습니다.
- **1.0.2**부터 **`-windows7-x64`** 및 **`-windows7-x86`** 패키지(설치 프로그램 또는 포터블 zip)는 WinForms 창을 사용하는 **.NET Framework 4.8**용으로 작성된 별도의 프로그램입니다(소스의 `Win7` 폴더). 엔진, 지도, GRAVES 보기는 표준 빌드와 같은 코드이며, 창과 그리기(GDI+)는 새로 작성되었습니다. 같은 탭, 같은 36개 언어.
- **Microsoft .NET Framework 4.8**이 필요합니다(Windows 10/11에 포함, Windows 7 SP1 및 8.1용은 무료 다운로드): 없으면 설치 프로그램이 확인하고 Microsoft 다운로드 페이지를 엽니다.
- Windows 7에서 빠진 기능: 지도 축의 OCR 판독과 수동 보정 도구(Hepburn과 F5LEN 영역은 출고 시 범위가 정해져 있으므로 실제로는 달라지는 것이 없음).
- Windows 7에 1.0.0 또는 1.0.1을 설치했다면 `windows7` 설치 프로그램을 직접 다운로드하여 이전 버전 위에 설치하세요. 설정과 데이터는 유지되며, 그 후부터는 업데이트가 자동입니다. 자세한 내용: [위키 – Windows 7 e 8.1](../../wiki/Windows-7-e-8.1).

## 자동 업데이트
프로그램은 30분마다 최신 Release를 확인하고, 더 새로우면 해당 플랫폼용 포터블 패키지를 다운로드하여 자신의 파일을 조용히 교체합니다. 새 버전은 다음 실행 시 시작됩니다. 설정, 아카이브, `Dati\`, `CALL3.TXT`는 절대 건드리지 않습니다.

## 문서
- [위키](../../wiki) – 빠른 시작, 제외 기준, 지도 색상.
- [CHANGELOG.md](CHANGELOG.md) – 버전 기록.
- 프로그램 내: *Funzionamento*, *Costruzione della mappa*, *Come si forma la tropo* 탭(이탈리아어, Word로 내보내기 가능).

## 크레딧
Tropo 지도: W. R. Hepburn (DX Info Centre), F5LEN. 기상: NOAA GFS (NOMADS) 및 Open-Meteo; 전파 기후는 Open-Meteo를 통한 ECMWF ERA5(Copernicus Climate Change Service, CC BY 4.0). 지형: Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 및 © Airbus Defence and Space GmbH 2014–2018, 유럽연합과 ESA가 COPERNICUS에 따라 제공). 전파 모델: NTIA/ITS Irregular Terrain Model (미국 정부 저작물), ITU-R P.452, P.617, P.453, NBS TN101. 해안선: Natural Earth. 스팟: DX 클러스터, Reverse Beacon Network, DM4X, PSKReporter. 호출부호 데이터베이스: CALL3.TXT / MMMonVHF, G7VRD 로케이터 API. GRAVES 데이터: PE1ITR 및 YA-MS 프로젝트.

Windows 7과 Windows 8에서 테스트해 주신 **I5MZY Massimo Zannoni**님께 감사드립니다.

## 라이선스
LIVETROPOVHF는 **GNU General Public License v3.0**([LICENSE](LICENSE)) 기반의 자유 소프트웨어입니다: 사용, 연구, 공유, 수정할 수 있으며, 배포하는 수정 버전은 소스 코드와 함께 GPL-3.0으로 유지되어야 합니다. 보증 없음.

서드파티 구성 요소(모두 GPL-3.0 호환): Avalonia (MIT), MQTTnet (MIT), Microsoft.Data.Sqlite 및 System.Text.Json (MIT), SQLite (퍼블릭 도메인), NTIA/ITS 코드에서 이식한 ITM (미국 정부 저작물). 데이터는 실행 시 각 제공처에서 다운로드되며 여기서 재배포되지 않습니다(ITU-R 데이터, Copernicus DEM, GFS, ERA5, 지도와 스팟 네트워크는 각자의 조건을 따름).

---
*아마추어 무선용 소프트웨어입니다. 예보는 참고 사항이며 보장이 아닙니다.*
