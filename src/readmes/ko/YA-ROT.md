<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT, 대륙 지도](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

방위 등거리 지도를 갖춘 안테나 로테이터 제어 프로그램, Windows(7 포함), Linux, Raspberry Pi, Mac용.
제작: Costantino Cerrotta IC8TEM, 라이선스 GPL-3.0-or-later. 첫 공개 버전 0.1.0, **실험적**.

## 기능

- **방위 등거리 지도**: 내 로케이터를 중심으로 하며 두 가지 기본 레이아웃이 있습니다: **대륙**(반경 선택 가능, 마우스 휠 확대/축소, 그리드 스퀘어)과 **전 세계**. 육지, 해안선과 국경(Natural Earth), 거리 원, 그레이라인, 태양과 달, 선택한 빔폭의 안테나 로브와 지시된 방향을 표시합니다. 한 점을 클릭하면 그 로케이터, 거리, 방위가 나오고, 더블클릭하면 안테나가 그쪽으로 돌아갑니다.
- **로테이터**: Prosistel(D 및 Combi-Track), Yaesu GS-232A/B(k3ng, ERC 및 유사 제품 포함), SPID Rot1Prog/Rot2Prog, EasyComm I/II, Hy-Gain DCU-1 / Rotor-EZ, 그리고 **rotctld**를 통한 모든 Hamlib 로테이터. 프로토콜은 Hamlib 드라이버를 바탕으로 새로 작성되었습니다.
- **회전 범위와 오버랩**: 기본 회전 범위는 드라이버의 것입니다(0–360°, 0–450°, −180…540°). rotctld를 사용할 때는 설정된 로테이터에서 읽어 옵니다. 직접 입력할 수도 있습니다(450, 500, 540°…). 오버랩이 있으면 프로그램이 가장 짧은 회전을 고르며, 로테이터가 360°를 넘어가면 **OVERLAP** 경고를 표시합니다.
- **금지 섹터**: 안테나는 절대 그 방향을 향하거나 그곳을 지나가지 않습니다. 금지 섹터가 필요한 명령은 경고와 함께 거부됩니다.
- **지형 수평선**(선택 사항, 참고용). Open-Meteo를 통해 Copernicus DEM GLO-90 고도를 사용합니다. 수평선이 막힌 방향을 가리키면 경고하지만 막지는 않습니다.
- **추적**: 달(YAEC 천체력), 태양, 위성, 전파원(YAEC 표).
  - 위성은 SGP4(SGP.NET)를 사용하며, 자동으로 업데이트되는 CelesTrak 케플러 요소와 도플러 보정된 SatNOGS 주파수를 사용합니다.
  - 앙각 로테이터가 없으면 방위각으로만 추적합니다.
- **다른 프로그램의 명령**:
  - PstRotator UDP (포트 12000)
  - N1MM Logger+ (12040)
  - Win-Test (9871)
  - AirScout (9872): 항공기 추적은 앙각 없이도 작동합니다
  - UDP를 통한 WSJT-X/JTDX/MSHV (2237)
  - 상태 파일 `wsjtx_status.txt`(WSJT-X, JTDX, NBMODES-IC8TEM)와 `mshv_status.txt`(MSHV): FT8 프로그램에서 국을 선택하면 제한이 허용하는 한 안테나가 그 국을 향해 돌아갑니다.
- **CALL3.TXT**: 호출부호 → 로케이터 조회, LIVETROPOVHF와 같은 출처에서 업데이트됩니다. 직접 입력한 항목은 맨 위에 유지됩니다.

![YA-ROT, 달 추적이 표시된 세계 지도](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## 매뉴얼

매뉴얼(이탈리아어)은 [위키](https://github.com/ic8tem/YA-ROT/wiki)에 있습니다: 설치, 첫 실행, 로테이터, 제한과 오버랩, 지도, 추적, 다른 프로그램, CALL3.TXT, 데이터와 파일.

📄 [Raspberry 가이드(PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Arduino/ESP32 가이드(PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## 빌드

[.NET 8 SDK](https://dotnet.microsoft.com/download)가 필요합니다.

- Windows 10/11: `compila.bat` (또는 처음 실행할 때 빌드하는 `avvia.bat`)
- Windows 7/8: `compila_win7.bat`
- Linux, Raspberry Pi, Mac: `./compila.sh`

모든 데이터(설정, 지도, CALL3.TXT, TLE, 수평선, 로그)는 프로그램 옆의 `Dati` 폴더에 저장되며, AppData에는 절대 저장되지 않습니다.

## 크레딧

- 로테이터 프로토콜: [Hamlib](https://github.com/Hamlib/Hamlib) (IZ7CRX의 Prosistel 드라이버, gs232a, spid, easycomm, rotorez).
- 위성: [SGP.NET](https://github.com/parzivail/SGP.NET) (MIT), [CelesTrak](https://celestrak.org), [SatNOGS DB](https://db.satnogs.org).
- 지도: [Natural Earth](https://www.naturalearthdata.com) (퍼블릭 도메인).
- 고도: Copernicus DEM GLO-90 (© DLR 및 Airbus, Copernicus에 따라 제공), [Open-Meteo](https://open-meteo.com) 경유.
- Win-Test/AirScout 메시지: DL2ALF의 [AirScout](https://github.com/dl2alf/AirScout).
- 달, 태양 및 전파원: IC8TEM의 YAEC.

## 감사의 말

- IU6PPX Cristian 및 IC8FAX Giacobbe 아이디어와 프로그램 요청에 대해.
- IK7FPV Giuseppe (Pino)와 IK7IMK Nicola: 맨 처음 테스트와 도움에 감사드립니다.
- IU5HIU Simona: Linux 테스트와 도움에 감사드립니다. 그녀 덕분에 YA-ROT에 스스로 갱신되는 시리얼 포트 목록, 첫 설정의 rotctld 호스트와 포트, 명령줄 옵션(--help, --version, --view-cfg, --force-setup), 설정을 저장할 수 없을 때의 경고, 실제 마우스 클릭을 사용하는 자동 테스트가 생겼습니다.
