[English](Settings-and-Data-Folder) · [Italiano](Settings-and-Data-Folder-it) · [Deutsch](Settings-and-Data-Folder-de) · [Nederlands](Settings-and-Data-Folder-nl) · [Français](Settings-and-Data-Folder-fr) · [Español](Settings-and-Data-Folder-es) · [Português](Settings-and-Data-Folder-pt) · **Português (Brasil)** · [Dansk](Settings-and-Data-Folder-da) · [Norsk](Settings-and-Data-Folder-nb) · [Svenska](Settings-and-Data-Folder-sv) · [Íslenska](Settings-and-Data-Folder-is) · [Eesti](Settings-and-Data-Folder-et) · [Lietuvių](Settings-and-Data-Folder-lt) · [Latviešu](Settings-and-Data-Folder-lv) · [Polski](Settings-and-Data-Folder-pl) · [Čeština](Settings-and-Data-Folder-cs) · [Magyar](Settings-and-Data-Folder-hu) · [Română](Settings-and-Data-Folder-ro) · [Ελληνικά](Settings-and-Data-Folder-el) · [Русский](Settings-and-Data-Folder-ru) · [Українська](Settings-and-Data-Folder-uk) · [Türkçe](Settings-and-Data-Folder-tr) · [Afrikaans](Settings-and-Data-Folder-af) · [العربية](Settings-and-Data-Folder-ar) · [עברית](Settings-and-Data-Folder-he) · [اردو](Settings-and-Data-Folder-ur) · [हिन्दी](Settings-and-Data-Folder-hi) · [বাংলা](Settings-and-Data-Folder-bn) · [ไทย](Settings-and-Data-Folder-th) · [Bahasa Indonesia](Settings-and-Data-Folder-id) · [Tagalog](Settings-and-Data-Folder-tl) · [日本語](Settings-and-Data-Folder-ja) · [한국어](Settings-and-Data-Folder-ko) · [中文](Settings-and-Data-Folder-zh) · [中文 (繁體)](Settings-and-Data-Folder-zh-tw)

# Configurações e pasta de dados

## A aba Configurações

A aba Configurações reúne o funcionamento geral do programa: Aparência (fonte, tema e idioma), Atualizações do programa (verificação no GitHub ao iniciar e a cada 30 minutos, atualizações automáticas e silenciosas, Verificar agora), Fontes ao vivo (atualização automática a cada 5 minutos), RMOB (observador, download imediato e coleta automática) e Programa (linhas de comandos e pasta de dados). Os parâmetros do cálculo ficam nas linhas de comandos acima das abas.

**Modo compacto**: O modo compacto recolhe na inicialização as linhas de comandos, encurta a faixa dos horizontes e esconde as descrições longas (ficam nas dicas): útil em notebooks de 13-15 polegadas.

## A barra de abas

Na extremidade direita da barra de abas, da direita para a esquerda:

| Comando | O que faz |
|---|---|
| **Idioma** (lista) | Idioma da interface; veja [Idioma](#idioma) |
| **Comandos ▴ / ▾** | Oculta ou mostra as duas linhas de comandos acima das abas; veja [Fonte e Comandos](#fonte-e-comandos) |

Ao mudar o idioma ou o tema as configurações são salvas e **a janela é reconstruída** na mesma posição e tamanho, na mesma aba: não é preciso reiniciar.

## Idioma

36 idiomas de interface, os mesmos do YAEC e do E-LAYER ANALYZER (os termos comuns com o YAEC são traduzidos da mesma forma):

| Idioma | Código | Arquivo |
|---|---|---|
| Italiano | `it` | nenhum: o italiano é o idioma base (as chaves) |
| English | `en` | `data/lingue/en.txt` |
| Deutsch | `de` | `data/lingue/de.txt` |
| Français | `fr` | `data/lingue/fr.txt` |
| Español | `es` | `data/lingue/es.txt` |
| Português (Portugal) | `pt` | `data/lingue/pt.txt` |
| Português (Brasil) | `pt-br` | `data/lingue/pt-br.txt` |
| Nederlands | `nl` | `data/lingue/nl.txt` |
| Svenska | `sv` | `data/lingue/sv.txt` |
| Norsk (bokmål) | `nb` | `data/lingue/nb.txt` |
| Dansk | `da` | `data/lingue/da.txt` |
| Íslenska | `is` | `data/lingue/is.txt` |
| Eesti | `et` | `data/lingue/et.txt` |
| Latviešu | `lv` | `data/lingue/lv.txt` |
| Lietuvių | `lt` | `data/lingue/lt.txt` |
| Polski | `pl` | `data/lingue/pl.txt` |
| Čeština | `cs` | `data/lingue/cs.txt` |
| Magyar | `hu` | `data/lingue/hu.txt` |
| Română | `ro` | `data/lingue/ro.txt` |
| Ελληνικά | `el` | `data/lingue/el.txt` |
| Русский | `ru` | `data/lingue/ru.txt` |
| Українська | `uk` | `data/lingue/uk.txt` |
| Türkçe | `tr` | `data/lingue/tr.txt` |
| Afrikaans | `af` | `data/lingue/af.txt` |
| العربية | `ar` | `data/lingue/ar.txt` |
| עברית | `he` | `data/lingue/he.txt` |
| اردو | `ur` | `data/lingue/ur.txt` |
| हिन्दी | `hi` | `data/lingue/hi.txt` |
| বাংলা | `bn` | `data/lingue/bn.txt` |
| ไทย | `th` | `data/lingue/th.txt` |
| Bahasa Indonesia | `id` | `data/lingue/id.txt` |
| Tagalog | `tl` | `data/lingue/tl.txt` |
| 中文 (简体) | `zh` | `data/lingue/zh.txt` |
| 中文 (繁體) | `zh-tw` | `data/lingue/zh-tw.txt` |
| 日本語 | `ja` | `data/lingue/ja.txt` |
| 한국어 | `ko` | `data/lingue/ko.txt` |

Na primeira inicialização o YA-MS usa o **idioma do sistema** se for um destes; caso contrário, o italiano. Os números e as datas seguem o idioma escolhido (p. ex. ponto decimal em inglês, vírgula em italiano e alemão). Qualquer texto ausente em um arquivo de tradução é mostrado em italiano. No Linux, o chinês, o japonês, o coreano, o árabe, o hebraico, o urdu, o hindi e o bengali precisam de fontes adequadas (p. ex. as famílias Noto): veja [Problemas](Troubleshooting-FAQ-pt-br#linux-o-texto-japonês-aparece-como-quadradinhos).

O documento [Explicação do cálculo da eficiência](Efficiency-Explanation-pt-br) segue o idioma da interface; o manual de cálculo está em `doc/` (italiano) e em `doc/manuali/` (os outros 35 idiomas).

## Esquemas de cores

A lista **Tema** oferece 12 esquemas, os mesmos do programa EME do autor, o YAEC, mais a paleta original do YA-MS:

| Esquema | Descrição |
|---|---|
| **Claro** | padrão |
| **Noite** | tons de azul-escuro, para usar à noite |
| **Preto** | fundo preto, para ambientes escuros e para telas OLED |
| Pastel azul-claro · Pastel laranja · Pastel água-marinha · Pastel verde · Pastel rosa · Pastel lilás · Pastel índigo · Pastel marrom | oito esquemas pastel claros |
| **Rastro meteórico** | o estilo original do YA-MS (até a versão 1.2.0): violeta noturno com azul-claro, violeta, verde-claro, amarelo e laranja |

O esquema se aplica a todas as abas e é salvo em `config.ini` (chave `tema`).

## Fonte e Comandos

- **Fonte** (Configurações): amplia **todo o texto** de **85 a 140 %** em passos de 5 %; linhas, círculos e mapas mantêm o tamanho. Com fonte grande as abas passam para uma segunda linha e os cartões crescem.
- **Comandos**: com fonte grande ou uma tela pequena, oculte as duas linhas de comandos para deixar espaço para mapas e gráficos. A escolha fica memorizada.

## Pasta de dados

Todos os dados e configurações estão em uma única pasta **`data`** **ao lado do programa**, sem AppData nem pastas do sistema:

| Sistema | Programa | Dados |
|---|---|---|
| Windows (instalador) | `C:\YA-MS\YA-MS.exe` | `C:\YA-MS\data` |
| Windows (portátil) | onde você o extraiu | `data` ao lado de `YA-MS.exe` |
| Linux | `~/YA-MS/YA-MS` | `~/YA-MS/data` |
| macOS | `~/YA-MS/YA-MS.app` | `~/Library/Application Support/YA-MS` |

Na inicialização, o programa cria a pasta se necessário e copia apenas os arquivos iniciais **ausentes**: os arquivos que você alterou nunca são substituídos. Os arquivos de tradução em `data/lingue` são arquivos do programa e são substituídos quando os da nova versão são mais recentes.

### Arquivos que você pode editar

| Arquivo | Conteúdo |
|---|---|
| `sciami.csv` | Catálogo de chuvas (valores IMO e valores de trabalho); veja [Chuvas](Showers-pt-br#editar-o-catálogo) |
| `massimi_imo.csv` | Datas e horas dos máximos publicadas pela IMO (2026, 2027): **acrescente aqui os anos novos** |
| `ant_radiante.csv` | Posição da Fonte Anti-helion (tabela 6 da IMO) |
| `fonti_radar.csv` | Endereços dos radares; `attivo=1` baixa, `0` ignora |
| `regole_sperimentali.csv` | Constantes e regras usadas, cada uma com a sua fonte (referência) |
| `lingue/<code>.txt` | Traduções da interface; veja [Contribuir](Contributing-and-Contacts-pt-br#traduções) |
| `config.ini` | Configurações (veja abaixo) |

### Arquivos criados pelo programa

| Arquivo / pasta | Conteúdo |
|---|---|
| `config.ini` | Configurações |
| `flusso_collm.csv` | Arquivo horário do fluxo de Collm |
| `quote_collm.csv` | Arquivo das altitudes dos rastros |
| `radar/` | Últimas imagens de radar e arquivos RMOB |
| `mappa/` | Costas e fronteiras do Natural Earth (baixadas na primeira inicialização) |
| `adif_quadrati.csv` | Quadrados do último ADIF carregado |
| `efficienza_spiegazione.txt`, `.docx` | O [documento de explicação](Efficiency-Explanation-pt-br) |
| `backup/` | Cópias dos arquivos do programa substituídos por uma atualização (uma pasta por versão) |
| `aggiornamento/` | Pacote baixado durante uma atualização (apagado na inicialização seguinte) |

## config.ini

Texto simples, um `chave=valor` por linha (as linhas que começam com `#` ou `;` são comentários). O programa o grava ao fechar, por isso **edite-o com o YA-MS fechado**. As chaves que você pode querer conhecer:

| Chave | Padrão | Significado |
|---|---|---|
| `mio_locator`, `mia_quota_m` | JN70CN, 62 | O seu locator e altitude (m) |
| `dx_locator`, `dx_quota_m` | JO62QM, 50 | Locator e altitude do correspondente (m) |
| `banda_MHz` | 144 | Banda (28, 50, 70, 144, 222, 432) |
| `quota_scie_km`, `quota_da_radar` | 90, 1 | Altitude dos rastros (km); 1 = usar a moda de Collm |
| `elevazione_lobo_gradi` | 0 | Elevação do lóbulo (°) |
| `boom_m` | 4.6 | Comprimento do boom da Yagi (m) |
| `hot_spot_km` | 150 | Distância de Hot A / Hot B ao ponto médio (30–400 km) |
| `lingua` | sistema / `it` | Código do idioma (um dos 36 códigos acima, p. ex. `it`, `en`, `de`) |
| `tema` | `chiaro` | Esquema de cores: `chiaro` (Claro), `scuro` (Noite), `nero` (Preto), `pastello-azzurro`, `pastello-arancione`, `pastello-acquamarina`, `pastello-verde`, `pastello-rosa`, `pastello-lilla`, `pastello-indaco`, `pastello-marrone`, `scia` (Rastro meteórico) |
| `carattere_pct` | 100 | Tamanho da fonte (85–140 %) |
| `comandi_visibili` | 1 | 1 = linhas de comandos visíveis, 0 = ocultas |
| `mostra_mappa`, `vista_alto` | 1, 1 | Mapa da Europa, vista de cima na Abóbada celeste |
| `aggiornamento_automatico` | 1 | Verificação automática das fontes a cada 5 minutos |
| `esponente_lambda` | 3 | Expoente λ na aba Fluxo radar |
| `potenza_W`, `guadagno_dBi`, `sensibilita_dBm`, `densita_esponente_q` | 400, 14, −130, 14 | Dados de entrada do balanço do enlace |
| `prev_frequenza_MHz`, `prev_esponente`, `prev_fattore_stazione` | 144, 3, 1 | Previsão experimental: frequência, k, K |
| `rmob_osservatore` | vazio | Nome do observador RMOB |
| `rmob_automatico` | 0 | Download automático do RMOB (ative-a só com autorização do RMOB) |
| `rmob_url` | `https://rmob.org/index.php/livedata/live_datas/{NOME}_{MMAAAA}rmob.TXT` | Modelo de endereço do RMOB |
| `graves_sequenza` | 0 | Sequência do feixe do GRAVES: 0 = 0,8 s (2021), 1 = 3,2 s (2007) |
| `controlla_aggiornamenti` | 1 | Procurar versões novas no GitHub ao iniciar (uma vez por dia); 0 = não |
| `aggiornamenti_salta` | vazio | Versão para a qual você escolheu *Pular esta versão* |

## Privacidade

O YA-MS não coleta dados nem mostra publicidade. Conecta-se à internet apenas para baixar dados públicos: as imagens dos radares de Collm e Sodankylä, o mapa do Natural Earth (primeira inicialização) e, se você pedir, um arquivo RMOB.
