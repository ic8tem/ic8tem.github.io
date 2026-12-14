<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT, mapa continental](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

Controlo do rotor de antena com mapa azimutal, para Windows (também o 7), Linux, Raspberry Pi e Mac.
De Costantino Cerrotta IC8TEM, licença GPL-3.0-or-later. Primeira versão pública 0.1.0, **experimental**.

## O que faz

- **Mapa azimutal equidistante** centrado no teu locator, em dois formatos gerais: **continental** (raio à tua escolha, zoom com a roda do rato, quadrados do locator) e **mundial**. Mostra terras, costas e fronteiras (Natural Earth), círculos de distância, a greyline, o Sol e a Lua, o lóbulo da antena com a abertura de feixe que escolheres e a direção comandada. Um clique num ponto dá o seu locator, distância e rumo; um duplo clique roda a antena.
- **Rotores**: Prosistel (D e Combi-Track), Yaesu GS-232A/B (também k3ng, ERC e semelhantes), SPID Rot1Prog/Rot2Prog, EasyComm I/II, Hy-Gain DCU-1 / Rotor-EZ, e qualquer rotor Hamlib através do **rotctld**. Os protocolos foram reescritos a partir dos drivers do Hamlib.
- **Curso e overlap**: o curso por omissão é o do driver (0–360°, 0–450°, −180…540°); com o rotctld é lido do rotor configurado. Também pode ser escrito à mão (450, 500, 540°…). Com overlap o programa escolhe a rotação mais curta e, quando o rotor passa dos 360°, mostra o aviso **OVERLAP**.
- **Setores proibidos**: a antena nunca aponta para eles nem passa por eles. Um comando que precise deles é recusado com um aviso.
- **Horizonte do terreno** (opcional, apenas informativo). Usa as alturas do Copernicus DEM GLO-90 através do Open-Meteo. Avisa-te quando apontas para onde o horizonte está fechado, mas não te impede.
- **Seguimento** da Lua (efemérides do YAEC), do Sol, de satélites e de radiofontes (tabela do YAEC).
  - Os satélites usam SGP4 (SGP.NET), com elementos keplerianos da CelesTrak atualizados automaticamente e frequências do SatNOGS corrigidas para o Doppler.
  - Sem rotor de elevação, o seguimento é feito só em azimute.
- **Comandos de outros programas**:
  - PstRotator UDP (porta 12000)
  - N1MM Logger+ (12040)
  - Win-Test (9871)
  - AirScout (9872): o seguimento de aviões funciona também sem elevação
  - WSJT-X/JTDX/MSHV por UDP (2237)
  - os ficheiros de estado `wsjtx_status.txt` (WSJT-X, JTDX, NBMODES-IC8TEM) e `mshv_status.txt` (MSHV): quando escolhes uma estação no teu programa de FT8, a antena roda para ela, se os limites o permitirem.
- **CALL3.TXT**: pesquisa indicativo → locator, atualizada a partir das mesmas fontes do LIVETROPOVHF. As entradas feitas à mão ficam no topo.

![YA-ROT, mapa mundial com seguimento da Lua](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## Manual

O manual (em italiano) está na [wiki](https://github.com/ic8tem/YA-ROT/wiki): instalação, primeiro arranque, rotores, limites e overlap, mapa, seguimento, outros programas, CALL3.TXT, dados e ficheiros.

📄 [Guia Raspberry (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Guia Arduino/ESP32 (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## Compilação

Precisas do [SDK do .NET 8](https://dotnet.microsoft.com/download).

- Windows 10/11: `compila.bat` (ou `avvia.bat`, que compila no primeiro arranque)
- Windows 7/8: `compila_win7.bat`
- Linux, Raspberry Pi, Mac: `./compila.sh`

Todos os dados (definições, mapas, CALL3.TXT, TLE, horizonte, log) ficam na pasta `Dati` ao lado do programa, nunca em AppData.

## Créditos

- Protocolos dos rotores: [Hamlib](https://github.com/Hamlib/Hamlib) (driver Prosistel de IZ7CRX, gs232a, spid, easycomm, rotorez).
- Satélites: [SGP.NET](https://github.com/parzivail/SGP.NET) (MIT), [CelesTrak](https://celestrak.org), [SatNOGS DB](https://db.satnogs.org).
- Mapas: [Natural Earth](https://www.naturalearthdata.com) (domínio público).
- Alturas: Copernicus DEM GLO-90 (© DLR e Airbus, fornecido no âmbito do Copernicus) através do [Open-Meteo](https://open-meteo.com).
- Mensagens Win-Test/AirScout: [AirScout](https://github.com/dl2alf/AirScout) de DL2ALF.
- Lua, Sol e radiofontes: YAEC de IC8TEM.

## Agradecimentos

- IU6PPX Cristian e IC8FAX Giacobbe pela ideia e pelo pedido do programa.
- IK7FPV Giuseppe (Pino) e IK7IMK Nicola pelos primeiros testes e pela ajuda.
- IU5HIU Simona pelos testes em Linux e pela ajuda: graças a ela, o YA-ROT tem a lista de portas série que se atualiza sozinha, o host e a porta do rotctld na primeira configuração, as opções de linha de comandos (--help, --version, --view-cfg, --force-setup), o aviso quando as definições não podem ser guardadas e o teste automático com cliques reais do rato.
