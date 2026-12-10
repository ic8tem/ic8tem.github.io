<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – análise dos modos de propagação em VHF que envolvem a camada E: E esporádica (também multi-hop e intercontinental), FAI, meteor scatter (com o programa YA-MS integrado) e aurora rádio.
Por Costantino Cerrotta IC8TEM. .NET 8 + Avalonia, mesma aparência do YA-MS.
Nenhum dado em AppData: tudo fica na pasta `data` ao lado do programa.

## Distribuições e atualizações

| Sistema | Pacote (página Releases) | Atualização automática |
|---|---|---|
| Windows 10 e 11: 64 bits, 32 bits, ARM64 (Snapdragon) | `-win-x64-setup.exe`, `-win-x86-`, `-win-arm64-` ou os zips portáteis | sim |
| Windows 7 SP1, 8 e 8.1 (64 e 32 bits, .NET 6) | `-win7-x64-setup.exe`, `-win7-x86-` ou os zips portáteis `-win7-...` | sim |
| Mac Apple Silicon e Intel | `-osx-arm64.dmg`, `-osx-x64.dmg` ou `-app.zip` | sim |
| Qualquer Linux x86_64 e aarch64 | `.AppImage` ou `-linux-x64-portatile.tar.gz`, `-linux-arm64-portatile.tar.gz` | sim |
| Raspberry Pi OS 64 e 32 bits, Linux armv7l | `-linux-arm64-`, `-linux-arm-`, `-linux-armv7l-portatile.tar.gz` | sim |
| Alpine Linux (musl) x86_64 e aarch64 | `-alpine-x64-portatile.tar.gz`, `-alpine-arm64-portatile.tar.gz` | sim |
| Debian, Ubuntu, Mint, Raspberry Pi OS | `_amd64.deb`, `_arm64.deb`, `_armhf.deb` | **não**: instale o novo `.deb` |
| Fedora, openSUSE | `.x86_64.rpm`, `.aarch64.rpm`, `.armv7hl.rpm` | **não**: instale o novo `.rpm` |
| Arch, Manjaro, EndeavourOS, Arch Linux ARM | `-x86_64.pkg.tar.zst`, `-aarch64.pkg.tar.zst` | **não**: instale o novo pacote |
| Slackware x86_64 e ARM64 | `-x86_64-1_ic8tem.txz`, `-aarch64-1_ic8tem.txz` | **não**: `upgradepkg` com o novo pacote |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**experimental, não testado**) | sim, se o programa iniciar |

As atualizações automáticas e silenciosas funcionam com todos os pacotes, **exceto os dos gerenciadores de pacotes do sistema** (`.deb`, `.rpm`, Arch, Slackware): nesses o programa avisa sobre a nova versão, que você instala com o novo pacote, como na primeira vez.
Não há versões para Linux i686 (PCs de 32 bits) e OpenBSD, porque o .NET não existe para esses sistemas.

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| Aba | Conteúdo |
|---|---|
| SPORADIC-E | mapa azimutal (salto único ou distância máxima) ou mapa retangular, spots com os primeiros saltos de ambas as estações, nuvens Es sobre os quadrados Maidenhead, tabela de saltos de IK3XTV, regra dos 144 MHz |
| BENCHMARK Es | um log ADIF inteiro (também de outras estações): QSOs por dia e hora, skip por setor, foEs, verificação de multi-hop, movimento das nuvens |
| IONOSONDES | foEs, foF2 e MUF(D) ao vivo das ionossondas GIRO (a cada 15 minutos), gráfico de 24 horas, MUF da E esporádica a 1000-2400 km com as bandas que abrem, comparação com a foEs derivada dos spots |
| Es CLOUDS OVER TIME | nuvens Es passo a passo (5-15 minutos) em células de 1-4°, foEs mínima e NmE com o método Chartier 2022, a partir dos spots da sessão, de um log ADIF ou de spots CSV |
| Cadeias multi-hop em 50 MHz | dentro de SPORADIC-E, Precursores multi-hop: primeiro e último salto curto com MUF em torno de 50 MHz e saltos centrais (condições de IC8TEM), cadeias a partir do seu QTH, corredores no mundo inteiro e «encontre a nuvem» (só onde há estações), projeção do seu próprio sinal (pontos rosa), alerta no topo, verificação no BENCHMARK de 50 MHz com spots CSV; salto duplo igual até cerca de 4700 km (saltos «2 =», ITU-R P.534-6) |
| FAI | trilha de espalhamento dos pontos de scatter para um par de estações e curvas de isorreflexão (IGRF-14) |
| METEOR SCATTER | o YA-MS completo (última versão) |
| AURORA | oval OVATION, Kp, vento solar (NOAA SWPC), trilha de espalhamento auroral e isorreflexão, spots <AU>/<AUR> com o cálculo |
| DATA COLLECTION | 3 sessões telnet (cluster à sua escolha, RBN, cluster DM4X com PSKReporter), PSKReporter MQTT, WSJT-X UDP, spots coletados, arquivo CALL3 |
| SETTINGS | opções gerais (estação, idioma, cores, fonte, continente, hora, atualizações) e distribuição dos spots entre as abas, com os filtros e um teste de uma linha |
| ADIF LOG | quadrados trabalhados e confirmados, banda por banda a partir de 28 MHz |
| SOURCES | fontes citadas pelo programa |
| SUMMARY OF CALCULATION CHOICES / USER MANUAL / TECHNICAL REPORT | fórmulas e escolhas de cálculo, manual do usuário detalhado, relatório técnico sobre as escolhas (exportável para Word) |
| HOP TABLE | quantos saltos são necessários em 50 MHz de 500 a 12000 km (passos de 100 km), com a foEs de cada salto e as fontes (exportável para Word) |

Fontes principais: G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011);
https://qsl.net/ic8fax/page4.html; tabela de saltos Es de F. Egano IK3XTV.

## Compilação
Os instaladores são gerados pelo GitHub Actions (`.github/workflows/build.yml`) a cada atualização do branch `release`
(versão a partir do arquivo `VERSION`). A cada push em `main`: compilação de verificação no Linux, log no branch `ci-log`
e capturas de tela das abas no branch `ci-screenshots`.
Localmente: `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`; pacotes Linux com `installer/make-deb.sh`, `make-rpm.sh`, `make-arch.sh`, `make-txz.sh`, `make-appimage.sh`.
Documentos Word: `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`.

## Agradecimentos
Pelo desenvolvimento da E esporádica em 50 MHz: Johan IW2DNI e Fabio IZ7NLJ.

## Licença
O E-LAYER ANALYZER é software livre: você pode redistribuí-lo e modificá-lo nos termos da GNU General Public License versão 3 ([COPYING](COPYING)), a mesma do YA-MS, que o programa contém. É distribuído sem qualquer garantia. Os dados de fontes externas continuam sendo propriedade de seus respectivos órgãos, sob seus próprios termos (por exemplo os dados das ionossondas GIRO, CC BY-NC-SA 4.0, somente uso não comercial); a lista está na aba SOURCES.

### Verificação da licença (23/11/2026)
- **Código**: GNU GPL-3.0; `COPYING` é o texto oficial e inalterado da Free Software Foundation, e o GitHub reconhece a licença.
- **Bibliotecas incluídas**: Avalonia 11.2.3 (MIT), fonte Inter (SIL Open Font License 1.1), runtime .NET (MIT): todas compatíveis com a GPL-3.0.
- **Dados incluídos no pacote**: coeficientes IGRF-14 (IAGA, distribuídos pela NOAA NCEI como material governamental não sujeito a copyright); `call3.txt` do JTDX (arquivo indicativo → locator, fonte [21]).
- **Dados baixados durante a execução do programa** (não incluídos no pacote): Natural Earth (domínio público); NOAA SWPC (dados do governo dos EUA, domínio público); ionossondas GIRO (CC BY-NC-SA 4.0, somente uso não comercial); APRS-IS somente leitura, sem senha e sem envio de pacotes; spots públicos de DX cluster, RBN e PSKReporter. O arquivo de spots fica no computador do usuário.

## Apoie o projeto
O E-LAYER ANALYZER é gratuito. Se ele for útil para você, pode me pagar um café no **[Ko-fi](https://ko-fi.com/ic8tem)**.
