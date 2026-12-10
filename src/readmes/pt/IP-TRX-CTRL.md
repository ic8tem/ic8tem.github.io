<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

Controlo remoto de um rádio HF pela internet: áudio bidirecional com cifra AES-256 (Opus a partir da 0.3.6, PCM a 8 kHz nas versões anteriores e no browser), controlo CAT com Hamlib ou TCI (também o áudio do rádio por TCI, sem placas de som nem cabos), PTT (CAT, RTS, DTR, VOX, TCI), keyer com mensagens WAV em SSB e macros de texto em CW, waterfall e descodificador de CW, VFO B com split, potência de TX, acesso também a partir do browser de um telemóvel, tablet ou PC sem instalar nada (a partir da 0.3.1), proteção de ROE (aviso e bloqueio da emissão), tempo máximo de emissão, prioridade a quem está junto ao rádio, clientes só de escuta, comandos do rádio (NR, NB, Notch, ATT, pré-amplificador, AGC, compressor, squelch, ALC), bandas, passo e memórias, o panadapter do rádio (Icom via CI-V, SDR via TCI), silenciamento das placas de som do servidor. No cliente: programas digitais (WSJT-X, JTDX, fldigi…) com um rigctld local e cabos de áudio virtuais, pedal de PTT e manipulador CW mecânico numa porta série, manipuladores CW USB e MIDI (VBand, Vail) com keyer iâmbico, log de QSO enviado por UDP para programas de log (GridTracker, JTAlert, Log4OM) e exportação ADIF. No servidor: vários ouvintes ao mesmo tempo enquanto um opera, e rádios Icom ligados à rede (IC-7610, IC-9700, IC-705…) sem cabos USB, como o wfview (a partir da 0.3.6). A partir da 0.3.9: descodificação de CW com a rede neuronal DeepCW (também abaixo do ruído, com sintonia fina automática), waterfall de CW ao estilo SkyRoof (VE3NEA) com contraste e paletas, menos RAM e nenhum CPU desperdiçado à procura do router. A partir da 0.3.8: ligação cifrada (TLS) aos brokers MQTT, chaves efémeras para cada sessão e um limite global de tentativas de código. A partir da 0.3.7: redução de ruído neuronal (HamNoise) para voz e CW, VOX com o botão ao lado do PTT, squelch de voz, notas entre operador e ouvintes, gravação de QSO, ligação IPv6 direta com PCP, servidor sem janela (Raspberry Pi headless, serviço systemd) e emulação WinKeyer para programas de log. Portas abertas com UPnP e verificadas a partir do exterior, ligação inversa e áudio por UDP quando possível.

Um único programa para os dois PC: **servidor** (aqui está ligado o rádio) e **cliente** (o operador). Os papéis escolhem-se no primeiro arranque e podem ser trocados.

Versões: Windows 10/11 64 e 32 bits e ARM, Windows 7 SP1, 8 e 8.1 (64 e 32 bits), Linux (Debian e derivadas, Fedora, openSUSE, Arch, Slackware, Alpine, AppImage para todas), Raspberry Pi 64 e 32 bits, macOS Apple Silicon e Intel.

## Download

Os ficheiros estão na página **Releases**; no topo de cada release há a tabela «Descarrega a versão para o teu sistema» com uma ligação direta para cada pacote.

| Distribuição | Ficheiro a descarregar | Atualiza-se sozinho | Notas |
|---|---|---|---|
| **Windows 64 bits** | `IP-TRX-CTRL-…-win-x64-setup.exe` (portátil: `…-win-x64-portatile.zip`) | sim | Hamlib incluído; o setup oferece também o cabo de áudio virtual VB-CABLE para os programas digitais |
| **Windows 32 bits** | `IP-TRX-CTRL-…-win-x86-setup.exe` (portátil: `…-win-x86-portatile.zip`) | sim | Hamlib incluído |
| **Windows 7 SP1, 8, 8.1** (64 e 32 bits) | `IP-TRX-CTRL-…-win7-x64-setup.exe` ou `…-win7-x86-setup.exe` (portátil: `…-win7-x64-portatile.zip`, `…-win7-x86-portatile.zip`) | sim | a partir da 0.3.5, com .NET 6 (o último que funciona nestas versões do Windows); Hamlib incluído. Os pacotes `-win-` exigem Windows 10 ou 11 |
| **Windows ARM** (Snapdragon) | `IP-TRX-CTRL-…-win-arm64-setup.exe` (portátil: `…-win-arm64-portatile.zip`) | sim | Hamlib incluído (rigctld x64, executado pela emulação do Windows 11) |
| **Debian, Ubuntu, Mint** (x86_64) | `ip-trx-ctrl_…_amd64.deb` | não, avisa | `sudo apt install ./<file>.deb` instala também o Hamlib |
| **Fedora, openSUSE, RHEL** | `ip-trx-ctrl-….x86_64.rpm` (ou `.aarch64.rpm`, `.armv7hl.rpm`) | não, avisa | `sudo dnf install ./<file>.rpm` ou `sudo zypper install ./<file>.rpm`; Hamlib recomendado (`hamlib`) |
| **Arch, Manjaro, EndeavourOS, Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst` (ou `-aarch64`) | não, avisa | `sudo pacman -U ./<file>.pkg.tar.zst` instala também o Hamlib |
| **Slackware** (x86_64 e ARM64) | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz` (ou `-aarch64-`) | não, avisa | como root `installpkg <file>.txz` (versões seguintes: `upgradepkg`); Hamlib a partir dos SlackBuilds |
| **Qualquer Linux** (x86_64 e ARM64) | `IP-TRX-CTRL-…-x86_64.AppImage` (ou `-aarch64`) | sim | um único ficheiro: torna-o executável e executa-o; Hamlib e ALSA do sistema |
| **Linux x86_64 portátil** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | sim | descompacta e executa; Hamlib a partir do gestor de pacotes |
| **Linux i686** (32 bits) | — | — | não disponível: o .NET 8, sobre o qual o programa é construído, não existe para Linux de 32 bits em PC |
| **Alpine Linux** (musl, x86_64 e ARM64) | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz` (ou `-linux-musl-arm64-`) | sim | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi (ARM)** | `ip-trx-ctrl_…_arm64.deb` (Raspberry Pi OS 64 bits) ou `…_armhf.deb` (32 bits) | não, avisa | `sudo apt install ./<file>.deb` instala também o Hamlib; para atualizações automáticas há o portátil `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` ou `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | o portátil sim | Hamlib a partir dos SlackBuilds (`hamlib`) |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`, `ip-trx-ctrl-….armv7hl.rpm` ou `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | o portátil sim | ARM de 32 bits; Hamlib a partir do gestor de pacotes |
| **FreeBSD amd64** | — | — | não disponível: o .NET 8 não tem uma versão oficial para FreeBSD (só compilações da comunidade, não adequadas a um programa que controla um emissor) |
| **macOS** | `…-osx-arm64.dmg` (Apple Silicon) ou `…-osx-x64.dmg` (Intel); só a app: `…-app.zip` | sim, se a app estiver em Aplicações ou noutra pasta com permissão de escrita | Hamlib com `brew install hamlib`; no primeiro arranque clica com o botão direito na app › Abrir |

### Instalar com um gestor de pacotes

**macOS — Homebrew** (Apple Silicon e Intel, [ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)):

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget**: `winget install ic8tem.IP-TRX-CTRL` (x64, x86 e ARM64), assim que a Microsoft aceitar o pacote ([pedido](https://github.com/microsoft/winget-pkgs/pull/494933)).

## Atualizações automáticas

A partir da **0.3.2** o programa atualiza-se sozinho. No arranque e depois a cada 6 horas verifica a última versão publicada aqui no GitHub; se for mais recente, descarrega o pacote para o PC, verifica o tamanho e a impressão digital SHA-256 e reinicia na nova versão. Fá-lo **só quando não há nenhuma sessão em curso e nada está a ser emitido**: se houver uma sessão aberta, a nova versão espera e é instalada assim que esta termina. Um servidor deixado ligado atualiza-se e reinicia sozinho, com as mesmas definições. Definições, chaves, emparelhamentos e logs não são tocados.

Atualizam-se sozinhos: o instalador e o zip portátil do Windows, os arquivos tar.gz portáteis (Linux, Raspberry Pi, Alpine), o AppImage, IP-TRX-CTRL.app no Mac (movido para Aplicações ou para outra pasta onde o utilizador possa escrever).

Os pacotes dos gestores de pacotes do sistema **não** se atualizam sozinhos: **.deb** (Debian, Ubuntu, Mint, Raspberry Pi OS), **.rpm** (Fedora, openSUSE), **Arch** e **Slackware**. São instalados pelo root em `/opt` e pertencem ao gestor de pacotes: o programa só mostra o aviso de nova versão, e instalas-la com o mesmo comando da primeira vez. Se quiseres atualizações automáticas, usa o AppImage ou o tar.gz portátil.

Podem ser desativadas em **Definições › Janela principal** (caixa «Atualizações automáticas»): o aviso mantém-se, com o botão «Atualizar agora». As versões 0.3.0 e 0.3.1 não se atualizam sozinhas: instala a 0.3.2 à mão uma vez, e as versões seguintes chegam sozinhas. As novas versões do mesmo protocolo comunicam com as anteriores; se um dia o protocolo mudar, os dois PC alinham-se na primeira verificação (no arranque ou dentro de 6 horas).

Também podes usar o **browser** sem instalar nada (a partir da 0.3.1): vê [docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md).

## Erros e logs

O programa escreve os erros em `errori.log` e o registo das ligações em `sessioni.log`, na pasta de dados:

- Windows: `%APPDATA%\IP-TRX-CTRL` (Win+R, escreve o caminho e prime Enter)
- Linux e Raspberry Pi: `~/.config/IP-TRX-CTRL`
- macOS: `~/.config/IP-TRX-CTRL`

A partir do programa: **Definições › Abrir pasta de dados**. Para comunicar um problema abre uma **Issue** e anexa `errori.log` (e `sessioni.log` para problemas de ligação). Detalhes em `docs/Registri-e-risoluzione-problemi.md`.

A documentação está na pasta `docs`. As notas de licença dos componentes de terceiros estão em `THIRD-PARTY-NOTICES.txt` e na janela «Sobre e licenças» do programa.

Uso declarado: atividade de radioamador.

## Versões compatíveis

Servidor e cliente devem ter versões do mesmo protocolo:

| Versões | Protocolo | Compatível com |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | só 0.1.x |
| 0.2.0 – 0.2.8 | 2 | todas as 0.2.x (algumas funções exigem uma versão mínima nos dois PC) |
| 0.3.0 – 0.3.9 | 3 | só 0.3.x (número de 10 algarismos, código de servidor fixo, vários clientes no servidor, segurança na emissão, panadapter; a partir da 0.3.1 acesso pelo browser; a partir da 0.3.2 atualizações automáticas) |

Detalhes e verificação automática: [docs/Versioni-compatibili.md](docs/Versioni-compatibili.md).

## Apoia o projeto

O IP-TRX-CTRL é gratuito. Se o achares útil e quiseres apoiar o seu desenvolvimento: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem).

## Licença

O IP-TRX-CTRL é software livre, Copyright (C) 2026 Costantino Cerrotta IC8TEM, distribuído sob a **GNU Affero General Public License versão 3 ou posterior** (AGPL-3.0-or-later, ficheiro [`LICENSE`](LICENSE)), sem qualquer garantia. É a GPL 3 com uma cláusula adicional para programas usados através de uma rede: quem modificar o programa e deixar outros usarem a sua versão através da rede (por exemplo a página «Acesso pelo browser») tem de lhes oferecer também o código-fonte. A partir da 0.3.6; as versões até à 0.3.5 continuam sob GPL 3.0 ou posterior. O código GPL 3 de outros projetos (por exemplo o wfview) pode continuar a ser usado, porque as duas licenças podem ser combinadas. As licenças dos componentes de terceiros estão em `THIRD-PARTY-NOTICES.txt`.
