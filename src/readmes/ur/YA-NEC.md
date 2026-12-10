<!-- src: 403c441b1598 -->
[Italiano](README.md) · **English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# YA-NEC

Windows، Linux اور macOS کے لیے **NEC-2 وائر اینٹینا سمیولیٹر** (C#، .NET 8، Avalonia)۔
از Costantino Cerrotta **IC8TEM**۔

> *اس پروگرام کی کہانی آپ لکھیں گے: اپنے منصوبوں، اپنے خیالات، اپنی ذہانت، اپنی دریافتوں اور اپنے یقین کے ساتھ۔*

انجن **nec2c** (Lawrence Livermore National Laboratory کا NEC-2) کا C# ترجمہ ہے، جسے ہر ریلیز پر nec2c اور EZNEC کے مقابلے میں جانچا جاتا ہے۔ یہ **NEC (.nec)**، **MMANA (.maa)**، **AutoEZ (.weq)**، **EZNEC (.ez)**، **K6STI YO/AO (.yag, .ant)** ماڈلز اور اپنا **.yanec** فارمیٹ کھولتا ہے۔

خصوصیات: امپیڈنس، SWR، گین، 2D اور 3D پیٹرن، فریکوئنسی سویپ اور Smith چارٹ؛ ٹیلی اسکوپک (مرحلہ وار قطر والی) ٹیوبوں کے لیے Leeson تصحیح، جیسے EZNEC میں؛ گراؤنڈ (مثالی، انعکاسی ضریب، Sommerfeld، ریڈیل اسکرین)؛ متغیرات، فارمولے اور آپٹیمائزر؛ 40 سے زیادہ کیلکولیٹر (DL6WU لمبا Yagi، Quagi، LPDA، Moxon، hexbeam، ملٹی بینڈ ڈائپول اور Yagi، four-square، ورٹیکل، ڈش اور فیڈ، ایلیمنٹ بریکٹ اور مزید)؛ ریسیونگ اینٹینا اور RDF؛ نوائز، G/T اور اسٹیکنگ؛ کواکس چارٹ، میچنگ لائنیں اور بالن؛ ان پٹ ڈیٹا کی جانچ۔ ہر حسابی انتخاب اور ہر چیک باکس کی وضاحت [مینوئل](doc/Manuale_d_uso.pdf) میں ہے، جو پروگرام کے اندر بھی دستیاب ہے (Manual ٹیب)۔ مزید [Wiki](https://github.com/ic8tem/YA-NEC/wiki) میں۔

**زبان:** انٹرفیس 37 زبانوں میں دستیاب ہے (Language مینو، اوپر دائیں)؛ Wiki بھی۔ مینوئل اطالوی زبان میں ہے۔

## اسکرین شاٹس

<table><tr><td width="50%" align="center"><a href="docs/screenshots/struttura-3d.png"><img src="docs/screenshots/struttura-3d.png" alt="کرنٹس اور لوب کے ساتھ 3D ساخت"></a><br><sub>کرنٹس اور لوب کے ساتھ 3D ساخت</sub></td><td width="50%" align="center"><a href="docs/screenshots/terreno-reale.png"><img src="docs/screenshots/terreno-reale.png" alt="DEM پروفائل پر HFTA طرز کا حقیقی زمینی خطہ"></a><br><sub>DEM پروفائل پر HFTA طرز کا حقیقی زمینی خطہ</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/ricezione-rdf.png"><img src="docs/screenshots/ricezione-rdf.png" alt="ریسیپشن: RDF، DMF اور نوائز"></a><br><sub>ریسیپشن: RDF، DMF اور نوائز</sub></td><td width="50%" align="center"><a href="docs/screenshots/tolleranze.png"><img src="docs/screenshots/tolleranze.png" alt="تعمیری ٹالرنس (Monte Carlo)"></a><br><sub>تعمیری ٹالرنس (Monte Carlo)</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/cavo-balun.png"><img src="docs/screenshots/cavo-balun.png" alt="کیبل اور بالن: کامن موڈ کرنٹ"></a><br><sub>کیبل اور بالن: کامن موڈ کرنٹ</sub></td><td width="50%" align="center"><a href="docs/screenshots/yagi-incrociate.png"><img src="docs/screenshots/yagi-incrociate.png" alt="کراسڈ Yagi: RHCP، LHCP، محوری تناسب"></a><br><sub>کراسڈ Yagi: RHCP، LHCP، محوری تناسب</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/vento.png"><img src="docs/screenshots/vento.png" alt="میکانیکی حسابات: ہوا (NTC 2018)"></a><br><sub>میکانیکی حسابات: ہوا (NTC 2018)</sub></td><td width="50%" align="center"><a href="docs/screenshots/divisori.png"><img src="docs/screenshots/divisori.png" alt="پاور ڈیوائیڈر اور فیزنگ لائنیں"></a><br><sub>پاور ڈیوائیڈر اور فیزنگ لائنیں</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/carichi-hf.png"><img src="docs/screenshots/carichi-hf.png" alt="HF لوڈ: ٹریپ اور کوائل"></a><br><sub>HF لوڈ: ٹریپ اور کوائل</sub></td><td width="50%" align="center"><a href="docs/screenshots/smith.png"><img src="docs/screenshots/smith.png" alt="Smith چارٹ"></a><br><sub>Smith چارٹ</sub></td></tr></table>

## ورژن 1.7 میں نیا کیا ہے

- **نئے کیلکولیٹر**: ٹیوننگ گائیڈ کے ساتھ 2-3 ایلیمنٹ HF Yagi، انٹرلیسڈ ڈوئل بینڈ Yagi، ٹریپ ملٹی بینڈ ورٹیکل، 160 m کے لیے inverted L / T، ٹاور پر half-sloper، براڈ بینڈ ڈائپول، ریلے ملٹی بینڈ ڈائپول، لینیئر لوڈنگ، ہارمونکس پر ریزونینٹ وائر، Smith چارٹ کے ساتھ gamma match اور stub میچنگ۔
- غیر فیڈ شدہ بینڈز کی لائنوں اور ڈی کپلنگ لائنوں کے ساتھ **ملٹی بینڈ کواڈ**؛ **میگنیٹک لوپ** مستطیل، متوازی ٹرنز کے ساتھ، ٹرانسفارمر اور L نیٹ ورک کے ساتھ؛ تار کے مواد اور FT-82-43 کے ساتھ **وائر اینٹینا**۔
- مؤثر رقبے کے ساتھ **اسٹیک**؛ **SWR** جو دکھاتا ہے کہ R کس طرف ہے؛ کسی لوکیٹر کی سمت ٹیک آف زاویوں کے ساتھ **حقیقی زمینی خطہ**؛ کوائل اور ٹریپ والے کیلکولیٹرز میں کارکردگی؛ نیا **Tips** ٹیب۔
- **1.7.1**: 3D ساخت میں قابلِ کلک بلندیاں؛ Patterns میں اسٹیک کا فاصلہ براہِ راست بدلتا ہے۔
- **1.7.2 (سیکیورٹی)**: خودکار اپڈیٹ صرف YA-NEC کے دستخط شدہ پیکجز انسٹال کرتا ہے؛ جان بوجھ کر تیار کی گئی فائلیں اب پروگرام کو بند نہیں کرتیں۔

پچھلے ورژنز (1.1 سے 1.6) میں نیا کیا تھا، یہ [ریلیز نوٹس](https://github.com/ic8tem/YA-NEC/releases)، [Wiki](https://github.com/ic8tem/YA-NEC/wiki) اور مینوئل میں ہے۔

## ڈاؤن لوڈ

**[Releases](https://github.com/ic8tem/YA-NEC/releases)** صفحے سے اپنے پلیٹ فارم کی zip ڈاؤن لوڈ کریں، اسے کسی **قابلِ تحریر فولڈر** میں نکالیں (مثلاً `C:\YA-NEC` یا `~/YA-NEC`) اور `YA-NEC.exe` چلائیں (Linux اور macOS: `YA-NEC`)۔ .NET انسٹال کرنے کی ضرورت نہیں۔ سیٹنگز اور ڈیٹا پروگرام کے ساتھ `data` فولڈر میں رہتے ہیں: نہ AppData، نہ رجسٹری۔

| سسٹم | پیکج |
|---|---|
| Windows 10/11 64-bit | `YA-NEC-<version>-windows-x64-portatile.zip` |
| Windows 10/11 32-bit | `YA-NEC-<version>-windows-x86-portatile.zip` |
| Windows on ARM (Snapdragon) | `YA-NEC-<version>-windows-arm64-portatile.zip` |
| Windows 7 SP1, 8, 8.1 (.NET 6) | `YA-NEC-<version>-windows7-x64-portatile.zip`، `-windows7-x86-portatile.zip` (اپڈیٹس KB2533623 اور KB2999226 ضروری ہیں) |
| Linux x86_64 | `YA-NEC-<version>-linux-x64.tar.gz` |
| Linux ARM64 (Raspberry Pi OS 64-bit، دیگر aarch64) | `YA-NEC-<version>-linux-arm64.tar.gz` |
| Linux ARM 32-bit (Raspberry Pi OS 32-bit، armv7l) | `YA-NEC-<version>-linux-armv7l.tar.gz` |
| Alpine اور دیگر musl Linux | `YA-NEC-<version>-alpine-x64.tar.gz`، `-alpine-arm64.tar.gz` |
| macOS Apple Silicon (M1-M4) | `YA-NEC-<version>-mac-apple-silicon-app.zip` |
| macOS Intel | `YA-NEC-<version>-mac-intel-app.zip` |

ہر zip کے ساتھ اس کا `.sha256` چیک سم آتا ہے۔

- **Linux**: نکالنے کے بعد، ضرورت ہو تو `chmod +x YA-NEC`؛ `libfontconfig1` اور `libicu` درکار ہیں (ڈیسک ٹاپ ڈسٹری بیوشنز میں پہلے سے موجود)۔
- **macOS**: پروگرام Apple سے دستخط شدہ نہیں ہے۔ نکالنے کے بعد، Terminal میں: `xattr -dr com.apple.quarantine ~/YA-NEC` (نکالا گیا فولڈر)، پھر `~/YA-NEC/YA-NEC`۔

## خودکار اپڈیٹ

پروگرام شروع ہونے کے 10 سیکنڈ بعد اور پھر ہر 3 منٹ بعد یہاں نئے ورژن کی جانچ کرتا ہے۔ اگر کوئی ہو تو اسے ڈاؤن لوڈ کر کے اس کا SHA-256 چیک سم اور، 1.7.2 سے، **YA-NEC دستخط** (ECDSA P-256) تصدیق کرتا ہے: دستخط کے بغیر، یا غلط دستخط کے ساتھ، کچھ بھی انسٹال نہیں ہوتا۔ نیا ورژن ری اسٹارٹ پر شروع ہوتا ہے، جو پروگرام خود کرتا ہے اور ماڈل دوبارہ کھولتا ہے؛ پچھلا ورژن `data/aggiornamenti/precedente-<version>` میں محفوظ رہتا ہے، سیٹنگز اور ماڈلز کو نہیں چھیڑا جاتا۔ اسے **Settings > Update** میں بند کیا جا سکتا ہے۔

**استثنا: Debian/Ubuntu (.deb) اور Fedora/openSUSE (.rpm) پیکجز۔** دستیاب ہونے پر یہ ایڈمنسٹریٹر اختیارات کے ساتھ سسٹم فولڈرز میں انسٹال ہوں گے، اس لیے پروگرام خود کو تبدیل نہیں کر سکتا (اور اسے نہیں کرنا چاہیے): انہیں پیکج مینیجر سے اپڈیٹ کیا جائے گا۔ ان پیکجز میں خودکار اپڈیٹ بند ہے، اور Settings میں یہی بتایا جاتا ہے۔

## سورس سے بنانا

.NET 8 SDK درکار ہے۔ Windows: `compila.bat` (پروگرام `build\win-x64` میں)، خود مکتفی ورژن کے لیے `compila.bat /distribuzione`، Windows 7 کے لیے `compila_win7.bat`۔ Linux اور macOS: `./compila.sh`۔ تفصیلات [LEGGIMI.txt](LEGGIMI.txt) میں (اطالوی)۔

## کریڈٹس اور لائسنس

**GPL-3.0-or-later** ([LICENSE](LICENSE)، [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt))، nec2c اور xnec2c کی طرح جن سے انجن ماخوذ ہے۔ YA-NEC ساتھی ریڈیو ایمیچرز اور محققین کے کام کی بدولت موجود ہے: مکمل فہرست [CREDITI.txt](CREDITI.txt) اور **Credits** ٹیب میں ہے۔ Luis IV3PRK کا ان کی ویب سائٹ پر مفت اشاعتوں کے لیے شکریہ۔ نام "YA-NEC"، لوگو اور IC8TEM دستخط تجارتی استعمال کے لیے لائسنس یافتہ نہیں ہیں، اور ترمیم شدہ ورژنز کسی اور نام سے تقسیم کیے جانے چاہئیں: اضافی شرائط (GPL سیکشن 7) [TERMINI-AGGIUNTIVI.txt](TERMINI-AGGIUNTIVI.txt) میں۔

## رابطہ

ic8tem@gmail.com · [QRZ](https://www.qrz.com/db/ic8tem) · [Facebook گروپ](https://www.facebook.com/groups/1675310160982493) · عطیات: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)
