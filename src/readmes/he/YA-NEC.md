<!-- src: 403c441b1598 -->
[Italiano](README.md) · **English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# YA-NEC

**סימולטור אנטנות חוטיות NEC-2** עבור Windows, Linux ו-macOS (C#, .NET 8, Avalonia).
מאת Costantino Cerrotta **IC8TEM**.

> *את סיפורה של התוכנה הזאת תכתבו אתם: בפרויקטים שלכם, ברעיונות שלכם, בכושר ההמצאה שלכם, בתגליות שלכם ובוודאויות שלכם.*

המנוע הוא תרגום ל-C# של **nec2c** (ה-NEC-2 של Lawrence Livermore National Laboratory), הנבדק בכל גרסה מול nec2c ו-EZNEC. הוא פותח מודלים של **NEC (.nec)**, **MMANA (.maa)**, **AutoEZ (.weq)**, **EZNEC (.ez)**, **K6STI YO/AO (.yag, .ant)** ואת הפורמט שלו **.yanec**.

תכונות: עכבה, SWR, הגבר, דיאגרמות קרינה דו-ממדיות ותלת-ממדיות, סריקת תדרים ודיאגרמת Smith; תיקון Leeson לצינורות טלסקופיים (בקטרים מדורגים), כמו ב-EZNEC; קרקעות (מושלמת, מקדם החזרה, Sommerfeld, רשת רדיאלים); משתנים, נוסחאות ואופטימייזר; יותר מ-40 מחשבונים (Yagi ארוכה DL6WU, Quagi, LPDA, Moxon, hexbeam, דיפולים ו-Yagi רב-תחומיים, four-square, אנטנות אנכיות, צלחות ומזינים, תושבות אלמנטים ועוד); אנטנות קליטה ו-RDF; רעש, G/T ו-stacking; טבלת כבלי קואקס, קווי תיאום ובלונים; בדיקת נתוני קלט. כל בחירת חישוב וכל תיבת סימון מוסברות ב[מדריך](doc/Manuale_d_uso.pdf), הזמין גם בתוך התוכנה (לשונית Manual). עוד ב-[Wiki](https://github.com/ic8tem/YA-NEC/wiki).

**שפה:** הממשק זמין ב-37 שפות (תפריט השפה, למעלה מימין); גם ה-Wiki. המדריך באיטלקית.

## צילומי מסך

<table><tr><td width="50%" align="center"><a href="docs/screenshots/struttura-3d.png"><img src="docs/screenshots/struttura-3d.png" alt="מבנה תלת-ממדי עם זרמים ואונה"></a><br><sub>מבנה תלת-ממדי עם זרמים ואונה</sub></td><td width="50%" align="center"><a href="docs/screenshots/terreno-reale.png"><img src="docs/screenshots/terreno-reale.png" alt="שטח אמיתי בסגנון HFTA על פרופיל ה-DEM"></a><br><sub>שטח אמיתי בסגנון HFTA על פרופיל ה-DEM</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/ricezione-rdf.png"><img src="docs/screenshots/ricezione-rdf.png" alt="קליטה: RDF, DMF ורעש"></a><br><sub>קליטה: RDF, DMF ורעש</sub></td><td width="50%" align="center"><a href="docs/screenshots/tolleranze.png"><img src="docs/screenshots/tolleranze.png" alt="סבולות בנייה (Monte Carlo)"></a><br><sub>סבולות בנייה (Monte Carlo)</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/cavo-balun.png"><img src="docs/screenshots/cavo-balun.png" alt="כבל ובלון: זרם אופן משותף"></a><br><sub>כבל ובלון: זרם אופן משותף</sub></td><td width="50%" align="center"><a href="docs/screenshots/yagi-incrociate.png"><img src="docs/screenshots/yagi-incrociate.png" alt="Yagi מוצלבות: RHCP, LHCP, יחס צירים"></a><br><sub>Yagi מוצלבות: RHCP, LHCP, יחס צירים</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/vento.png"><img src="docs/screenshots/vento.png" alt="חישובים מכניים: רוח (NTC 2018)"></a><br><sub>חישובים מכניים: רוח (NTC 2018)</sub></td><td width="50%" align="center"><a href="docs/screenshots/divisori.png"><img src="docs/screenshots/divisori.png" alt="מחלקי הספק וקווי פאזה"></a><br><sub>מחלקי הספק וקווי פאזה</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/carichi-hf.png"><img src="docs/screenshots/carichi-hf.png" alt="עומסי HF: טראפים וסלילים"></a><br><sub>עומסי HF: טראפים וסלילים</sub></td><td width="50%" align="center"><a href="docs/screenshots/smith.png"><img src="docs/screenshots/smith.png" alt="דיאגרמת Smith"></a><br><sub>דיאגרמת Smith</sub></td></tr></table>

## מה חדש בגרסה 1.7

- **מחשבונים חדשים**: Yagi ל-HF בת 2-3 אלמנטים עם מדריך כוונון, Yagi דו-תחומית משולבת (interlaced), אנטנה אנכית רב-תחומית עם טראפים, inverted L / T ל-160 m, half-sloper על התורן, דיפול רחב-סרט, דיפול רב-תחומי עם ממסרים, העמסה ליניארית, חוט מהודהד על הרמוניות, gamma match ותיאום stub עם דיאגרמת Smith.
- **Quad רב-תחומית** עם הקווים של התחומים שאינם מוזנים וקווי ניתוק; **לולאה מגנטית** מלבנית, עם כריכות במקביל, עם שנאי ועם רשת L; **אנטנות חוטיות** עם חומר החוט ו-FT-82-43.
- **Stack** עם השטח האפקטיבי; **SWR** המראה באיזה צד נמצא R; **שטח אמיתי** עם זוויות יציאה לעבר לוקטור; נצילות במחשבונים עם סלילים וטראפים; לשונית **עצות** חדשה.
- **1.7.1**: גבהים לחיצים במבנה התלת-ממדי; בדיאגרמות הקרינה המרווח של stack משתנה בזמן אמת.
- **1.7.2 (אבטחה)**: העדכון האוטומטי מתקין רק חבילות החתומות על ידי YA-NEC; קבצים שהוכנו בכוונה כבר לא סוגרים את התוכנה.

החידושים בגרסאות קודמות (1.1 עד 1.6) נמצאים ב[הערות הגרסה](https://github.com/ic8tem/YA-NEC/releases), ב-[Wiki](https://github.com/ic8tem/YA-NEC/wiki) ובמדריך.

## הורדה

מדף **[Releases](https://github.com/ic8tem/YA-NEC/releases)** הורידו את קובץ ה-zip עבור הפלטפורמה שלכם, חלצו אותו ל**תיקייה עם הרשאת כתיבה** (לדוגמה `C:\YA-NEC` או `~/YA-NEC`) והפעילו את `YA-NEC.exe` (Linux ו-macOS: `YA-NEC`). אין צורך בהתקנת .NET. ההגדרות והנתונים נשמרים בתיקייה `data` שליד התוכנה: בלי AppData, בלי רישום (registry).

| מערכת | חבילה |
|---|---|
| Windows 10/11 64 סיביות | `YA-NEC-<version>-windows-x64-portatile.zip` |
| Windows 10/11 32 סיביות | `YA-NEC-<version>-windows-x86-portatile.zip` |
| Windows on ARM (Snapdragon) | `YA-NEC-<version>-windows-arm64-portatile.zip` |
| Windows 7 SP1, 8, 8.1 (.NET 6) | `YA-NEC-<version>-windows7-x64-portatile.zip`, `-windows7-x86-portatile.zip` (נדרשים העדכונים KB2533623 ו-KB2999226) |
| Linux x86_64 | `YA-NEC-<version>-linux-x64.tar.gz` |
| Linux ARM64 (Raspberry Pi OS 64 סיביות, aarch64 אחרים) | `YA-NEC-<version>-linux-arm64.tar.gz` |
| Linux ARM 32 סיביות (Raspberry Pi OS 32 סיביות, armv7l) | `YA-NEC-<version>-linux-armv7l.tar.gz` |
| Alpine ו-Linux musl אחרים | `YA-NEC-<version>-alpine-x64.tar.gz`, `-alpine-arm64.tar.gz` |
| macOS Apple Silicon (M1-M4) | `YA-NEC-<version>-mac-apple-silicon-app.zip` |
| macOS Intel | `YA-NEC-<version>-mac-intel-app.zip` |

לכל zip מצורף קובץ סיכום הביקורת `.sha256` שלו.

- **Linux**: לאחר החילוץ, `chmod +x YA-NEC` במידת הצורך; נדרשים `libfontconfig1` ו-`libicu` (כבר קיימים בהפצות שולחניות).
- **macOS**: התוכנה אינה חתומה על ידי Apple. לאחר החילוץ, ב-Terminal: `xattr -dr com.apple.quarantine ~/YA-NEC` (התיקייה שחולצה), ואחר כך `~/YA-NEC/YA-NEC`.

## עדכון אוטומטי

התוכנה בודקת כאן אם יש גרסה חדשה 10 שניות לאחר ההפעלה ולאחר מכן כל 3 דקות. אם יש, היא מורידה אותה ומאמתת את סיכום הביקורת SHA-256 שלה, ומגרסה 1.7.2 גם את **החתימה של YA-NEC** (ECDSA P-256): ללא חתימה, או עם חתימה שגויה, דבר אינו מותקן. הגרסה החדשה עולה בהפעלה מחדש, שהתוכנה מבצעת בעצמה תוך פתיחה מחדש של המודל; הגרסה הקודמת נשמרת ב-`data/aggiornamenti/precedente-<version>`, וההגדרות והמודלים אינם נפגעים. ניתן לכבות זאת ב-**Settings > Update**.

**חריג: חבילות Debian/Ubuntu (.deb) ו-Fedora/openSUSE (.rpm).** כשיהיו זמינות, הן יותקנו בתיקיות מערכת עם הרשאות מנהל, ולכן התוכנה אינה יכולה (ואסור לה) לשנות את עצמה: הן יעודכנו באמצעות מנהל החבילות. בחבילות אלה העדכון האוטומטי כבוי, וההגדרות מציינות זאת.

## בנייה מקוד המקור

נדרש .NET 8 SDK. Windows: `compila.bat` (התוכנה ב-`build\win-x64`), `compila.bat /distribuzione` לגרסה העצמאית (self-contained), `compila_win7.bat` עבור Windows 7. Linux ו-macOS: `./compila.sh`. פרטים ב-[LEGGIMI.txt](LEGGIMI.txt) (באיטלקית).

## קרדיטים ורישיון

**GPL-3.0-or-later** ([LICENSE](LICENSE), [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)), כמו nec2c ו-xnec2c שמהם נגזר המנוע. YA-NEC קיימת בזכות עבודתם של חובבי רדיו וחוקרים עמיתים: הרשימה המלאה נמצאת ב-[CREDITI.txt](CREDITI.txt) ובלשונית **Credits**. תודה ל-Luis IV3PRK על הפרסומים החופשיים באתר שלו. השם "YA-NEC", הלוגו והחתימה IC8TEM אינם מורשים לשימוש מסחרי, וגרסאות שעברו שינוי חייבות להיות מופצות תחת שם אחר: תנאים נוספים (סעיף 7 של GPL) ב-[TERMINI-AGGIUNTIVI.txt](TERMINI-AGGIUNTIVI.txt).

## יצירת קשר

ic8tem@gmail.com · [QRZ](https://www.qrz.com/db/ic8tem) · [קבוצת Facebook](https://www.facebook.com/groups/1675310160982493) · תרומות: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)
