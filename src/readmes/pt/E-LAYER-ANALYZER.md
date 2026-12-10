<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – análise dos modos de propagação VHF que envolvem a camada E: E esporádica (também multi-salto e intercontinental), FAI, meteor scatter (com o programa YA-MS incorporado) e aurora rádio.
De Costantino Cerrotta IC8TEM. .NET 8 + Avalonia, com o mesmo aspeto do YA-MS.
Nenhum dado em AppData: tudo fica na pasta `data` ao lado do programa.

## Distribuições e atualizações

| Sistema | Pacote (página Releases) | Atualização automática |
|---|---|---|
| Windows 10 e 11: 64 bits, 32 bits, ARM64 (Snapdragon) | `-win-x64-setup.exe`, `-win-x86-`, `-win-arm64-` ou os zip portáteis | sim |
| Windows 7 SP1, 8 e 8.1 (64 e 32 bits, .NET 6) | `-win7-x64-setup.exe`, `-win7-x86-` ou os zip portáteis `-win7-...` | sim |
| Mac Apple Silicon e Intel | `-osx-arm64.dmg`, `-osx-x64.dmg` ou `-app.zip` | sim |
| Qualquer Linux x86_64 e aarch64 | `.AppImage` ou `-linux-x64-portatile.tar.gz`, `-linux-arm64-portatile.tar.gz` | sim |
| Raspberry Pi OS 64 e 32 bits, Linux armv7l | `-linux-arm64-`, `-linux-arm-`, `-linux-armv7l-portatile.tar.gz` | sim |
| Alpine Linux (musl) x86_64 e aarch64 | `-alpine-x64-portatile.tar.gz`, `-alpine-arm64-portatile.tar.gz` | sim |
| Debian, Ubuntu, Mint, Raspberry Pi OS | `_amd64.deb`, `_arm64.deb`, `_armhf.deb` | **não**: instala o novo `.deb` |
| Fedora, openSUSE | `.x86_64.rpm`, `.aarch64.rpm`, `.armv7hl.rpm` | **não**: instala o novo `.rpm` |
| Arch, Manjaro, EndeavourOS, Arch Linux ARM | `-x86_64.pkg.tar.zst`, `-aarch64.pkg.tar.zst` | **não**: instala o novo pacote |
| Slackware x86_64 e ARM64 | `-x86_64-1_ic8tem.txz`, `-aarch64-1_ic8tem.txz` | **não**: `upgradepkg` com o novo pacote |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**experimental, não testado**) | sim, se o programa arrancar |

As atualizações automáticas e silenciosas funcionam com todos os pacotes **exceto os dos gestores de pacotes do sistema** (`.deb`, `.rpm`, Arch, Slackware): aí o programa anuncia a nova versão, que instalas com o novo pacote, como da primeira vez.
Não há versões para Linux i686 (PC de 32 bits) nem para OpenBSD, porque o .NET não existe para esses sistemas.

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| Separador | Conteúdo |
|---|---|
| SPORADIC-E | mapa azimutal (salto único ou distância máxima) ou mapa retangular, spots com os primeiros saltos de ambas as estações, nuvens de Es sobre os quadrados Maidenhead, tabela de saltos de IK3XTV, regra dos 144 MHz |
| BENCHMARK Es | um log ADIF completo (também de outras estações): QSO por dia e hora, skip por setor, foEs, verificação multi-salto, movimento das nuvens |
| IONOSONDES | foEs, foF2 e MUF(D) em direto das ionossondas GIRO (a cada 15 minutos), gráfico de 24 horas, MUF de E esporádica a 1000-2400 km com as bandas que abrem, comparação com a foEs derivada dos spots |
| Es CLOUDS OVER TIME | nuvens de Es passo a passo (5-15 minutos) em células de 1-4°, foEs mínima e NmE com o método Chartier 2022, a partir dos spots da sessão, de um log ADIF ou de spots CSV |
| Cadeias multi-salto em 50 MHz | dentro de SPORADIC-E, precursores multi-salto: primeiro e último salto curto com MUF à volta dos 50 MHz e saltos centrais (condições de IC8TEM), cadeias a partir do teu QTH, corredores em todo o mundo e «encontra a nuvem» (só onde há estações), projeção do teu próprio sinal (pontos cor-de-rosa), aviso no topo, verificação no BENCHMARK de 50 MHz com spots CSV; duplo salto igual até cerca de 4700 km (saltos «2 =», ITU-R P.534-6) |
| FAI | rasto de dispersão dos pontos de scatter para um par de estações e curvas de iso-reflexão (IGRF-14) |
| METEOR SCATTER | o YA-MS completo (última versão) |
| AURORA | oval OVATION, Kp, vento solar (NOAA SWPC), rasto de scatter auroral e iso-reflexão, spots <AU>/<AUR> com o cálculo |
| DATA COLLECTION | 3 sessões telnet (cluster à tua escolha, RBN, cluster DM4X com PSKReporter), PSKReporter MQTT, WSJT-X UDP, spots recolhidos, arquivo CALL3 |
| SETTINGS | opções gerais (estação, idioma, cores, tipo de letra, continente, hora, atualizações) e distribuição dos spots pelos separadores, com os filtros e um teste de uma linha |
| ADIF LOG | quadrados trabalhados e confirmados, banda a banda a partir dos 28 MHz |
| SOURCES | fontes citadas pelo programa |
| SUMMARY OF CALCULATION CHOICES / USER MANUAL / TECHNICAL REPORT | fórmulas e escolhas de cálculo, manual do utilizador detalhado, relatório técnico sobre as escolhas (exportável para Word) |
| HOP TABLE | quantos saltos são necessários em 50 MHz de 500 a 12000 km (passos de 100 km), com a foEs de cada salto e as fontes (exportável para Word) |

Fontes principais: G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011);
https://qsl.net/ic8fax/page4.html; tabela de saltos de Es de F. Egano IK3XTV.

## Compilação
Os instaladores são produzidos pelo GitHub Actions (`.github/workflows/build.yml`) a cada atualização do ramo `release`
(versão a partir do ficheiro `VERSION`). A cada push para `main`: compilação de verificação em Linux, log no ramo `ci-log`
e capturas de ecrã dos separadores no ramo `ci-screenshots`.
Localmente: `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`; pacotes Linux com `installer/make-deb.sh`, `make-rpm.sh`, `make-arch.sh`, `make-txz.sh`, `make-appimage.sh`.
Documentos Word: `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`.

## Agradecimentos
Pelo desenvolvimento da E esporádica em 50 MHz: Johan IW2DNI e Fabio IZ7NLJ.

## Licença
O E-LAYER ANALYZER é software livre: podes redistribuí-lo e modificá-lo nos termos da GNU General Public License versão 3 ([COPYING](COPYING)), a mesma do YA-MS, que o programa contém. É distribuído sem qualquer garantia. Os dados de fontes externas continuam a ser propriedade das respetivas entidades, nos seus próprios termos (por exemplo os dados das ionossondas GIRO, CC BY-NC-SA 4.0, apenas para uso não comercial); a lista está no separador SOURCES.

### Verificação da licença (23/11/2026)
- **Código**: GNU GPL-3.0; `COPYING` é o texto oficial e inalterado da Free Software Foundation, e o GitHub reconhece a licença.
- **Bibliotecas incluídas**: Avalonia 11.2.3 (MIT), tipo de letra Inter (SIL Open Font License 1.1), runtime .NET (MIT): todas compatíveis com a GPL-3.0.
- **Dados incluídos no pacote**: coeficientes IGRF-14 (IAGA, distribuídos pela NOAA NCEI como material governamental não sujeito a direitos de autor); `call3.txt` do JTDX (arquivo indicativo → locator, fonte [21]).
- **Dados descarregados durante a execução do programa** (não incluídos no pacote): Natural Earth (domínio público); NOAA SWPC (dados do governo dos EUA, domínio público); ionossondas GIRO (CC BY-NC-SA 4.0, apenas para uso não comercial); APRS-IS só em leitura, sem palavra-passe e sem envio de pacotes; spots públicos de DX cluster, RBN e PSKReporter. O arquivo de spots fica no computador do utilizador.

## Apoia o projeto
O E-LAYER ANALYZER é gratuito. Se o achares útil, podes pagar-me um café no **[Ko-fi](https://ko-fi.com/ic8tem)**.
