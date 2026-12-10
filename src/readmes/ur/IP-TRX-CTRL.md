<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

انٹرنیٹ کے ذریعے HF ریڈیو کا ریموٹ کنٹرول: AES-256 خفیہ کاری کے ساتھ دو طرفہ آڈیو (0.3.6 سے Opus، پچھلے ورژنز اور براؤزر کے ساتھ 8 kHz PCM)، Hamlib یا TCI کے ساتھ CAT کنٹرول (TCI پر ریڈیو کا آڈیو بھی، ساؤنڈ کارڈز یا کیبلز کے بغیر)، PTT (CAT، RTS، DTR، VOX، TCI)، SSB میں WAV پیغامات اور CW میں ٹیکسٹ میکروز کے ساتھ keyer، CW واٹر فال اور ڈیکوڈر، split کے ساتھ VFO B، TX پاور، فون، ٹیبلٹ یا PC کے براؤزر سے بھی رسائی بغیر کچھ انسٹال کیے (0.3.1 سے)، SWR تحفظ (انتباہ اور ٹرانسمٹ لاک)، زیادہ سے زیادہ ٹرانسمٹ وقت، ریڈیو پر موجود شخص کو ترجیح، صرف سننے والے کلائنٹس، ریڈیو کنٹرولز (NR، NB، Notch، ATT، preamp، AGC، کمپریسر، squelch، ALC)، بینڈز، اسٹیپ اور میموریز، ریڈیو کا panadapter (Icom بذریعہ CI-V، SDR بذریعہ TCI)، سرور کے ساؤنڈ کارڈز کا mute۔ کلائنٹ پر: مقامی rigctld اور ورچوئل آڈیو کیبلز کے ساتھ ڈیجیٹل پروگرام (WSJT-X، JTDX، fldigi…)، سیریل پورٹ پر PTT فٹ سوئچ اور میکانیکی CW key، iambic keyer کے ساتھ USB اور MIDI CW keys (VBand، Vail)، UDP پر لاگنگ پروگراموں (GridTracker، JTAlert، Log4OM) کو بھیجا جانے والا QSO لاگ اور ADIF برآمد۔ سرور پر: ایک وقت میں کئی سامعین جبکہ ایک آپریٹ کرے، اور USB کیبلز کے بغیر نیٹ ورک سے جڑے Icom ریڈیو (IC-7610، IC-9700، IC-705…)، wfview کی طرح (0.3.6 سے)۔ 0.3.9 سے: DeepCW نیورل نیٹ ورک کے ساتھ CW ڈیکوڈنگ (نوائز سے نیچے بھی، خودکار باریک ٹیوننگ کے ساتھ)، کنٹراسٹ اور پیلیٹس کے ساتھ SkyRoof طرز کا CW واٹر فال (VE3NEA)، کم RAM اور روٹر تلاش کرنے میں CPU کا کوئی ضیاع نہیں۔ 0.3.8 سے: MQTT بروکرز سے خفیہ (TLS) رابطہ، ہر سیشن کے لیے عارضی keys اور کوڈ کی کوششوں پر عالمی حد۔ 0.3.7 سے: آواز اور CW کے لیے نیورل نوائز ریڈکشن (HamNoise)، PTT کے ساتھ بٹن کے ذریعے VOX، صوتی squelch، آپریٹر اور سامعین کے درمیان نوٹس، QSO ریکارڈنگ، PCP کے ساتھ براہِ راست IPv6 کنکشن، بغیر ونڈو کا سرور (headless Raspberry Pi، systemd سروس) اور لاگنگ پروگراموں کے لیے WinKeyer ایمولیشن۔ پورٹس UPnP سے کھولے جاتے ہیں اور باہر سے جانچے جاتے ہیں، ممکن ہو تو ریورس کنکشن اور UDP پر آڈیو۔

دونوں PCs کے لیے ایک ہی پروگرام: **سرور** (ریڈیو یہاں جڑا ہوتا ہے) اور **کلائنٹ** (آپریٹر)۔ کردار پہلی بار شروع کرنے پر منتخب کیے جاتے ہیں اور بدلے جا سکتے ہیں۔

ورژنز: Windows 10/11 64 اور 32 bit اور ARM، Windows 7 SP1، 8 اور 8.1 (64 اور 32 bit)، Linux (Debian اور اس سے ماخوذ، Fedora، openSUSE، Arch، Slackware، Alpine، سب کے لیے AppImage)، Raspberry Pi 64 اور 32 bit، macOS Apple Silicon اور Intel۔

## ڈاؤن لوڈ

فائلیں **Releases** صفحے پر ہیں؛ ہر ریلیز کے اوپر «اپنے سسٹم کا ورژن ڈاؤن لوڈ کریں» ٹیبل ہے جس میں ہر پیکج کا براہِ راست لنک ہے۔

| ڈسٹری بیوشن | ڈاؤن لوڈ کرنے والی فائل | خود اپڈیٹ ہوتا ہے | نوٹس |
|---|---|---|---|
| **Windows 64 bit** | `IP-TRX-CTRL-…-win-x64-setup.exe` (پورٹیبل: `…-win-x64-portatile.zip`) | ہاں | Hamlib شامل؛ setup ڈیجیٹل پروگراموں کے لیے VB-CABLE ورچوئل آڈیو کیبل بھی پیش کرتا ہے |
| **Windows 32 bit** | `IP-TRX-CTRL-…-win-x86-setup.exe` (پورٹیبل: `…-win-x86-portatile.zip`) | ہاں | Hamlib شامل |
| **Windows 7 SP1، 8، 8.1** (64 اور 32 bit) | `IP-TRX-CTRL-…-win7-x64-setup.exe` یا `…-win7-x86-setup.exe` (پورٹیبل: `…-win7-x64-portatile.zip`، `…-win7-x86-portatile.zip`) | ہاں | 0.3.5 سے، .NET 6 کے ساتھ (آخری جو ان Windows ورژنز پر چلتا ہے)؛ Hamlib شامل۔ `-win-` پیکجز کے لیے Windows 10 یا 11 ضروری ہے |
| **Windows ARM** (Snapdragon) | `IP-TRX-CTRL-…-win-arm64-setup.exe` (پورٹیبل: `…-win-arm64-portatile.zip`) | ہاں | Hamlib شامل (x64 rigctld، Windows 11 ایمولیشن سے چلتا ہے) |
| **Debian، Ubuntu، Mint** (x86_64) | `ip-trx-ctrl_…_amd64.deb` | نہیں، اطلاع دیتا ہے | `sudo apt install ./<file>.deb` Hamlib بھی انسٹال کرتا ہے |
| **Fedora، openSUSE، RHEL** | `ip-trx-ctrl-….x86_64.rpm` (یا `.aarch64.rpm`، `.armv7hl.rpm`) | نہیں، اطلاع دیتا ہے | `sudo dnf install ./<file>.rpm` یا `sudo zypper install ./<file>.rpm`؛ Hamlib تجویز کردہ (`hamlib`) |
| **Arch، Manjaro، EndeavourOS، Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst` (یا `-aarch64`) | نہیں، اطلاع دیتا ہے | `sudo pacman -U ./<file>.pkg.tar.zst` Hamlib بھی انسٹال کرتا ہے |
| **Slackware** (x86_64 اور ARM64) | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz` (یا `-aarch64-`) | نہیں، اطلاع دیتا ہے | root کے طور پر `installpkg <file>.txz` (بعد کے ورژنز: `upgradepkg`)؛ Hamlib بذریعہ SlackBuilds |
| **کوئی بھی Linux** (x86_64 اور ARM64) | `IP-TRX-CTRL-…-x86_64.AppImage` (یا `-aarch64`) | ہاں | ایک ہی فائل: اسے قابلِ عمل بنائیں اور چلائیں؛ Hamlib اور ALSA سسٹم سے |
| **Linux x86_64 پورٹیبل** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | ہاں | کھولیں اور چلائیں؛ Hamlib پیکج مینیجر سے |
| **Linux i686** (32 bit) | — | — | دستیاب نہیں: .NET 8، جس پر پروگرام بنا ہے، PCs پر 32-bit Linux کے لیے موجود نہیں |
| **Alpine Linux** (musl، x86_64 اور ARM64) | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz` (یا `-linux-musl-arm64-`) | ہاں | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi (ARM)** | `ip-trx-ctrl_…_arm64.deb` (Raspberry Pi OS 64 bit) یا `…_armhf.deb` (32 bit) | نہیں، اطلاع دیتا ہے | `sudo apt install ./<file>.deb` Hamlib بھی انسٹال کرتا ہے؛ خودکار اپڈیٹس کے لیے پورٹیبل `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` موجود ہے |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` یا `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | پورٹیبل والا ہوتا ہے | Hamlib بذریعہ SlackBuilds (`hamlib`) |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`، `ip-trx-ctrl-….armv7hl.rpm` یا `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | پورٹیبل والا ہوتا ہے | 32-bit ARM؛ Hamlib پیکج مینیجر سے |
| **FreeBSD amd64** | — | — | دستیاب نہیں: .NET 8 کا کوئی سرکاری FreeBSD ورژن نہیں (صرف کمیونٹی بلڈز، جو ٹرانسمیٹر کنٹرول کرنے والے پروگرام کے لیے موزوں نہیں) |
| **macOS** | `…-osx-arm64.dmg` (Apple Silicon) یا `…-osx-x64.dmg` (Intel)؛ صرف ایپ: `…-app.zip` | ہاں، اگر ایپ Applications یا کسی اور قابلِ تحریر فولڈر میں ہو | Hamlib بذریعہ `brew install hamlib`؛ پہلی بار شروع کرنے پر ایپ پر رائٹ کلک › Open |

### پیکج مینیجر کے ساتھ انسٹال کریں

**macOS — Homebrew** (Apple Silicon اور Intel، [ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)):

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget**: `winget install ic8tem.IP-TRX-CTRL` (x64، x86 اور ARM64)، جیسے ہی Microsoft پیکج قبول کر لے ([درخواست](https://github.com/microsoft/winget-pkgs/pull/494933))۔

## خودکار اپڈیٹس

**0.3.2** سے پروگرام خود کو اپڈیٹ کرتا ہے۔ شروع ہونے پر اور پھر ہر 6 گھنٹے بعد یہ یہاں GitHub پر شائع شدہ تازہ ترین ورژن کی جانچ کرتا ہے؛ اگر وہ نیا ہو تو PC کے لیے پیکج ڈاؤن لوڈ کرتا ہے، اس کا سائز اور SHA-256 فنگر پرنٹ جانچتا ہے اور نئے ورژن میں دوبارہ شروع ہوتا ہے۔ یہ ایسا **صرف تب کرتا ہے جب کوئی سیشن نہ چل رہا ہو اور کچھ ٹرانسمٹ نہ ہو رہا ہو**: اگر کوئی سیشن کھلا ہو تو نیا ورژن انتظار کرتا ہے اور اس کے ختم ہوتے ہی انسٹال ہو جاتا ہے۔ آن چھوڑا گیا سرور خود اپڈیٹ اور ری اسٹارٹ ہوتا ہے، انہی سیٹنگز کے ساتھ۔ سیٹنگز، keys، pairings اور لاگز کو نہیں چھیڑا جاتا۔

یہ خود اپڈیٹ ہوتے ہیں: Windows انسٹالر اور پورٹیبل zip، پورٹیبل tar.gz آرکائیوز (Linux، Raspberry Pi، Alpine)، AppImage، Mac پر IP-TRX-CTRL.app (Applications یا کسی اور فولڈر میں منتقل کیا گیا جس میں صارف لکھ سکے)۔

سسٹم پیکج مینیجرز کے پیکجز خود اپڈیٹ **نہیں** ہوتے: **.deb** (Debian، Ubuntu، Mint، Raspberry Pi OS)، **.rpm** (Fedora، openSUSE)، **Arch** اور **Slackware**۔ یہ root کے ذریعے `/opt` میں انسٹال ہوتے ہیں اور پیکج مینیجر کی ملکیت ہیں: پروگرام صرف نئے ورژن کی اطلاع دکھاتا ہے، اور آپ اسے پہلی بار والی کمانڈ سے انسٹال کرتے ہیں۔ اگر آپ خودکار اپڈیٹس چاہتے ہیں تو AppImage یا پورٹیبل tar.gz استعمال کریں۔

انہیں **Settings › Main window** («Automatic updates» باکس) میں بند کیا جا سکتا ہے: اطلاع باقی رہتی ہے، «Update now» بٹن کے ساتھ۔ 0.3.0 اور 0.3.1 خود اپڈیٹ نہیں ہوتے: ایک بار 0.3.2 ہاتھ سے انسٹال کریں، اور بعد کے ورژنز خود آ جائیں گے۔ ایک ہی پروٹوکول کے نئے ورژنز پچھلوں سے بات کرتے ہیں؛ اگر کسی دن پروٹوکول بدلے تو دونوں PCs پہلی جانچ پر (شروع ہونے پر یا 6 گھنٹوں کے اندر) ہم آہنگ ہو جاتے ہیں۔

آپ کچھ انسٹال کیے بغیر **براؤزر** بھی استعمال کر سکتے ہیں (0.3.1 سے): دیکھیں [docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md)۔

## خرابیاں اور لاگز

پروگرام خرابیاں `errori.log` میں اور کنکشن لاگ `sessioni.log` میں لکھتا ہے، ڈیٹا فولڈر میں:

- Windows: `%APPDATA%\IP-TRX-CTRL` (Win+R، راستہ ٹائپ کریں اور Enter دبائیں)
- Linux اور Raspberry Pi: `~/.config/IP-TRX-CTRL`
- macOS: `~/.config/IP-TRX-CTRL`

پروگرام سے: **Settings › Open data folder**۔ کسی مسئلے کی اطلاع دینے کے لیے ایک **Issue** کھولیں اور `errori.log` منسلک کریں (اور کنکشن کے مسائل کے لیے `sessioni.log`)۔ تفصیلات `docs/Registri-e-risoluzione-problemi.md` میں۔

دستاویزات `docs` فولڈر میں ہیں۔ تیسرے فریق کے اجزاء کے لائسنس نوٹس `THIRD-PARTY-NOTICES.txt` اور پروگرام کی «About and licenses» ونڈو میں ہیں۔

اعلان کردہ استعمال: شوقیہ ریڈیو سرگرمی۔

## ہم آہنگ ورژنز

سرور اور کلائنٹ کے ورژنز ایک ہی پروٹوکول کے ہونے چاہئیں:

| ورژنز | پروٹوکول | ہم آہنگ |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | صرف 0.1.x |
| 0.2.0 – 0.2.8 | 2 | تمام 0.2.x (کچھ افعال کے لیے دونوں PCs پر کم از کم ورژن ضروری ہے) |
| 0.3.0 – 0.3.9 | 3 | صرف 0.3.x (10 ہندسوں کا نمبر، مقررہ سرور کوڈ، سرور پر کئی کلائنٹس، ٹرانسمٹ حفاظت، panadapter؛ 0.3.1 سے براؤزر رسائی؛ 0.3.2 سے خودکار اپڈیٹس) |

تفصیلات اور خودکار جانچ: [docs/Versioni-compatibili.md](docs/Versioni-compatibili.md)۔

## منصوبے کی مدد کریں

IP-TRX-CTRL مفت ہے۔ اگر آپ کو یہ مفید لگے اور آپ اس کی تیاری میں مدد کرنا چاہیں: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)۔

## لائسنس

IP-TRX-CTRL آزاد سافٹ ویئر ہے، Copyright (C) 2026 Costantino Cerrotta IC8TEM، **GNU Affero General Public License version 3 or later** (AGPL-3.0-or-later، فائل [`LICENSE`](LICENSE)) کے تحت تقسیم کیا جاتا ہے، کسی ضمانت کے بغیر۔ یہ GPL 3 ہے جس میں نیٹ ورک پر استعمال ہونے والے پروگراموں کے لیے ایک اضافی شق ہے: جو کوئی پروگرام میں ترمیم کرے اور دوسروں کو اپنا ورژن نیٹ ورک پر استعمال کرنے دے (مثلاً «Browser access» صفحہ) اسے انہیں سورس کوڈ بھی پیش کرنا ہوگا۔ 0.3.6 سے؛ 0.3.5 تک کے ورژنز GPL 3.0 or later کے تحت رہتے ہیں۔ دوسرے منصوبوں کا GPL 3 کوڈ (مثلاً wfview) اب بھی استعمال کیا جا سکتا ہے، کیونکہ دونوں لائسنس ملائے جا سکتے ہیں۔ تیسرے فریق کے اجزاء کے لائسنس `THIRD-PARTY-NOTICES.txt` میں ہیں۔
