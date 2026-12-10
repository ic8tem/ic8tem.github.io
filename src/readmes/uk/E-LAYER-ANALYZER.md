<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – аналіз видів поширення УКХ, пов'язаних із шаром E: спорадичний E (також багатострибковий і міжконтинентальний), FAI, meteor scatter (з вбудованою програмою YA-MS) і радіоаврора.
Автор — Костянтино Черротта (Costantino Cerrotta) IC8TEM. .NET 8 + Avalonia, такий самий вигляд, як у YA-MS.
Жодних даних в AppData: усе зберігається в папці `data` поруч із програмою.

## Дистрибутиви та оновлення

| Система | Пакет (сторінка Releases) | Автоматичне оновлення |
|---|---|---|
| Windows 10 і 11: 64 біт, 32 біт, ARM64 (Snapdragon) | `-win-x64-setup.exe`, `-win-x86-`, `-win-arm64-` або портативні zip | так |
| Windows 7 SP1, 8 і 8.1 (64 і 32 біт, .NET 6) | `-win7-x64-setup.exe`, `-win7-x86-` або портативні zip `-win7-...` | так |
| Mac Apple Silicon та Intel | `-osx-arm64.dmg`, `-osx-x64.dmg` або `-app.zip` | так |
| Будь-який Linux x86_64 і aarch64 | `.AppImage` або `-linux-x64-portatile.tar.gz`, `-linux-arm64-portatile.tar.gz` | так |
| Raspberry Pi OS 64 і 32 біт, Linux armv7l | `-linux-arm64-`, `-linux-arm-`, `-linux-armv7l-portatile.tar.gz` | так |
| Alpine Linux (musl) x86_64 і aarch64 | `-alpine-x64-portatile.tar.gz`, `-alpine-arm64-portatile.tar.gz` | так |
| Debian, Ubuntu, Mint, Raspberry Pi OS | `_amd64.deb`, `_arm64.deb`, `_armhf.deb` | **ні**: встановіть новий `.deb` |
| Fedora, openSUSE | `.x86_64.rpm`, `.aarch64.rpm`, `.armv7hl.rpm` | **ні**: встановіть новий `.rpm` |
| Arch, Manjaro, EndeavourOS, Arch Linux ARM | `-x86_64.pkg.tar.zst`, `-aarch64.pkg.tar.zst` | **ні**: встановіть новий пакет |
| Slackware x86_64 і ARM64 | `-x86_64-1_ic8tem.txz`, `-aarch64-1_ic8tem.txz` | **ні**: `upgradepkg` з новим пакетом |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**експериментально, не перевірено**) | так, якщо програма запускається |

Автоматичні тихі оновлення працюють з усіма пакетами, **крім пакетів системних менеджерів пакетів** (`.deb`, `.rpm`, Arch, Slackware): там програма повідомляє про нову версію, яку ви встановлюєте новим пакетом, як і першого разу.
Версій для Linux i686 (32-бітні ПК) і OpenBSD немає, бо для цих систем не існує .NET.

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| Вкладка | Вміст |
|---|---|
| SPORADIC-E | азимутальна карта (один стрибок або максимальна відстань) чи прямокутна карта, споти з першими стрибками обох станцій, хмари Es на квадратах Maidenhead, таблиця стрибків IK3XTV, правило 144 МГц |
| BENCHMARK Es | цілий лог ADIF (також інших станцій): QSO за днями й годинами, skip за секторами, foEs, перевірка багатострибковості, рух хмар |
| IONOSONDES | foEs, foF2 і MUF(D) у реальному часі з іонозондів GIRO (кожні 15 хвилин), 24-годинний графік, МПЧ спорадичного E на 1000-2400 км з діапазонами, що відкриваються, порівняння з foEs, отриманою зі спотів |
| Es CLOUDS OVER TIME | хмари Es крок за кроком (5-15 хвилин) у комірках 1-4°, мінімальна foEs і NmE за методом Chartier 2022, зі спотів сеансу, логу ADIF або CSV-спотів |
| Багатострибкові ланцюжки 50 МГц | усередині SPORADIC-E, Предвісники багатострибковості: перший і останній короткий стрибок з МПЧ близько 50 МГц і центральні стрибки (умови IC8TEM), ланцюжки з вашого QTH, коридори по всьому світу та «знайти хмару» (лише там, де є станції), проєкція вашого власного сигналу (рожеві точки), попередження вгорі, перевірка в BENCHMARK 50 МГц із CSV-спотами; рівний подвійний стрибок до приблизно 4700 км (стрибки «2 =», ITU-R P.534-6) |
| FAI | слід розсіяння точок розсіювання для пари станцій і криві ізовідбиття (IGRF-14) |
| METEOR SCATTER | повна YA-MS (остання версія) |
| AURORA | овал OVATION, Kp, сонячний вітер (NOAA SWPC), слід аврорального розсіяння та ізовідбиття, споти <AU>/<AUR> з розрахунком |
| DATA COLLECTION | 3 telnet-сеанси (кластер на ваш вибір, RBN, кластер DM4X з PSKReporter), PSKReporter MQTT, WSJT-X UDP, зібрані споти, архів CALL3 |
| SETTINGS | загальні параметри (станція, мова, кольори, шрифт, континент, час, оновлення) і розподіл спотів між вкладками, з фільтрами та однорядковим тестом |
| ADIF LOG | спрацьовані та підтверджені квадрати, діапазон за діапазоном від 28 МГц і вище |
| SOURCES | джерела, на які посилається програма |
| SUMMARY OF CALCULATION CHOICES / USER MANUAL / TECHNICAL REPORT | формули та вибір методів розрахунку, докладний посібник користувача, технічний звіт про зроблений вибір (з експортом у Word) |
| HOP TABLE | скільки стрибків потрібно на 50 МГц від 500 до 12000 км (з кроком 100 км), з foEs кожного стрибка та джерелами (з експортом у Word) |

Основні джерела: G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011);
https://qsl.net/ic8fax/page4.html; таблиця стрибків Es від F. Egano IK3XTV.

## Збирання
Інсталятори створюються GitHub Actions (`.github/workflows/build.yml`) при кожному оновленні гілки `release`
(версія з файлу `VERSION`). При кожному push у `main`: перевірочне збирання на Linux, лог у гілці `ci-log`
і знімки екрана вкладок у гілці `ci-screenshots`.
Локально: `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`; пакети Linux — за допомогою `installer/make-deb.sh`, `make-rpm.sh`, `make-arch.sh`, `make-txz.sh`, `make-appimage.sh`.
Документи Word: `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`.

## Подяки
За розвиток спорадичного E на 50 МГц: Johan IW2DNI і Fabio IZ7NLJ.

## Ліцензія
E-LAYER ANALYZER — вільне програмне забезпечення: ви можете поширювати та змінювати його на умовах GNU General Public License версії 3 ([COPYING](COPYING)), як і YA-MS, яку містить програма. Поширюється без будь-яких гарантій. Дані зовнішніх джерел залишаються власністю відповідних організацій на їхніх власних умовах (наприклад, дані іонозондів GIRO, CC BY-NC-SA 4.0, лише некомерційне використання); перелік — на вкладці SOURCES.

### Перевірка ліцензії (23/11/2026)
- **Код**: GNU GPL-3.0; `COPYING` — офіційний незмінений текст Free Software Foundation, і GitHub розпізнає ліцензію.
- **Включені бібліотеки**: Avalonia 11.2.3 (MIT), шрифт Inter (SIL Open Font License 1.1), середовище виконання .NET (MIT): усі сумісні з GPL-3.0.
- **Дані, включені в пакет**: коефіцієнти IGRF-14 (IAGA, поширюються NOAA NCEI як державний матеріал, не захищений авторським правом); JTDX `call3.txt` (архів позивний → локатор, джерело [21]).
- **Дані, що завантажуються під час роботи програми** (не включені в пакет): Natural Earth (суспільне надбання); NOAA SWPC (дані уряду США, суспільне надбання); іонозонди GIRO (CC BY-NC-SA 4.0, лише некомерційне використання); APRS-IS лише для читання, без пароля та без надсилання пакетів; публічні споти DX-кластерів, RBN і PSKReporter. Архів спотів залишається на комп'ютері користувача.

## Підтримайте проєкт
E-LAYER ANALYZER безкоштовна. Якщо вона вам корисна, можете пригостити мене кавою на **[Ko-fi](https://ko-fi.com/ic8tem)**.
