<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**Тропосферне поширення УКХ/УВЧ у реальному часі для радіоаматорів — від IC8TEM**

LIVETROPOVHF показує на одній карті прогноз тропо і те, що справді відбувається в ефірі від 144 МГц і вище.

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## Що вона робить
- **Прогноз** – тропо-карти Hepburn і F5LEN, об'єднані для всього світу; ізобари, ізотерми 850 гПа та температурна інверсія (Open-Meteo).
- **Реальний час** – споти з DX-кластерів (ON0DXK, DXMAPS із RBN-скімером, S50CLX), RBN і DM4X, PSKReporter (MQTT), ваші власні декодування WSJT-X / JTDX / MSHV (UDP), QSO, виведені з RR73/73.
- **Чисті дані** – лише від 144 МГц і вище (GRAVES 143.050 залишено); meteor scatter, EME, QO-100 і фальшиві слухачі відфільтровуються; траси понад 1000 км затримуються до підтвердження.
- **Локатори** – завжди 6 символів: CALL3.TXT, ручні записи, багатошарові файли, автоматичні виправлення з DM4X/RBN, оновлення MMMonVHF і G7VRD як останнє джерело.
- **Власний прогноз (експериментальний, 1.2.0)** – карта підсилення, обчислена з вертикальних профілів GFS (Bean & Dutton, Kerr), прогноз сигналу між двома станціями над рельєфом Copernicus GLO-30 (SRTM1 до 1.3.2) (дифракція, тропосферне розсіяння, хвилеводи, шум ITU-R P.372), необов'язкові контури підсилення, ізобари та лінії інверсії. Також у збірці для Windows 7 з 1.2.3.
- **Вкладки (п'ять груп)** – Карта; Прогнози (власний β, Hepburn, F5LEN); GRAVES; Дані та джерела; Посібники. Старіший перелік: Карта, Hepburn, F5LEN, Прогноз (експериментальний), GRAVES, Підозрілі рапорти (самонавчання), Збір даних, три технічні посібники з джерелами.
- **Портативність** – усе поруч із програмою (LIVETROPOVHF.ini, LIVETROPOVHF.db, Dati\\): жодного реєстру, жодного AppData. Інтерфейс 36 мовами.

## Завантаження
Завантажте останню версію з **[Releases](../../releases/latest)**:
- **Windows 10/11**: `LIVETROPOVHF-…-windows-x64-setup.exe` (встановлюється в `C:\LIVETROPOVHF`, без прав адміністратора) або портативний zip; є також збірки x86 і ARM64.
- **Windows 7 SP1 / 8.1**: `LIVETROPOVHF-…-windows7-x64-setup.exe` (або x86, або портативний zip): нативна збірка для .NET Framework 4.8.
- **Linux**: `.deb`, `.rpm`, Arch `.pkg.tar.zst`, Slackware `.txz`, `AppImage`, `tar.gz`; **Raspberry Pi** 64/32 біт; **Alpine**.
- **Mac**: `.dmg` для Apple Silicon або Intel.

Щоб зібрати з вихідного коду у Windows: двічі клацніть `build-win64.bat` (він локально встановлює .NET 10 SDK, якщо його немає).

## Windows 7 SP1 / 8.1
Стандартна збірка для Windows використовує .NET 10, який не запускається на Windows 7 (*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*); пакети .NET 6 версії 1.0.1 теж запускалися не на кожній Windows 7.
- З **1.0.2** пакети **`-windows7-x64`** і **`-windows7-x86`** (інсталятор або портативний zip) — це окрема програма, написана для **.NET Framework 4.8** з вікном WinForms (папка `Win7` у вихідному коді). Ядро, карта й вигляд GRAVES — той самий код, що й у стандартній збірці; вікно та малювання (GDI+) переписано. Ті самі вкладки, ті самі 36 мов.
- Потрібен **Microsoft .NET Framework 4.8** (входить до Windows 10/11, безкоштовно завантажується для Windows 7 SP1 і 8.1): інсталятор перевіряє його наявність і, якщо його немає, відкриває сторінку завантаження Microsoft.
- Чого немає у Windows 7: OCR-зчитування осей карт і ручного стенда калібрування (регіони Hepburn і F5LEN мають заводські межі, тож на практиці нічого не змінюється).
- Якщо ви встановили 1.0.0 або 1.0.1 на Windows 7, завантажте інсталятор `windows7` вручну й встановіть його поверх старої версії. Налаштування й дані зберігаються; надалі оновлення автоматичні. Подробиці: [Wiki – Windows 7 e 8.1](../../wiki/Windows-7-e-8.1).

## Автоматичні оновлення
Кожні 30 хвилин програма перевіряє останній Release і, якщо він новіший, завантажує портативний пакет для своєї платформи та тихо замінює власні файли; нова версія запускається під час наступного запуску. Налаштування, архів, `Dati\` і `CALL3.TXT` ніколи не змінюються.

## Документація
- [Wiki](../../wiki) – швидкий старт, критерії відкидання, кольори карти.
- [CHANGELOG.md](CHANGELOG.md) – історія версій.
- У програмі: вкладки *Funzionamento*, *Costruzione della mappa*, *Come si forma la tropo* (італійською, з експортом у Word).

## Подяки
Тропо-карти: W. R. Hepburn (DX Info Centre), F5LEN. Погода: NOAA GFS (NOMADS) і Open-Meteo; радіоклімат з ECMWF ERA5 через Open-Meteo (Copernicus Climate Change Service, CC BY 4.0). Рельєф: Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 і © Airbus Defence and Space GmbH 2014–2018, надано в межах COPERNICUS Європейським Союзом та ESA). Моделі поширення: NTIA/ITS Irregular Terrain Model (робота уряду США), ITU-R P.452, P.617, P.453, NBS TN101. Берегові лінії: Natural Earth. Споти: DX-кластери, Reverse Beacon Network, DM4X, PSKReporter. База позивних: CALL3.TXT / MMMonVHF, API локаторів G7VRD. Дані GRAVES: PE1ITR і проєкт YA-MS.

Дякую **I5MZY Massimo Zannoni** за тестування на Windows 7 і Windows 8.

## Ліцензія
LIVETROPOVHF — вільне програмне забезпечення на умовах **GNU General Public License v3.0** ([LICENSE](LICENSE)): ви можете використовувати, вивчати, поширювати та змінювати його; змінені версії, які ви поширюєте, мають залишатися під GPL-3.0 разом зі своїм вихідним кодом. Без гарантій.

Сторонні компоненти (усі сумісні з GPL-3.0): Avalonia (MIT), MQTTnet (MIT), Microsoft.Data.Sqlite і System.Text.Json (MIT), SQLite (суспільне надбання), порт ITM з коду NTIA/ITS (робота уряду США). Дані завантажуються під час роботи від їхніх постачальників і тут не поширюються повторно (дані ITU-R, Copernicus DEM, GFS, ERA5, карти та мережі спотів зберігають власні умови).

---
*Програмне забезпечення для радіоаматорського використання. Прогнози є орієнтирами, а не гарантіями.*
