[English](Settings-and-Data-Folder) · [Italiano](Settings-and-Data-Folder-it) · [Deutsch](Settings-and-Data-Folder-de) · [Nederlands](Settings-and-Data-Folder-nl) · [Français](Settings-and-Data-Folder-fr) · **Español** · [Português](Settings-and-Data-Folder-pt) · [Português (Brasil)](Settings-and-Data-Folder-pt-br) · [Dansk](Settings-and-Data-Folder-da) · [Norsk](Settings-and-Data-Folder-nb) · [Svenska](Settings-and-Data-Folder-sv) · [Íslenska](Settings-and-Data-Folder-is) · [Eesti](Settings-and-Data-Folder-et) · [Lietuvių](Settings-and-Data-Folder-lt) · [Latviešu](Settings-and-Data-Folder-lv) · [Polski](Settings-and-Data-Folder-pl) · [Čeština](Settings-and-Data-Folder-cs) · [Magyar](Settings-and-Data-Folder-hu) · [Română](Settings-and-Data-Folder-ro) · [Ελληνικά](Settings-and-Data-Folder-el) · [Русский](Settings-and-Data-Folder-ru) · [Українська](Settings-and-Data-Folder-uk) · [Türkçe](Settings-and-Data-Folder-tr) · [Afrikaans](Settings-and-Data-Folder-af) · [العربية](Settings-and-Data-Folder-ar) · [עברית](Settings-and-Data-Folder-he) · [اردو](Settings-and-Data-Folder-ur) · [हिन्दी](Settings-and-Data-Folder-hi) · [বাংলা](Settings-and-Data-Folder-bn) · [ไทย](Settings-and-Data-Folder-th) · [Bahasa Indonesia](Settings-and-Data-Folder-id) · [Tagalog](Settings-and-Data-Folder-tl) · [日本語](Settings-and-Data-Folder-ja) · [한국어](Settings-and-Data-Folder-ko) · [中文](Settings-and-Data-Folder-zh) · [中文 (繁體)](Settings-and-Data-Folder-zh-tw)

# Ajustes y carpeta de datos

## La pestaña Ajustes

La pestaña Ajustes reúne el funcionamiento general del programa: Aspecto (letra, tema e idioma), Actualizaciones del programa (comprobación en GitHub al arrancar y cada 30 minutos, actualizaciones automáticas y silenciosas, Comprobar ahora), Fuentes en directo (actualización automática cada 5 minutos), RMOB (observador, descarga inmediata y recogida automática) y Programa (filas de mandos y carpeta de datos). Los parámetros del cálculo siguen en las filas de mandos sobre las pestañas.

**Modo compacto**: El modo compacto pliega al arrancar las filas de mandos, acorta la franja de horizontes y oculta las descripciones largas (quedan en las ayudas emergentes): útil en portátiles de 13-15 pulgadas.

## La barra de pestañas

En el extremo derecho de la barra de pestañas, de derecha a izquierda:

| Control | Qué hace |
|---|---|
| **Idioma** (lista) | Idioma de la interfaz; ver [Idioma](#idioma) |
| **Controles ▴ / ▾** | Pliega o despliega las dos filas de controles encima de las pestañas; ver [Fuente de letra y Controles](#fuente-de-letra-y-controles) |

Al cambiar el idioma o el tema se guardan los ajustes y **se reconstruye la ventana** en la misma posición y tamaño, en la misma pestaña: no hace falta reiniciar.

## Idioma

36 idiomas de interfaz, los mismos que YAEC y E-LAYER ANALYZER (los términos comunes con YAEC se traducen igual):

| Idioma | Código | Archivo |
|---|---|---|
| Italiano | `it` | ninguno: el italiano es el idioma base (las claves) |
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

En el primer arranque YA-MS usa el **idioma del sistema** si es uno de estos; si no, el italiano. Los números y las fechas siguen el idioma elegido (p. ej. punto decimal en inglés, coma en italiano y alemán). Cualquier texto que falte en un archivo de traducción se muestra en italiano. En Linux, el chino, el japonés, el coreano, el árabe, el hebreo, el urdu, el hindi y el bengalí necesitan fuentes adecuadas (p. ej. las familias Noto): ver [Problemas](Troubleshooting-FAQ-es#linux-el-texto-japonés-aparece-como-cuadraditos).

El documento [Explicación del cálculo de la eficiencia](Efficiency-Explanation-es) sigue el idioma de la interfaz; el manual de cálculo está en `doc/` (italiano) y en `doc/manuali/` (los otros 35 idiomas).

## Esquemas de colores

La lista **Tema** ofrece 12 esquemas, los mismos del programa EME del autor, YAEC, más la paleta original de YA-MS:

| Esquema | Descripción |
|---|---|
| **Claro** | por defecto |
| **Noche** | tonos azul oscuro, para usar de noche |
| **Negro** | fondo negro, para la oscuridad y para pantallas OLED |
| Pastel celeste · Pastel naranja · Pastel aguamarina · Pastel verde · Pastel rosa · Pastel lila · Pastel índigo · Pastel marrón | ocho esquemas pastel claros |
| **Estela meteórica** | el estilo original de YA-MS (hasta la versión 1.2.0): violeta nocturno con celeste, violeta, verde claro, amarillo y naranja |

El esquema se aplica a todas las pestañas y se guarda en `config.ini` (clave `tema`).

## Fuente de letra y Controles

- **Fuente de letra** (Ajustes): amplía **todo el texto** del **85 al 140 %** en pasos del 5 %; líneas, círculos y mapas mantienen su tamaño. Con fuentes grandes las pestañas pasan a una segunda línea y las tarjetas crecen.
- **Controles**: con fuentes grandes o una pantalla pequeña, pliega las dos filas de controles para dejar sitio a mapas y gráficos. El estado se recuerda.

## Carpeta de datos

Todos los datos y ajustes están en una única carpeta **`data`** **junto al programa**, sin AppData ni carpetas del sistema:

| Sistema | Programa | Datos |
|---|---|---|
| Windows (instalador) | `C:\YA-MS\YA-MS.exe` | `C:\YA-MS\data` |
| Windows (portable) | donde lo hayas descomprimido | `data` junto a `YA-MS.exe` |
| Linux | `~/YA-MS/YA-MS` | `~/YA-MS/data` |
| macOS | `~/YA-MS/YA-MS.app` | `~/Library/Application Support/YA-MS` |

Al arrancar, el programa crea la carpeta si hace falta y copia solo los archivos iniciales **que faltan**: los archivos que hayas modificado nunca se sobrescriben. Los archivos de traducción de `data/lingue` son archivos del programa y se sustituyen cuando los de la nueva versión son más recientes.

### Archivos que puedes editar

| Archivo | Contenido |
|---|---|
| `sciami.csv` | Catálogo de lluvias (valores IMO y valores de trabajo); ver [Lluvias](Showers-es#editar-el-catálogo) |
| `massimi_imo.csv` | Fechas y horas de los máximos publicadas por la IMO (2026, 2027): **añade aquí los años nuevos** |
| `ant_radiante.csv` | Posición de la Fuente Antihelio (tabla 6 de la IMO) |
| `fonti_radar.csv` | Direcciones de los radares; `attivo=1` descarga, `0` ignora |
| `regole_sperimentali.csv` | Constantes y reglas usadas, cada una con su fuente (referencia) |
| `lingue/<code>.txt` | Traducciones de la interfaz; ver [Contribuir](Contributing-and-Contacts-es#traducciones) |
| `config.ini` | Ajustes (ver abajo) |

### Archivos creados por el programa

| Archivo / carpeta | Contenido |
|---|---|
| `config.ini` | Ajustes |
| `flusso_collm.csv` | Archivo histórico horario del flujo de Collm |
| `quote_collm.csv` | Archivo histórico de las alturas de las estelas |
| `radar/` | Últimas imágenes de radar y archivos RMOB |
| `mappa/` | Costas y fronteras de Natural Earth (descargadas en el primer arranque) |
| `adif_quadrati.csv` | Cuadrículas del último ADIF cargado |
| `efficienza_spiegazione.txt`, `.docx` | El [documento de explicación](Efficiency-Explanation-es) |
| `backup/` | Copias de los archivos del programa sustituidos por una actualización (una carpeta por versión) |
| `aggiornamento/` | Paquete descargado durante una actualización (se borra en el siguiente arranque) |

## config.ini

Texto plano, un `clave=valor` por línea (las líneas que empiezan por `#` o `;` son comentarios). El programa lo escribe al cerrarse, así que **edítalo con YA-MS cerrado**. Las claves que te puede interesar conocer:

| Clave | Por defecto | Significado |
|---|---|---|
| `mio_locator`, `mia_quota_m` | JN70CN, 62 | Tu locator y altura (m) |
| `dx_locator`, `dx_quota_m` | JO62QM, 50 | Locator y altura del corresponsal (m) |
| `banda_MHz` | 144 | Banda (28, 50, 70, 144, 222, 432) |
| `quota_scie_km`, `quota_da_radar` | 90, 1 | Altura de las estelas (km); 1 = usar la moda de Collm |
| `elevazione_lobo_gradi` | 0 | Elevación del lóbulo (°) |
| `boom_m` | 4.6 | Longitud del boom de la Yagi (m) |
| `hot_spot_km` | 150 | Distancia de Hot A / Hot B al punto medio (30–400 km) |
| `lingua` | sistema / `it` | Código de idioma (uno de los 36 códigos de arriba, p. ej. `it`, `en`, `de`) |
| `tema` | `chiaro` | Esquema de colores: `chiaro` (Claro), `scuro` (Noche), `nero` (Negro), `pastello-azzurro`, `pastello-arancione`, `pastello-acquamarina`, `pastello-verde`, `pastello-rosa`, `pastello-lilla`, `pastello-indaco`, `pastello-marrone`, `scia` (Estela meteórica) |
| `carattere_pct` | 100 | Tamaño de letra (85–140 %) |
| `comandi_visibili` | 1 | 1 = filas de controles visibles, 0 = plegadas |
| `mostra_mappa`, `vista_alto` | 1, 1 | Mapa de Europa, vista desde arriba en la Bóveda celeste |
| `aggiornamento_automatico` | 1 | Comprobación automática de las fuentes cada 5 minutos |
| `esponente_lambda` | 3 | Exponente λ en la pestaña Flujo radar |
| `potenza_W`, `guadagno_dBi`, `sensibilita_dBm`, `densita_esponente_q` | 400, 14, −130, 14 | Datos de entrada del balance del enlace |
| `prev_frequenza_MHz`, `prev_esponente`, `prev_fattore_stazione` | 144, 3, 1 | Previsión experimental: frecuencia, k, K |
| `rmob_osservatore` | vacío | Nombre del observador RMOB |
| `rmob_automatico` | 0 | Descarga automática de RMOB (actívala solo con el permiso de RMOB) |
| `rmob_url` | `https://rmob.org/index.php/livedata/live_datas/{NOME}_{MMAAAA}rmob.TXT` | Plantilla de dirección de RMOB |
| `graves_sequenza` | 0 | Secuencia del haz de GRAVES: 0 = 0,8 s (2021), 1 = 3,2 s (2007) |
| `controlla_aggiornamenti` | 1 | Comprobar versiones nuevas en GitHub al arrancar (una vez al día); 0 = no |
| `aggiornamenti_salta` | vacío | Versión para la que elegiste *Omitir esta versión* |

## Privacidad

YA-MS no recoge ningún dato ni muestra publicidad. Se conecta a internet solo para descargar datos públicos: las imágenes de los radares de Collm y Sodankylä, el mapa de Natural Earth (primer arranque) y, si lo pides, un archivo RMOB.
