<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – E층이 관여하는 VHF 전파 모드 분석: 스포라딕 E(다중 홉 및 대륙간 포함), FAI, meteor scatter(YA-MS 프로그램 내장), 오로라 전파.
제작: Costantino Cerrotta IC8TEM. .NET 8 + Avalonia, YA-MS와 같은 모양.
AppData에는 데이터가 없습니다: 모든 것이 프로그램 옆의 `data` 폴더에 저장됩니다.

## 배포판과 업데이트

| 시스템 | 패키지 (Releases 페이지) | 자동 업데이트 |
|---|---|---|
| Windows 10 및 11: 64비트, 32비트, ARM64 (Snapdragon) | `-win-x64-setup.exe`, `-win-x86-`, `-win-arm64-` 또는 포터블 zip | 예 |
| Windows 7 SP1, 8 및 8.1 (64 및 32비트, .NET 6) | `-win7-x64-setup.exe`, `-win7-x86-` 또는 포터블 zip `-win7-...` | 예 |
| Mac Apple Silicon 및 Intel | `-osx-arm64.dmg`, `-osx-x64.dmg` 또는 `-app.zip` | 예 |
| 모든 Linux x86_64 및 aarch64 | `.AppImage` 또는 `-linux-x64-portatile.tar.gz`, `-linux-arm64-portatile.tar.gz` | 예 |
| Raspberry Pi OS 64 및 32비트, Linux armv7l | `-linux-arm64-`, `-linux-arm-`, `-linux-armv7l-portatile.tar.gz` | 예 |
| Alpine Linux (musl) x86_64 및 aarch64 | `-alpine-x64-portatile.tar.gz`, `-alpine-arm64-portatile.tar.gz` | 예 |
| Debian, Ubuntu, Mint, Raspberry Pi OS | `_amd64.deb`, `_arm64.deb`, `_armhf.deb` | **아니요**: 새 `.deb` 설치 |
| Fedora, openSUSE | `.x86_64.rpm`, `.aarch64.rpm`, `.armv7hl.rpm` | **아니요**: 새 `.rpm` 설치 |
| Arch, Manjaro, EndeavourOS, Arch Linux ARM | `-x86_64.pkg.tar.zst`, `-aarch64.pkg.tar.zst` | **아니요**: 새 패키지 설치 |
| Slackware x86_64 및 ARM64 | `-x86_64-1_ic8tem.txz`, `-aarch64-1_ic8tem.txz` | **아니요**: 새 패키지로 `upgradepkg` |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**실험적, 테스트되지 않음**) | 예, 프로그램이 실행되는 경우 |

자동·무음 업데이트는 **시스템 패키지 관리자의 패키지를 제외한**(`.deb`, `.rpm`, Arch, Slackware) 모든 패키지에서 작동합니다: 이 경우 프로그램이 새 버전을 알려 주며, 처음과 마찬가지로 새 패키지로 설치하면 됩니다.
Linux i686(32비트 PC)과 OpenBSD용 버전은 없습니다. 해당 시스템용 .NET이 존재하지 않기 때문입니다.

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| 탭 | 내용 |
|---|---|
| SPORADIC-E | 방위 등거리 지도(단일 홉 또는 최대 거리) 또는 직사각형 지도, 양쪽 국의 첫 홉이 표시된 스팟, Maidenhead 그리드 위의 Es 구름, IK3XTV의 홉 표, 144 MHz 규칙 |
| BENCHMARK Es | ADIF 로그 전체(다른 국의 로그도 가능): 일별·시간별 QSO, 섹터별 스킵, foEs, 다중 홉 확인, 구름의 이동 |
| IONOSONDES | GIRO 이오노존데의 실시간 foEs, foF2, MUF(D)(15분마다), 24시간 차트, 1000-2400 km에서의 스포라딕 E MUF와 열리는 밴드, 스팟에서 도출한 foEs와의 비교 |
| Es CLOUDS OVER TIME | 1-4° 셀 위의 Es 구름을 단계별(5-15분)로 표시, Chartier 2022 방법에 의한 최소 foEs와 NmE, 세션 스팟·ADIF 로그·CSV 스팟 기반 |
| 50 MHz 다중 홉 체인 | SPORADIC-E 안의 Multi-hop precursors: MUF가 50 MHz 부근인 처음과 마지막 짧은 홉 및 중간 홉(IC8TEM의 조건), 내 QTH에서 시작하는 체인, 전 세계의 회랑과 «구름 찾기»(국이 있는 곳만), 자기 신호의 투영(분홍색 점), 상단 경고, CSV 스팟으로 50 MHz BENCHMARK에서 확인; 약 4700 km까지의 동일 이중 홉(«2 =» 홉, ITU-R P.534-6) |
| FAI | 두 국 사이의 산란점 산란 궤적과 등반사 곡선(IGRF-14) |
| METEOR SCATTER | 완전한 YA-MS(최신 버전) |
| AURORA | OVATION 오벌, Kp, 태양풍(NOAA SWPC), 오로라 산란 궤적과 등반사 곡선, 계산이 포함된 <AU>/<AUR> 스팟 |
| DATA COLLECTION | 텔넷 세션 3개(원하는 클러스터, RBN, PSKReporter가 포함된 DM4X 클러스터), PSKReporter MQTT, WSJT-X UDP, 수집된 스팟, CALL3 아카이브 |
| SETTINGS | 일반 옵션(국, 언어, 색상, 글꼴, 대륙, 시간, 업데이트)과 탭 간 스팟 분류, 필터 및 한 줄 테스트 |
| ADIF LOG | 교신 및 확인된 그리드, 28 MHz 이상 밴드별 |
| SOURCES | 프로그램이 인용하는 출처 |
| SUMMARY OF CALCULATION CHOICES / USER MANUAL / TECHNICAL REPORT | 공식과 계산 방식 선택, 상세 사용자 매뉴얼, 선택에 관한 기술 보고서(Word로 내보내기 가능) |
| HOP TABLE | 50 MHz에서 500 ~ 12000 km(100 km 간격)에 필요한 홉 수, 각 홉의 foEs와 출처(Word로 내보내기 가능) |

주요 출처: G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011);
https://qsl.net/ic8fax/page4.html; F. Egano IK3XTV의 Es 홉 표.

## 빌드
설치 파일은 `release` 브랜치가 업데이트될 때마다 GitHub Actions(`.github/workflows/build.yml`)로 만들어집니다
(버전은 `VERSION` 파일에서). `main`에 push할 때마다: Linux에서 빌드 확인, 로그는 `ci-log` 브랜치에,
탭 스크린샷은 `ci-screenshots` 브랜치에 저장됩니다.
로컬에서는: `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`; Linux 패키지는 `installer/make-deb.sh`, `make-rpm.sh`, `make-arch.sh`, `make-txz.sh`, `make-appimage.sh`로 만듭니다.
Word 문서: `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`.

## 감사의 말
50 MHz 스포라딕 E 개발에 도움을 주신 분들: Johan IW2DNI, Fabio IZ7NLJ.

## 라이선스
E-LAYER ANALYZER는 자유 소프트웨어입니다: 프로그램에 포함된 YA-MS와 마찬가지로 GNU General Public License 버전 3([COPYING](COPYING))의 조건에 따라 재배포하고 수정할 수 있습니다. 어떠한 보증도 없이 배포됩니다. 외부 출처의 데이터는 각 기관의 소유로 남으며 해당 기관의 조건이 적용됩니다(예: GIRO 이오노존데 데이터, CC BY-NC-SA 4.0, 비상업적 용도만 허용). 목록은 SOURCES 탭에 있습니다.

### 라이선스 점검 (23/11/2026)
- **코드**: GNU GPL-3.0; `COPYING`은 Free Software Foundation의 공식 원문을 변경 없이 담고 있으며, GitHub가 라이선스를 인식합니다.
- **포함된 라이브러리**: Avalonia 11.2.3 (MIT), Inter 글꼴 (SIL Open Font License 1.1), .NET 런타임 (MIT): 모두 GPL-3.0과 호환됩니다.
- **패키지에 포함된 데이터**: IGRF-14 계수(IAGA, NOAA NCEI가 저작권 대상이 아닌 정부 자료로 배포); JTDX `call3.txt`(호출부호 → 로케이터 아카이브, 출처 [21]).
- **프로그램 실행 중 다운로드되는 데이터**(패키지에 포함되지 않음): Natural Earth(퍼블릭 도메인); NOAA SWPC(미국 정부 데이터, 퍼블릭 도메인); GIRO 이오노존데(CC BY-NC-SA 4.0, 비상업적 용도만); APRS-IS 읽기 전용, 비밀번호 없이 패킷 전송 없음; 공개 DX 클러스터, RBN 및 PSKReporter 스팟. 스팟 아카이브는 사용자의 컴퓨터에 남습니다.

## 프로젝트 후원
E-LAYER ANALYZER는 무료입니다. 유용하다고 생각하시면 커피 한 잔으로 응원해 주세요: **[Ko-fi](https://ko-fi.com/ic8tem)**.
