<!-- src: 66179f479ff2 -->
# YA-GT

![YA-GT](assets/screenshot-linux.jpg)

YA-GT מציגה על מפת עולם מי שומע את אות הקריאה שלכם ואת מי אתם שומעים, עם **בועת SNR הנראית בבירור** לכל תחנה, יחד עם ה-QSO שלכם מ-LoTW, מ-QLog ומלוגים אחרים של התחנה, הפענוחים שלכם ב-UDP, ה-greyline, ההתפשטות של KC2G והאורורה של NOAA. **כל תכונה היא שכבה במפה** שניתן להדליק או לכבות.

ממשק ב-**37 שפות** (אותן שפות כמו בכל תוכנות IC8TEM): שפת המערכת בהפעלה הראשונה, ואחר כך בחרו אותה ב-*Settings > Language*.

מאת **Costantino Cerrotta • IC8TEM** — ccerrotta@gmail.com · ic8tem@gmail.com · [qrz.com/db/ic8tem](https://www.qrz.com/db/ic8tem) · [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)

- **חלון פתיחה**: אות קריאה ולוקטור בן 6 תווים (מרכז המפה האזימוטלית, מרחק וכיוון של כל ספוט).
- **מפה**: Mercator או אזימוטלית שוות-מרחק הממורכזת על הלוקטור שלכם; זום בגלגלת, גרירה להזזה, לחיצה כפולה לתצוגה המלאה; ריחוף מעל בועה לפרטים. רשימה נפתחת **רענון נתונים**: 1, 3, 5, 10, 15 או 30 דקות.
- **שכבות**: שמעו אותי (בועות SNR מלבניות, מסגרת כחולה) · אני שמעתי (מסגרת סגולה) · הפענוחים שלי ב-UDP (בועת מחשבה אליפטית, צורה שונה) · נתיבי מעגל גדול · רשת Maidenhead · greyline · ‏KC2G MUF/foF2 · אורורה של NOAA ‏(OVATION) · ריבועי LoTW · ‏QSO מ-QLog ומלוגים אחרים.
- **מקורות**: PSKReporter MQTT (ועוד היסטוריית HTTP של השעה האחרונה), Reverse Beacon Network (פורטים 7000/7001), ‏DM4X telnet cluster ‏`dm4x.ddns.net:8500`, ‏telnet cluster שני DXMAPS ‏`dxmaps.com:7300` עם רשת skimmer הניתנת להפעלה, פרוטוקול WSJT-X UDP עם **ממסר UDP דו-כיווני** ליעד `host:port` אחד או יותר: החבילות עוברות ללא שינוי (כולל QSO שנרשמו, כך ש-QLog רושם את ה-QSO בעצמו) והתשובות חוזרות לתוכנת המודים הדיגיטליים.
- **מיקומי תחנות**: ‏**CALL3.TXT** המצורף (~18 MB) ‏(LIVETROPOVHF ממוזג עם מאגרי הלוקטורים של MSHV-IC8TEM), קובץ אוניברסלי אחד; תיקונים מהרשת נכתבים לתוכו; חיפושים אוטומטיים (G7VRD) כל 6 שעות; מיקום המדינה מ-cty.dat כמוצא אחרון.
- **LoTW** (מ-LoTW Grid Map v2): כתום = עבד, ירוק = אושר ב-LoTW, כחול = QSL בלבד, אפור = אושר ב**כל אחד** מ-80, 40, 30, 20, 17, 15, 12 ו-10 m ‏(60 m לא נכלל); קבוצות הכול, HF 80-10 m, ‏VHF, ‏UHF ותחומים בודדים. הסיסמה לעולם אינה נשמרת.
- **QLog**: קוראת עותק של `qlog.db` (טבלה `contacts`), לעולם אינה משנה את הקובץ של QLog.
- **בדיקת UDP**: קוראת, ולפי בקשה מתקנת, את הגדרות ה-UDP של WSJT-X, ‏JTDX, ‏MSHV, ‏MadModem, ‏Aurora, ‏N1MM Logger+, ‏CQRLOG ו-QLog (רק כשהן סגורות, לאחר עותק גיבוי); גם בהפעלה.
- **לוגים אחרים של התחנה**: ADIF/ADX (WSJT-X, JTDX, MSHV, Logger32…), ‏Cabrillo, ‏SQLite (Log4OM 2/1, N1MM Logger+, KLog, MacLoggerDX), ‏Access ב-Windows ‏(DXKeeper, ACLog, Swisslog, HRD), ‏MySQL/MariaDB ‏(CQRLOG, HRD), ממשקי ה-API של Wavelog/Cloudlog ו-QRZ Logbook. קבצים של תוכנות אחרות לעולם אינם משתנים: מאגרי נתונים נקראים מעותק.
- **לשונית התפשטות (ניסיונית)**: לחצו על בועה (או הקלידו לוקטור) לתחזית **VOACAP** לאותה תחנה, באמצעות פורט ל-C# של DVOACAP של VE3NEA ‏(MIT), שנבדק מול מקרי הבדיקה שלו. ‏24 שעות UTC × תחומי 160-10 m (צבע = אמינות, מספר = SNR חציוני ב-2500 Hz), ‏MUF של המעגל, התחום הטוב ביותר לכל שעה; נתיב קצר או ארוך, אני משדר או אני קולט, אופן עם ה-SNR הנדרש, הספק, רעש מקומי; eSSN יומי מ-KC2G (SSN חזוי של NOAA או ידני כגיבוי) ו-Kp של NOAA; **תחזית מול נשמע**: ספוטים מהשעה האחרונה מתקנים את השעות סביב העכשיו; האנטנה שלכם ממודלים מוכנים (דיפול, inverted V, אנכיות λ/4 ו-5/8 λ, ‏Yagi של 2-6 אלמנטים עם זרמי עכבה הדדית, Moxon, quad, ‏delta loop) מעל הקרקע שנבחרה, קובצי אנטנה של VOACAP (סוגים 11, 13, 14), אנטנה אחת לכל תחום, או **על השטח האמיתי** (חישוב בסגנון HFTA של YA-NEC על פרופיל Copernicus GLO-30 לעבר התחנה); **ייצוא ל-voacapl** ‏(`voacapx.dat`) ול-VOACAP for Windows ‏(`.voa`), עם האנטנה שלכם כקובץ מסוג 14 ‏(`ya-gt.ant`). מודל חציון חודשי: ללא Es, פיזור, אורורה, TEP, שיפור greyline או סערות נוכחיות.
- **עדכונים אוטומטיים** מ-GitHub כל 3 דקות (חבילות חתומות; YA-GT.ini, ‏CALL3.TXT ו-Dati לעולם אינם נפגעים).
- **התקנה**: setup או zip נייד ל-Windows 10/11; ‏tar.gz ל-Linux x86_64/aarch64 או חבילת Flatpak ‏(`flatpak install --user ./YA-GT-…-linux-x86_64.flatpak`); ‏Mac ‏(macOS 14+, Apple Silicon או Intel) ‏dmg/zip או Homebrew ‏`brew install --cask ic8tem/tap/ya-gt`; חבילות Windows 7 SP1/8.1 ל-.NET Framework 4.8. כל הנתונים נשמרים ליד התוכנה, שום דבר ב-AppData.

קרדיטים כמפורט לעיל.
