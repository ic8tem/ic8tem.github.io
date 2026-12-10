<!-- src: 66179f479ff2 -->
# YA-GT

![YA-GT](assets/screenshot-linux.jpg)

YA-GT دنیا کے نقشے پر دکھاتا ہے کہ کون آپ کا کال سائن سنتا ہے اور آپ کس کو سنتے ہیں، ہر اسٹیشن کے لیے **واضح طور پر نظر آنے والے SNR بلبلے** کے ساتھ، اور ساتھ میں آپ کے LoTW، QLog اور دیگر اسٹیشن لاگ کے QSOs، آپ کے UDP ڈیکوڈز، greyline، KC2G پروپیگیشن اور NOAA aurora۔ **ہر خصوصیت نقشے کی ایک تہہ (layer) ہے** جسے آن یا آف کیا جا سکتا ہے۔

انٹرفیس **37 زبانوں** میں (وہی جو تمام IC8TEM پروگراموں میں ہیں): پہلی بار شروع کرنے پر سسٹم کی زبان، پھر *Settings > Language* میں منتخب کریں۔

از **Costantino Cerrotta • IC8TEM** — ccerrotta@gmail.com · ic8tem@gmail.com · [qrz.com/db/ic8tem](https://www.qrz.com/db/ic8tem) · [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)

- **آغاز کی ونڈو**: کال سائن اور 6 حرفی لوکیٹر (azimuthal نقشے کا مرکز، ہر اسپاٹ کا فاصلہ اور سمت)۔
- **نقشہ**: Mercator یا آپ کے لوکیٹر پر مرکوز azimuthal equidistant؛ وہیل سے زوم، کھینچ کر حرکت، پورے منظر کے لیے ڈبل کلک؛ تفصیلات کے لیے بلبلے پر ماؤس لائیں۔ **ڈیٹا ریفریش** ڈراپ ڈاؤن: 1، 3، 5، 10، 15 یا 30 منٹ۔
- **تہیں**: مجھے سنا (مستطیل SNR بلبلے، نیلا کنارہ) · میں نے سنا (جامنی کنارہ) · میرے UDP ڈیکوڈز (بیضوی خیالی بلبلہ، مختلف شکل) · great-circle راستے · Maidenhead گرڈ · greyline · KC2G MUF/foF2 · NOAA aurora (OVATION) · LoTW مربعے · QLog اور دیگر لاگز سے QSOs۔
- **ماخذ**: PSKReporter MQTT (اور آخری گھنٹے کی HTTP تاریخ)، Reverse Beacon Network (پورٹس 7000/7001)، DM4X telnet cluster `dm4x.ddns.net:8500`، دوسرا telnet cluster DXMAPS `dxmaps.com:7300` قابلِ تبدیل skimmer نیٹ ورک کے ساتھ، WSJT-X UDP پروٹوکول ایک یا زیادہ `host:port` اہداف تک **دو طرفہ UDP ریلے** کے ساتھ: پیکٹ بغیر تبدیلی کے گزرتے ہیں (لاگ شدہ QSOs سمیت، اس لیے QLog خود QSO لاگ کرتا ہے) اور جوابات ڈیجیٹل موڈ پروگرام کو واپس جاتے ہیں۔
- **اسٹیشنوں کی پوزیشنیں**: ساتھ شامل ~18 MB **CALL3.TXT** (LIVETROPOVHF اور MSHV-IC8TEM کے لوکیٹر ڈیٹا بیسز کو ملا کر)، ایک عالمگیر فائل؛ ویب تصحیحات اس میں لکھی جاتی ہیں؛ ہر 6 گھنٹے خودکار تلاش (G7VRD)؛ آخری چارے کے طور پر cty.dat ملک کی پوزیشن۔
- **LoTW** (LoTW Grid Map v2 سے): نارنجی = ورکڈ، سبز = LoTW تصدیق شدہ، نیلا = صرف QSL، سرمئی = 80، 40، 30، 20، 17، 15، 12 اور 10 m میں سے **ہر ایک** پر تصدیق شدہ (60 m شامل نہیں)؛ گروپس All، HF 80-10 m، VHF، UHF اور انفرادی بینڈز۔ پاس ورڈ کبھی محفوظ نہیں کیا جاتا۔
- **QLog**: `qlog.db` کی ایک کاپی پڑھتا ہے (ٹیبل `contacts`)، QLog کی فائل میں کبھی تبدیلی نہیں کرتا۔
- **UDP جانچ**: WSJT-X، JTDX، MSHV، MadModem، Aurora، N1MM Logger+، CQRLOG اور QLog کی UDP سیٹنگز پڑھتا ہے اور درخواست پر درست کرتا ہے (صرف جب وہ بند ہوں، بیک اپ کاپی کے بعد)؛ شروع ہونے پر بھی۔
- **دیگر اسٹیشن لاگز**: ADIF/ADX (WSJT-X، JTDX، MSHV، Logger32…)، Cabrillo، SQLite (Log4OM 2/1، N1MM Logger+، KLog، MacLoggerDX)، Windows پر Access (DXKeeper، ACLog، Swisslog، HRD)، MySQL/MariaDB (CQRLOG، HRD)، Wavelog/Cloudlog اور QRZ Logbook APIs۔ دوسرے پروگراموں کی فائلیں کبھی تبدیل نہیں کی جاتیں: ڈیٹا بیسز ایک کاپی سے پڑھے جاتے ہیں۔
- **پروپیگیشن (تجرباتی) ٹیب**: اس اسٹیشن کی طرف **VOACAP** پیشگوئی کے لیے کسی بلبلے پر کلک کریں (یا لوکیٹر ٹائپ کریں)، VE3NEA کے DVOACAP (MIT) کے C# پورٹ کے ذریعے، جسے اس کے ٹیسٹ کیسز کے مقابلے میں جانچا گیا ہے۔ 24 UTC گھنٹے × 160-10 m بینڈز (رنگ = قابلِ اعتمادیت، عدد = 2500 Hz میں میڈین SNR)، سرکٹ MUF، ہر گھنٹے کا بہترین بینڈ؛ short یا long path، میں ٹرانسمٹ کروں یا میں ریسیو کروں، مطلوبہ SNR کے ساتھ موڈ، پاور، مقامی نوائز؛ KC2G سے روزانہ eSSN (متبادل کے طور پر NOAA پیشگوئی شدہ SSN یا دستی) اور NOAA Kp؛ **پیشگوئی بمقابلہ سنا گیا**: آخری گھنٹے کے اسپاٹس موجودہ وقت کے آس پاس کے گھنٹوں کو درست کرتے ہیں؛ آپ کا اینٹینا تیار ماڈلز سے (ڈائپول، inverted V، λ/4 اور 5/8 λ ورٹیکل، باہمی امپیڈنس کرنٹس کے ساتھ 2-6 ایلیمنٹ Yagi، Moxon، quad، delta loop) منتخب گراؤنڈ پر، VOACAP اینٹینا فائلیں (اقسام 11، 13، 14)، ہر بینڈ کے لیے ایک اینٹینا، یا **حقیقی زمینی خطے پر** (اسٹیشن کی سمت Copernicus GLO-30 پروفائل پر YA-NEC کا HFTA طرز کا حساب)؛ **voacapl کے لیے برآمد** (`voacapx.dat`) اور VOACAP for Windows (`.voa`)، آپ کے اینٹینا کے ساتھ قسم 14 فائل کے طور پر (`ya-gt.ant`)۔ ماہانہ میڈین ماڈل: کوئی Es، scatter، aurora، TEP، greyline اضافہ یا موجودہ طوفان نہیں۔
- GitHub سے ہر 3 منٹ بعد **خودکار اپڈیٹس** (دستخط شدہ پیکجز؛ YA-GT.ini، CALL3.TXT اور Dati کو کبھی نہیں چھیڑا جاتا)۔
- **انسٹال**: Windows 10/11 setup یا پورٹیبل zip؛ Linux x86_64/aarch64 tar.gz یا Flatpak بنڈل (`flatpak install --user ./YA-GT-…-linux-x86_64.flatpak`)؛ Mac (macOS 14+، Apple Silicon یا Intel) dmg/zip یا Homebrew `brew install --cask ic8tem/tap/ya-gt`؛ .NET Framework 4.8 کے لیے Windows 7 SP1/8.1 پیکجز۔ تمام ڈیٹا پروگرام کے ساتھ رہتا ہے، AppData میں کچھ نہیں۔

کریڈٹس جیسا کہ اوپر درج ہیں۔
