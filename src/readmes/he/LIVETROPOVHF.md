<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**התפשטות טרופוספרית ב-VHF/UHF בזמן אמת לחובבי רדיו — מאת IC8TEM**

LIVETROPOVHF מציגה על מפה אחת את תחזית הטרופו ואת מה שקורה באמת באוויר מ-144 MHz ומעלה.

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## מה היא עושה
- **תחזית** – מפות הטרופו של Hepburn ושל F5LEN, ממוזגות לכל העולם; איזוברים, איזותרמות 850 hPa והיפוך טמפרטורה (Open-Meteo).
- **בזמן אמת** – ספוטים מ-DX clusters ‏(ON0DXK, DXMAPS עם skimmer של RBN, ‏S50CLX), ‏RBN ו-DM4X, ‏PSKReporter ‏(MQTT), הפענוחים שלכם מ-WSJT-X / JTDX / MSHV ‏(UDP), ‏QSO שהוסקו מ-RR73/73.
- **נתונים נקיים** – רק 144 MHz ומעלה (GRAVES 143.050 נשמר); meteor scatter, ‏EME, ‏QO-100 ומאזינים מזויפים מסוננים; נתיבים מעל 1000 km מוחזקים עד לאישור.
- **לוקטורים** – תמיד 6 תווים: CALL3.TXT, רשומות ידניות, קבצים בשכבות, תיקונים אוטומטיים מ-DM4X/RBN, עדכוני MMMonVHF ו-G7VRD כמקור אחרון.
- **תחזית עצמית (ניסיונית, 1.2.0)** – מפת הגבר המחושבת מפרופילים אנכיים של GFS ‏(Bean & Dutton, Kerr), חיזוי אות בין שתי תחנות מעל שטח Copernicus GLO-30 ‏(SRTM1 לפני 1.3.2) (עקיפה, troposcatter, תעלות (ducts), רעש ITU-R P.372), קווי גובה הגבר אופציונליים, איזוברים וקווי היפוך. גם בבנייה ל-Windows 7 מגרסה 1.2.3.
- **לשוניות (חמש קבוצות)** – מפה; תחזיות (עצמית β, ‏Hepburn, ‏F5LEN); ‏GRAVES; נתונים ומקורות; מדריכים. רשימה ישנה: מפה, Hepburn, ‏F5LEN, תחזית (ניסיונית), GRAVES, דיווחים חשודים (לומד בעצמו), איסוף נתונים, שלושה מדריכים טכניים עם מקורות.
- **נייד** – הכול ליד התוכנה (LIVETROPOVHF.ini, LIVETROPOVHF.db, Dati\\): בלי registry, בלי AppData. ממשק ב-36 שפות.

## הורדה
קבלו את הגרסה האחרונה מ-**[Releases](../../releases/latest)**:
- **Windows 10/11**: `LIVETROPOVHF-…-windows-x64-setup.exe` (מתקין ב-`C:\LIVETROPOVHF`, בלי הרשאות מנהל) או ה-zip הנייד; גם בניות x86 ו-ARM64.
- **Windows 7 SP1 / 8.1**: `LIVETROPOVHF-…-windows7-x64-setup.exe` (או x86, או ה-zip הנייד): בנייה טבעית ל-.NET Framework 4.8.
- **Linux**: `.deb`, `.rpm`, Arch `.pkg.tar.zst`, Slackware `.txz`, `AppImage`, `tar.gz`; **Raspberry Pi** ‏64/32 סיביות; **Alpine**.
- **Mac**: `.dmg` ל-Apple Silicon או ל-Intel.

לבנייה מקוד המקור ב-Windows: לחיצה כפולה על `build-win64.bat` (הוא מתקין את .NET 10 SDK מקומית אם הוא חסר).

## Windows 7 SP1 / 8.1
בניית ה-Windows הרגילה משתמשת ב-.NET 10, שאינו עולה על Windows 7 ‏(*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*); גם חבילות ה-.NET 6 של 1.0.1 לא עלו על כל מחשב Windows 7.
- מגרסה **1.0.2** החבילות **`-windows7-x64`** ו-**`-windows7-x86`** (setup או zip נייד) הן תוכנה נפרדת שנכתבה עבור **.NET Framework 4.8** עם חלון WinForms (התיקייה `Win7` בקוד המקור). המנוע, המפה ותצוגת GRAVES הם אותו קוד כמו בבנייה הרגילה; החלון והציור (GDI+) נכתבו מחדש. אותן לשוניות, אותן 36 שפות.
- נדרש **Microsoft .NET Framework 4.8** (כלול ב-Windows 10/11, הורדה חינמית ל-Windows 7 SP1 ו-8.1): תוכנית ההתקנה בודקת ופותחת את דף ההורדה של Microsoft אם הוא חסר.
- חסר ב-Windows 7: קריאת OCR של צירי המפות וספסל הכיול הידני (לאזורים של Hepburn ו-F5LEN יש תחומים מוגדרים מראש, כך שבפועל דבר אינו משתנה).
- אם התקנתם את 1.0.0 או 1.0.1 על Windows 7, הורידו ידנית את ה-setup של `windows7` והתקינו אותו מעל הישן. ההגדרות והנתונים נשמרים; מאז העדכונים אוטומטיים. פרטים: [Wiki – Windows 7 e 8.1](../../wiki/Windows-7-e-8.1).

## עדכונים אוטומטיים
כל 30 דקות התוכנה בודקת את ה-Release האחרון, ואם הוא חדש יותר, היא מורידה את החבילה הניידת לפלטפורמה שלה ומחליפה את קבציה בשקט; הגרסה החדשה עולה בהפעלה הבאה. ההגדרות, הארכיון, `Dati\` ו-`CALL3.TXT` לעולם אינם נפגעים.

## תיעוד
- [Wiki](../../wiki) – התחלה מהירה, קריטריוני פסילה, צבעי המפה.
- [CHANGELOG.md](CHANGELOG.md) – היסטוריית גרסאות.
- בתוכנה: הלשוניות *Funzionamento*, *Costruzione della mappa*, *Come si forma la tropo* (באיטלקית, ניתנות לייצוא ל-Word).

## קרדיטים
מפות טרופו: W. R. Hepburn (DX Info Centre), F5LEN. מזג אוויר: NOAA GFS (NOMADS) ו-Open-Meteo; אקלים רדיו מ-ECMWF ERA5 דרך Open-Meteo (Copernicus Climate Change Service, CC BY 4.0). שטח: Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 ו-© Airbus Defence and Space GmbH 2014–2018, מסופק במסגרת COPERNICUS על ידי האיחוד האירופי ו-ESA). מודלי התפשטות: NTIA/ITS Irregular Terrain Model (עבודת ממשלת ארה"ב), ITU-R P.452, P.617, P.453, NBS TN101. קווי חוף: Natural Earth. ספוטים: DX clusters, ‏Reverse Beacon Network, ‏DM4X, ‏PSKReporter. מאגר אותות קריאה: CALL3.TXT / MMMonVHF, ‏G7VRD locator API. נתוני GRAVES: ‏PE1ITR והפרויקט YA-MS.

תודה ל-**I5MZY Massimo Zannoni** על הבדיקות ב-Windows 7 וב-Windows 8.

## רישיון
LIVETROPOVHF היא תוכנה חופשית תחת **GNU General Public License v3.0** ([LICENSE](LICENSE)): מותר להשתמש בה, ללמוד אותה, לשתף ולשנות אותה; גרסאות משונות שאתם מפיצים חייבות להישאר תחת GPL-3.0 עם קוד המקור שלהן. ללא אחריות.

רכיבי צד שלישי (כולם תואמים ל-GPL-3.0): Avalonia (MIT), MQTTnet (MIT), Microsoft.Data.Sqlite ו-System.Text.Json (MIT), SQLite (נחלת הכלל), פורט ITM מקוד NTIA/ITS (עבודת ממשלת ארה"ב). הנתונים מורדים בזמן ריצה מהספקים שלהם ואינם מופצים כאן מחדש (נתוני ITU-R, ‏Copernicus DEM, ‏GFS, ‏ERA5, מפות ורשתות ספוטים שומרים על התנאים שלהם).

---
*תוכנה לשימוש חובבי רדיו. התחזיות הן אינדיקציות, לא ערובות.*
