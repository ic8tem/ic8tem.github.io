<!-- src: 48edb74d944c -->
# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

**YA-MS** מחשבת, בזמן אמת וכתחזית, את היעילות של מטר מטאורים לקשרי **meteor scatter** של חובבי רדיו (50–432 MHz): היכן נמצאים הרדיאנטים, באילו hot spots להשתמש, מתי הנתיב עובד הכי טוב וכמה אות מגיע.
מאת Costantino Cerrotta IC8TEM. חינמית, עבור Windows, Linux, Raspberry Pi ו-Mac. ממשק ב-37 שפות (סלובקית נוספה ב-27/11/2026), wiki ומדריכים ב-36.

![חישוב תחזית: מבט שמיים, מפת נתיב ו-hot spots](docs/screenshots/readme/en-1.png)

## מה היא עושה
- **חישוב תחזית**: מבט שמיים עם הרדיאנטים, מפת נתיב עם Hot A / Hot B, אונת האנטנה, אזורי PREV וכיווני הפנייה הטובים ביותר; רצועת סיכום עם היעילות ברגע הנבחר (תאריך ושעות מ-‎−12 עד ‎+36 שעות).
- **חישוב יעילות** שעה אחר שעה לכל מטר, בהשוואה לנוסחת DH9GCD, עם ההגדרות המוכנות *זהיר* (ברירת מחדל) ו-*כמו DJ5HG*.
- **גאומטריה והנחתת נתיב**: הנחתת נתיב (McKinley, ITU-R P.843) ומאזן קשר עם ערכים זהירים.
- **נתונים בזמן אמת**: שטף ממכ"מי המטאורים SKiYMET (Collm, Sodankylä) עם הערכה ב-50/144/432 MHz, מכ"ם GRAVES, איסוף ספוטים של MS מ-DX cluster, Reverse Beacon Network ו-PSKReporter (גם MQTT), תעבורה חיה על מפה.
- **מסמכים טכניים**: מקורות עם השוואות, מדריך חישוב והסבר היעילות עם כל המשוואות.

![חישוב יעילות שעתי](docs/screenshots/readme/en-2.png)

![שטף מכ"ם מטאורים](docs/screenshots/readme/en-3.png)

## התקנה
מדף **[Releases](https://github.com/ic8tem/YA-MS/releases/latest)**:
- **Windows**: `...-windows-x64-setup.exe` (32 סיביות: `...-windows-x86-setup.exe`, ARM/Snapdragon: `...-windows-arm64-setup.exe`) או קובץ ה-zip הנייד;
- **Linux**: `ya-ms_..._amd64.deb` או `...-linux-x64.tar.gz`;
- **Fedora, openSUSE**: `ya-ms-....x86_64.rpm` או `.aarch64.rpm` / `.armv7hl.rpm` (`sudo dnf install` / `sudo zypper install`);
- **Arch, Manjaro, Arch Linux ARM**: `ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst` (`sudo pacman -U`);
- **Slackware64, Slackware ARM64**: `ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz` (`installpkg`);
- **AppImage**: `YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`;
- **Flatpak** (Linux x86_64): `YA-MS-...-linux-x86_64.flatpak` (`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`; עדכון על ידי התקנת החבילה החדשה);
- **FreeBSD amd64** (ניסיונית, לא נבדקה): `YA-MS-...-freebsd-amd64-sperimentale.tar.gz` (ראו `LEGGIMI-FREEBSD.txt`);
- **Alpine Linux** (musl): `YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`;
- **Raspberry Pi**: `ya-ms_..._arm64.deb` / `_armhf.deb` או ה-tar.gz ל-64 ול-32 סיביות;
- **Linux ARM** (למשל Slackware ARM64, לוחות armv7l): `...-linux-arm64.tar.gz` או `...-linux-armv7l.tar.gz`;
- **Mac**: `...-mac-apple-silicon.dmg` או `...-mac-intel.dmg` (או ה-app.zip). אם macOS חוסמת את ההפעלה הראשונה: System Settings > Privacy & Security > **Open Anyway**. ב-macOS 11-13: החבילות `...-mac-legacy-...` (.NET 8).
- **Mac עם Homebrew**: `brew tap ic8tem/tap`, `brew trust --cask ic8tem/tap/ya-ms`, `brew install --cask ic8tem/tap/ya-ms` (מתקין ב-Applications/YA-MS);

הנתונים נשמרים בתיקייה `data` שליד התוכנה. הוראות מלאות ב-**[wiki](https://github.com/ic8tem/YA-MS/wiki)** וב-`LEGGIMI.txt`.

מגרסה 1.8.0 YA-MS בודקת בעצמה ב-GitHub אם יש גרסה חדשה ומתעדכנת בלחיצה אחת (כפתור **Updates** בתחתית), תוך שמירת התיקייה `data`; אם חסרים קבצי תוכנה היא מציעה להוריד אותם שוב.

## מקור עיקרי
C. Cerrotta IC8TEM, G. Sartori IV3GTH, «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026 (Meteor scatter: איך להגיע לכל אירופה ב-VHF לאורך כל השנה בלי אמצעים גדולים). שאר המקורות מפורטים בתוכנה וב-wiki.

## בנייה
תוכניות ההתקנה מופקות על ידי GitHub Actions (`.github/workflows/build.yml`) בכל פעם שהענף `release` מתעדכן (הגרסה מהקובץ `VERSION`). מקומית: `dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`. המסמכים בכל השפות נבנים מחדש עם `tools/build_documenti.sh`.

נתוני המכ"ם שייכים לבעליהם (University of Leipzig / IAP Kühlungsborn, Sodankylä Geophysical Observatory).

## רישיון
YA-MS חינמית לכל שימוש לא מסחרי (אישי, חובבות רדיו, לימוד ומחקר, גם על ידי בתי ספר, אגודות וגופים ציבוריים) תחת PolyForm Noncommercial License 1.0.0 (קובץ [LICENSE.md](LICENSE.md); הנוסח האנגלי הוא המחייב). שימוש מסחרי אינו מותר ללא רשות המחבר. היא מופצת ללא כל אחריות. גרסאות עד 1.8.27 נשארות תחת GNU GPL-3.0. הודעה ורכיבי צד שלישי: [NOTICE.md](NOTICE.md).

## תמכו בפרויקט
YA-MS חינמית. אם היא מועילה לכם, תוכלו לקנות לי קפה ב-**[Ko-fi](https://ko-fi.com/ic8tem)**.
