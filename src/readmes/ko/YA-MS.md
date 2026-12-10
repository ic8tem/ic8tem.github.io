<!-- src: 48edb74d944c -->
# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

**YA-MS**는 아마추어 무선 **meteor scatter**(유성산란) 교신(50–432 MHz)을 위한 유성우의 효율을 실시간으로, 그리고 예보로 계산합니다: 복사점이 어디에 있는지, 어떤 핫스팟을 사용할지, 언제 경로가 가장 잘 열리는지, 신호가 얼마나 도달하는지를 알려줍니다.
제작: Costantino Cerrotta IC8TEM. 무료이며 Windows, Linux, Raspberry Pi, Mac용입니다. 인터페이스는 37개 언어(2026년 11월 27일 슬로바키아어 추가), 위키와 매뉴얼은 36개 언어로 제공됩니다.

![예보 계산: 하늘 보기, 경로 지도, 핫스팟](docs/screenshots/readme/en-1.png)

## 기능
- **예보 계산**: 복사점이 표시된 하늘 보기, Hot A / Hot B가 표시된 경로 지도, 안테나 로브, PREV 영역과 최적 방위; 선택한 시점(날짜와 −12 ~ +36시간)의 효율을 보여주는 요약 띠.
- **효율 계산**: 모든 유성우에 대해 시간별로 계산하고 DH9GCD 공식과 비교하며, 기본 설정 *Cautious*(신중, 기본값)와 *As DJ5HG*(DJ5HG 방식)를 제공합니다.
- **기하 구조와 경로 손실**: 경로 손실(McKinley, ITU-R P.843)과 신중한 값을 적용한 링크 버짓.
- **실시간 데이터**: SKiYMET 유성 레이더(Collm, Sodankylä)의 플럭스와 50/144/432 MHz에서의 추정치, GRAVES 레이더, DX 클러스터·Reverse Beacon Network·PSKReporter(MQTT 포함)에서 MS 스팟 수집, 지도 위의 실시간 트래픽.
- **기술 문서**: 비교가 포함된 출처, 계산 매뉴얼, 모든 수식을 담은 효율 설명.

![시간별 효율 계산](docs/screenshots/readme/en-2.png)

![유성 레이더 플럭스](docs/screenshots/readme/en-3.png)

## 설치
**[Releases](https://github.com/ic8tem/YA-MS/releases/latest)** 페이지에서:
- **Windows**: `...-windows-x64-setup.exe` (32비트: `...-windows-x86-setup.exe`, ARM/Snapdragon: `...-windows-arm64-setup.exe`) 또는 포터블 zip;
- **Linux**: `ya-ms_..._amd64.deb` 또는 `...-linux-x64.tar.gz`;
- **Fedora, openSUSE**: `ya-ms-....x86_64.rpm` 또는 `.aarch64.rpm` / `.armv7hl.rpm` (`sudo dnf install` / `sudo zypper install`);
- **Arch, Manjaro, Arch Linux ARM**: `ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst` (`sudo pacman -U`);
- **Slackware64, Slackware ARM64**: `ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz` (`installpkg`);
- **AppImage**: `YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`;
- **Flatpak** (Linux x86_64): `YA-MS-...-linux-x86_64.flatpak` (`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`; 업데이트는 새 패키지를 설치하면 됩니다);
- **FreeBSD amd64** (실험적, 테스트되지 않음): `YA-MS-...-freebsd-amd64-sperimentale.tar.gz` (`LEGGIMI-FREEBSD.txt` 참조);
- **Alpine Linux** (musl): `YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`;
- **Raspberry Pi**: `ya-ms_..._arm64.deb` / `_armhf.deb` 또는 64비트 및 32비트 tar.gz;
- **Linux ARM** (예: Slackware ARM64, armv7l 보드): `...-linux-arm64.tar.gz` 또는 `...-linux-armv7l.tar.gz`;
- **Mac**: `...-mac-apple-silicon.dmg` 또는 `...-mac-intel.dmg` (또는 app.zip). macOS가 첫 실행을 차단하면: 시스템 설정 > 개인정보 보호 및 보안 > **그래도 열기**. macOS 11-13에서는: `...-mac-legacy-...` 패키지(.NET 8).
- **Homebrew를 사용하는 Mac**: `brew tap ic8tem/tap`, `brew trust --cask ic8tem/tap/ya-ms`, `brew install --cask ic8tem/tap/ya-ms` (Applications/YA-MS에 설치됨);

데이터는 프로그램 옆의 `data` 폴더에 저장됩니다. 전체 설명은 `LEGGIMI.txt` 및 **[위키](https://github.com/ic8tem/YA-MS/wiki)** 에 있습니다.

1.8.0부터 YA-MS는 GitHub에서 새 버전을 스스로 확인하고 클릭 한 번으로 업데이트합니다(하단의 **Updates** 버튼). 이때 `data` 폴더는 유지되며, 프로그램 파일이 없으면 다시 다운로드하도록 제안합니다.

## 주요 출처
C. Cerrotta IC8TEM, G. Sartori IV3GTH, «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026 (Meteor scatter: 큰 장비 없이 일 년 내내 VHF로 유럽 전역과 교신하는 방법). 그 밖의 출처는 프로그램과 위키에 나와 있습니다.

## 빌드
설치 파일은 `release` 브랜치가 업데이트될 때마다 GitHub Actions(`.github/workflows/build.yml`)로 만들어집니다(버전은 `VERSION` 파일에서). 로컬에서는: `dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`. 모든 언어의 문서는 `tools/build_documenti.sh`로 다시 생성됩니다.

레이더 데이터는 각 소유 기관(University of Leipzig / IAP Kühlungsborn, Sodankylä Geophysical Observatory)에 속합니다.

## 라이선스
YA-MS는 PolyForm Noncommercial License 1.0.0(파일 [LICENSE.md](LICENSE.md), 영어 원문이 우선함)에 따라 모든 비상업적 용도(개인, 아마추어 무선, 학습 및 연구, 학교·단체·공공기관 포함)에 무료입니다. 저작자의 허가 없이 상업적으로 사용할 수 없습니다. 어떠한 보증도 없이 배포됩니다. 1.8.27까지의 버전은 GNU GPL-3.0으로 유지됩니다. 고지 사항 및 서드파티 구성 요소: [NOTICE.md](NOTICE.md).

## 프로젝트 후원
YA-MS는 무료입니다. 유용하다고 생각하시면 커피 한 잔으로 응원해 주세요: **[Ko-fi](https://ko-fi.com/ic8tem)**.
