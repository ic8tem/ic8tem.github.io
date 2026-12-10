<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

Controle remoto de um rádio HF pela internet: áudio bidirecional com criptografia AES-256 (Opus a partir da 0.3.6, PCM de 8 kHz nas versões anteriores e no navegador), controle CAT com Hamlib ou TCI (também o áudio do rádio via TCI, sem placas de som nem cabos), PTT (CAT, RTS, DTR, VOX, TCI), keyer com mensagens WAV em SSB e macros de texto em CW, waterfall e decodificador de CW, VFO B com split, potência de TX, acesso também pelo navegador de um celular, tablet ou PC sem instalar nada (a partir da 0.3.1), proteção de ROE (aviso e bloqueio da transmissão), tempo máximo de transmissão, prioridade para quem está no rádio, clientes somente escuta, controles do rádio (NR, NB, Notch, ATT, pré-amplificador, AGC, compressor, squelch, ALC), bandas, passo e memórias, o panadapter do rádio (Icom via CI-V, SDR via TCI), silenciamento das placas de som do servidor. No cliente: programas digitais (WSJT-X, JTDX, fldigi…) com um rigctld local e cabos de áudio virtuais, pedal de PTT e manipulador CW mecânico em porta serial, manipuladores CW USB e MIDI (VBand, Vail) com keyer iâmbico, log de QSO enviado via UDP para programas de log (GridTracker, JTAlert, Log4OM) e exportação ADIF. No servidor: vários ouvintes ao mesmo tempo enquanto um opera, e rádios Icom conectados à rede (IC-7610, IC-9700, IC-705…) sem cabos USB, como o wfview (a partir da 0.3.6). A partir da 0.3.9: decodificação de CW com a rede neural DeepCW (também abaixo do ruído, com sintonia fina automática), waterfall de CW no estilo SkyRoof (VE3NEA) com contraste e paletas, menos RAM e nenhuma CPU desperdiçada procurando o roteador. A partir da 0.3.8: conexão criptografada (TLS) com os brokers MQTT, chaves efêmeras para cada sessão e um limite global de tentativas de código. A partir da 0.3.7: redução de ruído neural (HamNoise) para voz e CW, VOX com o botão ao lado do PTT, squelch de voz, notas entre operador e ouvintes, gravação de QSO, conexão IPv6 direta com PCP, servidor sem janela (Raspberry Pi headless, serviço systemd) e emulação de WinKeyer para programas de log. Portas abertas com UPnP e verificadas de fora, conexão reversa e áudio via UDP quando possível.

Um único programa para os dois PCs: **servidor** (o rádio fica conectado aqui) e **cliente** (o operador). Os papéis são escolhidos na primeira inicialização e podem ser trocados.

Versões: Windows 10/11 64 e 32 bits e ARM, Windows 7 SP1, 8 e 8.1 (64 e 32 bits), Linux (Debian e derivados, Fedora, openSUSE, Arch, Slackware, Alpine, AppImage para todos), Raspberry Pi 64 e 32 bits, macOS Apple Silicon e Intel.

## Download

Os arquivos estão na página **Releases**; no topo de cada release há a tabela «Baixe a versão para o seu sistema» com um link direto para cada pacote.

| Distribuição | Arquivo a baixar | Atualiza-se sozinho | Observações |
|---|---|---|---|
| **Windows 64 bits** | `IP-TRX-CTRL-…-win-x64-setup.exe` (portátil: `…-win-x64-portatile.zip`) | sim | Hamlib incluído; o instalador também oferece o cabo de áudio virtual VB-CABLE para programas digitais |
| **Windows 32 bits** | `IP-TRX-CTRL-…-win-x86-setup.exe` (portátil: `…-win-x86-portatile.zip`) | sim | Hamlib incluído |
| **Windows 7 SP1, 8, 8.1** (64 e 32 bits) | `IP-TRX-CTRL-…-win7-x64-setup.exe` ou `…-win7-x86-setup.exe` (portátil: `…-win7-x64-portatile.zip`, `…-win7-x86-portatile.zip`) | sim | a partir da 0.3.5, com .NET 6 (o último que roda nessas versões do Windows); Hamlib incluído. Os pacotes `-win-` exigem Windows 10 ou 11 |
| **Windows ARM** (Snapdragon) | `IP-TRX-CTRL-…-win-arm64-setup.exe` (portátil: `…-win-arm64-portatile.zip`) | sim | Hamlib incluído (rigctld x64, executado pela emulação do Windows 11) |
| **Debian, Ubuntu, Mint** (x86_64) | `ip-trx-ctrl_…_amd64.deb` | não, avisa | `sudo apt install ./<file>.deb` também instala o Hamlib |
| **Fedora, openSUSE, RHEL** | `ip-trx-ctrl-….x86_64.rpm` (ou `.aarch64.rpm`, `.armv7hl.rpm`) | não, avisa | `sudo dnf install ./<file>.rpm` ou `sudo zypper install ./<file>.rpm`; Hamlib recomendado (`hamlib`) |
| **Arch, Manjaro, EndeavourOS, Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst` (ou `-aarch64`) | não, avisa | `sudo pacman -U ./<file>.pkg.tar.zst` também instala o Hamlib |
| **Slackware** (x86_64 e ARM64) | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz` (ou `-aarch64-`) | não, avisa | como root `installpkg <file>.txz` (versões seguintes: `upgradepkg`); Hamlib do SlackBuilds |
| **Qualquer Linux** (x86_64 e ARM64) | `IP-TRX-CTRL-…-x86_64.AppImage` (ou `-aarch64`) | sim | um único arquivo: torne-o executável e execute-o; Hamlib e ALSA do sistema |
| **Linux x86_64 portátil** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | sim | descompacte e execute; Hamlib do gerenciador de pacotes |
| **Linux i686** (32 bits) | — | — | não disponível: o .NET 8, sobre o qual o programa é construído, não existe para Linux de 32 bits em PCs |
| **Alpine Linux** (musl, x86_64 e ARM64) | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz` (ou `-linux-musl-arm64-`) | sim | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi (ARM)** | `ip-trx-ctrl_…_arm64.deb` (Raspberry Pi OS 64 bits) ou `…_armhf.deb` (32 bits) | não, avisa | `sudo apt install ./<file>.deb` também instala o Hamlib; para atualizações automáticas existe o portátil `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` ou `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | o portátil sim | Hamlib do SlackBuilds (`hamlib`) |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`, `ip-trx-ctrl-….armv7hl.rpm` ou `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | o portátil sim | ARM de 32 bits; Hamlib do gerenciador de pacotes |
| **FreeBSD amd64** | — | — | não disponível: o .NET 8 não tem versão oficial para FreeBSD (só builds da comunidade, não adequados para um programa que controla um transmissor) |
| **macOS** | `…-osx-arm64.dmg` (Apple Silicon) ou `…-osx-x64.dmg` (Intel); só o app: `…-app.zip` | sim, se o app estiver em Aplicativos ou em outra pasta com permissão de escrita | Hamlib com `brew install hamlib`; na primeira inicialização clique com o botão direito no app › Abrir |

### Instalar com um gerenciador de pacotes

**macOS — Homebrew** (Apple Silicon e Intel, [ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)):

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget**: `winget install ic8tem.IP-TRX-CTRL` (x64, x86 e ARM64), assim que a Microsoft aceitar o pacote ([solicitação](https://github.com/microsoft/winget-pkgs/pull/494933)).

## Atualizações automáticas

A partir da **0.3.2** o programa se atualiza sozinho. Na inicialização e depois a cada 6 horas ele verifica a última versão publicada aqui no GitHub; se for mais nova, baixa o pacote para o PC, confere seu tamanho e a impressão digital SHA-256 e reinicia na nova versão. Faz isso **somente quando nenhuma sessão está em andamento e nada está sendo transmitido**: se uma sessão estiver aberta, a nova versão espera e é instalada assim que ela terminar. Um servidor deixado ligado se atualiza e reinicia sozinho, com as mesmas configurações. Configurações, chaves, pareamentos e logs não são alterados.

Estes se atualizam sozinhos: o instalador e o zip portátil do Windows, os arquivos tar.gz portáteis (Linux, Raspberry Pi, Alpine), o AppImage, o IP-TRX-CTRL.app no Mac (movido para Aplicativos ou outra pasta em que o usuário possa escrever).

Os pacotes dos gerenciadores de pacotes do sistema **não** se atualizam sozinhos: **.deb** (Debian, Ubuntu, Mint, Raspberry Pi OS), **.rpm** (Fedora, openSUSE), **Arch** e **Slackware**. Eles são instalados pelo root em `/opt` e pertencem ao gerenciador de pacotes: o programa apenas mostra o aviso de nova versão, e você a instala com o mesmo comando da primeira vez. Se quiser atualizações automáticas, use o AppImage ou o tar.gz portátil.

Podem ser desativadas em **Configurações › Janela principal** (caixa «Atualizações automáticas»): o aviso continua, com o botão «Atualizar agora». As versões 0.3.0 e 0.3.1 não se atualizam sozinhas: instale a 0.3.2 manualmente uma vez, e as versões seguintes chegarão sozinhas. Versões novas do mesmo protocolo conversam com as anteriores; se um dia o protocolo mudar, os dois PCs se alinham na primeira verificação (na inicialização ou dentro de 6 horas).

Você também pode usar o **navegador** sem instalar nada (a partir da 0.3.1): veja [docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md).

## Erros e logs

O programa grava os erros em `errori.log` e o log de conexão em `sessioni.log`, na pasta de dados:

- Windows: `%APPDATA%\IP-TRX-CTRL` (Win+R, digite o caminho e pressione Enter)
- Linux e Raspberry Pi: `~/.config/IP-TRX-CTRL`
- macOS: `~/.config/IP-TRX-CTRL`

Pelo programa: **Configurações › Abrir pasta de dados**. Para relatar um problema abra uma **Issue** e anexe `errori.log` (e `sessioni.log` para problemas de conexão). Detalhes em `docs/Registri-e-risoluzione-problemi.md`.

A documentação está na pasta `docs`. As notas de licença dos componentes de terceiros estão em `THIRD-PARTY-NOTICES.txt` e na janela «Sobre e licenças» do programa.

Uso declarado: atividade de radioamador.

## Versões compatíveis

Servidor e cliente devem ter versões do mesmo protocolo:

| Versões | Protocolo | Compatível com |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | somente 0.1.x |
| 0.2.0 – 0.2.8 | 2 | todas as 0.2.x (algumas funções exigem uma versão mínima nos dois PCs) |
| 0.3.0 – 0.3.9 | 3 | somente 0.3.x (número de 10 dígitos, código fixo do servidor, vários clientes no servidor, segurança na transmissão, panadapter; a partir da 0.3.1 acesso pelo navegador; a partir da 0.3.2 atualizações automáticas) |

Detalhes e verificação automática: [docs/Versioni-compatibili.md](docs/Versioni-compatibili.md).

## Apoie o projeto

O IP-TRX-CTRL é gratuito. Se ele for útil para você e quiser apoiar seu desenvolvimento: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem).

## Licença

O IP-TRX-CTRL é software livre, Copyright (C) 2026 Costantino Cerrotta IC8TEM, distribuído sob a **GNU Affero General Public License versão 3 ou posterior** (AGPL-3.0-or-later, arquivo [`LICENSE`](LICENSE)), sem qualquer garantia. É a GPL 3 com uma cláusula a mais para programas usados em rede: quem modificar o programa e permitir que outros usem sua versão pela rede (por exemplo a página «Acesso pelo navegador») deve oferecer também o código-fonte a eles. A partir da 0.3.6; as versões até a 0.3.5 continuam sob a GPL 3.0 ou posterior. Código GPL 3 de outros projetos (por exemplo o wfview) ainda pode ser usado, porque as duas licenças podem ser combinadas. As licenças dos componentes de terceiros estão em `THIRD-PARTY-NOTICES.txt`.
