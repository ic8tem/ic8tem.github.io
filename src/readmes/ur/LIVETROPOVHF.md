<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**ریڈیو ایمیچرز کے لیے براہِ راست VHF/UHF ٹروپوسفیرک پروپیگیشن — از IC8TEM**

LIVETROPOVHF ایک ہی نقشے پر tropo کی پیشگوئی اور 144 MHz سے اوپر فضا میں واقعتاً جو ہو رہا ہے، دونوں دکھاتا ہے۔

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## یہ کیا کرتا ہے
- **پیشگوئی** – Hepburn اور F5LEN کے tropo نقشے، دنیا بھر میں یکجا؛ isobars، 850 hPa isotherms اور حرارتی inversion (Open-Meteo)۔
- **براہِ راست** – DX clusters (ON0DXK، RBN skimmer کے ساتھ DXMAPS، S50CLX)، RBN اور DM4X، PSKReporter (MQTT) سے اسپاٹس، آپ کے اپنے WSJT-X / JTDX / MSHV ڈیکوڈز (UDP)، RR73/73 سے اخذ کردہ QSOs۔
- **صاف ڈیٹا** – صرف 144 MHz اور اوپر (GRAVES 143.050 برقرار)؛ meteor scatter، EME، QO-100 اور جعلی سامعین فلٹر کیے جاتے ہیں؛ 1000 km سے زیادہ کے راستے تصدیق تک روکے جاتے ہیں۔
- **لوکیٹرز** – ہمیشہ 6 حروف: CALL3.TXT، دستی اندراجات، تہہ دار فائلیں، DM4X/RBN سے خودکار تصحیحات، MMMonVHF اپڈیٹس اور آخری ماخذ کے طور پر G7VRD۔
- **اپنی پیشگوئی (تجرباتی، 1.2.0)** – GFS عمودی پروفائلز سے حساب شدہ گین نقشہ (Bean & Dutton، Kerr)، Copernicus GLO-30 زمینی خطے پر (1.3.2 سے پہلے SRTM1) دو اسٹیشنوں کے درمیان سگنل کی پیشگوئی (diffraction، troposcatter، ducts، ITU-R P.372 نوائز)، اختیاری گین کنٹورز، isobars اور inversion لائنیں۔ 1.2.3 سے Windows 7 بلڈ میں بھی۔
- **ٹیبز (پانچ گروپ)** – Map؛ Forecasts (اپنی β، Hepburn، F5LEN)؛ GRAVES؛ Data & sources؛ Guides۔ پرانی فہرست: Map، Hepburn، F5LEN، Forecast (تجرباتی)، GRAVES، مشکوک رپورٹس (خود سیکھنے والی)، Data collection، ماخذ کے ساتھ تین تکنیکی مینوئلز۔
- **پورٹیبل** – سب کچھ پروگرام کے ساتھ (LIVETROPOVHF.ini، LIVETROPOVHF.db، Dati\\): نہ رجسٹری، نہ AppData۔ انٹرفیس 36 زبانوں میں۔

## ڈاؤن لوڈ
تازہ ترین ورژن **[Releases](../../releases/latest)** سے حاصل کریں:
- **Windows 10/11**: `LIVETROPOVHF-…-windows-x64-setup.exe` (`C:\LIVETROPOVHF` میں انسٹال ہوتا ہے، ایڈمن اختیارات کے بغیر) یا پورٹیبل zip؛ x86 اور ARM64 بلڈز بھی۔
- **Windows 7 SP1 / 8.1**: `LIVETROPOVHF-…-windows7-x64-setup.exe` (یا x86، یا پورٹیبل zip): مقامی .NET Framework 4.8 بلڈ۔
- **Linux**: `.deb`، `.rpm`، Arch `.pkg.tar.zst`، Slackware `.txz`، `AppImage`، `tar.gz`؛ **Raspberry Pi** 64/32 bit؛ **Alpine**۔
- **Mac**: Apple Silicon یا Intel کے لیے `.dmg`۔

Windows پر سورس سے بنانے کے لیے: `build-win64.bat` پر ڈبل کلک کریں (اگر .NET 10 SDK موجود نہ ہو تو اسے مقامی طور پر انسٹال کرتا ہے)۔

## Windows 7 SP1 / 8.1
معیاری Windows بلڈ .NET 10 استعمال کرتا ہے، جو Windows 7 پر شروع نہیں ہوتا (*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*)؛ 1.0.1 کے .NET 6 پیکجز بھی ہر Windows 7 پر شروع نہیں ہوتے تھے۔
- **1.0.2** سے **`-windows7-x64`** اور **`-windows7-x86`** پیکجز (setup یا پورٹیبل zip) ایک الگ پروگرام ہیں جو **.NET Framework 4.8** کے لیے WinForms ونڈو کے ساتھ لکھا گیا ہے (سورسز میں `Win7` فولڈر)۔ انجن، نقشہ اور GRAVES منظر معیاری بلڈ والا ہی کوڈ ہیں؛ ونڈو اور ڈرائنگ (GDI+) دوبارہ لکھے گئے ہیں۔ وہی ٹیبز، وہی 36 زبانیں۔
- اسے **Microsoft .NET Framework 4.8** درکار ہے (Windows 10/11 میں شامل، Windows 7 SP1 اور 8.1 کے لیے مفت ڈاؤن لوڈ): setup جانچتا ہے اور اگر یہ موجود نہ ہو تو Microsoft کا ڈاؤن لوڈ صفحہ کھولتا ہے۔
- Windows 7 پر موجود نہیں: نقشے کے محوروں کی OCR ریڈنگ اور دستی کیلیبریشن بینچ (Hepburn اور F5LEN خطوں کی حدود فیکٹری سے طے ہیں، اس لیے عملاً کچھ نہیں بدلتا)۔
- اگر آپ نے Windows 7 پر 1.0.0 یا 1.0.1 انسٹال کیا تھا تو `windows7` setup دستی طور پر ڈاؤن لوڈ کریں اور پرانے کے اوپر انسٹال کریں۔ سیٹنگز اور ڈیٹا محفوظ رہتے ہیں؛ اس کے بعد اپڈیٹس خودکار ہیں۔ تفصیلات: [Wiki – Windows 7 اور 8.1](../../wiki/Windows-7-e-8.1)۔

## خودکار اپڈیٹس
ہر 30 منٹ بعد پروگرام تازہ ترین Release کی جانچ کرتا ہے اور، اگر وہ نیا ہو، اپنے پلیٹ فارم کا پورٹیبل پیکج ڈاؤن لوڈ کر کے خاموشی سے اپنی فائلیں بدل دیتا ہے؛ نیا ورژن اگلی بار چلانے پر شروع ہوتا ہے۔ سیٹنگز، آرکائیو، `Dati\` اور `CALL3.TXT` کو کبھی نہیں چھیڑا جاتا۔

## دستاویزات
- [Wiki](../../wiki) – فوری آغاز، رد کرنے کے معیار، نقشے کے رنگ۔
- [CHANGELOG.md](CHANGELOG.md) – ورژن کی تاریخ۔
- پروگرام میں: ٹیبز *Funzionamento*، *Costruzione della mappa*، *Come si forma la tropo* (اطالوی، Word میں برآمد کے قابل)۔

## کریڈٹس
Tropo نقشے: W. R. Hepburn (DX Info Centre)، F5LEN۔ موسم: NOAA GFS (NOMADS) اور Open-Meteo؛ ریڈیو آب و ہوا ECMWF ERA5 سے بذریعہ Open-Meteo (Copernicus Climate Change Service، CC BY 4.0)۔ زمینی خطہ: Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 اور © Airbus Defence and Space GmbH 2014–2018، یورپی یونین اور ESA کی طرف سے COPERNICUS کے تحت فراہم کردہ)۔ پروپیگیشن ماڈلز: NTIA/ITS Irregular Terrain Model (U.S. Government work)، ITU-R P.452، P.617، P.453، NBS TN101۔ ساحلی لکیریں: Natural Earth۔ اسپاٹس: DX clusters، Reverse Beacon Network، DM4X، PSKReporter۔ کال سائن ڈیٹا بیس: CALL3.TXT / MMMonVHF، G7VRD locator API۔ GRAVES ڈیٹا: PE1ITR اور YA-MS منصوبہ۔

Windows 7 اور Windows 8 پر جانچ کے لیے **I5MZY Massimo Zannoni** کا شکریہ۔

## لائسنس
LIVETROPOVHF **GNU General Public License v3.0** ([LICENSE](LICENSE)) کے تحت آزاد سافٹ ویئر ہے: آپ اسے استعمال کر سکتے ہیں، اس کا مطالعہ کر سکتے ہیں، اسے شیئر اور ترمیم کر سکتے ہیں؛ آپ کے تقسیم کردہ ترمیم شدہ ورژنز کو اپنے سورس کوڈ کے ساتھ GPL-3.0 کے تحت ہی رہنا ہوگا۔ کوئی ضمانت نہیں۔

تیسرے فریق کے اجزاء (سب GPL-3.0 کے ساتھ ہم آہنگ): Avalonia (MIT)، MQTTnet (MIT)، Microsoft.Data.Sqlite اور System.Text.Json (MIT)، SQLite (پبلک ڈومین)، NTIA/ITS کوڈ سے ITM پورٹ (U.S. Government work)۔ ڈیٹا چلتے وقت اپنے فراہم کنندگان سے ڈاؤن لوڈ کیا جاتا ہے اور یہاں دوبارہ تقسیم نہیں کیا جاتا (ITU-R ڈیٹا، Copernicus DEM، GFS، ERA5، نقشے اور اسپاٹ نیٹ ورکس اپنی شرائط رکھتے ہیں)۔

---
*شوقیہ ریڈیو استعمال کے لیے سافٹ ویئر۔ پیشگوئیاں اشارے ہیں، ضمانت نہیں۔*
