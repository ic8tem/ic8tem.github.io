<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**Propagação troposférica VHF/UHF ao vivo para radioamadores — por IC8TEM**

LIVETROPOVHF reúne em um único mapa a previsão de tropo e o que realmente está acontecendo no ar de 144 MHz para cima.

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## O que faz
- **Previsão** – mapas de tropo de Hepburn e F5LEN, mesclados no mundo inteiro; isóbaras, isotermas de 850 hPa e inversão térmica (Open-Meteo).
- **Ao vivo** – spots de DX clusters (ON0DXK, DXMAPS com skimmer RBN, S50CLX), RBN e DM4X, PSKReporter (MQTT), suas próprias decodificações do WSJT-X / JTDX / MSHV (UDP), QSOs deduzidos de RR73/73.
- **Dados limpos** – somente 144 MHz para cima (GRAVES 143.050 mantido); meteor scatter, EME, QO-100 e falsos ouvintes filtrados; percursos acima de 1000 km retidos até serem confirmados.
- **Locators** – sempre com 6 caracteres: CALL3.TXT, entradas manuais, arquivos em camadas, correções automáticas a partir de DM4X/RBN, atualizações do MMMonVHF e G7VRD como última fonte.
- **Previsão própria (experimental, 1.2.0)** – mapa de ganho calculado a partir dos perfis verticais do GFS (Bean & Dutton, Kerr), previsão de sinal entre duas estações sobre o terreno Copernicus GLO-30 (SRTM1 antes da 1.3.2) (difração, troposcatter, dutos, ruído ITU-R P.372), contornos de ganho opcionais, isóbaras e linhas de inversão. Também na versão para Windows 7 a partir da 1.2.3.
- **Abas (cinco grupos)** – Mapa; Previsões (própria β, Hepburn, F5LEN); GRAVES; Dados e fontes; Guias. Lista antiga: Mapa, Hepburn, F5LEN, Previsão (experimental), GRAVES, Relatos suspeitos (autoaprendizado), Coleta de dados, três manuais técnicos com fontes.
- **Portátil** – tudo ao lado do programa (LIVETROPOVHF.ini, LIVETROPOVHF.db, Dati\\): nada de registro, nada de AppData. Interface em 36 idiomas.

## Download
Baixe a versão mais recente em **[Releases](../../releases/latest)**:
- **Windows 10/11**: `LIVETROPOVHF-…-windows-x64-setup.exe` (instala em `C:\LIVETROPOVHF`, sem direitos de administrador) ou o zip portátil; há também versões x86 e ARM64.
- **Windows 7 SP1 / 8.1**: `LIVETROPOVHF-…-windows7-x64-setup.exe` (ou x86, ou o zip portátil): uma versão nativa para .NET Framework 4.8.
- **Linux**: `.deb`, `.rpm`, Arch `.pkg.tar.zst`, Slackware `.txz`, `AppImage`, `tar.gz`; **Raspberry Pi** 64/32 bits; **Alpine**.
- **Mac**: `.dmg` para Apple Silicon ou Intel.

Para compilar a partir do código-fonte no Windows: clique duas vezes em `build-win64.bat` (ele instala localmente o SDK do .NET 10 se estiver faltando).

## Windows 7 SP1 / 8.1
A versão padrão para Windows usa o .NET 10, que não inicia no Windows 7 (*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*); os pacotes .NET 6 da 1.0.1 também não iniciavam em todos os Windows 7.
- A partir da **1.0.2** os pacotes **`-windows7-x64`** e **`-windows7-x86`** (instalador ou zip portátil) são um programa separado escrito para o **.NET Framework 4.8** com uma janela WinForms (pasta `Win7` no código-fonte). Motor, mapa e visualização do GRAVES são o mesmo código da versão padrão; a janela e o desenho (GDI+) foram reescritos. Mesmas abas, mesmos 36 idiomas.
- Requer o **Microsoft .NET Framework 4.8** (incluído no Windows 10/11, download gratuito para Windows 7 SP1 e 8.1): o instalador verifica e abre a página de download da Microsoft se estiver faltando.
- Ausentes no Windows 7: leitura OCR dos eixos dos mapas e a bancada de calibração manual (as regiões de Hepburn e F5LEN têm extensões de fábrica, então na prática nada muda).
- Se você instalou a 1.0.0 ou a 1.0.1 no Windows 7, baixe manualmente o instalador `windows7` e instale-o por cima do antigo. Configurações e dados são mantidos; a partir daí as atualizações são automáticas. Detalhes: [Wiki – Windows 7 e 8.1](../../wiki/Windows-7-e-8.1).

## Atualizações automáticas
A cada 30 minutos o programa verifica a última Release e, se for mais nova, baixa o pacote portátil para sua plataforma e substitui os próprios arquivos silenciosamente; a nova versão começa na próxima execução. Configurações, arquivo, `Dati\` e `CALL3.TXT` nunca são alterados.

## Documentação
- [Wiki](../../wiki) – início rápido, critérios de descarte, cores do mapa.
- [CHANGELOG.md](CHANGELOG.md) – histórico de versões.
- No programa: abas *Funzionamento*, *Costruzione della mappa*, *Come si forma la tropo* (em italiano, exportáveis para Word).

## Créditos
Mapas de tropo: W. R. Hepburn (DX Info Centre), F5LEN. Meteorologia: NOAA GFS (NOMADS) e Open-Meteo; clima radioelétrico do ECMWF ERA5 via Open-Meteo (Copernicus Climate Change Service, CC BY 4.0). Terreno: Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 e © Airbus Defence and Space GmbH 2014–2018, fornecido no âmbito do COPERNICUS pela União Europeia e pela ESA). Modelos de propagação: NTIA/ITS Irregular Terrain Model (obra do Governo dos EUA), ITU-R P.452, P.617, P.453, NBS TN101. Linhas costeiras: Natural Earth. Spots: DX clusters, Reverse Beacon Network, DM4X, PSKReporter. Banco de dados de indicativos: CALL3.TXT / MMMonVHF, API de locators G7VRD. Dados do GRAVES: PE1ITR e o projeto YA-MS.

Agradecimentos a **I5MZY Massimo Zannoni** pelos testes no Windows 7 e no Windows 8.

## Licença
LIVETROPOVHF é software livre sob a **GNU General Public License v3.0** ([LICENSE](LICENSE)): você pode usá-lo, estudá-lo, compartilhá-lo e modificá-lo; as versões modificadas que você distribuir devem continuar sob a GPL-3.0, com seu código-fonte. Nenhuma garantia.

Componentes de terceiros (todos compatíveis com a GPL-3.0): Avalonia (MIT), MQTTnet (MIT), Microsoft.Data.Sqlite e System.Text.Json (MIT), SQLite (domínio público), port do ITM a partir do código NTIA/ITS (obra do Governo dos EUA). Os dados são baixados durante a execução de seus fornecedores e não são redistribuídos aqui (dados ITU-R, Copernicus DEM, GFS, ERA5, mapas e redes de spots mantêm seus próprios termos).

---
*Software para uso radioamador. As previsões são indicações, não garantias.*
