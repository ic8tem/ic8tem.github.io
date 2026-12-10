<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

인터넷을 통한 HF 무선기 원격 제어: AES-256 암호화 양방향 오디오(0.3.6부터 Opus, 이전 버전과 브라우저에서는 8 kHz PCM), Hamlib 또는 TCI를 이용한 CAT 제어(TCI로 무선기 오디오도 전송, 사운드카드나 케이블 불필요), PTT(CAT, RTS, DTR, VOX, TCI), SSB용 WAV 메시지와 CW용 텍스트 매크로를 갖춘 키어, CW 워터폴과 디코더, 스플릿이 가능한 VFO B, 송신 출력, 휴대폰·태블릿·PC의 브라우저에서 아무것도 설치하지 않고 접속(0.3.1부터), SWR 보호(경고 및 송신 잠금), 최대 송신 시간, 무선기 앞에 있는 사람에게 우선권, 수신 전용 클라이언트, 무선기 컨트롤(NR, NB, Notch, ATT, 프리앰프, AGC, 컴프레서, 스켈치, ALC), 밴드, 스텝과 메모리, 무선기의 팬어댑터(Icom은 CI-V, SDR은 TCI), 서버 사운드카드 음소거. 클라이언트에서는: 로컬 rigctld와 가상 오디오 케이블을 이용한 디지털 프로그램(WSJT-X, JTDX, fldigi…), 시리얼 포트에 연결한 PTT 풋스위치와 기계식 CW 전건, 이앰빅 키어를 갖춘 USB 및 MIDI CW 키(VBand, Vail), UDP로 로깅 프로그램(GridTracker, JTAlert, Log4OM)에 보내는 QSO 로그와 ADIF 내보내기. 서버에서는: 한 사람이 운용하는 동안 여러 청취자가 동시에 접속, 그리고 wfview처럼 USB 케이블 없이 네트워크에 연결된 Icom 무선기(IC-7610, IC-9700, IC-705…)(0.3.6부터). 0.3.9부터: DeepCW 신경망을 이용한 CW 디코딩(잡음 아래에서도, 자동 미세 동조 포함), 대비와 팔레트를 갖춘 SkyRoof 스타일 CW 워터폴(VE3NEA), RAM 사용 감소, 라우터 검색에 CPU를 낭비하지 않음. 0.3.8부터: MQTT 브로커와의 암호화(TLS) 연결, 세션마다 임시 키, 코드 시도 횟수에 대한 전체 제한. 0.3.7부터: 음성과 CW용 신경망 잡음 제거(HamNoise), PTT 옆 버튼으로 켜는 VOX, 음성 스켈치, 운용자와 청취자 간 메모, QSO 녹음, PCP를 이용한 IPv6 직접 연결, 창 없는 서버(헤드리스 Raspberry Pi, systemd 서비스), 로깅 프로그램용 WinKeyer 에뮬레이션. UPnP로 포트를 열고 외부에서 확인하며, 가능하면 역방향 연결과 UDP 오디오를 사용합니다.

두 PC 모두에 쓰는 하나의 프로그램: **서버**(무선기가 연결된 쪽)와 **클라이언트**(운용자 쪽). 역할은 처음 실행할 때 선택하며 서로 바꿀 수 있습니다.

버전: Windows 10/11 64비트·32비트 및 ARM, Windows 7 SP1, 8 및 8.1(64비트·32비트), Linux(Debian 및 파생판, Fedora, openSUSE, Arch, Slackware, Alpine, 모든 배포판용 AppImage), Raspberry Pi 64비트·32비트, macOS Apple Silicon 및 Intel.

## 다운로드

파일은 **Releases** 페이지에 있습니다. 각 릴리스 맨 위에는 모든 패키지로 바로 가는 링크가 있는 «내 시스템용 버전 다운로드» 표가 있습니다.

| 배포판 | 다운로드할 파일 | 자동 업데이트 | 참고 |
|---|---|---|---|
| **Windows 64비트** | `IP-TRX-CTRL-…-win-x64-setup.exe` (포터블: `…-win-x64-portatile.zip`) | 예 | Hamlib 포함; 설치 프로그램이 디지털 프로그램용 VB-CABLE 가상 오디오 케이블도 제공 |
| **Windows 32비트** | `IP-TRX-CTRL-…-win-x86-setup.exe` (포터블: `…-win-x86-portatile.zip`) | 예 | Hamlib 포함 |
| **Windows 7 SP1, 8, 8.1** (64비트·32비트) | `IP-TRX-CTRL-…-win7-x64-setup.exe` 또는 `…-win7-x86-setup.exe` (포터블: `…-win7-x64-portatile.zip`, `…-win7-x86-portatile.zip`) | 예 | 0.3.5부터, .NET 6 사용(이 Windows 버전들에서 실행되는 마지막 버전); Hamlib 포함. `-win-` 패키지는 Windows 10 또는 11이 필요 |
| **Windows ARM** (Snapdragon) | `IP-TRX-CTRL-…-win-arm64-setup.exe` (포터블: `…-win-arm64-portatile.zip`) | 예 | Hamlib 포함(x64 rigctld, Windows 11 에뮬레이션으로 실행) |
| **Debian, Ubuntu, Mint** (x86_64) | `ip-trx-ctrl_…_amd64.deb` | 아니요, 알림만 | `sudo apt install ./<file>.deb`로 Hamlib도 설치됨 |
| **Fedora, openSUSE, RHEL** | `ip-trx-ctrl-….x86_64.rpm` (또는 `.aarch64.rpm`, `.armv7hl.rpm`) | 아니요, 알림만 | `sudo dnf install ./<file>.rpm` 또는 `sudo zypper install ./<file>.rpm`; Hamlib 권장(`hamlib`) |
| **Arch, Manjaro, EndeavourOS, Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst` (또는 `-aarch64`) | 아니요, 알림만 | `sudo pacman -U ./<file>.pkg.tar.zst`로 Hamlib도 설치됨 |
| **Slackware** (x86_64 및 ARM64) | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz` (또는 `-aarch64-`) | 아니요, 알림만 | root로 `installpkg <file>.txz` (이후 버전: `upgradepkg`); Hamlib은 SlackBuilds에서 |
| **모든 Linux** (x86_64 및 ARM64) | `IP-TRX-CTRL-…-x86_64.AppImage` (또는 `-aarch64`) | 예 | 단일 파일: 실행 권한을 주고 실행; Hamlib과 ALSA는 시스템에서 |
| **Linux x86_64 포터블** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | 예 | 압축을 풀고 실행; Hamlib은 패키지 관리자에서 |
| **Linux i686** (32비트) | — | — | 제공되지 않음: 프로그램의 기반인 .NET 8은 PC용 32비트 Linux를 지원하지 않음 |
| **Alpine Linux** (musl, x86_64 및 ARM64) | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz` (또는 `-linux-musl-arm64-`) | 예 | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi (ARM)** | `ip-trx-ctrl_…_arm64.deb` (Raspberry Pi OS 64비트) 또는 `…_armhf.deb` (32비트) | 아니요, 알림만 | `sudo apt install ./<file>.deb`로 Hamlib도 설치됨; 자동 업데이트를 원하면 포터블 `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` 사용 |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` 또는 `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | 포터블은 예 | Hamlib은 SlackBuilds에서(`hamlib`) |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`, `ip-trx-ctrl-….armv7hl.rpm` 또는 `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | 포터블은 예 | 32비트 ARM; Hamlib은 패키지 관리자에서 |
| **FreeBSD amd64** | — | — | 제공되지 않음: .NET 8에는 공식 FreeBSD 버전이 없음(커뮤니티 빌드만 있으며, 송신기를 제어하는 프로그램에는 적합하지 않음) |
| **macOS** | `…-osx-arm64.dmg` (Apple Silicon) 또는 `…-osx-x64.dmg` (Intel); 앱만: `…-app.zip` | 예, 앱이 응용 프로그램 폴더나 쓰기 가능한 다른 폴더에 있는 경우 | Hamlib은 `brew install hamlib`; 처음 실행할 때 앱을 오른쪽 클릭 › 열기 |

### 패키지 관리자로 설치

**macOS — Homebrew** (Apple Silicon 및 Intel, [ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)):

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget**: `winget install ic8tem.IP-TRX-CTRL` (x64, x86 및 ARM64), Microsoft가 패키지를 승인하는 대로 사용 가능([요청](https://github.com/microsoft/winget-pkgs/pull/494933)).

## 자동 업데이트

**0.3.2**부터 프로그램이 스스로 업데이트합니다. 시작할 때와 그 후 6시간마다 이곳 GitHub에 게시된 최신 버전을 확인하고, 더 새로우면 해당 PC용 패키지를 다운로드하여 크기와 SHA-256 지문을 확인한 뒤 새 버전으로 다시 시작합니다. 이 작업은 **세션이 진행 중이 아니고 아무것도 송신하지 않을 때만** 이루어집니다: 세션이 열려 있으면 새 버전은 기다렸다가 세션이 끝나는 즉시 설치됩니다. 켜 둔 서버는 같은 설정으로 스스로 업데이트하고 다시 시작합니다. 설정, 키, 페어링, 로그는 건드리지 않습니다.

스스로 업데이트되는 것: Windows 설치 프로그램과 포터블 zip, 포터블 tar.gz 아카이브(Linux, Raspberry Pi, Alpine), AppImage, Mac의 IP-TRX-CTRL.app(응용 프로그램 폴더나 사용자가 쓸 수 있는 다른 폴더로 옮긴 경우).

시스템 패키지 관리자의 패키지는 스스로 업데이트되지 **않습니다**: **.deb**(Debian, Ubuntu, Mint, Raspberry Pi OS), **.rpm**(Fedora, openSUSE), **Arch** 및 **Slackware**. 이 패키지들은 root가 `/opt`에 설치하며 패키지 관리자에 속합니다: 프로그램은 새 버전 알림만 표시하고, 설치는 처음과 같은 명령으로 직접 합니다. 자동 업데이트를 원하면 AppImage나 포터블 tar.gz를 사용하세요.

**설정 › 메인 창**(«자동 업데이트» 확인란)에서 끌 수 있습니다: 알림은 «지금 업데이트» 버튼과 함께 계속 표시됩니다. 0.3.0과 0.3.1은 스스로 업데이트되지 않습니다: 0.3.2를 한 번 직접 설치하면 이후 버전은 저절로 들어옵니다. 같은 프로토콜의 새 버전은 이전 버전과 통신합니다. 언젠가 프로토콜이 바뀌면 두 PC는 첫 확인 시(시작할 때 또는 6시간 이내) 서로 맞춰집니다.

아무것도 설치하지 않고 **브라우저**를 사용할 수도 있습니다(0.3.1부터): [docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md) 참조.

## 오류와 로그

프로그램은 오류를 `errori.log`에, 연결 로그를 `sessioni.log`에 기록하며, 데이터 폴더에 저장됩니다:

- Windows: `%APPDATA%\IP-TRX-CTRL` (Win+R을 누르고 경로를 입력한 뒤 Enter)
- Linux 및 Raspberry Pi: `~/.config/IP-TRX-CTRL`
- macOS: `~/.config/IP-TRX-CTRL`

프로그램에서: **설정 › 데이터 폴더 열기**. 문제를 보고하려면 **Issue**를 열고 `errori.log`를 첨부하세요(연결 문제라면 `sessioni.log`도). 자세한 내용은 `docs/Registri-e-risoluzione-problemi.md`에 있습니다.

문서는 `docs` 폴더에 있습니다. 서드파티 구성 요소의 라이선스 고지는 `THIRD-PARTY-NOTICES.txt`와 프로그램의 «정보 및 라이선스» 창에 있습니다.

신고된 용도: 아마추어 무선 활동.

## 호환 버전

서버와 클라이언트는 같은 프로토콜의 버전이어야 합니다:

| 버전 | 프로토콜 | 호환 대상 |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | 0.1.x만 |
| 0.2.0 – 0.2.8 | 2 | 모든 0.2.x (일부 기능은 두 PC 모두에 최소 버전 필요) |
| 0.3.0 – 0.3.9 | 3 | 0.3.x만 (10자리 번호, 고정 서버 코드, 서버에 여러 클라이언트, 송신 안전, 팬어댑터; 0.3.1부터 브라우저 접속; 0.3.2부터 자동 업데이트) |

자세한 내용과 자동 확인: [docs/Versioni-compatibili.md](docs/Versioni-compatibili.md).

## 프로젝트 후원

IP-TRX-CTRL은 무료입니다. 유용하다고 생각하시고 개발을 후원하고 싶으시면: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem).

## 라이선스

IP-TRX-CTRL은 자유 소프트웨어입니다. Copyright (C) 2026 Costantino Cerrotta IC8TEM, **GNU Affero General Public License 버전 3 이상**(AGPL-3.0-or-later, 파일 [`LICENSE`](LICENSE))으로 어떠한 보증도 없이 배포됩니다. 이는 네트워크로 사용되는 프로그램을 위한 조항이 하나 더 추가된 GPL 3입니다: 프로그램을 수정하고 그 버전을 네트워크를 통해 다른 사람이 사용하게 하는 경우(예: «브라우저 접속» 페이지) 그 사람들에게 소스 코드도 제공해야 합니다. 0.3.6부터 적용되며, 0.3.5까지의 버전은 GPL 3.0 이상으로 유지됩니다. 다른 프로젝트(예: wfview)의 GPL 3 코드는 두 라이선스를 결합할 수 있으므로 계속 사용할 수 있습니다. 서드파티 구성 요소의 라이선스는 `THIRD-PARTY-NOTICES.txt`에 있습니다.
