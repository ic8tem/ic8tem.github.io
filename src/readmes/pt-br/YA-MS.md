<!-- src: 48edb74d944c -->
# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

O **YA-MS** calcula, ao vivo e como previsão, a eficiência das chuvas de meteoros para contatos de radioamador em **meteor scatter** (50–432 MHz): onde estão os radiantes, quais hot spots usar, quando o percurso funciona melhor e quanto sinal chega.
Por Costantino Cerrotta IC8TEM. Gratuito, para Windows, Linux, Raspberry Pi e Mac. Interface em 37 idiomas (eslovaco adicionado em 27/11/2026), wiki e manuais em 36.

![Cálculo de previsão: vista do céu, mapa do percurso e hot spots](docs/screenshots/readme/en-1.png)

## O que faz
- **Cálculo de previsão**: vista do céu com os radiantes, mapa do percurso com Hot A / Hot B, lóbulo da antena, zonas PREV e melhores rumos; uma faixa de resumo com a eficiência no momento escolhido (data e horas de −12 a +36 h).
- **Cálculo de eficiência** hora a hora para cada chuva, comparado com a fórmula de DH9GCD, com as configurações prontas *Cautelosa* (padrão) e *Como DJ5HG*.
- **Geometria e perda de percurso**: perda de percurso (McKinley, ITU-R P.843) e balanço de enlace com valores cautelosos.
- **Dados ao vivo**: fluxo dos radares de meteoros SKiYMET (Collm, Sodankylä) com uma estimativa em 50/144/432 MHz, o radar GRAVES, coleta de spots MS de DX cluster, Reverse Beacon Network e PSKReporter (também MQTT), tráfego ao vivo em um mapa.
- **Documentos técnicos**: fontes com comparações, manual de cálculo e explicação da eficiência com todas as equações.

![Cálculo de eficiência horária](docs/screenshots/readme/en-2.png)

![Fluxo do radar de meteoros](docs/screenshots/readme/en-3.png)

## Instalação
Na página **[Releases](https://github.com/ic8tem/YA-MS/releases/latest)**:
- **Windows**: `...-windows-x64-setup.exe` (32 bits: `...-windows-x86-setup.exe`, ARM/Snapdragon: `...-windows-arm64-setup.exe`) ou o zip portátil;
- **Linux**: `ya-ms_..._amd64.deb` ou `...-linux-x64.tar.gz`;
- **Fedora, openSUSE**: `ya-ms-....x86_64.rpm` ou `.aarch64.rpm` / `.armv7hl.rpm` (`sudo dnf install` / `sudo zypper install`);
- **Arch, Manjaro, Arch Linux ARM**: `ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst` (`sudo pacman -U`);
- **Slackware64, Slackware ARM64**: `ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz` (`installpkg`);
- **AppImage**: `YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`;
- **Flatpak** (Linux x86_64): `YA-MS-...-linux-x86_64.flatpak` (`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`; para atualizar, instale o novo pacote);
- **FreeBSD amd64** (experimental, não testado): `YA-MS-...-freebsd-amd64-sperimentale.tar.gz` (veja `LEGGIMI-FREEBSD.txt`);
- **Alpine Linux** (musl): `YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`;
- **Raspberry Pi**: `ya-ms_..._arm64.deb` / `_armhf.deb` ou os tar.gz de 64 e 32 bits;
- **Linux ARM** (ex. Slackware ARM64, placas armv7l): `...-linux-arm64.tar.gz` ou `...-linux-armv7l.tar.gz`;
- **Mac**: `...-mac-apple-silicon.dmg` ou `...-mac-intel.dmg` (ou o app.zip). Se o macOS bloquear a primeira execução: Ajustes do Sistema > Privacidade e Segurança > **Abrir Mesmo Assim**. No macOS 11-13: os pacotes `...-mac-legacy-...` (.NET 8).
- **Mac com Homebrew**: `brew tap ic8tem/tap`, `brew trust --cask ic8tem/tap/ya-ms`, `brew install --cask ic8tem/tap/ya-ms` (instala em Aplicativos/YA-MS);

Os dados ficam na pasta `data` ao lado do programa. Instruções completas na **[wiki](https://github.com/ic8tem/YA-MS/wiki)** e em `LEGGIMI.txt`.

A partir da 1.8.0 o YA-MS verifica sozinho no GitHub se há uma nova versão e se atualiza com um clique (botão **Atualizações** na parte inferior), mantendo a pasta `data`; se faltarem arquivos do programa, oferece baixá-los novamente.

## Fonte principal
C. Cerrotta IC8TEM, G. Sartori IV3GTH, «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026 (Meteor scatter: como alcançar toda a Europa em VHF o ano inteiro sem grandes recursos). As outras fontes estão listadas no programa e na wiki.

## Compilação
Os instaladores são gerados pelo GitHub Actions (`.github/workflows/build.yml`) sempre que o branch `release` é atualizado (versão a partir do arquivo `VERSION`). Localmente: `dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`. Os documentos em todos os idiomas são reconstruídos com `tools/build_documenti.sh`.

Os dados de radar pertencem aos seus proprietários (Universidade de Leipzig / IAP Kühlungsborn, Observatório Geofísico de Sodankylä).

## Licença
O YA-MS é gratuito para qualquer uso não comercial (pessoal, radioamadorismo, estudo e pesquisa, também por escolas, associações e órgãos públicos) sob a PolyForm Noncommercial License 1.0.0 (arquivo [LICENSE.md](LICENSE.md); o texto em inglês é o que vale). O uso comercial não é permitido sem a autorização do autor. É distribuído sem qualquer garantia. As versões até a 1.8.27 continuam sob a GNU GPL-3.0. Aviso e partes de terceiros: [NOTICE.md](NOTICE.md).

## Apoie o projeto
O YA-MS é gratuito. Se ele for útil para você, pode me pagar um café no **[Ko-fi](https://ko-fi.com/ic8tem)**.
