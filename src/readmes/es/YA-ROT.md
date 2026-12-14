<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT, mapa continental](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

Control del rotor de antena con mapa azimutal, para Windows (también 7), Linux, Raspberry Pi y Mac.
De Costantino Cerrotta IC8TEM, licencia GPL-3.0-or-later. Primera versión pública 0.1.0, **experimental**.

## Qué hace

- **Mapa azimutal equidistante** centrado en su locator, en dos vistas generales: **continental** (radio a elección, zoom con la rueda del ratón, cuadrados del locator) y **mundial**. Muestra tierra, costas y fronteras (Natural Earth), círculos de distancia, la línea gris, el Sol y la Luna, el lóbulo de la antena con la abertura del haz que elija y la dirección ordenada. Un clic en un punto da su locator, distancia y rumbo; un doble clic gira la antena.
- **Rotores**: Prosistel (D y Combi-Track), Yaesu GS-232A/B (también k3ng, ERC y similares), SPID Rot1Prog/Rot2Prog, EasyComm I/II, Hy-Gain DCU-1 / Rotor-EZ, y cualquier rotor de Hamlib a través de **rotctld**. Los protocolos están reescritos a partir de los drivers de Hamlib.
- **Recorrido y overlap**: el recorrido predeterminado es el del driver (0–360°, 0–450°, −180…540°); con rotctld se lee del rotor configurado. También se puede escribir a mano (450, 500, 540°…). Con overlap el programa elige el giro más corto y, cuando el rotor ha pasado de 360°, muestra el aviso **OVERLAP**.
- **Sectores prohibidos**: la antena nunca apunta hacia ellos ni pasa a través de ellos. Una orden que los necesite se rechaza con un aviso.
- **Horizonte del terreno** (opcional, solo informativo). Usa las alturas Copernicus DEM GLO-90 a través de Open-Meteo. Le avisa cuando apunta hacia donde el horizonte está cerrado, pero no se lo impide.
- **Seguimiento** de la Luna (efemérides de YAEC), del Sol, de satélites y de radiofuentes (tabla de YAEC).
  - Los satélites usan SGP4 (SGP.NET), con elementos keplerianos de CelesTrak actualizados automáticamente y frecuencias de SatNOGS corregidas por Doppler.
  - Sin rotor de elevación, el seguimiento se hace solo en azimut.
- **Órdenes desde otros programas**:
  - PstRotator UDP (puerto 12000)
  - N1MM Logger+ (12040)
  - Win-Test (9871)
  - AirScout (9872): el seguimiento de aviones funciona también sin elevación
  - WSJT-X/JTDX/MSHV por UDP (2237)
  - los archivos de estado `wsjtx_status.txt` (WSJT-X, JTDX, NBMODES-IC8TEM) y `mshv_status.txt` (MSHV): cuando elige una estación en su programa de FT8, la antena gira hacia ella, si los límites lo permiten.
- **CALL3.TXT**: búsqueda indicativo → locator, actualizada desde las mismas fuentes que LIVETROPOVHF. Las entradas hechas a mano se quedan arriba.

![YA-ROT, mapa mundial con seguimiento de la Luna](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## Manual

El manual (en italiano) está en la [wiki](https://github.com/ic8tem/YA-ROT/wiki): instalación, primer arranque, rotores, límites y overlap, mapa, seguimiento, otros programas, CALL3.TXT, datos y archivos.

📄 [Guía Raspberry (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Guía Arduino/ESP32 (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## Compilación

Necesita el [SDK de .NET 8](https://dotnet.microsoft.com/download).

- Windows 10/11: `compila.bat` (o `avvia.bat`, que compila en el primer arranque)
- Windows 7/8: `compila_win7.bat`
- Linux, Raspberry Pi, Mac: `./compila.sh`

Todos los datos (configuración, mapas, CALL3.TXT, TLE, horizonte, registro) están en la carpeta `Dati` junto al programa, nunca en AppData.

## Créditos

- Protocolos de rotor: [Hamlib](https://github.com/Hamlib/Hamlib) (driver Prosistel de IZ7CRX, gs232a, spid, easycomm, rotorez).
- Satélites: [SGP.NET](https://github.com/parzivail/SGP.NET) (MIT), [CelesTrak](https://celestrak.org), [SatNOGS DB](https://db.satnogs.org).
- Mapas: [Natural Earth](https://www.naturalearthdata.com) (dominio público).
- Alturas: Copernicus DEM GLO-90 (© DLR y Airbus, proporcionado en el marco de Copernicus) a través de [Open-Meteo](https://open-meteo.com).
- Mensajes de Win-Test/AirScout: [AirScout](https://github.com/dl2alf/AirScout) de DL2ALF.
- Luna, Sol y radiofuentes: YAEC de IC8TEM.

## Agradecimientos

- IU6PPX Cristian y IC8FAX Giacobbe por la idea y la petición del programa.
- IK7FPV Giuseppe (Pino) y IK7IMK Nicola por las primeras pruebas y por su ayuda.
- IU5HIU Simona por las pruebas en Linux y por su ayuda: gracias a ella, YA-ROT tiene la lista de puertos serie que se actualiza sola, el host y el puerto de rotctld en la primera configuración, las opciones de línea de comandos (--help, --version, --view-cfg, --force-setup), el aviso cuando los ajustes no se pueden guardar y la prueba automática con clics reales del ratón.
