<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT، براعظمی نقشہ](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

azimuthal نقشے کے ساتھ اینٹینا روٹیٹر کنٹرول، Windows (7 بھی)، Linux، Raspberry Pi اور Mac کے لیے۔
از Costantino Cerrotta IC8TEM، لائسنس GPL-3.0-or-later۔ پہلا عوامی ورژن 0.1.0، **تجرباتی**۔

## یہ کیا کرتا ہے

- آپ کے لوکیٹر پر مرکوز **azimuthal equidistant نقشہ**، دو عمومی ترتیبوں میں: **براعظمی** (آپ کی پسند کا رداس، ماؤس وہیل سے زوم، گرڈ مربعے) اور **عالمی**۔ یہ خشکی، ساحل اور سرحدیں (Natural Earth)، فاصلے کے دائرے، greyline، سورج اور چاند، آپ کی منتخب beamwidth کے ساتھ اینٹینا لوب اور حکم دی گئی سمت دکھاتا ہے۔ کسی نقطے پر کلک اس کا لوکیٹر، فاصلہ اور سمت دیتا ہے؛ ڈبل کلک اینٹینا گھماتا ہے۔
- **روٹیٹرز**: Prosistel (D اور Combi-Track)، Yaesu GS-232A/B (k3ng، ERC اور اسی طرح کے بھی)، SPID Rot1Prog/Rot2Prog، EasyComm I/II، Hy-Gain DCU-1 / Rotor-EZ، اور **rotctld** کے ذریعے کوئی بھی Hamlib روٹیٹر۔ پروٹوکولز Hamlib ڈرائیورز سے دوبارہ لکھے گئے ہیں۔
- **گردش کی حد اور overlap**: پہلے سے طے شدہ حد ڈرائیور کی ہے (0–360°، 0–450°، −180…540°)؛ rotctld کے ساتھ یہ ترتیب دیے گئے روٹیٹر سے پڑھی جاتی ہے۔ اسے ہاتھ سے بھی ٹائپ کیا جا سکتا ہے (450، 500، 540°…)۔ overlap کے ساتھ پروگرام سب سے مختصر گردش منتخب کرتا ہے اور، جب روٹیٹر 360° سے آگے ہو، **OVERLAP** انتباہ دکھاتا ہے۔
- **ممنوعہ سیکٹرز**: اینٹینا کبھی ان کی طرف اشارہ نہیں کرتا اور نہ ان سے گزرتا ہے۔ جس حکم کو ان کی ضرورت ہو اسے انتباہ کے ساتھ رد کر دیا جاتا ہے۔
- **زمینی افق** (اختیاری، صرف معلومات کے لیے)۔ یہ Open-Meteo کے ذریعے Copernicus DEM GLO-90 بلندیاں استعمال کرتا ہے۔ جب آپ وہاں اشارہ کریں جہاں افق بند ہو تو خبردار کرتا ہے، لیکن آپ کو روکتا نہیں۔
- چاند (YAEC ephemeris)، سورج، سیٹلائٹس اور ریڈیو ماخذ (YAEC ٹیبل) کی **ٹریکنگ**۔
  - سیٹلائٹس SGP4 (SGP.NET) استعمال کرتے ہیں، خودکار طور پر اپڈیٹ ہونے والے CelesTrak Keplerian عناصر اور Doppler کے لیے درست کی گئی SatNOGS فریکوئنسیز کے ساتھ۔
  - elevation روٹیٹر کے بغیر، ٹریکنگ صرف azimuth میں ہوتی ہے۔
- **دوسرے پروگراموں سے احکامات**:
  - PstRotator UDP (پورٹ 12000)
  - N1MM Logger+ (12040)
  - Win-Test (9871)
  - AirScout (9872): ہوائی جہاز کی ٹریکنگ elevation کے بغیر بھی کام کرتی ہے
  - UDP پر WSJT-X/JTDX/MSHV (2237)
  - اسٹیٹس فائلیں `wsjtx_status.txt` (WSJT-X، JTDX، NBMODES-IC8TEM) اور `mshv_status.txt` (MSHV): جب آپ اپنے FT8 پروگرام میں کوئی اسٹیشن منتخب کرتے ہیں تو اینٹینا اس کی طرف گھوم جاتا ہے، اگر حدود اجازت دیں۔
- **CALL3.TXT**: کال سائن → لوکیٹر تلاش، LIVETROPOVHF والے ماخذ سے ہی اپڈیٹ ہوتی ہے۔ ہاتھ سے کیے گئے اندراجات سب سے اوپر رہتے ہیں۔

![YA-ROT، چاند کی ٹریکنگ کے ساتھ عالمی نقشہ](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## مینوئل

مینوئل (اطالوی میں) [wiki](https://github.com/ic8tem/YA-ROT/wiki) میں ہے: انسٹالیشن، پہلا آغاز، روٹیٹرز، حدود اور overlap، نقشہ، ٹریکنگ، دوسرے پروگرام، CALL3.TXT، ڈیٹا اور فائلیں۔

📄 [Raspberry رہنما (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Arduino/ESP32 رہنما (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## بنانا

آپ کو [.NET 8 SDK](https://dotnet.microsoft.com/download) درکار ہے۔

- Windows 10/11: `compila.bat` (یا `avvia.bat`، جو پہلی بار شروع کرنے پر بلڈ کرتا ہے)
- Windows 7/8: `compila_win7.bat`
- Linux، Raspberry Pi، Mac: `./compila.sh`

تمام ڈیٹا (سیٹنگز، نقشے، CALL3.TXT، TLEs، افق، لاگ) پروگرام کے ساتھ `Dati` فولڈر میں رہتا ہے، کبھی AppData میں نہیں۔

## کریڈٹس

- روٹیٹر پروٹوکولز: [Hamlib](https://github.com/Hamlib/Hamlib) (IZ7CRX کا Prosistel ڈرائیور، gs232a، spid، easycomm، rotorez)۔
- سیٹلائٹس: [SGP.NET](https://github.com/parzivail/SGP.NET) (MIT)، [CelesTrak](https://celestrak.org)، [SatNOGS DB](https://db.satnogs.org)۔
- نقشے: [Natural Earth](https://www.naturalearthdata.com) (پبلک ڈومین)۔
- بلندیاں: Copernicus DEM GLO-90 (© DLR اور Airbus، Copernicus کے تحت فراہم کردہ) بذریعہ [Open-Meteo](https://open-meteo.com)۔
- Win-Test/AirScout پیغامات: DL2ALF کا [AirScout](https://github.com/dl2alf/AirScout)۔
- چاند، سورج اور ریڈیو ماخذ: IC8TEM کا YAEC۔

## اظہارِ تشکر

- IU6PPX Cristian اور IC8FAX Giacobbe خیال اور پروگرام کی فرمائش کے لیے.
- IK7FPV Giuseppe (Pino) اور IK7IMK Nicola کا ابتدائی ٹیسٹوں اور مدد کے لیے شکریہ۔
- IU5HIU Simona کا لینکس پر ٹیسٹوں اور مدد کے لیے شکریہ: ان کی بدولت YA-ROT میں خود تازہ ہونے والی سیریل پورٹ فہرست، پہلی ترتیب میں rotctld کا ہوسٹ اور پورٹ، کمانڈ لائن آپشنز (--help, --version, --view-cfg, --force-setup)، ترتیبات محفوظ نہ ہونے پر انتباہ اور ماؤس کے حقیقی کلکس کے ساتھ خودکار ٹیسٹ شامل ہوئے۔
