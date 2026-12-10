<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – ניתוח אופני ההתפשטות ב-VHF המערבים את שכבת E: E ספורדי (גם רב-דילוגי ובין-יבשתי), FAI, meteor scatter (עם התוכנה YA-MS מובנית) ואורורה רדיו.
מאת Costantino Cerrotta IC8TEM. ‏.NET 8 + Avalonia, אותו מראה כמו YA-MS.
אין נתונים ב-AppData: הכול נשמר בתיקייה `data` שליד התוכנה.

## הפצות ועדכונים

| מערכת | חבילה (דף Releases) | עדכון אוטומטי |
|---|---|---|
| Windows 10 ו-11: ‏64 סיביות, 32 סיביות, ARM64 (Snapdragon) | `-win-x64-setup.exe`, `-win-x86-`, `-win-arm64-` או קובצי ה-zip הניידים | כן |
| Windows 7 SP1, 8 ו-8.1 (64 ו-32 סיביות, .NET 6) | `-win7-x64-setup.exe`, `-win7-x86-` או קובצי ה-zip הניידים `-win7-...` | כן |
| Mac Apple Silicon ו-Intel | `-osx-arm64.dmg`, `-osx-x64.dmg` או `-app.zip` | כן |
| כל Linux x86_64 ו-aarch64 | `.AppImage` או `-linux-x64-portatile.tar.gz`, `-linux-arm64-portatile.tar.gz` | כן |
| Raspberry Pi OS ‏64 ו-32 סיביות, Linux armv7l | `-linux-arm64-`, `-linux-arm-`, `-linux-armv7l-portatile.tar.gz` | כן |
| Alpine Linux (musl) x86_64 ו-aarch64 | `-alpine-x64-portatile.tar.gz`, `-alpine-arm64-portatile.tar.gz` | כן |
| Debian, Ubuntu, Mint, Raspberry Pi OS | `_amd64.deb`, `_arm64.deb`, `_armhf.deb` | **לא**: התקינו את ה-`.deb` החדש |
| Fedora, openSUSE | `.x86_64.rpm`, `.aarch64.rpm`, `.armv7hl.rpm` | **לא**: התקינו את ה-`.rpm` החדש |
| Arch, Manjaro, EndeavourOS, Arch Linux ARM | `-x86_64.pkg.tar.zst`, `-aarch64.pkg.tar.zst` | **לא**: התקינו את החבילה החדשה |
| Slackware x86_64 ו-ARM64 | `-x86_64-1_ic8tem.txz`, `-aarch64-1_ic8tem.txz` | **לא**: `upgradepkg` עם החבילה החדשה |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**ניסיונית, לא נבדקה**) | כן, אם התוכנה עולה |

עדכונים אוטומטיים ושקטים פועלים עם כל חבילה **מלבד אלה של מנהלי החבילות של המערכת** (`.deb`, `.rpm`, Arch, Slackware): שם התוכנה מודיעה על הגרסה החדשה, ואתם מתקינים אותה עם החבילה החדשה, כמו בפעם הראשונה.
אין גרסאות ל-Linux i686 (מחשבים של 32 סיביות) ול-OpenBSD, כי .NET אינו קיים למערכות אלה.

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| לשונית | תוכן |
|---|---|
| SPORADIC-E | מפה אזימוטלית (דילוג יחיד או מרחק מרבי) או מפה מלבנית, ספוטים עם הדילוגים הראשונים של שתי התחנות, ענני Es על ריבועי Maidenhead, טבלת הדילוגים של IK3XTV, כלל 144 MHz |
| BENCHMARK Es | לוג ADIF שלם (גם של תחנות אחרות): QSO לפי יום ושעה, skip לפי מגזר, foEs, בדיקת ריבוי דילוגים, תנועת העננים |
| IONOSONDES | foEs, foF2 ו-MUF(D) בזמן אמת מהיונוסונדות של GIRO (כל 15 דקות), תרשים של 24 שעות, MUF של E ספורדי ב-1000-2400 km עם התחומים הנפתחים, השוואה עם ה-foEs הנגזר מהספוטים |
| Es CLOUDS OVER TIME | ענני Es שלב אחר שלב (5-15 דקות) על תאים של 1-4°, foEs מינימלי ו-NmE בשיטת Chartier 2022, מספוטים של הסשן, מלוג ADIF או מספוטים ב-CSV |
| שרשראות רב-דילוגיות ב-50 MHz | בתוך SPORADIC-E, מקדימי ריבוי דילוגים: דילוג קצר ראשון ואחרון עם MUF סביב 50 MHz ודילוגים מרכזיים (התנאים של IC8TEM), שרשראות מה-QTH שלכם, מסדרונות בכל העולם ו«מצא את הענן» (רק היכן שיש תחנות), הקרנת האות שלכם (נקודות ורודות), התרעה בראש המסך, בדיקה ב-BENCHMARK של 50 MHz עם ספוטים ב-CSV; דילוג כפול שווה עד כ-4700 km (דילוגי «2 =», ITU-R P.534-6) |
| FAI | מסלול הפיזור של נקודות הפיזור עבור זוג תחנות ועקומות שוות-החזרה (IGRF-14) |
| METEOR SCATTER | YA-MS המלאה (הגרסה האחרונה) |
| AURORA | אליפסת OVATION, ‏Kp, רוח סולרית (NOAA SWPC), מסלול פיזור אורורלי ושוות-החזרה, ספוטים <AU>/<AUR> עם החישוב |
| DATA COLLECTION | 3 סשנים של telnet (cluster לבחירתכם, RBN, DM4X cluster עם PSKReporter), PSKReporter MQTT, WSJT-X UDP, ספוטים שנאספו, ארכיון CALL3 |
| SETTINGS | אפשרויות כלליות (תחנה, שפה, צבעים, גופן, יבשת, שעה, עדכונים) ומיון הספוטים בין הלשוניות, עם המסננים ובדיקה של שורה אחת |
| ADIF LOG | ריבועים שעבדו ושאושרו, תחום אחר תחום מ-28 MHz ומעלה |
| SOURCES | מקורות שהתוכנה מצטטת |
| SUMMARY OF CALCULATION CHOICES / USER MANUAL / TECHNICAL REPORT | נוסחאות ובחירות חישוב, מדריך משתמש מפורט, דוח טכני על הבחירות (ניתן לייצוא ל-Word) |
| HOP TABLE | כמה דילוגים נחוצים ב-50 MHz מ-500 עד 12000 km (בצעדים של 100 km), עם ה-foEs של כל דילוג והמקורות (ניתן לייצוא ל-Word) |

מקורות עיקריים: G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011);
https://qsl.net/ic8fax/page4.html; טבלת דילוגי Es מאת F. Egano IK3XTV.

## בנייה
תוכניות ההתקנה מופקות על ידי GitHub Actions (`.github/workflows/build.yml`) בכל עדכון של הענף `release`
(הגרסה מהקובץ `VERSION`). בכל push ל-`main`: בניית בדיקה על Linux, לוג בענף `ci-log`
וצילומי מסך של הלשוניות בענף `ci-screenshots`.
מקומית: `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`; חבילות Linux עם `installer/make-deb.sh`, `make-rpm.sh`, `make-arch.sh`, `make-txz.sh`, `make-appimage.sh`.
מסמכי Word: `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`.

## תודות
על הפיתוח של E ספורדי ב-50 MHz: ‏Johan IW2DNI ו-Fabio IZ7NLJ.

## רישיון
E-LAYER ANALYZER היא תוכנה חופשית: ניתן להפיץ אותה מחדש ולשנות אותה לפי תנאי GNU General Public License גרסה 3 ([COPYING](COPYING)), כמו YA-MS, שהתוכנה מכילה. היא מופצת ללא כל אחריות. נתוני המקורות החיצוניים נשארים רכוש הגופים בהתאמה, לפי התנאים שלהם (לדוגמה נתוני היונוסונדות של GIRO, ‏CC BY-NC-SA 4.0, לשימוש לא מסחרי בלבד); הרשימה נמצאת בלשונית SOURCES.

### בדיקת רישיון (23/11/2026)
- **קוד**: GNU GPL-3.0; ‏`COPYING` הוא הנוסח הרשמי והבלתי משונה של Free Software Foundation, ו-GitHub מזהה את הרישיון.
- **ספריות כלולות**: Avalonia 11.2.3 (MIT), גופן Inter (SIL Open Font License 1.1), ‏.NET runtime (MIT): כולן תואמות ל-GPL-3.0.
- **נתונים הכלולים בחבילה**: מקדמי IGRF-14 (IAGA, מופצים על ידי NOAA NCEI כחומר ממשלתי שאינו כפוף לזכויות יוצרים); ‏`call3.txt` של JTDX (ארכיון אות קריאה → לוקטור, מקור [21]).
- **נתונים המורדים בזמן ריצת התוכנה** (אינם כלולים בחבילה): Natural Earth (נחלת הכלל); NOAA SWPC (נתוני ממשלת ארה"ב, נחלת הכלל); יונוסונדות GIRO (CC BY-NC-SA 4.0, לשימוש לא מסחרי בלבד); APRS-IS לקריאה בלבד, ללא סיסמה וללא שליחת חבילות; ספוטים ציבוריים של DX cluster, ‏RBN ו-PSKReporter. ארכיון הספוטים נשאר במחשב של המשתמש.

## תמכו בפרויקט
E-LAYER ANALYZER חינמית. אם היא מועילה לכם, תוכלו לקנות לי קפה ב-**[Ko-fi](https://ko-fi.com/ic8tem)**.
