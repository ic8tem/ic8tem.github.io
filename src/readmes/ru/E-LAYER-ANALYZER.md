<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – анализ видов УКВ-прохождения, связанных со слоем E: спорадический E (в том числе многоскачковый и межконтинентальный), FAI, meteor scatter (со встроенной программой YA-MS) и радиоаврора.
Автор — Costantino Cerrotta IC8TEM. .NET 8 + Avalonia, тот же внешний вид, что у YA-MS.
Никаких данных в AppData: всё хранится в папке `data` рядом с программой.

## Дистрибутивы и обновления

| Система | Пакет (страница Releases) | Автоматическое обновление |
|---|---|---|
| Windows 10 и 11: 64 бит, 32 бит, ARM64 (Snapdragon) | `-win-x64-setup.exe`, `-win-x86-`, `-win-arm64-` или портативные zip | да |
| Windows 7 SP1, 8 и 8.1 (64 и 32 бит, .NET 6) | `-win7-x64-setup.exe`, `-win7-x86-` или портативные zip `-win7-...` | да |
| Mac Apple Silicon и Intel | `-osx-arm64.dmg`, `-osx-x64.dmg` или `-app.zip` | да |
| Любой Linux x86_64 и aarch64 | `.AppImage` или `-linux-x64-portatile.tar.gz`, `-linux-arm64-portatile.tar.gz` | да |
| Raspberry Pi OS 64 и 32 бит, Linux armv7l | `-linux-arm64-`, `-linux-arm-`, `-linux-armv7l-portatile.tar.gz` | да |
| Alpine Linux (musl) x86_64 и aarch64 | `-alpine-x64-portatile.tar.gz`, `-alpine-arm64-portatile.tar.gz` | да |
| Debian, Ubuntu, Mint, Raspberry Pi OS | `_amd64.deb`, `_arm64.deb`, `_armhf.deb` | **нет**: установите новый `.deb` |
| Fedora, openSUSE | `.x86_64.rpm`, `.aarch64.rpm`, `.armv7hl.rpm` | **нет**: установите новый `.rpm` |
| Arch, Manjaro, EndeavourOS, Arch Linux ARM | `-x86_64.pkg.tar.zst`, `-aarch64.pkg.tar.zst` | **нет**: установите новый пакет |
| Slackware x86_64 и ARM64 | `-x86_64-1_ic8tem.txz`, `-aarch64-1_ic8tem.txz` | **нет**: `upgradepkg` с новым пакетом |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**экспериментально, не тестировалось**) | да, если программа запускается |

Автоматические фоновые обновления работают со всеми пакетами, **кроме пакетов системных менеджеров пакетов** (`.deb`, `.rpm`, Arch, Slackware): там программа сообщает о новой версии, которую вы устанавливаете новым пакетом, как в первый раз.
Версий для Linux i686 (32-битные ПК) и OpenBSD нет, потому что для этих систем не существует .NET.

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| Вкладка | Содержание |
|---|---|
| SPORADIC-E | азимутальная карта (один скачок или максимальная дальность) или прямоугольная карта, споты с первыми скачками обеих станций, облака Es на квадратах Maidenhead, таблица скачков IK3XTV, правило 144 МГц |
| BENCHMARK Es | целый ADIF-журнал (в том числе других станций): QSO по дням и часам, мёртвая зона по секторам, foEs, проверка многоскачкового прохождения, движение облаков |
| IONOSONDES | foEs, foF2 и MUF(D) в реальном времени с ионозондов GIRO (каждые 15 минут), 24-часовой график, MUF спорадического E на 1000-2400 км с открывающимися диапазонами, сравнение с foEs, полученной по спотам |
| Es CLOUDS OVER TIME | облака Es шаг за шагом (5-15 минут) на ячейках 1-4°, минимальная foEs и NmE по методу Chartier 2022, по спотам сеанса, ADIF-журналу или спотам из CSV |
| Многоскачковые цепочки 50 МГц | внутри SPORADIC-E, предвестники многоскачкового прохождения: первый и последний короткий скачок с MUF около 50 МГц и центральные скачки (условия IC8TEM), цепочки от вашего QTH, коридоры по всему миру и «найди облако» (только там, где есть станции), проекция вашего собственного сигнала (розовые точки), предупреждение вверху, проверка в BENCHMARK 50 МГц по спотам из CSV; равный двойной скачок примерно до 4700 км (скачки «2 =», ITU-R P.534-6) |
| FAI | след рассеяния точек рассеяния для пары станций и кривые изоотражения (IGRF-14) |
| METEOR SCATTER | полный YA-MS (последняя версия) |
| AURORA | овал OVATION, Kp, солнечный ветер (NOAA SWPC), след аврорального рассеяния и изоотражение, споты <AU>/<AUR> с расчётом |
| DATA COLLECTION | 3 telnet-сеанса (кластер на ваш выбор, RBN, кластер DM4X с PSKReporter), PSKReporter MQTT, WSJT-X UDP, собранные споты, архив CALL3 |
| SETTINGS | общие параметры (станция, язык, цвета, шрифт, континент, время, обновления) и распределение спотов по вкладкам, с фильтрами и проверкой одной строки |
| ADIF LOG | сработанные и подтверждённые квадраты, по диапазонам начиная с 28 МГц |
| SOURCES | источники, на которые ссылается программа |
| SUMMARY OF CALCULATION CHOICES / USER MANUAL / TECHNICAL REPORT | формулы и выбор методов расчёта, подробное руководство пользователя, технический отчёт о сделанном выборе (экспорт в Word) |
| HOP TABLE | сколько скачков нужно на 50 МГц от 500 до 12000 км (шаг 100 км), с foEs каждого скачка и источниками (экспорт в Word) |

Основные источники: G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011);
https://qsl.net/ic8fax/page4.html; таблица скачков Es F. Egano IK3XTV.

## Сборка
Установщики создаются GitHub Actions (`.github/workflows/build.yml`) при каждом обновлении ветки `release`
(версия из файла `VERSION`). При каждом push в `main`: контрольная сборка на Linux, журнал в ветке `ci-log`
и снимки экрана вкладок в ветке `ci-screenshots`.
Локально: `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`; пакеты Linux — с помощью `installer/make-deb.sh`, `make-rpm.sh`, `make-arch.sh`, `make-txz.sh`, `make-appimage.sh`.
Документы Word: `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`.

## Благодарности
За разработку спорадического E на 50 МГц: Johan IW2DNI и Fabio IZ7NLJ.

## Лицензия
E-LAYER ANALYZER — свободное программное обеспечение: вы можете распространять и изменять его на условиях GNU General Public License версии 3 ([COPYING](COPYING)), как и YA-MS, который содержится в программе. Распространяется без каких-либо гарантий. Данные внешних источников остаются собственностью соответствующих организаций и подчиняются их собственным условиям (например, данные ионозондов GIRO, CC BY-NC-SA 4.0, только некоммерческое использование); список — на вкладке SOURCES.

### Проверка лицензий (23/11/2026)
- **Код**: GNU GPL-3.0; `COPYING` — официальный неизменённый текст Free Software Foundation, и GitHub распознаёт лицензию.
- **Включённые библиотеки**: Avalonia 11.2.3 (MIT), шрифт Inter (SIL Open Font License 1.1), среда выполнения .NET (MIT): все совместимы с GPL-3.0.
- **Данные, входящие в пакет**: коэффициенты IGRF-14 (IAGA, распространяются NOAA NCEI как государственный материал, не защищённый авторским правом); `call3.txt` из JTDX (архив позывной → локатор, источник [21]).
- **Данные, загружаемые во время работы программы** (не входят в пакет): Natural Earth (общественное достояние); NOAA SWPC (данные правительства США, общественное достояние); ионозонды GIRO (CC BY-NC-SA 4.0, только некоммерческое использование); APRS-IS только для чтения, без пароля и без отправки пакетов; публичные споты DX-кластеров, RBN и PSKReporter. Архив спотов остаётся на компьютере пользователя.

## Поддержать проект
E-LAYER ANALYZER бесплатен. Если он вам полезен, вы можете угостить меня кофе на **[Ko-fi](https://ko-fi.com/ic8tem)**.
