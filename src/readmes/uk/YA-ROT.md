<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT, континентальна карта](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

Керування поворотним пристроєм антени з азимутальною картою, для Windows (також 7), Linux, Raspberry Pi і Mac.
Автор — Костянтино Черротта (Costantino Cerrotta) IC8TEM, ліцензія GPL-3.0-or-later. Перша публічна версія 0.1.0, **експериментальна**.

## Що вона робить

- **Азимутальна рівнопроміжна карта** з центром у вашому локаторі, у двох загальних макетах: **континентальна** (радіус на ваш вибір, масштабування коліщатком миші, квадрати локаторів) і **світова**. Вона показує суходіл, узбережжя та кордони (Natural Earth), кола відстаней, сіру лінію (greyline), Сонце й Місяць, пелюстку антени з вибраною вами шириною променя та заданий напрямок. Клацання на точці показує її локатор, відстань і азимут; подвійне клацання повертає антену.
- **Поворотні пристрої**: Prosistel (D і Combi-Track), Yaesu GS-232A/B (також k3ng, ERC та подібні), SPID Rot1Prog/Rot2Prog, EasyComm I/II, Hy-Gain DCU-1 / Rotor-EZ, а також будь-який поворотний пристрій Hamlib через **rotctld**. Протоколи переписано з драйверів Hamlib.
- **Діапазон обертання та перекриття (overlap)**: типовий діапазон обертання береться з драйвера (0–360°, 0–450°, −180…540°); з rotctld він зчитується з налаштованого поворотного пристрою. Його також можна ввести вручну (450, 500, 540°…). З перекриттям програма вибирає найкоротший поворот і, коли пристрій зайшов за 360°, показує попередження **OVERLAP**.
- **Заборонені сектори**: антена ніколи не спрямовується в них і не проходить через них. Команда, яка цього потребує, відхиляється з попередженням.
- **Горизонт рельєфу** (необов'язково, лише для інформації). Використовує висоти Copernicus DEM GLO-90 через Open-Meteo. Попереджає, коли ви спрямовуєте антену туди, де горизонт закритий, але не зупиняє вас.
- **Супровід** Місяця (ефемериди YAEC), Сонця, супутників і радіоджерел (таблиця YAEC).
  - Для супутників використовується SGP4 (SGP.NET) з кеплерівськими елементами CelesTrak, що оновлюються автоматично, і частотами SatNOGS з поправкою на Доплера.
  - Без поворотного пристрою за кутом місця супровід виконується лише за азимутом.
- **Команди від інших програм**:
  - PstRotator UDP (порт 12000)
  - N1MM Logger+ (12040)
  - Win-Test (9871)
  - AirScout (9872): супровід літаків працює й без кута місця
  - WSJT-X/JTDX/MSHV через UDP (2237)
  - файли стану `wsjtx_status.txt` (WSJT-X, JTDX, NBMODES-IC8TEM) і `mshv_status.txt` (MSHV): коли ви вибираєте станцію у своїй програмі FT8, антена повертається на неї, якщо дозволяють обмеження.
- **CALL3.TXT**: пошук позивний → локатор, оновлюється з тих самих джерел, що й LIVETROPOVHF. Записи, внесені вручну, залишаються вгорі.

![YA-ROT, світова карта із супроводом Місяця](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## Посібник

Посібник (італійською) знаходиться у [wiki](https://github.com/ic8tem/YA-ROT/wiki): встановлення, перший запуск, поворотні пристрої, обмеження та перекриття, карта, супровід, інші програми, CALL3.TXT, дані та файли.

📄 [Посібник Raspberry (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Посібник Arduino/ESP32 (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## Збирання

Потрібен [.NET 8 SDK](https://dotnet.microsoft.com/download).

- Windows 10/11: `compila.bat` (або `avvia.bat`, який збирає програму під час першого запуску)
- Windows 7/8: `compila_win7.bat`
- Linux, Raspberry Pi, Mac: `./compila.sh`

Усі дані (налаштування, карти, CALL3.TXT, TLE, горизонт, журнал) зберігаються в папці `Dati` поруч із програмою, ніколи в AppData.

## Подяки

- Протоколи поворотних пристроїв: [Hamlib](https://github.com/Hamlib/Hamlib) (драйвер Prosistel від IZ7CRX, gs232a, spid, easycomm, rotorez).
- Супутники: [SGP.NET](https://github.com/parzivail/SGP.NET) (MIT), [CelesTrak](https://celestrak.org), [SatNOGS DB](https://db.satnogs.org).
- Карти: [Natural Earth](https://www.naturalearthdata.com) (суспільне надбання).
- Висоти: Copernicus DEM GLO-90 (© DLR і Airbus, надано в межах Copernicus) через [Open-Meteo](https://open-meteo.com).
- Повідомлення Win-Test/AirScout: [AirScout](https://github.com/dl2alf/AirScout) від DL2ALF.
- Місяць, Сонце та радіоджерела: YAEC від IC8TEM.

## Подяки

- IU6PPX Cristian і IC8FAX Giacobbe за ідею та прохання про програму.
- IK7FPV Giuseppe (Pino) та IK7IMK Nicola — за найперші тести та допомогу.
- IU5HIU Simona — за тести в Linux та допомогу: завдяки їй у YA-ROT з'явилися список послідовних портів, що оновлюється сам, хост і порт rotctld під час першого налаштування, параметри командного рядка (--help, --version, --view-cfg, --force-setup), попередження, якщо налаштування не вдається зберегти, і автоматичний тест зі справжніми клацаннями миші.
