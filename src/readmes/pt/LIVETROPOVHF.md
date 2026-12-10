<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**Propagação troposférica VHF/UHF em tempo real para radioamadores — de IC8TEM**

O LIVETROPOVHF junta num único mapa a previsão de tropo e o que está realmente a acontecer no ar, dos 144 MHz para cima.

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## O que faz
- **Previsão** – mapas de tropo de Hepburn e F5LEN, fundidos à escala mundial; isóbaras, isotérmicas a 850 hPa e inversão térmica (Open-Meteo).
- **Em direto** – spots dos DX clusters (ON0DXK, DXMAPS com skimmer RBN, S50CLX), RBN e DM4X, PSKReporter (MQTT), as tuas próprias descodificações WSJT-X / JTDX / MSHV (UDP), QSO deduzidos de RR73/73.
- **Dados limpos** – só 144 MHz e acima (GRAVES 143.050 mantido); meteor scatter, EME, QO-100 e falsos ouvintes filtrados; percursos acima de 1000 km retidos até serem confirmados.
- **Locators** – sempre de 6 caracteres: CALL3.TXT, entradas manuais, ficheiros por camadas, correções automáticas a partir de DM4X/RBN, atualizações MMMonVHF e G7VRD como última fonte.
- **Previsão própria (experimental, 1.2.0)** – mapa de ganho calculado a partir dos perfis verticais do GFS (Bean & Dutton, Kerr), previsão do sinal entre duas estações sobre o terreno Copernicus GLO-30 (SRTM1 antes da 1.3.2) (difração, troposcatter, ductos, ruído ITU-R P.372), contornos de ganho opcionais, isóbaras e linhas de inversão. Também na versão para Windows 7 a partir da 1.2.3.
- **Separadores (cinco grupos)** – Mapa; Previsões (própria β, Hepburn, F5LEN); GRAVES; Dados e fontes; Guias. Lista anterior: Mapa, Hepburn, F5LEN, Previsão (experimental), GRAVES, Relatórios suspeitos (autoaprendizagem), Recolha de dados, três manuais técnicos com fontes.
- **Portátil** – tudo ao lado do programa (LIVETROPOVHF.ini, LIVETROPOVHF.db, Dati\\): sem registo, sem AppData. Interface em 36 idiomas.

## Download
Obtém a versão mais recente em **[Releases](../../releases/latest)**:
- **Windows 10/11**: `LIVETROPOVHF-…-windows-x64-setup.exe` (instala em `C:\LIVETROPOVHF`, sem direitos de administrador) ou o zip portátil; também versões x86 e ARM64.
- **Windows 7 SP1 / 8.1**: `LIVETROPOVHF-…-windows7-x64-setup.exe` (ou x86, ou o zip portátil): uma versão nativa para .NET Framework 4.8.
- **Linux**: `.deb`, `.rpm`, Arch `.pkg.tar.zst`, Slackware `.txz`, `AppImage`, `tar.gz`; **Raspberry Pi** 64/32 bits; **Alpine**.
- **Mac**: `.dmg` para Apple Silicon ou Intel.

Para compilar a partir do código-fonte em Windows: faz duplo clique em `build-win64.bat` (instala localmente o SDK do .NET 10 se faltar).

## Windows 7 SP1 / 8.1
A versão standard para Windows usa o .NET 10, que não arranca no Windows 7 (*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*); os pacotes .NET 6 da 1.0.1 também não arrancavam em todos os Windows 7.
- A partir da **1.0.2** os pacotes **`-windows7-x64`** e **`-windows7-x86`** (setup ou zip portátil) são um programa separado escrito para o **.NET Framework 4.8** com uma janela WinForms (pasta `Win7` no código-fonte). Motor, mapa e vista GRAVES são o mesmo código da versão standard; a janela e o desenho (GDI+) foram reescritos. Os mesmos separadores, os mesmos 36 idiomas.
- Precisa do **Microsoft .NET Framework 4.8** (incluído no Windows 10/11, download gratuito para Windows 7 SP1 e 8.1): o setup verifica e abre a página de download da Microsoft se faltar.
- Em falta no Windows 7: leitura OCR dos eixos dos mapas e a bancada de calibração manual (as regiões Hepburn e F5LEN têm extensões de fábrica, por isso na prática nada muda).
- Se instalaste a 1.0.0 ou a 1.0.1 no Windows 7, descarrega manualmente o setup `windows7` e instala-o por cima do antigo. Definições e dados são mantidos; a partir daí as atualizações são automáticas. Detalhes: [Wiki – Windows 7 e 8.1](../../wiki/Windows-7-e-8.1).

## Atualizações automáticas
A cada 30 minutos o programa verifica a última Release e, se for mais recente, descarrega o pacote portátil para a sua plataforma e substitui os seus próprios ficheiros em silêncio; a nova versão arranca no lançamento seguinte. Definições, arquivo, `Dati\` e `CALL3.TXT` nunca são tocados.

## Documentação
- [Wiki](../../wiki) – início rápido, critérios de descarte, cores do mapa.
- [CHANGELOG.md](CHANGELOG.md) – histórico de versões.
- No programa: separadores *Funzionamento*, *Costruzione della mappa*, *Come si forma la tropo* (em italiano, exportáveis para Word).

## Créditos
Mapas de tropo: W. R. Hepburn (DX Info Centre), F5LEN. Meteorologia: NOAA GFS (NOMADS) e Open-Meteo; clima rádio do ECMWF ERA5 via Open-Meteo (Copernicus Climate Change Service, CC BY 4.0). Terreno: Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 e © Airbus Defence and Space GmbH 2014–2018, fornecido no âmbito do COPERNICUS pela União Europeia e pela ESA). Modelos de propagação: NTIA/ITS Irregular Terrain Model (obra do Governo dos EUA), ITU-R P.452, P.617, P.453, NBS TN101. Linhas de costa: Natural Earth. Spots: DX clusters, Reverse Beacon Network, DM4X, PSKReporter. Base de dados de indicativos: CALL3.TXT / MMMonVHF, API de locators G7VRD. Dados GRAVES: PE1ITR e o projeto YA-MS.

Obrigado a **I5MZY Massimo Zannoni** pelos testes em Windows 7 e Windows 8.

## Licença
O LIVETROPOVHF é software livre sob a **GNU General Public License v3.0** ([LICENSE](LICENSE)): podes usá-lo, estudá-lo, partilhá-lo e modificá-lo; as versões modificadas que distribuíres têm de continuar sob GPL-3.0, com o seu código-fonte. Sem garantia.

Componentes de terceiros (todos compatíveis com a GPL-3.0): Avalonia (MIT), MQTTnet (MIT), Microsoft.Data.Sqlite e System.Text.Json (MIT), SQLite (domínio público), port do ITM a partir do código NTIA/ITS (obra do Governo dos EUA). Os dados são descarregados durante a execução a partir dos respetivos fornecedores e não são redistribuídos aqui (dados ITU-R, Copernicus DEM, GFS, ERA5, mapas e redes de spots mantêm os seus próprios termos).

---
*Software para uso radioamador. As previsões são indicações, não garantias.*
