<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – E لیئر سے متعلق VHF پروپیگیشن موڈز کا تجزیہ: sporadic-E (multi-hop اور بین البراعظمی بھی)، FAI، meteor scatter (YA-MS پروگرام کے ساتھ اندر شامل) اور ریڈیو aurora۔
از Costantino Cerrotta IC8TEM۔ .NET 8 + Avalonia، YA-MS جیسی شکل و صورت۔
AppData میں کوئی ڈیٹا نہیں: سب کچھ پروگرام کے ساتھ `data` فولڈر میں رہتا ہے۔

## ڈسٹری بیوشنز اور اپڈیٹس

| سسٹم | پیکج (Releases صفحہ) | خودکار اپڈیٹ |
|---|---|---|
| Windows 10 اور 11: 64 bit، 32 bit، ARM64 (Snapdragon) | `-win-x64-setup.exe`، `-win-x86-`، `-win-arm64-` یا پورٹیبل zip | ہاں |
| Windows 7 SP1، 8 اور 8.1 (64 اور 32 bit، .NET 6) | `-win7-x64-setup.exe`، `-win7-x86-` یا پورٹیبل zip `-win7-...` | ہاں |
| Mac Apple Silicon اور Intel | `-osx-arm64.dmg`، `-osx-x64.dmg` یا `-app.zip` | ہاں |
| کوئی بھی Linux x86_64 اور aarch64 | `.AppImage` یا `-linux-x64-portatile.tar.gz`، `-linux-arm64-portatile.tar.gz` | ہاں |
| Raspberry Pi OS 64 اور 32 bit، Linux armv7l | `-linux-arm64-`، `-linux-arm-`، `-linux-armv7l-portatile.tar.gz` | ہاں |
| Alpine Linux (musl) x86_64 اور aarch64 | `-alpine-x64-portatile.tar.gz`، `-alpine-arm64-portatile.tar.gz` | ہاں |
| Debian، Ubuntu، Mint، Raspberry Pi OS | `_amd64.deb`، `_arm64.deb`، `_armhf.deb` | **نہیں**: نیا `.deb` انسٹال کریں |
| Fedora، openSUSE | `.x86_64.rpm`، `.aarch64.rpm`، `.armv7hl.rpm` | **نہیں**: نیا `.rpm` انسٹال کریں |
| Arch، Manjaro، EndeavourOS، Arch Linux ARM | `-x86_64.pkg.tar.zst`، `-aarch64.pkg.tar.zst` | **نہیں**: نیا پیکج انسٹال کریں |
| Slackware x86_64 اور ARM64 | `-x86_64-1_ic8tem.txz`، `-aarch64-1_ic8tem.txz` | **نہیں**: نئے پیکج کے ساتھ `upgradepkg` |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**تجرباتی، غیر آزمودہ**) | ہاں، اگر پروگرام چل جائے |

خودکار، خاموش اپڈیٹس ہر پیکج کے ساتھ کام کرتی ہیں **سوائے سسٹم پیکج مینیجرز کے پیکجز کے** (`.deb`، `.rpm`، Arch، Slackware): وہاں پروگرام نئے ورژن کا اعلان کرتا ہے، جسے آپ پہلی بار کی طرح نئے پیکج سے انسٹال کرتے ہیں۔
Linux i686 (32-bit PCs) اور OpenBSD کے لیے کوئی ورژن نہیں، کیونکہ ان سسٹمز کے لیے .NET موجود نہیں۔

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| ٹیب | مواد |
|---|---|
| SPORADIC-E | azimuthal نقشہ (سنگل ہاپ یا زیادہ سے زیادہ فاصلہ) یا مستطیل نقشہ، دونوں اسٹیشنوں کے پہلے ہاپس کے ساتھ اسپاٹس، Maidenhead مربعوں پر Es بادل، IK3XTV کی ہاپ ٹیبل، 144 MHz اصول |
| BENCHMARK Es | پورا ADIF لاگ (دوسرے اسٹیشنوں کا بھی): دن اور گھنٹے کے لحاظ سے QSOs، سیکٹر کے لحاظ سے skip، foEs، multi-hop جانچ، بادلوں کی حرکت |
| IONOSONDES | GIRO ionosondes سے براہِ راست foEs، foF2 اور MUF(D) (ہر 15 منٹ)، 24 گھنٹے کا چارٹ، 1000-2400 km پر sporadic-E MUF اور کھلنے والے بینڈز، اسپاٹس سے اخذ کردہ foEs سے موازنہ |
| Es CLOUDS OVER TIME | 1-4° خانوں پر مرحلہ وار (5-15 منٹ) Es بادل، Chartier 2022 طریقے سے کم از کم foEs اور NmE، سیشن اسپاٹس، ADIF لاگ یا CSV اسپاٹس سے |
| 50 MHz multi-hop chains | SPORADIC-E کے اندر، Multi-hop precursors: تقریباً 50 MHz MUF کے ساتھ پہلا اور آخری مختصر ہاپ اور درمیانی ہاپس (IC8TEM کی شرائط)، آپ کے QTH سے زنجیریں، پوری دنیا میں راہداریاں اور «بادل تلاش کریں» (صرف جہاں اسٹیشن ہوں)، آپ کے اپنے سگنل کا تخمینی پھیلاؤ (گلابی نقطے)، اوپر انتباہ، CSV اسپاٹس کے ساتھ 50 MHz BENCHMARK میں جانچ؛ تقریباً 4700 km تک برابر دوہرا ہاپ («2 =» ہاپس، ITU-R P.534-6) |
| FAI | اسٹیشنوں کے ایک جوڑے کے لیے scatter پوائنٹس کا scatter trail اور iso-reflection منحنیات (IGRF-14) |
| METEOR SCATTER | مکمل YA-MS (تازہ ترین ورژن) |
| AURORA | OVATION بیضوی، Kp، شمسی ہوا (NOAA SWPC)، auroral scatter trail اور iso-reflection، حساب کے ساتھ <AU>/<AUR> اسپاٹس |
| DATA COLLECTION | 3 telnet سیشنز (آپ کی پسند کا cluster، RBN، PSKReporter کے ساتھ DM4X cluster)، PSKReporter MQTT، WSJT-X UDP، جمع شدہ اسپاٹس، CALL3 آرکائیو |
| SETTINGS | عمومی اختیارات (اسٹیشن، زبان، رنگ، فونٹ، براعظم، وقت، اپڈیٹس) اور ٹیبز کے درمیان اسپاٹس کی ترتیب، فلٹرز اور ایک سطری ٹیسٹ کے ساتھ |
| ADIF LOG | ورکڈ اور تصدیق شدہ مربعے، 28 MHz سے اوپر بینڈ بہ بینڈ |
| SOURCES | پروگرام کے حوالہ کردہ ماخذ |
| SUMMARY OF CALCULATION CHOICES / USER MANUAL / TECHNICAL REPORT | فارمولے اور حسابی انتخاب، تفصیلی صارف مینوئل، انتخاب پر تکنیکی رپورٹ (Word میں برآمد کے قابل) |
| HOP TABLE | 500 سے 12000 km تک (100 km کے مراحل) 50 MHz پر کتنے ہاپس درکار ہیں، ہر ہاپ کے foEs اور ماخذ کے ساتھ (Word میں برآمد کے قابل) |

بنیادی ماخذ: G. Cerrotta IC8FAX، C. Cerrotta IC8TEM، "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011)؛
https://qsl.net/ic8fax/page4.html؛ F. Egano IK3XTV کی Es ہاپ ٹیبل۔

## بنانا
انسٹالرز GitHub Actions (`.github/workflows/build.yml`) کے ذریعے `release` برانچ کی ہر اپڈیٹ پر تیار ہوتے ہیں
(ورژن `VERSION` فائل سے)۔ `main` پر ہر push پر: Linux پر بلڈ کی جانچ، `ci-log` برانچ پر لاگ
اور `ci-screenshots` برانچ پر ٹیبز کے اسکرین شاٹس۔
مقامی طور پر: `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`؛ Linux پیکجز `installer/make-deb.sh`، `make-rpm.sh`، `make-arch.sh`، `make-txz.sh`، `make-appimage.sh` سے۔
Word دستاویزات: `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`۔

## شکریہ
50 MHz sporadic-E کی تیاری کے لیے: Johan IW2DNI اور Fabio IZ7NLJ۔

## لائسنس
E-LAYER ANALYZER آزاد سافٹ ویئر ہے: آپ اسے GNU General Public License version 3 ([COPYING](COPYING)) کی شرائط کے تحت دوبارہ تقسیم اور ترمیم کر سکتے ہیں، وہی جو YA-MS کا ہے، جو پروگرام میں شامل ہے۔ یہ کسی ضمانت کے بغیر تقسیم کیا جاتا ہے۔ بیرونی ماخذ کا ڈیٹا اپنے متعلقہ اداروں کی ملکیت رہتا ہے، ان کی اپنی شرائط کے تحت (مثلاً GIRO ionosonde ڈیٹا، CC BY-NC-SA 4.0، صرف غیر تجارتی استعمال)؛ فہرست SOURCES ٹیب میں ہے۔

### لائسنس کی جانچ (23/11/2026)
- **کوڈ**: GNU GPL-3.0؛ `COPYING` Free Software Foundation کا سرکاری، غیر ترمیم شدہ متن ہے، اور GitHub لائسنس کو پہچانتا ہے۔
- **شامل لائبریریاں**: Avalonia 11.2.3 (MIT)، Inter فونٹ (SIL Open Font License 1.1)، .NET runtime (MIT): سب GPL-3.0 کے ساتھ ہم آہنگ۔
- **پیکج میں شامل ڈیٹا**: IGRF-14 ضرائب (IAGA، NOAA NCEI کی طرف سے سرکاری مواد کے طور پر تقسیم کردہ جو کاپی رائٹ کے تابع نہیں)؛ JTDX `call3.txt` (کال سائن → لوکیٹر آرکائیو، ماخذ [21])۔
- **پروگرام چلتے وقت ڈاؤن لوڈ ہونے والا ڈیٹا** (پیکج میں شامل نہیں): Natural Earth (پبلک ڈومین)؛ NOAA SWPC (امریکی حکومت کا ڈیٹا، پبلک ڈومین)؛ GIRO ionosondes (CC BY-NC-SA 4.0، صرف غیر تجارتی استعمال)؛ APRS-IS صرف پڑھنے کے لیے، پاس ورڈ کے بغیر اور پیکٹ بھیجے بغیر؛ عوامی DX cluster، RBN اور PSKReporter اسپاٹس۔ اسپاٹ آرکائیو صارف کے کمپیوٹر پر رہتا ہے۔

## منصوبے کی مدد کریں
E-LAYER ANALYZER مفت ہے۔ اگر آپ کو یہ مفید لگے تو آپ **[Ko-fi](https://ko-fi.com/ic8tem)** پر مجھے ایک کافی پلا سکتے ہیں۔
