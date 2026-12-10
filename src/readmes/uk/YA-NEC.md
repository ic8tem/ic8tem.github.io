<!-- src: 403c441b1598 -->
[Italiano](README.md) · **English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# YA-NEC

**Симулятор дротяних антен NEC-2** для Windows, Linux і macOS (C#, .NET 8, Avalonia).
Автор — Костянтино Черротта (Costantino Cerrotta) **IC8TEM**.

> *Історію цієї програми напишете ви: своїми проєктами, своїми ідеями, своєю винахідливістю, своїми відкриттями та своїми впевненостями.*

Обчислювальне ядро — це переклад на C# програми **nec2c** (NEC-2 Ліверморської національної лабораторії імені Лоуренса), який у кожному релізі перевіряється за nec2c та EZNEC. Програма відкриває моделі **NEC (.nec)**, **MMANA (.maa)**, **AutoEZ (.weq)**, **EZNEC (.ez)**, **K6STI YO/AO (.yag, .ant)** і власний формат **.yanec**.

Можливості: імпеданс, КСХ, підсилення, 2D- і 3D-діаграми спрямованості, розгортка за частотою та діаграма Сміта; поправка Лісона (Leeson) для телескопічних труб (зі ступінчастим діаметром), як в EZNEC; типи землі (ідеальна, коефіцієнт відбиття, Зоммерфельд, радіальна сітка); змінні, формули та оптимізатор; понад 40 калькуляторів (довгі Yagi за DL6WU, Quagi, LPDA, Moxon, hexbeam, багатодіапазонні диполі та Yagi, four-square, вертикали, параболічні антени та опромінювачі, кріплення елементів тощо); приймальні антени та RDF; шум, G/T і стекування; таблиця коаксіальних кабелів, узгоджувальні лінії та балуни; перевірка вхідних даних. Кожен вибір у розрахунках і кожен прапорець пояснено в [посібнику](doc/Manuale_d_uso.pdf), який доступний і в самій програмі (вкладка «Посібник»). Більше — у [Wiki](https://github.com/ic8tem/YA-NEC/wiki).

**Мова:** інтерфейс доступний 37 мовами (меню «Мова», праворуч угорі); Wiki також. Посібник — італійською.

## Знімки екрана

<table><tr><td width="50%" align="center"><a href="docs/screenshots/struttura-3d.png"><img src="docs/screenshots/struttura-3d.png" alt="3D-структура зі струмами та пелюсткою"></a><br><sub>3D-структура зі струмами та пелюсткою</sub></td><td width="50%" align="center"><a href="docs/screenshots/terreno-reale.png"><img src="docs/screenshots/terreno-reale.png" alt="Реальний рельєф за профілем DEM у стилі HFTA"></a><br><sub>Реальний рельєф за профілем DEM у стилі HFTA</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/ricezione-rdf.png"><img src="docs/screenshots/ricezione-rdf.png" alt="Прийом: RDF, DMF і шум"></a><br><sub>Прийом: RDF, DMF і шум</sub></td><td width="50%" align="center"><a href="docs/screenshots/tolleranze.png"><img src="docs/screenshots/tolleranze.png" alt="Допуски виготовлення (Монте-Карло)"></a><br><sub>Допуски виготовлення (Монте-Карло)</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/cavo-balun.png"><img src="docs/screenshots/cavo-balun.png" alt="Кабель і балун: синфазний струм"></a><br><sub>Кабель і балун: синфазний струм</sub></td><td width="50%" align="center"><a href="docs/screenshots/yagi-incrociate.png"><img src="docs/screenshots/yagi-incrociate.png" alt="Схрещені Yagi: RHCP, LHCP, коефіцієнт еліптичності"></a><br><sub>Схрещені Yagi: RHCP, LHCP, коефіцієнт еліптичності</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/vento.png"><img src="docs/screenshots/vento.png" alt="Механічні розрахунки: вітер (NTC 2018)"></a><br><sub>Механічні розрахунки: вітер (NTC 2018)</sub></td><td width="50%" align="center"><a href="docs/screenshots/divisori.png"><img src="docs/screenshots/divisori.png" alt="Дільники потужності та фазувальні лінії"></a><br><sub>Дільники потужності та фазувальні лінії</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/carichi-hf.png"><img src="docs/screenshots/carichi-hf.png" alt="Навантаження КХ: трапи та котушки"></a><br><sub>Навантаження КХ: трапи та котушки</sub></td><td width="50%" align="center"><a href="docs/screenshots/smith.png"><img src="docs/screenshots/smith.png" alt="Діаграма Сміта"></a><br><sub>Діаграма Сміта</sub></td></tr></table>

## Що нового у 1.7

- **Нові калькулятори**: 2-3-елементна КХ Yagi з посібником із налаштування, дводіапазонна Yagi з переплетеними елементами, багатодіапазонний вертикал із трапами, перевернута L / T для 160 м, half-sloper на щоглі, широкосмуговий диполь, багатодіапазонний диполь із реле, лінійне подовження, дріт, резонансний на гармоніках, гамма-узгодження та узгодження шлейфом за діаграмою Сміта.
- **Багатодіапазонний квадрат** із лініями неживлених діапазонів і розв'язувальними лініями; **магнітна рамка** прямокутна, з паралельними витками, з трансформатором і L-ланкою; **Дротяні антени** з матеріалом дроту та FT-82-43.
- **Стек** з ефективною площею; **КСХ** із показом, з якого боку лежить R; **Реальний рельєф** з кутами випромінювання в напрямку локатора; ККД у калькуляторах із котушками та трапами; нова вкладка **Поради**.
- **1.7.1**: висоти в 3D-структурі можна натискати; у «Діаграмах» відстань між антенами стеку змінюється в реальному часі.
- **1.7.2 (безпека)**: автоматичне оновлення встановлює лише пакети, підписані YA-NEC; спеціально підготовлені файли більше не закривають програму.

Що нового в попередніх версіях (з 1.1 до 1.6) — у [примітках до релізів](https://github.com/ic8tem/YA-NEC/releases), у [Wiki](https://github.com/ic8tem/YA-NEC/wiki) та в посібнику.

## Завантаження

Зі сторінки **[Releases](https://github.com/ic8tem/YA-NEC/releases)** завантажте zip для своєї платформи, розпакуйте його в **папку з правом запису** (наприклад `C:\YA-NEC` або `~/YA-NEC`) і запустіть `YA-NEC.exe` (Linux і macOS: `YA-NEC`). Встановлювати .NET не потрібно. Налаштування й дані зберігаються в папці `data` поруч із програмою: жодного AppData, жодного реєстру.

| Система | Пакет |
|---|---|
| Windows 10/11 64-біт | `YA-NEC-<version>-windows-x64-portatile.zip` |
| Windows 10/11 32-біт | `YA-NEC-<version>-windows-x86-portatile.zip` |
| Windows на ARM (Snapdragon) | `YA-NEC-<version>-windows-arm64-portatile.zip` |
| Windows 7 SP1, 8, 8.1 (.NET 6) | `YA-NEC-<version>-windows7-x64-portatile.zip`, `-windows7-x86-portatile.zip` (потрібні оновлення KB2533623 і KB2999226) |
| Linux x86_64 | `YA-NEC-<version>-linux-x64.tar.gz` |
| Linux ARM64 (Raspberry Pi OS 64-біт, інші aarch64) | `YA-NEC-<version>-linux-arm64.tar.gz` |
| Linux ARM 32-біт (Raspberry Pi OS 32-біт, armv7l) | `YA-NEC-<version>-linux-armv7l.tar.gz` |
| Alpine та інші Linux на musl | `YA-NEC-<version>-alpine-x64.tar.gz`, `-alpine-arm64.tar.gz` |
| macOS Apple Silicon (M1-M4) | `YA-NEC-<version>-mac-apple-silicon-app.zip` |
| macOS Intel | `YA-NEC-<version>-mac-intel-app.zip` |

До кожного zip додається контрольна сума `.sha256`.

- **Linux**: після розпакування за потреби виконайте `chmod +x YA-NEC`; потрібні `libfontconfig1` і `libicu` (у настільних дистрибутивах вони вже є).
- **macOS**: програма не підписана Apple. Після розпакування в Терміналі: `xattr -dr com.apple.quarantine ~/YA-NEC` (розпакована папка), потім `~/YA-NEC/YA-NEC`.

## Автоматичне оновлення

Програма перевіряє наявність нової версії тут через 10 секунд після запуску, а потім кожні 3 хвилини. Якщо вона є, програма завантажує її та перевіряє контрольну суму SHA-256, а з версії 1.7.2 — також **підпис YA-NEC** (ECDSA P-256): без підпису або з неправильним підписом нічого не встановлюється. Нова версія запускається після перезапуску, який програма виконує сама, знову відкриваючи модель; попередня зберігається в `data/aggiornamenti/precedente-<version>`, налаштування й моделі не змінюються. Вимкнути оновлення можна в **Налаштування > Оновлення**.

**Виняток: пакети Debian/Ubuntu (.deb) і Fedora/openSUSE (.rpm).** Коли вони з'являться, вони встановлюватимуться в системні папки з правами адміністратора, тож програма не може (і не повинна) змінювати сама себе: їх оновлюватимуть менеджером пакетів. У цих пакетах автоматичне оновлення вимкнено, про що сказано в Налаштуваннях.

## Збирання з вихідного коду

Потрібен .NET 8 SDK. Windows: `compila.bat` (програма в `build\win-x64`), `compila.bat /distribuzione` для автономної версії, `compila_win7.bat` для Windows 7. Linux і macOS: `./compila.sh`. Подробиці в [LEGGIMI.txt](LEGGIMI.txt) (італійською).

## Подяки та ліцензія

**GPL-3.0-or-later** ([LICENSE](LICENSE), [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)), як і nec2c та xnec2c, від яких походить ядро. YA-NEC існує завдяки праці колег-радіоаматорів і дослідників: повний перелік — у [CREDITI.txt](CREDITI.txt) і на вкладці **Подяки**. Дякую Luis IV3PRK за вільні публікації на його сайті. Назва «YA-NEC», логотип і підпис IC8TEM не ліцензуються для комерційного використання, а змінені версії мають поширюватися під іншою назвою: додаткові умови (розділ 7 GPL) — у [TERMINI-AGGIUNTIVI.txt](TERMINI-AGGIUNTIVI.txt).

## Контакти

ic8tem@gmail.com · [QRZ](https://www.qrz.com/db/ic8tem) · [Група у Facebook](https://www.facebook.com/groups/1675310160982493) · пожертви: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)
