<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT, континентальная карта](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

Управление поворотным устройством антенны с азимутальной картой, для Windows (в том числе 7), Linux, Raspberry Pi и Mac.
Автор — Costantino Cerrotta IC8TEM, лицензия GPL-3.0-or-later. Первая публичная версия 0.1.0, **экспериментальная**.

## Что делает программа

- **Азимутальная равнопромежуточная карта** с центром на вашем локаторе, в двух общих вариантах: **континентальная** (радиус на ваш выбор, масштаб колёсиком мыши, квадраты локатора) и **мировая**. На ней показаны суша, побережья и границы (Natural Earth), круги расстояний, greyline, Солнце и Луна, лепесток антенны с выбранной вами шириной луча и заданное направление. Щелчок по точке даёт её локатор, расстояние и азимут; двойной щелчок поворачивает антенну.
- **Поворотные устройства**: Prosistel (D и Combi-Track), Yaesu GS-232A/B (также k3ng, ERC и аналогичные), SPID Rot1Prog/Rot2Prog, EasyComm I/II, Hy-Gain DCU-1 / Rotor-EZ и любое поворотное устройство Hamlib через **rotctld**. Протоколы переписаны по драйверам Hamlib.
- **Диапазон поворота и перекрытие (overlap)**: по умолчанию диапазон поворота берётся из драйвера (0–360°, 0–450°, −180…540°); при работе через rotctld он считывается из настроенного поворотного устройства. Его можно также ввести вручную (450, 500, 540°…). При наличии перекрытия программа выбирает кратчайший поворот и, когда поворотное устройство зашло за 360°, показывает предупреждение **OVERLAP**.
- **Запрещённые секторы**: антенна никогда не направляется в них и не проходит через них. Команда, требующая этого, отклоняется с предупреждением.
- **Горизонт по рельефу** (по желанию, только для информации). Используются высоты Copernicus DEM GLO-90 через Open-Meteo. Программа предупреждает, когда вы направляете антенну туда, где горизонт закрыт, но не мешает вам.
- **Сопровождение** Луны (эфемериды YAEC), Солнца, спутников и радиоисточников (таблица YAEC).
  - Для спутников используется SGP4 (SGP.NET), с автоматически обновляемыми кеплеровыми элементами CelesTrak и частотами SatNOGS с поправкой на доплеровский сдвиг.
  - Без поворотного устройства по углу места сопровождение выполняется только по азимуту.
- **Команды от других программ**:
  - PstRotator UDP (порт 12000)
  - N1MM Logger+ (12040)
  - Win-Test (9871)
  - AirScout (9872): сопровождение самолётов работает и без угла места
  - WSJT-X/JTDX/MSHV по UDP (2237)
  - файлы состояния `wsjtx_status.txt` (WSJT-X, JTDX, NBMODES-IC8TEM) и `mshv_status.txt` (MSHV): когда вы выбираете станцию в своей программе FT8, антенна поворачивается на неё, если позволяют ограничения.
- **CALL3.TXT**: поиск позывной → локатор, обновляемый из тех же источников, что и в LIVETROPOVHF. Записи, внесённые вручную, остаются наверху.

![YA-ROT, мировая карта с сопровождением Луны](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## Руководство

Руководство (на итальянском) находится в [wiki](https://github.com/ic8tem/YA-ROT/wiki): установка, первый запуск, поворотные устройства, ограничения и перекрытие, карта, сопровождение, другие программы, CALL3.TXT, данные и файлы.

📄 [Руководство Raspberry (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Руководство Arduino/ESP32 (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## Сборка

Требуется [.NET 8 SDK](https://dotnet.microsoft.com/download).

- Windows 10/11: `compila.bat` (или `avvia.bat`, который собирает программу при первом запуске)
- Windows 7/8: `compila_win7.bat`
- Linux, Raspberry Pi, Mac: `./compila.sh`

Все данные (настройки, карты, CALL3.TXT, TLE, горизонт, журнал) хранятся в папке `Dati` рядом с программой, никогда в AppData.

## Благодарности

- Протоколы поворотных устройств: [Hamlib](https://github.com/Hamlib/Hamlib) (драйвер Prosistel от IZ7CRX, gs232a, spid, easycomm, rotorez).
- Спутники: [SGP.NET](https://github.com/parzivail/SGP.NET) (MIT), [CelesTrak](https://celestrak.org), [SatNOGS DB](https://db.satnogs.org).
- Карты: [Natural Earth](https://www.naturalearthdata.com) (общественное достояние).
- Высоты: Copernicus DEM GLO-90 (© DLR и Airbus, предоставлено в рамках Copernicus) через [Open-Meteo](https://open-meteo.com).
- Сообщения Win-Test/AirScout: [AirScout](https://github.com/dl2alf/AirScout) от DL2ALF.
- Луна, Солнце и радиоисточники: YAEC от IC8TEM.

## Благодарности

- IU6PPX Cristian и IC8FAX Giacobbe за идею и просьбу о программе.
- IK7FPV Giuseppe (Pino) и IK7IMK Nicola — за самые первые тесты и помощь.
- IU5HIU Simona — за тесты в Linux и помощь: благодаря ей в YA-ROT появились самообновляющийся список последовательных портов, хост и порт rotctld при первой настройке, параметры командной строки (--help, --version, --view-cfg, --force-setup), предупреждение, если настройки не удаётся сохранить, и автоматический тест с настоящими щелчками мыши.
