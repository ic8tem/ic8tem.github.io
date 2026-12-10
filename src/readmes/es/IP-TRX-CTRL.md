<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

Control remoto de un equipo de HF por internet: audio bidireccional con cifrado AES-256 (Opus desde la 0.3.6, PCM a 8 kHz con las versiones anteriores y con el navegador), control CAT con Hamlib o TCI (también el audio del equipo por TCI, sin tarjetas de sonido ni cables), PTT (CAT, RTS, DTR, VOX, TCI), manipulador con mensajes WAV en SSB y macros de texto en CW, cascada (waterfall) y decodificador de CW, VFO B con split, potencia de TX, acceso también desde el navegador de un teléfono, tableta o PC sin instalar nada (desde la 0.3.1), protección de ROE (aviso y bloqueo de la transmisión), tiempo máximo de transmisión, prioridad para quien está junto al equipo, clientes solo de escucha, controles del equipo (NR, NB, Notch, ATT, preamplificador, AGC, compresor, squelch, ALC), bandas, paso y memorias, el panadapter del equipo (Icom vía CI-V, SDR vía TCI), silenciamiento de las tarjetas de sonido del servidor. En el cliente: programas digitales (WSJT-X, JTDX, fldigi…) con un rigctld local y cables de audio virtuales, pedal de PTT y manipulador mecánico de CW en un puerto serie, manipuladores de CW USB y MIDI (VBand, Vail) con keyer iámbico, log de QSO enviado por UDP a los programas de log (GridTracker, JTAlert, Log4OM) y exportación ADIF. En el servidor: varios oyentes a la vez mientras uno opera, y equipos Icom conectados a la red (IC-7610, IC-9700, IC-705…) sin cables USB, como wfview (desde la 0.3.6). Desde la 0.3.9: decodificación de CW con la red neuronal DeepCW (también por debajo del ruido, con sintonía fina automática), cascada de CW al estilo SkyRoof (VE3NEA) con contraste y paletas, menos RAM y nada de CPU desperdiciada buscando el router. Desde la 0.3.8: enlace cifrado (TLS) con los brokers MQTT, claves efímeras para cada sesión y un límite global de intentos de código. Desde la 0.3.7: reducción de ruido neuronal (HamNoise) para voz y CW, VOX con el botón junto al PTT, squelch de voz, notas entre operador y oyentes, grabación de QSO, conexión IPv6 directa con PCP, servidor sin ventana (Raspberry Pi headless, servicio systemd) y emulación de WinKeyer para los programas de log. Puertos abiertos con UPnP y comprobados desde fuera, conexión inversa y audio por UDP cuando es posible.

Un solo programa para los dos PC: **servidor** (aquí se conecta el equipo) y **cliente** (el operador). Los papeles se eligen en el primer arranque y pueden intercambiarse.

Versiones: Windows 10/11 de 64 y 32 bits y ARM, Windows 7 SP1, 8 y 8.1 (64 y 32 bits), Linux (Debian y derivadas, Fedora, openSUSE, Arch, Slackware, Alpine, AppImage para todas), Raspberry Pi de 64 y 32 bits, macOS Apple Silicon e Intel.

## Descarga

Los archivos están en la página **Releases**; al principio de cada versión está la tabla «Descargue la versión para su sistema» con un enlace directo a cada paquete.

| Distribución | Archivo que descargar | Se actualiza solo | Notas |
|---|---|---|---|
| **Windows 64 bits** | `IP-TRX-CTRL-…-win-x64-setup.exe` (portable: `…-win-x64-portatile.zip`) | sí | Hamlib incluido; el instalador también ofrece el cable de audio virtual VB-CABLE para los programas digitales |
| **Windows 32 bits** | `IP-TRX-CTRL-…-win-x86-setup.exe` (portable: `…-win-x86-portatile.zip`) | sí | Hamlib incluido |
| **Windows 7 SP1, 8, 8.1** (64 y 32 bits) | `IP-TRX-CTRL-…-win7-x64-setup.exe` o `…-win7-x86-setup.exe` (portable: `…-win7-x64-portatile.zip`, `…-win7-x86-portatile.zip`) | sí | desde la 0.3.5, con .NET 6 (el último que funciona en estas versiones de Windows); Hamlib incluido. Los paquetes `-win-` requieren Windows 10 u 11 |
| **Windows ARM** (Snapdragon) | `IP-TRX-CTRL-…-win-arm64-setup.exe` (portable: `…-win-arm64-portatile.zip`) | sí | Hamlib incluido (rigctld x64, ejecutado por la emulación de Windows 11) |
| **Debian, Ubuntu, Mint** (x86_64) | `ip-trx-ctrl_…_amd64.deb` | no, avisa | `sudo apt install ./<file>.deb` instala también Hamlib |
| **Fedora, openSUSE, RHEL** | `ip-trx-ctrl-….x86_64.rpm` (o `.aarch64.rpm`, `.armv7hl.rpm`) | no, avisa | `sudo dnf install ./<file>.rpm` o `sudo zypper install ./<file>.rpm`; Hamlib recomendado (`hamlib`) |
| **Arch, Manjaro, EndeavourOS, Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst` (o `-aarch64`) | no, avisa | `sudo pacman -U ./<file>.pkg.tar.zst` instala también Hamlib |
| **Slackware** (x86_64 y ARM64) | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz` (o `-aarch64-`) | no, avisa | como root `installpkg <file>.txz` (versiones posteriores: `upgradepkg`); Hamlib desde SlackBuilds |
| **Cualquier Linux** (x86_64 y ARM64) | `IP-TRX-CTRL-…-x86_64.AppImage` (o `-aarch64`) | sí | un solo archivo: hágalo ejecutable y ejecútelo; Hamlib y ALSA del sistema |
| **Linux x86_64 portable** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | sí | descomprimir y ejecutar; Hamlib desde el gestor de paquetes |
| **Linux i686** (32 bits) | — | — | no disponible: .NET 8, sobre el que está construido el programa, no existe para Linux de 32 bits en PC |
| **Alpine Linux** (musl, x86_64 y ARM64) | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz` (o `-linux-musl-arm64-`) | sí | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi (ARM)** | `ip-trx-ctrl_…_arm64.deb` (Raspberry Pi OS 64 bits) o `…_armhf.deb` (32 bits) | no, avisa | `sudo apt install ./<file>.deb` instala también Hamlib; para las actualizaciones automáticas está el portable `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` o `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | el portable sí | Hamlib desde SlackBuilds (`hamlib`) |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`, `ip-trx-ctrl-….armv7hl.rpm` o `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | el portable sí | ARM de 32 bits; Hamlib desde el gestor de paquetes |
| **FreeBSD amd64** | — | — | no disponible: .NET 8 no tiene una versión oficial para FreeBSD (solo compilaciones de la comunidad, no adecuadas para un programa que controla un transmisor) |
| **macOS** | `…-osx-arm64.dmg` (Apple Silicon) o `…-osx-x64.dmg` (Intel); solo la app: `…-app.zip` | sí, si la app está en Aplicaciones o en otra carpeta con permiso de escritura | Hamlib con `brew install hamlib`; en el primer arranque, clic derecho en la app › Abrir |

### Instalar con un gestor de paquetes

**macOS — Homebrew** (Apple Silicon e Intel, [ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)):

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget**: `winget install ic8tem.IP-TRX-CTRL` (x64, x86 y ARM64), en cuanto Microsoft acepte el paquete ([solicitud](https://github.com/microsoft/winget-pkgs/pull/494933)).

## Actualizaciones automáticas

Desde la **0.3.2** el programa se actualiza solo. Al arrancar y después cada 6 horas comprueba la última versión publicada aquí en GitHub; si es más reciente, descarga el paquete para el PC, comprueba su tamaño y su huella SHA-256 y se reinicia en la nueva versión. Lo hace **solo cuando no hay ninguna sesión en curso y no se está transmitiendo nada**: si hay una sesión abierta, la nueva versión espera y se instala en cuanto termina. Un servidor que se deja encendido se actualiza y se reinicia solo, con la misma configuración. La configuración, las claves, los emparejamientos y los registros no se tocan.

Se actualizan solos: el instalador y el zip portable de Windows, los archivos tar.gz portables (Linux, Raspberry Pi, Alpine), la AppImage, IP-TRX-CTRL.app en el Mac (movida a Aplicaciones o a otra carpeta en la que el usuario pueda escribir).

Los paquetes de los gestores de paquetes del sistema **no** se actualizan solos: **.deb** (Debian, Ubuntu, Mint, Raspberry Pi OS), **.rpm** (Fedora, openSUSE), **Arch** y **Slackware**. Los instala root en `/opt` y pertenecen al gestor de paquetes: el programa solo muestra el aviso de nueva versión, y usted la instala con el mismo comando que la primera vez. Si quiere actualizaciones automáticas, use la AppImage o el tar.gz portable.

Se pueden desactivar en **Configuración › Ventana principal** (casilla «Actualizaciones automáticas»): el aviso se mantiene, con el botón «Actualizar ahora». La 0.3.0 y la 0.3.1 no se actualizan solas: instale la 0.3.2 a mano una vez, y las versiones posteriores llegarán solas. Las versiones nuevas del mismo protocolo se entienden con las anteriores; si un día cambia el protocolo, los dos PC se alinean en la primera comprobación (al arrancar o en un plazo de 6 horas).

También puede usar el **navegador** sin instalar nada (desde la 0.3.1): vea [docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md).

## Errores y registros

El programa escribe los errores en `errori.log` y el registro de conexiones en `sessioni.log`, en la carpeta de datos:

- Windows: `%APPDATA%\IP-TRX-CTRL` (Win+R, escriba la ruta y pulse Intro)
- Linux y Raspberry Pi: `~/.config/IP-TRX-CTRL`
- macOS: `~/.config/IP-TRX-CTRL`

Desde el programa: **Configuración › Abrir carpeta de datos**. Para informar de un problema abra un **Issue** y adjunte `errori.log` (y `sessioni.log` para problemas de conexión). Detalles en `docs/Registri-e-risoluzione-problemi.md`.

La documentación está en la carpeta `docs`. Las notas de licencia de los componentes de terceros están en `THIRD-PARTY-NOTICES.txt` y en la ventana «Acerca de y licencias» del programa.

Uso declarado: actividad de radioaficionado.

## Versiones compatibles

Servidor y cliente deben tener versiones del mismo protocolo:

| Versiones | Protocolo | Compatible con |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | solo 0.1.x |
| 0.2.0 – 0.2.8 | 2 | todas las 0.2.x (algunas funciones requieren una versión mínima en ambos PC) |
| 0.3.0 – 0.3.9 | 3 | solo 0.3.x (número de 10 cifras, código de servidor fijo, varios clientes en el servidor, seguridad en transmisión, panadapter; desde la 0.3.1 acceso desde el navegador; desde la 0.3.2 actualizaciones automáticas) |

Detalles y comprobación automática: [docs/Versioni-compatibili.md](docs/Versioni-compatibili.md).

## Apoye el proyecto

IP-TRX-CTRL es gratuito. Si le resulta útil y quiere apoyar su desarrollo: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem).

## Licencia

IP-TRX-CTRL es software libre, Copyright (C) 2026 Costantino Cerrotta IC8TEM, distribuido bajo la **GNU Affero General Public License versión 3 o posterior** (AGPL-3.0-or-later, archivo [`LICENSE`](LICENSE)), sin ninguna garantía. Es la GPL 3 con una cláusula más para los programas usados a través de una red: quien modifique el programa y permita a otros usar su versión a través de la red (por ejemplo la página «Acceso desde el navegador») debe ofrecerles también el código fuente. Desde la 0.3.6; las versiones hasta la 0.3.5 siguen bajo GPL 3.0 o posterior. El código GPL 3 de otros proyectos (por ejemplo wfview) puede seguir utilizándose, porque las dos licencias pueden combinarse. Las licencias de los componentes de terceros están en `THIRD-PARTY-NOTICES.txt`.
