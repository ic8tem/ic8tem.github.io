<!-- src: 403c441b1598 -->
[Italiano](README.md) · **English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# YA-NEC

**Симулятор проволочных антенн NEC-2** для Windows, Linux и macOS (C#, .NET 8, Avalonia).
Автор — Costantino Cerrotta **IC8TEM**.

> *Историю этой программы напишете вы: своими проектами, своими идеями, своей изобретательностью, своими открытиями и своими уверенностями.*

Расчётное ядро — перевод на C# программы **nec2c** (NEC-2 Ливерморской национальной лаборатории им. Лоуренса), проверяемый в каждом выпуске по nec2c и EZNEC. Программа открывает модели **NEC (.nec)**, **MMANA (.maa)**, **AutoEZ (.weq)**, **EZNEC (.ez)**, **K6STI YO/AO (.yag, .ant)** и собственный формат **.yanec**.

Возможности: импеданс, КСВ, усиление, 2D- и 3D-диаграммы направленности, частотная развёртка и диаграмма Смита; коррекция Лисона для телескопических труб (со ступенчатым диаметром), как в EZNEC; типы земли (идеальная, коэффициент отражения, Зоммерфельд, радиальная сетка); переменные, формулы и оптимизатор; более 40 калькуляторов (длинная Yagi DL6WU, Quagi, LPDA, Moxon, hexbeam, многодиапазонные диполи и Yagi, four-square, вертикалы, параболы и облучатели, крепления элементов и другое); приёмные антенны и RDF; шумы, G/T и синфазные решётки (stacking); номограмма коаксиальных кабелей, согласующие линии и балуны; проверка входных данных. Каждый вариант расчёта и каждый флажок объяснён в [руководстве](doc/Manuale_d_uso.pdf), которое также доступно в самой программе (вкладка «Руководство»). Подробнее — в [Wiki](https://github.com/ic8tem/YA-NEC/wiki).

**Язык:** интерфейс доступен на 37 языках (меню «Язык», справа вверху); Wiki — тоже. Руководство — на итальянском языке.

## Снимки экрана

<table><tr><td width="50%" align="center"><a href="docs/screenshots/struttura-3d.png"><img src="docs/screenshots/struttura-3d.png" alt="3D-структура с токами и лепестком"></a><br><sub>3D-структура с токами и лепестком</sub></td><td width="50%" align="center"><a href="docs/screenshots/terreno-reale.png"><img src="docs/screenshots/terreno-reale.png" alt="Реальный рельеф в стиле HFTA по профилю DEM"></a><br><sub>Реальный рельеф в стиле HFTA по профилю DEM</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/ricezione-rdf.png"><img src="docs/screenshots/ricezione-rdf.png" alt="Приём: RDF, DMF и шумы"></a><br><sub>Приём: RDF, DMF и шумы</sub></td><td width="50%" align="center"><a href="docs/screenshots/tolleranze.png"><img src="docs/screenshots/tolleranze.png" alt="Допуски изготовления (Монте-Карло)"></a><br><sub>Допуски изготовления (Монте-Карло)</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/cavo-balun.png"><img src="docs/screenshots/cavo-balun.png" alt="Кабель и балун: синфазный ток"></a><br><sub>Кабель и балун: синфазный ток</sub></td><td width="50%" align="center"><a href="docs/screenshots/yagi-incrociate.png"><img src="docs/screenshots/yagi-incrociate.png" alt="Скрещённые Yagi: RHCP, LHCP, коэффициент эллиптичности"></a><br><sub>Скрещённые Yagi: RHCP, LHCP, коэффициент эллиптичности</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/vento.png"><img src="docs/screenshots/vento.png" alt="Механические расчёты: ветер (NTC 2018)"></a><br><sub>Механические расчёты: ветер (NTC 2018)</sub></td><td width="50%" align="center"><a href="docs/screenshots/divisori.png"><img src="docs/screenshots/divisori.png" alt="Делители мощности и фазирующие линии"></a><br><sub>Делители мощности и фазирующие линии</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/carichi-hf.png"><img src="docs/screenshots/carichi-hf.png" alt="КВ-нагрузки: трапы и катушки"></a><br><sub>КВ-нагрузки: трапы и катушки</sub></td><td width="50%" align="center"><a href="docs/screenshots/smith.png"><img src="docs/screenshots/smith.png" alt="Диаграмма Смита"></a><br><sub>Диаграмма Смита</sub></td></tr></table>

## Что нового в 1.7

- **Новые калькуляторы**: КВ Yagi на 2-3 элемента с руководством по настройке, двухдиапазонная Yagi с чередующимися элементами, многодиапазонный вертикал с трапами, inverted L / T на 160 м, half-sloper на мачте, широкополосный диполь, многодиапазонный диполь на реле, линейная нагрузка, провод, резонирующий на гармониках, гамма-согласование и согласование шлейфом по диаграмме Смита.
- **Многодиапазонный квадрат** с линиями непитаемых диапазонов и развязывающими линиями; **магнитная рамка** прямоугольная, с витками в параллель, с трансформатором и L-цепью; **Проволочные антенны** с материалом провода и FT-82-43.
- **Stack** с эффективной площадью; **КСВ** с указанием, с какой стороны лежит R; **Реальный рельеф** с углами излучения в сторону заданного локатора; КПД в калькуляторах с катушками и трапами; новая вкладка **Советы**.
- **1.7.1**: кликабельные высоты в 3D-структуре; в «Диаграммах» разнос в стеке меняется в реальном времени.
- **1.7.2 (безопасность)**: автоматическое обновление устанавливает только пакеты, подписанные YA-NEC; специально подготовленные файлы больше не закрывают программу.

Новшества более ранних версий (с 1.1 по 1.6) — в [примечаниях к выпускам](https://github.com/ic8tem/YA-NEC/releases), в [Wiki](https://github.com/ic8tem/YA-NEC/wiki) и в руководстве.

## Загрузка

На странице **[Releases](https://github.com/ic8tem/YA-NEC/releases)** скачайте zip для вашей платформы, распакуйте его в **папку с правом записи** (например, `C:\YA-NEC` или `~/YA-NEC`) и запустите `YA-NEC.exe` (Linux и macOS: `YA-NEC`). Установка .NET не требуется. Настройки и данные хранятся в папке `data` рядом с программой: ни AppData, ни реестра.

| Система | Пакет |
|---|---|
| Windows 10/11 64-бит | `YA-NEC-<version>-windows-x64-portatile.zip` |
| Windows 10/11 32-бит | `YA-NEC-<version>-windows-x86-portatile.zip` |
| Windows на ARM (Snapdragon) | `YA-NEC-<version>-windows-arm64-portatile.zip` |
| Windows 7 SP1, 8, 8.1 (.NET 6) | `YA-NEC-<version>-windows7-x64-portatile.zip`, `-windows7-x86-portatile.zip` (требуются обновления KB2533623 и KB2999226) |
| Linux x86_64 | `YA-NEC-<version>-linux-x64.tar.gz` |
| Linux ARM64 (Raspberry Pi OS 64-бит, другие aarch64) | `YA-NEC-<version>-linux-arm64.tar.gz` |
| Linux ARM 32-бит (Raspberry Pi OS 32-бит, armv7l) | `YA-NEC-<version>-linux-armv7l.tar.gz` |
| Alpine и другие Linux на musl | `YA-NEC-<version>-alpine-x64.tar.gz`, `-alpine-arm64.tar.gz` |
| macOS Apple Silicon (M1-M4) | `YA-NEC-<version>-mac-apple-silicon-app.zip` |
| macOS Intel | `YA-NEC-<version>-mac-intel-app.zip` |

К каждому zip прилагается контрольная сумма `.sha256`.

- **Linux**: после распаковки при необходимости выполните `chmod +x YA-NEC`; требуются `libfontconfig1` и `libicu` (уже есть в настольных дистрибутивах).
- **macOS**: программа не подписана Apple. После распаковки в Терминале: `xattr -dr com.apple.quarantine ~/YA-NEC` (распакованная папка), затем `~/YA-NEC/YA-NEC`.

## Автоматическое обновление

Программа проверяет наличие новой версии здесь через 10 секунд после запуска, а затем каждые 3 минуты. Если она есть, программа скачивает её и проверяет контрольную сумму SHA-256, а начиная с 1.7.2 — и **подпись YA-NEC** (ECDSA P-256): без подписи или с неверной подписью ничего не устанавливается. Новая версия запускается при перезапуске, который программа выполняет сама, снова открывая модель; предыдущая версия сохраняется в `data/aggiornamenti/precedente-<version>`, настройки и модели не затрагиваются. Обновление можно отключить в **Настройки > Обновление**.

**Исключение: пакеты Debian/Ubuntu (.deb) и Fedora/openSUSE (.rpm).** Когда они появятся, они будут устанавливаться в системные папки с правами администратора, поэтому программа не может (и не должна) изменять сама себя: их обновляют через менеджер пакетов. В этих пакетах автоматическое обновление отключено, о чём сообщается в Настройках.

## Сборка из исходного кода

Требуется .NET 8 SDK. Windows: `compila.bat` (программа в `build\win-x64`), `compila.bat /distribuzione` для автономной версии, `compila_win7.bat` для Windows 7. Linux и macOS: `./compila.sh`. Подробности — в [LEGGIMI.txt](LEGGIMI.txt) (на итальянском).

## Благодарности и лицензия

**GPL-3.0-or-later** ([LICENSE](LICENSE), [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)), как и nec2c и xnec2c, от которых происходит расчётное ядро. YA-NEC существует благодаря работе коллег-радиолюбителей и исследователей: полный список — в [CREDITI.txt](CREDITI.txt) и на вкладке **Благодарности**. Спасибо Luis IV3PRK за бесплатные публикации на его сайте. Название «YA-NEC», логотип и подпись IC8TEM не лицензируются для коммерческого использования, а изменённые версии должны распространяться под другим названием: дополнительные условия (раздел 7 GPL) — в [TERMINI-AGGIUNTIVI.txt](TERMINI-AGGIUNTIVI.txt).

## Контакты

ic8tem@gmail.com · [QRZ](https://www.qrz.com/db/ic8tem) · [Группа в Facebook](https://www.facebook.com/groups/1675310160982493) · пожертвования: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)
