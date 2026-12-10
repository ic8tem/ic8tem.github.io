<!-- src: 403c441b1598 -->
[Italiano](README.md) · **English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# YA-NEC

**Simulador de antenas filares NEC-2** para Windows, Linux e macOS (C#, .NET 8, Avalonia).
Por Costantino Cerrotta **IC8TEM**.

> *A história deste programa será escrita por você: com seus projetos, suas ideias, sua engenhosidade, suas descobertas e suas certezas.*

O motor é uma tradução em C# do **nec2c** (o NEC-2 do Lawrence Livermore National Laboratory), verificado a cada versão em relação ao nec2c e ao EZNEC. Ele abre modelos **NEC (.nec)**, **MMANA (.maa)**, **AutoEZ (.weq)**, **EZNEC (.ez)**, **K6STI YO/AO (.yag, .ant)** e seu próprio formato **.yanec**.

Recursos: impedância, ROE, ganho, diagramas 2D e 3D, varredura de frequência e carta de Smith; correção de Leeson para tubos telescópicos (de diâmetro escalonado), como no EZNEC; solos (perfeito, coeficiente de reflexão, Sommerfeld, tela de radiais); variáveis, fórmulas e otimizador; mais de 40 calculadoras (Yagi longa DL6WU, Quagi, LPDA, Moxon, hexbeam, dipolos e Yagis multibanda, four-square, verticais, parábolas e alimentadores, suportes de elementos e mais); antenas de recepção e RDF; ruído, G/T e empilhamento; ábaco de cabos coaxiais, linhas de casamento e baluns; verificação dos dados de entrada. Cada escolha de cálculo e cada caixa de seleção é explicada no [manual](doc/Manuale_d_uso.pdf), disponível também dentro do programa (aba Manual). Mais na [Wiki](https://github.com/ic8tem/YA-NEC/wiki).

**Idioma:** a interface está disponível em 37 idiomas (menu Idioma, no canto superior direito); a Wiki também. O manual está em italiano.

## Capturas de tela

<table><tr><td width="50%" align="center"><a href="docs/screenshots/struttura-3d.png"><img src="docs/screenshots/struttura-3d.png" alt="Estrutura 3D com correntes e lóbulo"></a><br><sub>Estrutura 3D com correntes e lóbulo</sub></td><td width="50%" align="center"><a href="docs/screenshots/terreno-reale.png"><img src="docs/screenshots/terreno-reale.png" alt="Terreno real no estilo HFTA sobre o perfil DEM"></a><br><sub>Terreno real no estilo HFTA sobre o perfil DEM</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/ricezione-rdf.png"><img src="docs/screenshots/ricezione-rdf.png" alt="Recepção: RDF, DMF e ruído"></a><br><sub>Recepção: RDF, DMF e ruído</sub></td><td width="50%" align="center"><a href="docs/screenshots/tolleranze.png"><img src="docs/screenshots/tolleranze.png" alt="Tolerâncias de construção (Monte Carlo)"></a><br><sub>Tolerâncias de construção (Monte Carlo)</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/cavo-balun.png"><img src="docs/screenshots/cavo-balun.png" alt="Cabo e balun: corrente de modo comum"></a><br><sub>Cabo e balun: corrente de modo comum</sub></td><td width="50%" align="center"><a href="docs/screenshots/yagi-incrociate.png"><img src="docs/screenshots/yagi-incrociate.png" alt="Yagis cruzadas: RHCP, LHCP, razão axial"></a><br><sub>Yagis cruzadas: RHCP, LHCP, razão axial</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/vento.png"><img src="docs/screenshots/vento.png" alt="Cálculos mecânicos: vento (NTC 2018)"></a><br><sub>Cálculos mecânicos: vento (NTC 2018)</sub></td><td width="50%" align="center"><a href="docs/screenshots/divisori.png"><img src="docs/screenshots/divisori.png" alt="Divisores de potência e linhas de defasagem"></a><br><sub>Divisores de potência e linhas de defasagem</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/carichi-hf.png"><img src="docs/screenshots/carichi-hf.png" alt="Cargas HF: traps e bobinas"></a><br><sub>Cargas HF: traps e bobinas</sub></td><td width="50%" align="center"><a href="docs/screenshots/smith.png"><img src="docs/screenshots/smith.png" alt="Carta de Smith"></a><br><sub>Carta de Smith</sub></td></tr></table>

## Novidades da 1.7

- **Novas calculadoras**: Yagi HF de 2-3 elementos com guia de ajuste, Yagi bibanda entrelaçada, vertical multibanda com traps, L / T invertido para 160 m, half-sloper na torre, dipolo de banda larga, dipolo multibanda com relés, carregamento linear, fio ressonante em harmônicas, gamma match e casamento por stub com a carta de Smith.
- **Quad multibanda** com as linhas das bandas não alimentadas e linhas de desacoplamento; **loop magnético** retangular, com espiras em paralelo, com transformador e rede em L; **Antenas filares** com material do fio e FT-82-43.
- **Empilhamento** com a área efetiva; **ROE** mostrando de que lado está R; **Terreno real** com ângulos de saída em direção a um locator; eficiência nas calculadoras com bobinas e traps; nova aba **Dicas**.
- **1.7.1**: alturas clicáveis na estrutura 3D; em Diagramas o espaçamento de um empilhamento muda ao vivo.
- **1.7.2 (segurança)**: a atualização automática instala apenas pacotes assinados pelo YA-NEC; arquivos preparados de propósito não fecham mais o programa.

As novidades das versões anteriores (1.1 a 1.6) estão nas [notas de versão](https://github.com/ic8tem/YA-NEC/releases), na [Wiki](https://github.com/ic8tem/YA-NEC/wiki) e no manual.

## Download

Na página **[Releases](https://github.com/ic8tem/YA-NEC/releases)** baixe o zip da sua plataforma, extraia-o em uma **pasta com permissão de escrita** (por exemplo `C:\YA-NEC` ou `~/YA-NEC`) e execute `YA-NEC.exe` (Linux e macOS: `YA-NEC`). Não é preciso instalar o .NET. Configurações e dados ficam na pasta `data` ao lado do programa: nada de AppData, nada de registro.

| Sistema | Pacote |
|---|---|
| Windows 10/11 64 bits | `YA-NEC-<version>-windows-x64-portatile.zip` |
| Windows 10/11 32 bits | `YA-NEC-<version>-windows-x86-portatile.zip` |
| Windows on ARM (Snapdragon) | `YA-NEC-<version>-windows-arm64-portatile.zip` |
| Windows 7 SP1, 8, 8.1 (.NET 6) | `YA-NEC-<version>-windows7-x64-portatile.zip`, `-windows7-x86-portatile.zip` (atualizações KB2533623 e KB2999226 necessárias) |
| Linux x86_64 | `YA-NEC-<version>-linux-x64.tar.gz` |
| Linux ARM64 (Raspberry Pi OS 64 bits, outros aarch64) | `YA-NEC-<version>-linux-arm64.tar.gz` |
| Linux ARM 32 bits (Raspberry Pi OS 32 bits, armv7l) | `YA-NEC-<version>-linux-armv7l.tar.gz` |
| Alpine e outros Linux musl | `YA-NEC-<version>-alpine-x64.tar.gz`, `-alpine-arm64.tar.gz` |
| macOS Apple Silicon (M1-M4) | `YA-NEC-<version>-mac-apple-silicon-app.zip` |
| macOS Intel | `YA-NEC-<version>-mac-intel-app.zip` |

Cada zip vem com seu checksum `.sha256`.

- **Linux**: após extrair, `chmod +x YA-NEC` se necessário; são exigidos `libfontconfig1` e `libicu` (já presentes nas distribuições desktop).
- **macOS**: o programa não é assinado pela Apple. Após extrair, no Terminal: `xattr -dr com.apple.quarantine ~/YA-NEC` (a pasta extraída), depois `~/YA-NEC/YA-NEC`.

## Atualização automática

O programa verifica aqui se há uma nova versão 10 segundos após a inicialização e depois a cada 3 minutos. Se houver, ele a baixa e verifica seu checksum SHA-256 e, a partir da 1.7.2, a **assinatura do YA-NEC** (ECDSA P-256): sem assinatura, ou com uma assinatura errada, nada é instalado. A nova versão começa a valer na reinicialização, que o próprio programa faz, reabrindo o modelo; a anterior é mantida em `data/aggiornamenti/precedente-<version>`, configurações e modelos não são alterados. Pode ser desativada em **Configurações > Atualização**.

**Exceção: pacotes Debian/Ubuntu (.deb) e Fedora/openSUSE (.rpm).** Quando disponíveis, eles serão instalados em pastas do sistema com direitos de administrador, portanto o programa não pode (e não deve) modificar a si mesmo: serão atualizados pelo gerenciador de pacotes. Nesses pacotes a atualização automática fica desativada, e as Configurações informam isso.

## Compilação a partir do código-fonte

É necessário o SDK do .NET 8. Windows: `compila.bat` (programa em `build\win-x64`), `compila.bat /distribuzione` para a versão autocontida, `compila_win7.bat` para o Windows 7. Linux e macOS: `./compila.sh`. Detalhes em [LEGGIMI.txt](LEGGIMI.txt) (em italiano).

## Créditos e licença

**GPL-3.0-or-later** ([LICENSE](LICENSE), [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)), como o nec2c e o xnec2c, dos quais o motor deriva. O YA-NEC existe graças ao trabalho de colegas radioamadores e pesquisadores: a lista completa está em [CREDITI.txt](CREDITI.txt) e na aba **Créditos**. Agradecimentos a Luis IV3PRK pelas publicações gratuitas em seu site. O nome "YA-NEC", o logotipo e a assinatura IC8TEM não são licenciados para uso comercial, e versões modificadas devem ser distribuídas com outro nome: termos adicionais (seção 7 da GPL) em [TERMINI-AGGIUNTIVI.txt](TERMINI-AGGIUNTIVI.txt).

## Contatos

ic8tem@gmail.com · [QRZ](https://www.qrz.com/db/ic8tem) · [Grupo no Facebook](https://www.facebook.com/groups/1675310160982493) · doações: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)
