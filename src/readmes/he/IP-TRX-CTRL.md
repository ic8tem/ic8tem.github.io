<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

שליטה מרחוק במכשיר HF דרך האינטרנט: אודיו דו-כיווני עם הצפנת AES-256 (Opus מגרסה 0.3.6, ‏PCM של 8 kHz בגרסאות קודמות ובדפדפן), שליטת CAT עם Hamlib או TCI (גם האודיו של המכשיר דרך TCI, בלי כרטיסי קול ובלי כבלים), PTT (CAT, RTS, DTR, VOX, TCI), keyer עם הודעות WAV ב-SSB ומאקרו טקסט ב-CW, waterfall ומפענח CW, ‏VFO B עם split, הספק שידור, גישה גם מהדפדפן של טלפון, טאבלט או מחשב בלי להתקין דבר (מגרסה 0.3.1), הגנת SWR (אזהרה ונעילת שידור), זמן שידור מרבי, עדיפות למי שנמצא ליד המכשיר, לקוחות להאזנה בלבד, בקרות המכשיר (NR, NB, Notch, ATT, preamp, AGC, compressor, squelch, ALC), תחומים, צעד וזיכרונות, ה-panadapter של המכשיר (Icom דרך CI-V, ‏SDR דרך TCI), השתקת כרטיסי הקול של השרת. בלקוח: תוכנות דיגיטליות (WSJT-X, JTDX, fldigi…) עם rigctld מקומי וכבלי אודיו וירטואליים, מתג רגל ל-PTT ומפתח CW מכני על יציאה טורית, מפתחות CW ב-USB וב-MIDI ‏(VBand, Vail) עם keyer יאמבי, לוג QSO הנשלח ב-UDP לתוכנות לוג (GridTracker, JTAlert, Log4OM) וייצוא ADIF. בשרת: כמה מאזינים בו-זמנית בזמן שאחד מפעיל, ומכשירי Icom המחוברים לרשת (IC-7610, IC-9700, IC-705…) בלי כבלי USB, כמו wfview (מגרסה 0.3.6). מגרסה 0.3.9: פענוח CW עם הרשת העצבית DeepCW (גם מתחת לרעש, עם כוונון עדין אוטומטי), waterfall של CW בסגנון SkyRoof ‏(VE3NEA) עם ניגודיות ופלטות, פחות RAM ובלי בזבוז CPU על חיפוש הנתב. מגרסה 0.3.8: חיבור מוצפן (TLS) לשרתי ה-MQTT, מפתחות חד-פעמיים לכל סשן ומגבלה גלובלית על ניסיונות קוד. מגרסה 0.3.7: הפחתת רעש עצבית (HamNoise) לקול ול-CW, ‏VOX עם הכפתור שליד ה-PTT, squelch קולי, הערות בין המפעיל למאזינים, הקלטת QSO, חיבור IPv6 ישיר עם PCP, שרת ללא חלון (Raspberry Pi ללא מסך, שירות systemd) ואמולציית WinKeyer לתוכנות לוג. פורטים נפתחים עם UPnP ונבדקים מבחוץ, חיבור הפוך ואודיו דרך UDP כשאפשר.

תוכנה אחת לשני המחשבים: **שרת** (המכשיר מחובר אליו) ו**לקוח** (המפעיל). התפקידים נבחרים בהפעלה הראשונה וניתן להחליף ביניהם.

גרסאות: Windows 10/11 ‏64 ו-32 סיביות ו-ARM, ‏Windows 7 SP1, 8 ו-8.1 (64 ו-32 סיביות), Linux (Debian ונגזרותיה, Fedora, openSUSE, Arch, Slackware, Alpine, ‏AppImage לכולן), Raspberry Pi ‏64 ו-32 סיביות, macOS Apple Silicon ו-Intel.

## הורדה

הקבצים נמצאים בדף **Releases**; בראש כל גרסה יש את הטבלה «הורידו את הגרסה למערכת שלכם» עם קישור ישיר לכל חבילה.

| הפצה | קובץ להורדה | מתעדכנת בעצמה | הערות |
|---|---|---|---|
| **Windows 64 סיביות** | `IP-TRX-CTRL-…-win-x64-setup.exe` (נייד: `…-win-x64-portatile.zip`) | כן | Hamlib כלול; תוכנית ההתקנה מציעה גם את כבל האודיו הווירטואלי VB-CABLE לתוכנות דיגיטליות |
| **Windows 32 סיביות** | `IP-TRX-CTRL-…-win-x86-setup.exe` (נייד: `…-win-x86-portatile.zip`) | כן | Hamlib כלול |
| **Windows 7 SP1, 8, 8.1** (64 ו-32 סיביות) | `IP-TRX-CTRL-…-win7-x64-setup.exe` או `…-win7-x86-setup.exe` (נייד: `…-win7-x64-portatile.zip`, `…-win7-x86-portatile.zip`) | כן | מגרסה 0.3.5, עם .NET 6 (האחרון שרץ על גרסאות Windows אלה); Hamlib כלול. החבילות `-win-` דורשות Windows 10 או 11 |
| **Windows ARM** (Snapdragon) | `IP-TRX-CTRL-…-win-arm64-setup.exe` (נייד: `…-win-arm64-portatile.zip`) | כן | Hamlib כלול (rigctld של x64, מורץ באמולציה של Windows 11) |
| **Debian, Ubuntu, Mint** (x86_64) | `ip-trx-ctrl_…_amd64.deb` | לא, היא מודיעה | `sudo apt install ./<file>.deb` מתקין גם את Hamlib |
| **Fedora, openSUSE, RHEL** | `ip-trx-ctrl-….x86_64.rpm` (או `.aarch64.rpm`, `.armv7hl.rpm`) | לא, היא מודיעה | `sudo dnf install ./<file>.rpm` או `sudo zypper install ./<file>.rpm`; מומלץ Hamlib ‏(`hamlib`) |
| **Arch, Manjaro, EndeavourOS, Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst` (או `-aarch64`) | לא, היא מודיעה | `sudo pacman -U ./<file>.pkg.tar.zst` מתקין גם את Hamlib |
| **Slackware** (x86_64 ו-ARM64) | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz` (או `-aarch64-`) | לא, היא מודיעה | כ-root ‏`installpkg <file>.txz` (גרסאות מאוחרות יותר: `upgradepkg`); Hamlib מ-SlackBuilds |
| **כל Linux** (x86_64 ו-ARM64) | `IP-TRX-CTRL-…-x86_64.AppImage` (או `-aarch64`) | כן | קובץ יחיד: הפכו אותו לבר-הרצה והריצו; Hamlib ו-ALSA מהמערכת |
| **Linux x86_64 נייד** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | כן | חלצו והריצו; Hamlib ממנהל החבילות |
| **Linux i686** (32 סיביות) | — | — | לא זמין: .NET 8, שעליו בנויה התוכנה, אינו קיים ל-Linux של 32 סיביות במחשבים אישיים |
| **Alpine Linux** (musl, x86_64 ו-ARM64) | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz` (או `-linux-musl-arm64-`) | כן | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi (ARM)** | `ip-trx-ctrl_…_arm64.deb` (Raspberry Pi OS ‏64 סיביות) או `…_armhf.deb` (32 סיביות) | לא, היא מודיעה | `sudo apt install ./<file>.deb` מתקין גם את Hamlib; לעדכונים אוטומטיים יש את הגרסה הניידת `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` או `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | הגרסה הניידת כן | Hamlib מ-SlackBuilds ‏(`hamlib`) |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`, `ip-trx-ctrl-….armv7hl.rpm` או `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | הגרסה הניידת כן | ARM של 32 סיביות; Hamlib ממנהל החבילות |
| **FreeBSD amd64** | — | — | לא זמין: ל-.NET 8 אין גרסה רשמית ל-FreeBSD (רק בניות קהילתיות, שאינן מתאימות לתוכנה השולטת במשדר) |
| **macOS** | `…-osx-arm64.dmg` (Apple Silicon) או `…-osx-x64.dmg` (Intel); האפליקציה בלבד: `…-app.zip` | כן, אם האפליקציה נמצאת ב-Applications או בתיקייה אחרת עם הרשאת כתיבה | Hamlib עם `brew install hamlib`; בהפעלה הראשונה לחיצה ימנית על האפליקציה › Open |

### התקנה עם מנהל חבילות

**macOS — Homebrew** ‏(Apple Silicon ו-Intel, ‏[ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)):

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget**: `winget install ic8tem.IP-TRX-CTRL` (x64, x86 ו-ARM64), ברגע ש-Microsoft תאשר את החבילה ([בקשה](https://github.com/microsoft/winget-pkgs/pull/494933)).

## עדכונים אוטומטיים

מגרסה **0.3.2** התוכנה מעדכנת את עצמה. בהפעלה ולאחר מכן כל 6 שעות היא בודקת את הגרסה האחרונה שפורסמה כאן ב-GitHub; אם היא חדשה יותר, היא מורידה את החבילה המתאימה למחשב, בודקת את גודלה ואת טביעת האצבע SHA-256 שלה ומופעלת מחדש בגרסה החדשה. היא עושה זאת **רק כשאין סשן פעיל ושום דבר אינו משודר**: אם סשן פתוח, הגרסה החדשה ממתינה ומותקנת מיד עם סיומו. שרת שנשאר דולק מתעדכן ומופעל מחדש בעצמו, עם אותן הגדרות. ההגדרות, המפתחות, הצימודים והלוגים אינם נפגעים.

אלה מתעדכנים בעצמם: תוכנית ההתקנה וה-zip הנייד של Windows, ארכיוני ה-tar.gz הניידים (Linux, Raspberry Pi, Alpine), ה-AppImage, ‏IP-TRX-CTRL.app ב-Mac (שהועבר ל-Applications או לתיקייה אחרת שהמשתמש יכול לכתוב אליה).

החבילות של מנהלי החבילות של המערכת **אינן** מתעדכנות בעצמן: **.deb** ‏(Debian, Ubuntu, Mint, Raspberry Pi OS), **.rpm** ‏(Fedora, openSUSE), **Arch** ו-**Slackware**. הן מותקנות על ידי root ב-`/opt` ושייכות למנהל החבילות: התוכנה רק מציגה את ההודעה על גרסה חדשה, ואתם מתקינים אותה באותה פקודה כמו בפעם הראשונה. אם אתם רוצים עדכונים אוטומטיים, השתמשו ב-AppImage או ב-tar.gz הנייד.

ניתן לכבות אותם ב-**Settings › Main window** (התיבה «Automatic updates»): ההודעה נשארת, עם הכפתור «Update now». הגרסאות 0.3.0 ו-0.3.1 אינן מתעדכנות בעצמן: התקינו את 0.3.2 ידנית פעם אחת, והגרסאות הבאות יגיעו בעצמן. גרסאות חדשות של אותו פרוטוקול מתקשרות עם גרסאות קודמות; אם יום אחד הפרוטוקול ישתנה, שני המחשבים יתיישרו בבדיקה הראשונה (בהפעלה או תוך 6 שעות).

תוכלו גם להשתמש ב**דפדפן** בלי להתקין דבר (מגרסה 0.3.1): ראו [docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md).

## שגיאות ולוגים

התוכנה כותבת את השגיאות ל-`errori.log` ואת לוג החיבורים ל-`sessioni.log`, בתיקיית הנתונים:

- Windows: `%APPDATA%\IP-TRX-CTRL` (Win+R, הקלידו את הנתיב והקישו Enter)
- Linux ו-Raspberry Pi: `~/.config/IP-TRX-CTRL`
- macOS: `~/.config/IP-TRX-CTRL`

מתוך התוכנה: **Settings › Open data folder**. כדי לדווח על בעיה פתחו **Issue** וצרפו את `errori.log` (ואת `sessioni.log` לבעיות חיבור). פרטים ב-`docs/Registri-e-risoluzione-problemi.md`.

התיעוד נמצא בתיקייה `docs`. הערות הרישיון של רכיבי צד שלישי נמצאות ב-`THIRD-PARTY-NOTICES.txt` ובחלון «About and licenses» של התוכנה.

שימוש מוצהר: פעילות חובבי רדיו.

## גרסאות תואמות

השרת והלקוח חייבים להיות בגרסאות של אותו פרוטוקול:

| גרסאות | פרוטוקול | תואם ל- |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | רק 0.1.x |
| 0.2.0 – 0.2.8 | 2 | כל ה-0.2.x (חלק מהפונקציות דורשות גרסה מינימלית בשני המחשבים) |
| 0.3.0 – 0.3.9 | 3 | רק 0.3.x (מספר בן 10 ספרות, קוד שרת קבוע, כמה לקוחות בשרת, בטיחות שידור, panadapter; מגרסה 0.3.1 גישה מהדפדפן; מגרסה 0.3.2 עדכונים אוטומטיים) |

פרטים ובדיקה אוטומטית: [docs/Versioni-compatibili.md](docs/Versioni-compatibili.md).

## תמכו בפרויקט

IP-TRX-CTRL חינמית. אם היא מועילה לכם ואתם רוצים לתמוך בפיתוח שלה: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem).

## רישיון

IP-TRX-CTRL היא תוכנה חופשית, Copyright (C) 2026 Costantino Cerrotta IC8TEM, המופצת תחת **GNU Affero General Public License גרסה 3 ואילך** (AGPL-3.0-or-later, קובץ [`LICENSE`](LICENSE)), ללא כל אחריות. זו GPL 3 עם סעיף נוסף לתוכנות המשמשות ברשת: מי שמשנה את התוכנה ומאפשר לאחרים להשתמש בגרסה שלו דרך הרשת (לדוגמה הדף «Browser access») חייב להציע להם גם את קוד המקור. מגרסה 0.3.6; גרסאות עד 0.3.5 נשארות תחת GPL 3.0 ואילך. עדיין ניתן להשתמש בקוד GPL 3 מפרויקטים אחרים (לדוגמה wfview), כי ניתן לשלב בין שני הרישיונות. הרישיונות של רכיבי צד שלישי נמצאים ב-`THIRD-PARTY-NOTICES.txt`.
