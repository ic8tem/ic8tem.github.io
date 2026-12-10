<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**Propagación troposférica VHF/UHF en tiempo real para radioaficionados — de IC8TEM**

LIVETROPOVHF reúne en un solo mapa la previsión tropo y lo que realmente está pasando en el aire de 144 MHz hacia arriba.

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## Qué hace
- **Previsión** – mapas tropo de Hepburn y F5LEN, fusionados a escala mundial; isobaras, isotermas de 850 hPa e inversión térmica (Open-Meteo).
- **En directo** – spots de DX clusters (ON0DXK, DXMAPS con skimmer RBN, S50CLX), RBN y DM4X, PSKReporter (MQTT), sus propias decodificaciones de WSJT-X / JTDX / MSHV (UDP), QSO deducidos de RR73/73.
- **Datos limpios** – solo 144 MHz y superiores (se conserva GRAVES 143.050); se filtran meteor scatter, EME, QO-100 y escuchas falsas; los trayectos de más de 1000 km quedan retenidos hasta su confirmación.
- **Locators** – siempre de 6 caracteres: CALL3.TXT, entradas manuales, archivos por capas, correcciones automáticas desde DM4X/RBN, actualizaciones de MMMonVHF y G7VRD como última fuente.
- **Previsión propia (experimental, 1.2.0)** – mapa de ganancia calculado a partir de los perfiles verticales GFS (Bean & Dutton, Kerr), predicción de la señal entre dos estaciones sobre el terreno Copernicus GLO-30 (SRTM1 antes de la 1.3.2) (difracción, troposcatter, ductos, ruido ITU-R P.372), contornos de ganancia opcionales, isobaras y líneas de inversión. También en la versión para Windows 7 desde la 1.2.3.
- **Pestañas (cinco grupos)** – Mapa; Previsiones (propia β, Hepburn, F5LEN); GRAVES; Datos y fuentes; Guías. Lista anterior: Mapa, Hepburn, F5LEN, Previsión (experimental), GRAVES, Reportes sospechosos (autoaprendizaje), Recogida de datos, tres manuales técnicos con fuentes.
- **Portable** – todo junto al programa (LIVETROPOVHF.ini, LIVETROPOVHF.db, Dati\\): sin registro, sin AppData. Interfaz en 36 idiomas.

## Descarga
Obtenga la última versión en **[Releases](../../releases/latest)**:
- **Windows 10/11**: `LIVETROPOVHF-…-windows-x64-setup.exe` (se instala en `C:\LIVETROPOVHF`, sin derechos de administrador) o el zip portable; también versiones x86 y ARM64.
- **Windows 7 SP1 / 8.1**: `LIVETROPOVHF-…-windows7-x64-setup.exe` (o x86, o el zip portable): una versión nativa para .NET Framework 4.8.
- **Linux**: `.deb`, `.rpm`, Arch `.pkg.tar.zst`, Slackware `.txz`, `AppImage`, `tar.gz`; **Raspberry Pi** 64/32 bits; **Alpine**.
- **Mac**: `.dmg` para Apple Silicon o Intel.

Para compilar desde el código fuente en Windows: doble clic en `build-win64.bat` (instala el SDK de .NET 10 en local si falta).

## Windows 7 SP1 / 8.1
La versión estándar para Windows usa .NET 10, que no arranca en Windows 7 (*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*); los paquetes .NET 6 de la 1.0.1 tampoco arrancaban en todos los Windows 7.
- Desde la **1.0.2** los paquetes **`-windows7-x64`** y **`-windows7-x86`** (instalador o zip portable) son un programa aparte escrito para **.NET Framework 4.8** con una ventana WinForms (carpeta `Win7` en el código fuente). Motor, mapa y vista GRAVES son el mismo código que la versión estándar; la ventana y el dibujo (GDI+) están reescritos. Mismas pestañas, mismos 36 idiomas.
- Necesita **Microsoft .NET Framework 4.8** (incluido en Windows 10/11, descarga gratuita para Windows 7 SP1 y 8.1): el instalador lo comprueba y abre la página de descarga de Microsoft si falta.
- Ausente en Windows 7: la lectura OCR de los ejes de los mapas y el banco de calibración manual (las regiones de Hepburn y F5LEN tienen extensiones de fábrica, así que en la práctica no cambia nada).
- Si instaló la 1.0.0 o la 1.0.1 en Windows 7, descargue manualmente el instalador `windows7` e instálelo sobre el antiguo. La configuración y los datos se conservan; a partir de entonces las actualizaciones son automáticas. Detalles: [Wiki – Windows 7 y 8.1](../../wiki/Windows-7-e-8.1).

## Actualizaciones automáticas
Cada 30 minutos el programa comprueba la última Release y, si es más reciente, descarga el paquete portable para su plataforma y sustituye sus propios archivos en silencio; la nueva versión arranca en el siguiente inicio. La configuración, el archivo, `Dati\` y `CALL3.TXT` nunca se tocan.

## Documentación
- [Wiki](../../wiki) – inicio rápido, criterios de descarte, colores del mapa.
- [CHANGELOG.md](CHANGELOG.md) – historial de versiones.
- En el programa: pestañas *Funzionamento*, *Costruzione della mappa*, *Come si forma la tropo* (en italiano, exportables a Word).

## Créditos
Mapas tropo: W. R. Hepburn (DX Info Centre), F5LEN. Meteorología: NOAA GFS (NOMADS) y Open-Meteo; radioclima de ECMWF ERA5 vía Open-Meteo (Copernicus Climate Change Service, CC BY 4.0). Terreno: Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 y © Airbus Defence and Space GmbH 2014–2018, proporcionado en el marco de COPERNICUS por la Unión Europea y la ESA). Modelos de propagación: NTIA/ITS Irregular Terrain Model (obra del Gobierno de EE. UU.), ITU-R P.452, P.617, P.453, NBS TN101. Líneas de costa: Natural Earth. Spots: DX clusters, Reverse Beacon Network, DM4X, PSKReporter. Base de datos de indicativos: CALL3.TXT / MMMonVHF, API de locators G7VRD. Datos GRAVES: PE1ITR y el proyecto YA-MS.

Gracias a **I5MZY Massimo Zannoni** por las pruebas en Windows 7 y Windows 8.

## Licencia
LIVETROPOVHF es software libre bajo la **GNU General Public License v3.0** ([LICENSE](LICENSE)): puede usarlo, estudiarlo, compartirlo y modificarlo; las versiones modificadas que distribuya deben seguir bajo GPL-3.0 con su código fuente. Sin garantía.

Componentes de terceros (todos compatibles con GPL-3.0): Avalonia (MIT), MQTTnet (MIT), Microsoft.Data.Sqlite y System.Text.Json (MIT), SQLite (dominio público), port del ITM a partir del código de NTIA/ITS (obra del Gobierno de EE. UU.). Los datos se descargan en tiempo de ejecución de sus proveedores y no se redistribuyen aquí (los datos ITU-R, Copernicus DEM, GFS, ERA5, los mapas y las redes de spots mantienen sus propias condiciones).

---
*Software para uso de radioaficionado. Las previsiones son indicaciones, no garantías.*
