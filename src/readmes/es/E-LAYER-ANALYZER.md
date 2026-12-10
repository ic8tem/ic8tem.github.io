<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – análisis de los modos de propagación VHF en los que interviene la capa E: esporádica E (también multisalto e intercontinental), FAI, meteor scatter (con el programa YA-MS integrado) y aurora radio.
De Costantino Cerrotta IC8TEM. .NET 8 + Avalonia, con el mismo aspecto que YA-MS.
Ningún dato en AppData: todo se queda en la carpeta `data`, junto al programa.

## Distribuciones y actualizaciones

| Sistema | Paquete (página Releases) | Actualización automática |
|---|---|---|
| Windows 10 y 11: 64 bits, 32 bits, ARM64 (Snapdragon) | `-win-x64-setup.exe`, `-win-x86-`, `-win-arm64-` o los zip portables | sí |
| Windows 7 SP1, 8 y 8.1 (64 y 32 bits, .NET 6) | `-win7-x64-setup.exe`, `-win7-x86-` o los zip portables `-win7-...` | sí |
| Mac Apple Silicon e Intel | `-osx-arm64.dmg`, `-osx-x64.dmg` o `-app.zip` | sí |
| Cualquier Linux x86_64 y aarch64 | `.AppImage` o `-linux-x64-portatile.tar.gz`, `-linux-arm64-portatile.tar.gz` | sí |
| Raspberry Pi OS 64 y 32 bits, Linux armv7l | `-linux-arm64-`, `-linux-arm-`, `-linux-armv7l-portatile.tar.gz` | sí |
| Alpine Linux (musl) x86_64 y aarch64 | `-alpine-x64-portatile.tar.gz`, `-alpine-arm64-portatile.tar.gz` | sí |
| Debian, Ubuntu, Mint, Raspberry Pi OS | `_amd64.deb`, `_arm64.deb`, `_armhf.deb` | **no**: instale el nuevo `.deb` |
| Fedora, openSUSE | `.x86_64.rpm`, `.aarch64.rpm`, `.armv7hl.rpm` | **no**: instale el nuevo `.rpm` |
| Arch, Manjaro, EndeavourOS, Arch Linux ARM | `-x86_64.pkg.tar.zst`, `-aarch64.pkg.tar.zst` | **no**: instale el nuevo paquete |
| Slackware x86_64 y ARM64 | `-x86_64-1_ic8tem.txz`, `-aarch64-1_ic8tem.txz` | **no**: `upgradepkg` con el nuevo paquete |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**experimental, no probado**) | sí, si el programa arranca |

Las actualizaciones automáticas y silenciosas funcionan con todos los paquetes **excepto los de los gestores de paquetes del sistema** (`.deb`, `.rpm`, Arch, Slackware): en ellos el programa avisa de la nueva versión, que se instala con el nuevo paquete, como la primera vez.
No hay versiones para Linux i686 (PC de 32 bits) ni para OpenBSD, porque .NET no existe para esos sistemas.

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| Pestaña | Contenido |
|---|---|
| SPORADIC-E | mapa azimutal (salto único o distancia máxima) o mapa rectangular, spots con los primeros saltos de ambas estaciones, nubes Es sobre los cuadrados Maidenhead, tabla de saltos de IK3XTV, regla de 144 MHz |
| BENCHMARK Es | un log ADIF completo (también de otras estaciones): QSO por día y hora, skip por sector, foEs, comprobación de multisalto, movimiento de las nubes |
| IONOSONDES | foEs, foF2 y MUF(D) en directo desde las ionosondas GIRO (cada 15 minutos), gráfico de 24 horas, MUF de esporádica E a 1000-2400 km con las bandas que se abren, comparación con la foEs derivada de los spots |
| Es CLOUDS OVER TIME | nubes Es paso a paso (5-15 minutos) en celdas de 1-4°, foEs mínima y NmE con el método Chartier 2022, a partir de los spots de la sesión, de un log ADIF o de spots CSV |
| Cadenas multisalto en 50 MHz | dentro de SPORADIC-E, Multi-hop precursors: primer y último salto corto con una MUF en torno a 50 MHz y saltos centrales (condiciones de IC8TEM), cadenas desde su QTH, corredores en todo el mundo y «encontrar la nube» (solo donde hay estaciones), proyección de su propia señal (puntos rosas), aviso en la parte superior, comprobación en el BENCHMARK de 50 MHz con spots CSV; doble salto igual hasta unos 4700 km (saltos «2 =», ITU-R P.534-6) |
| FAI | traza de dispersión de los puntos de scatter para un par de estaciones y curvas de isorreflexión (IGRF-14) |
| METEOR SCATTER | el YA-MS completo (última versión) |
| AURORA | óvalo OVATION, Kp, viento solar (NOAA SWPC), traza de dispersión auroral e isorreflexión, spots <AU>/<AUR> con el cálculo |
| DATA COLLECTION | 3 sesiones telnet (cluster a elección, RBN, cluster DM4X con PSKReporter), PSKReporter MQTT, WSJT-X UDP, spots recogidos, archivo CALL3 |
| SETTINGS | opciones generales (estación, idioma, colores, fuente, continente, hora, actualizaciones) y reparto de los spots entre las pestañas, con los filtros y una prueba de una línea |
| ADIF LOG | cuadrados trabajados y confirmados, banda por banda desde 28 MHz hacia arriba |
| SOURCES | fuentes citadas por el programa |
| SUMMARY OF CALCULATION CHOICES / USER MANUAL / TECHNICAL REPORT | fórmulas y elecciones de cálculo, manual de usuario detallado, informe técnico sobre las elecciones (exportable a Word) |
| HOP TABLE | cuántos saltos hacen falta en 50 MHz de 500 a 12000 km (pasos de 100 km), con la foEs de cada salto y las fuentes (exportable a Word) |

Fuentes principales: G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011);
https://qsl.net/ic8fax/page4.html; tabla de saltos Es de F. Egano IK3XTV.

## Compilación
Los instaladores los genera GitHub Actions (`.github/workflows/build.yml`) en cada actualización de la rama `release`
(versión tomada del archivo `VERSION`). En cada push a `main`: compilación de comprobación en Linux, log en la rama `ci-log`
y capturas de pantalla de las pestañas en la rama `ci-screenshots`.
En local: `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`; paquetes Linux con `installer/make-deb.sh`, `make-rpm.sh`, `make-arch.sh`, `make-txz.sh`, `make-appimage.sh`.
Documentos Word: `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`.

## Agradecimientos
Por el desarrollo de la esporádica E en 50 MHz: Johan IW2DNI y Fabio IZ7NLJ.

## Licencia
E-LAYER ANALYZER es software libre: puede redistribuirlo y modificarlo según los términos de la GNU General Public License versión 3 ([COPYING](COPYING)), la misma de YA-MS, que el programa contiene. Se distribuye sin ninguna garantía. Los datos de fuentes externas siguen siendo propiedad de sus respectivos organismos, bajo sus propias condiciones (por ejemplo los datos de las ionosondas GIRO, CC BY-NC-SA 4.0, solo uso no comercial); la lista está en la pestaña SOURCES.

### Verificación de la licencia (23/11/2026)
- **Código**: GNU GPL-3.0; `COPYING` es el texto oficial e inalterado de la Free Software Foundation, y GitHub reconoce la licencia.
- **Bibliotecas incluidas**: Avalonia 11.2.3 (MIT), fuente Inter (SIL Open Font License 1.1), runtime .NET (MIT): todas compatibles con GPL-3.0.
- **Datos incluidos en el paquete**: coeficientes IGRF-14 (IAGA, distribuidos por NOAA NCEI como material gubernamental no sujeto a copyright); `call3.txt` de JTDX (archivo indicativo → locator, fuente [21]).
- **Datos descargados durante la ejecución del programa** (no incluidos en el paquete): Natural Earth (dominio público); NOAA SWPC (datos del gobierno de EE. UU., dominio público); ionosondas GIRO (CC BY-NC-SA 4.0, solo uso no comercial); APRS-IS en solo lectura, sin contraseña y sin enviar paquetes; spots públicos de DX cluster, RBN y PSKReporter. El archivo de spots se queda en el ordenador del usuario.

## Apoye el proyecto
E-LAYER ANALYZER es gratuito. Si le resulta útil, puede invitarme a un café en **[Ko-fi](https://ko-fi.com/ic8tem)**.
