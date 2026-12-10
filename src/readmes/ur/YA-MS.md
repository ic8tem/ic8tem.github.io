<!-- src: 48edb74d944c -->
# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

**YA-MS** شوقیہ ریڈیو **meteor scatter** رابطوں (50–432 MHz) کے لیے شہابی بارشوں کی کارکردگی براہِ راست اور پیشگوئی کے طور پر حساب کرتا ہے: ریڈیئنٹس کہاں ہیں، کون سے hot spots استعمال کیے جائیں، راستہ کب بہترین کام کرتا ہے اور کتنا سگنل پہنچتا ہے۔
از Costantino Cerrotta IC8TEM۔ مفت، Windows، Linux، Raspberry Pi اور Mac کے لیے۔ انٹرفیس 37 زبانوں میں (سلوواک 27/11/2026 کو شامل کی گئی)، wiki اور مینوئلز 36 میں۔

![پیشگوئی کا حساب: آسمانی منظر، راستے کا نقشہ اور hot spots](docs/screenshots/readme/en-1.png)

## یہ کیا کرتا ہے
- **پیشگوئی کا حساب**: ریڈیئنٹس کے ساتھ آسمانی منظر، Hot A / Hot B کے ساتھ راستے کا نقشہ، اینٹینا لوب، PREV زونز اور بہترین سمتیں؛ منتخب لمحے پر کارکردگی کے ساتھ ایک خلاصہ پٹی (تاریخ اور گھنٹے −12 سے +36 h تک)۔
- ہر شہابی بارش کے لیے گھنٹہ وار **کارکردگی کا حساب**، DH9GCD فارمولے سے موازنہ، تیار سیٹنگز *Cautious* (پہلے سے طے شدہ) اور *As DJ5HG* کے ساتھ۔
- **جیومیٹری اور path loss**: path loss (McKinley، ITU-R P.843) اور محتاط اقدار کے ساتھ link budget۔
- **براہِ راست ڈیٹا**: SKiYMET شہابی ریڈارز (Collm، Sodankylä) کا فلکس اور 50/144/432 MHz پر تخمینہ، GRAVES ریڈار، DX cluster، Reverse Beacon Network اور PSKReporter (MQTT بھی) سے MS اسپاٹس کا مجموعہ، نقشے پر براہِ راست ٹریفک۔
- **تکنیکی دستاویزات**: موازنوں کے ساتھ ماخذ، حساب کا مینوئل اور تمام مساوات کے ساتھ کارکردگی کی وضاحت۔

![گھنٹہ وار کارکردگی کا حساب](docs/screenshots/readme/en-2.png)

![شہابی ریڈار کا فلکس](docs/screenshots/readme/en-3.png)

## انسٹالیشن
**[Releases](https://github.com/ic8tem/YA-MS/releases/latest)** صفحے سے:
- **Windows**: `...-windows-x64-setup.exe` (32-bit: `...-windows-x86-setup.exe`، ARM/Snapdragon: `...-windows-arm64-setup.exe`) یا پورٹیبل zip؛
- **Linux**: `ya-ms_..._amd64.deb` یا `...-linux-x64.tar.gz`؛
- **Fedora، openSUSE**: `ya-ms-....x86_64.rpm` یا `.aarch64.rpm` / `.armv7hl.rpm` (`sudo dnf install` / `sudo zypper install`)؛
- **Arch، Manjaro، Arch Linux ARM**: `ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst` (`sudo pacman -U`)؛
- **Slackware64، Slackware ARM64**: `ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz` (`installpkg`)؛
- **AppImage**: `YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`؛
- **Flatpak** (Linux x86_64): `YA-MS-...-linux-x86_64.flatpak` (`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`؛ نیا پیکج انسٹال کر کے اپڈیٹ کریں)؛
- **FreeBSD amd64** (تجرباتی، غیر آزمودہ): `YA-MS-...-freebsd-amd64-sperimentale.tar.gz` (دیکھیں `LEGGIMI-FREEBSD.txt`)؛
- **Alpine Linux** (musl): `YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`؛
- **Raspberry Pi**: `ya-ms_..._arm64.deb` / `_armhf.deb` یا 64 اور 32-bit tar.gz؛
- **Linux ARM** (مثلاً Slackware ARM64، armv7l بورڈز): `...-linux-arm64.tar.gz` یا `...-linux-armv7l.tar.gz`؛
- **Mac**: `...-mac-apple-silicon.dmg` یا `...-mac-intel.dmg` (یا app.zip)۔ اگر macOS پہلی بار چلانے سے روکے: System Settings > Privacy & Security > **Open Anyway**۔ macOS 11-13 پر: `...-mac-legacy-...` پیکجز (.NET 8)۔
- **Homebrew کے ساتھ Mac**: `brew tap ic8tem/tap`، `brew trust --cask ic8tem/tap/ya-ms`، `brew install --cask ic8tem/tap/ya-ms` (Applications/YA-MS میں انسٹال ہوتا ہے)؛

ڈیٹا پروگرام کے ساتھ `data` فولڈر میں رہتا ہے۔ مکمل ہدایات **[wiki](https://github.com/ic8tem/YA-MS/wiki)** اور `LEGGIMI.txt` میں۔

1.8.0 سے YA-MS خود GitHub پر نئے ورژن کی جانچ کرتا ہے اور ایک کلک میں اپڈیٹ ہوتا ہے (نیچے **Updates** بٹن)، `data` فولڈر کو برقرار رکھتے ہوئے؛ اگر پروگرام کی فائلیں غائب ہوں تو انہیں دوبارہ ڈاؤن لوڈ کرنے کی پیشکش کرتا ہے۔

## بنیادی ماخذ
C. Cerrotta IC8TEM، G. Sartori IV3GTH، «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026 (Meteor scatter: بغیر بڑے وسائل کے سارا سال VHF پر پورے یورپ تک کیسے پہنچیں)۔ دیگر ماخذ پروگرام اور wiki میں درج ہیں۔

## بنانا
انسٹالرز GitHub Actions (`.github/workflows/build.yml`) کے ذریعے تیار ہوتے ہیں جب بھی `release` برانچ اپڈیٹ ہو (ورژن `VERSION` فائل سے)۔ مقامی طور پر: `dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`۔ تمام زبانوں میں دستاویزات `tools/build_documenti.sh` سے دوبارہ بنائی جاتی ہیں۔

ریڈار ڈیٹا اپنے مالکان کی ملکیت ہے (University of Leipzig / IAP Kühlungsborn، Sodankylä Geophysical Observatory)۔

## لائسنس
YA-MS کسی بھی غیر تجارتی استعمال کے لیے مفت ہے (ذاتی، شوقیہ ریڈیو، مطالعہ اور تحقیق، اسکولوں، انجمنوں اور سرکاری اداروں کے لیے بھی) PolyForm Noncommercial License 1.0.0 کے تحت (فائل [LICENSE.md](LICENSE.md)؛ انگریزی متن مستند ہے)۔ مصنف کی اجازت کے بغیر تجارتی استعمال کی اجازت نہیں۔ یہ کسی ضمانت کے بغیر تقسیم کیا جاتا ہے۔ 1.8.27 تک کے ورژنز GNU GPL-3.0 کے تحت رہتے ہیں۔ نوٹس اور تیسرے فریق کے حصے: [NOTICE.md](NOTICE.md)۔

## منصوبے کی مدد کریں
YA-MS مفت ہے۔ اگر آپ کو یہ مفید لگے تو آپ **[Ko-fi](https://ko-fi.com/ic8tem)** پر مجھے ایک کافی پلا سکتے ہیں۔
