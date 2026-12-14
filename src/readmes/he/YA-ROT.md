<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT, מפה יבשתית](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

שליטה ברוטור אנטנה עם מפה אזימוטלית, עבור Windows (גם 7), ‏Linux, ‏Raspberry Pi ו-Mac.
מאת Costantino Cerrotta IC8TEM, רישיון GPL-3.0-or-later. גרסה ציבורית ראשונה 0.1.0, **ניסיונית**.

## מה היא עושה

- **מפה אזימוטלית שוות-מרחק** הממורכזת על הלוקטור שלכם, בשתי פריסות כלליות: **יבשתית** (רדיוס לבחירתכם, זום בגלגלת העכבר, ריבועי רשת) ו**עולמית**. היא מציגה יבשה, חופים וגבולות (Natural Earth), מעגלי מרחק, את ה-greyline, השמש והירח, אונת האנטנה עם רוחב האלומה שתבחרו ואת הכיוון שהוזמן. לחיצה על נקודה נותנת את הלוקטור, המרחק והכיוון שלה; לחיצה כפולה מסובבת את האנטנה.
- **רוטורים**: Prosistel (D ו-Combi-Track), ‏Yaesu GS-232A/B (גם k3ng, ‏ERC ודומים), ‏SPID Rot1Prog/Rot2Prog, ‏EasyComm I/II, ‏Hy-Gain DCU-1 / Rotor-EZ, וכל רוטור של Hamlib דרך **rotctld**. הפרוטוקולים נכתבו מחדש מהדרייברים של Hamlib.
- **טווח סיבוב ו-overlap**: טווח ברירת המחדל הוא של הדרייבר (0–360°, 0–450°, −180…540°); עם rotctld הוא נקרא מהרוטור המוגדר. ניתן גם להקליד אותו ידנית (450, 500, 540°…). עם overlap התוכנה בוחרת את הסיבוב הקצר ביותר, וכשהרוטור עבר את 360°, מציגה את האזהרה **OVERLAP**.
- **גזרות אסורות**: האנטנה לעולם אינה מכוונת אליהן ואינה עוברת דרכן. פקודה הדורשת אותן נדחית עם אזהרה.
- **אופק השטח** (אופציונלי, לידיעה בלבד). משתמש בגבהים של Copernicus DEM GLO-90 דרך Open-Meteo. מזהיר כשאתם מכוונים למקום שבו האופק סגור, אך אינו עוצר אתכם.
- **מעקב** אחר הירח (אפמריס של YAEC), השמש, לוויינים ומקורות רדיו (טבלת YAEC).
  - הלוויינים משתמשים ב-SGP4 ‏(SGP.NET), עם אלמנטים קפלריים של CelesTrak המתעדכנים אוטומטית ותדרי SatNOGS מתוקנים לדופלר.
  - ללא רוטור הגבהה, המעקב נעשה באזימוט בלבד.
- **פקודות מתוכנות אחרות**:
  - PstRotator UDP (פורט 12000)
  - N1MM Logger+ (12040)
  - Win-Test (9871)
  - AirScout (9872): מעקב אחר מטוסים עובד גם ללא הגבהה
  - WSJT-X/JTDX/MSHV דרך UDP (2237)
  - קובצי הסטטוס `wsjtx_status.txt` (WSJT-X, JTDX, NBMODES-IC8TEM) ו-`mshv_status.txt` (MSHV): כשאתם בוחרים תחנה בתוכנת ה-FT8 שלכם, האנטנה מסתובבת אליה, אם המגבלות מאפשרות.
- **CALL3.TXT**: חיפוש אות קריאה → לוקטור, מתעדכן מאותם מקורות כמו LIVETROPOVHF. רשומות שהוזנו ידנית נשארות למעלה.

![YA-ROT, מפה עולמית עם מעקב אחר הירח](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## מדריך

המדריך (באיטלקית) נמצא ב-[wiki](https://github.com/ic8tem/YA-ROT/wiki): התקנה, הפעלה ראשונה, רוטורים, מגבלות ו-overlap, מפה, מעקב, תוכנות אחרות, CALL3.TXT, נתונים וקבצים.

📄 [מדריך Raspberry ‏(PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [מדריך Arduino/ESP32 ‏(PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## בנייה

נדרש [.NET 8 SDK](https://dotnet.microsoft.com/download).

- Windows 10/11: `compila.bat` (או `avvia.bat`, שבונה בהפעלה הראשונה)
- Windows 7/8: `compila_win7.bat`
- Linux, Raspberry Pi, Mac: `./compila.sh`

כל הנתונים (הגדרות, מפות, CALL3.TXT, ‏TLE, אופק, לוג) נמצאים בתיקייה `Dati` שליד התוכנה, לעולם לא ב-AppData.

## קרדיטים

- פרוטוקולי רוטורים: [Hamlib](https://github.com/Hamlib/Hamlib) (דרייבר Prosistel מאת IZ7CRX, ‏gs232a, ‏spid, ‏easycomm, ‏rotorez).
- לוויינים: [SGP.NET](https://github.com/parzivail/SGP.NET) (MIT), [CelesTrak](https://celestrak.org), [SatNOGS DB](https://db.satnogs.org).
- מפות: [Natural Earth](https://www.naturalearthdata.com) (נחלת הכלל).
- גבהים: Copernicus DEM GLO-90 (© DLR ו-Airbus, מסופק במסגרת Copernicus) דרך [Open-Meteo](https://open-meteo.com).
- הודעות Win-Test/AirScout: ‏[AirScout](https://github.com/dl2alf/AirScout) מאת DL2ALF.
- ירח, שמש ומקורות רדיו: YAEC מאת IC8TEM.

## תודות

- IU6PPX Cristian ו IC8FAX Giacobbe על הרעיון ועל הבקשה לתוכנה.
- IK7FPV Giuseppe (Pino) ו-IK7IMK Nicola על הבדיקות הראשונות ועל העזרה.
- IU5HIU Simona על הבדיקות בלינוקס ועל העזרה: בזכותה יש ב-YA-ROT רשימת יציאות טוריות שמתעדכנת מעצמה, מארח ויציאה של rotctld בהגדרה הראשונה, אפשרויות שורת פקודה (--help, --version, --view-cfg, --force-setup), אזהרה כשאי אפשר לשמור את ההגדרות ובדיקה אוטומטית עם לחיצות עכבר אמיתיות.
