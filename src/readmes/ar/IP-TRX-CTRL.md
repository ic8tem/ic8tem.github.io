<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

التحكم عن بُعد بجهاز راديو HF عبر الإنترنت: صوت ثنائي الاتجاه مع تشفير AES-256 (‏Opus منذ 0.3.6، و8 kHz PCM مع الإصدارات الأقدم ومع المتصفح)، تحكم CAT عبر Hamlib أو TCI (وكذلك صوت الجهاز عبر TCI، دون بطاقات صوت أو كابلات)، PTT ‏(CAT، RTS، DTR، VOX، TCI)، مُفتاح إرسال (keyer) برسائل WAV في SSB وماكروهات نصية في CW، شلال (waterfall) ومفكك شيفرة CW، ‏VFO B مع split، قدرة الإرسال، الوصول أيضًا من متصفح هاتف أو جهاز لوحي أو حاسوب دون تثبيت أي شيء (منذ 0.3.1)، حماية SWR (تحذير وقفل الإرسال)، أقصى زمن للإرسال، الأولوية لمن هو عند الجهاز، عملاء للاستماع فقط، أدوات تحكم الجهاز (NR، NB، Notch، ATT، المضخم الأولي preamp، AGC، الضاغط compressor، squelch، ALC)، النطاقات والخطوة والذاكرات، شاشة الطيف panadapter الخاصة بالجهاز (Icom عبر CI-V، وSDR عبر TCI)، كتم بطاقات الصوت في الخادم. على العميل: البرامج الرقمية (WSJT-X، JTDX، fldigi…) مع rigctld محلي وكابلات صوت افتراضية، مفتاح PTT بالقدم ومفتاح CW ميكانيكي على منفذ تسلسلي، مفاتيح CW بمنفذ USB وMIDI ‏(VBand، Vail) مع keyer من نوع iambic، سجل الاتصالات QSO مُرسَل عبر UDP إلى برامج السجل (GridTracker، JTAlert، Log4OM) وتصدير ADIF. على الخادم: عدة مستمعين في الوقت نفسه بينما يشغّل أحدهم الجهاز، وأجهزة Icom المتصلة بالشبكة (IC-7610، IC-9700، IC-705…) دون كابلات USB، مثل wfview (منذ 0.3.6). منذ 0.3.9: فك شيفرة CW بالشبكة العصبية DeepCW (حتى تحت مستوى الضوضاء، مع ضبط دقيق تلقائي)، شلال CW على نمط SkyRoof ‏(VE3NEA) مع التباين ولوحات الألوان، ذاكرة RAM أقل وعدم إهدار المعالج في البحث عن الموجّه (router). منذ 0.3.8: اتصال مشفّر (TLS) بوسطاء MQTT، ومفاتيح مؤقتة لكل جلسة وحد عام لمحاولات إدخال الرمز. منذ 0.3.7: تقليل الضوضاء بالشبكة العصبية (HamNoise) للصوت وCW، ‏VOX بزر بجوار PTT، ‏squelch صوتي، ملاحظات بين المشغّل والمستمعين، تسجيل الاتصالات QSO، اتصال IPv6 مباشر مع PCP، خادم بلا نوافذ (Raspberry Pi دون شاشة headless، خدمة systemd) ومحاكاة WinKeyer لبرامج السجل. منافذ تُفتح عبر UPnP ويُتحقق منها من الخارج، اتصال عكسي وصوت عبر UDP متى أمكن.

برنامج واحد لكلا الحاسوبين: **الخادم** (يتصل به جهاز الراديو) و**العميل** (المشغّل). تُختار الأدوار عند التشغيل الأول ويمكن تبديلها.

الإصدارات: Windows 10/11 ‏64 و32 بت وARM، ‏Windows 7 SP1 و8 و8.1 (‏64 و32 بت)، Linux ‏(Debian ومشتقاتها، Fedora، openSUSE، Arch، Slackware، Alpine، وAppImage للجميع)، Raspberry Pi ‏64 و32 بت، macOS ‏Apple Silicon وIntel.

## التنزيل

الملفات موجودة في صفحة **Releases**؛ في أعلى كل إصدار يوجد جدول «Download the version for your system» مع رابط مباشر لكل حزمة.

| التوزيعة | الملف المطلوب تنزيله | يحدّث نفسه | ملاحظات |
|---|---|---|---|
| **Windows 64 بت** | `IP-TRX-CTRL-…-win-x64-setup.exe` (المحمول: `…-win-x64-portatile.zip`) | نعم | Hamlib مضمّن؛ يعرض برنامج الإعداد أيضًا كابل الصوت الافتراضي VB-CABLE للبرامج الرقمية |
| **Windows 32 بت** | `IP-TRX-CTRL-…-win-x86-setup.exe` (المحمول: `…-win-x86-portatile.zip`) | نعم | Hamlib مضمّن |
| **Windows 7 SP1، 8، 8.1** (‏64 و32 بت) | `IP-TRX-CTRL-…-win7-x64-setup.exe` أو `…-win7-x86-setup.exe` (المحمول: `…-win7-x64-portatile.zip`، `…-win7-x86-portatile.zip`) | نعم | منذ 0.3.5، مع .NET 6 (آخر إصدار يعمل على إصدارات Windows هذه)؛ Hamlib مضمّن. حزم `-win-` تتطلب Windows 10 أو 11 |
| **Windows ARM** ‏(Snapdragon) | `IP-TRX-CTRL-…-win-arm64-setup.exe` (المحمول: `…-win-arm64-portatile.zip`) | نعم | Hamlib مضمّن (rigctld بمعمارية x64، يعمل بمحاكاة Windows 11) |
| **Debian، Ubuntu، Mint** ‏(x86_64) | `ip-trx-ctrl_…_amd64.deb` | لا، يُنبّه | `sudo apt install ./<file>.deb` يثبّت Hamlib أيضًا |
| **Fedora، openSUSE، RHEL** | `ip-trx-ctrl-….x86_64.rpm` (أو `.aarch64.rpm`، `.armv7hl.rpm`) | لا، يُنبّه | `sudo dnf install ./<file>.rpm` أو `sudo zypper install ./<file>.rpm`؛ يُنصح بـ Hamlib ‏(`hamlib`) |
| **Arch، Manjaro، EndeavourOS، Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst` (أو `-aarch64`) | لا، يُنبّه | `sudo pacman -U ./<file>.pkg.tar.zst` يثبّت Hamlib أيضًا |
| **Slackware** ‏(x86_64 وARM64) | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz` (أو `-aarch64-`) | لا، يُنبّه | بصلاحيات root ‏`installpkg <file>.txz` (للإصدارات اللاحقة: `upgradepkg`)؛ Hamlib من SlackBuilds |
| **أي Linux** ‏(x86_64 وARM64) | `IP-TRX-CTRL-…-x86_64.AppImage` (أو `-aarch64`) | نعم | ملف واحد: اجعله قابلًا للتنفيذ وشغّله؛ Hamlib وALSA من النظام |
| **Linux x86_64 محمول** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | نعم | فك الضغط وشغّل؛ Hamlib من مدير الحزم |
| **Linux i686** ‏(32 بت) | — | — | غير متاح: ‏.NET 8، الذي بُني عليه البرنامج، غير موجود لـ Linux بـ 32 بت على الحواسيب الشخصية |
| **Alpine Linux** ‏(musl، x86_64 وARM64) | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz` (أو `-linux-musl-arm64-`) | نعم | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi ‏(ARM)** | `ip-trx-ctrl_…_arm64.deb` ‏(Raspberry Pi OS ‏64 بت) أو `…_armhf.deb` ‏(32 بت) | لا، يُنبّه | `sudo apt install ./<file>.deb` يثبّت Hamlib أيضًا؛ للتحديثات التلقائية توجد النسخة المحمولة `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` أو `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | النسخة المحمولة نعم | Hamlib من SlackBuilds ‏(`hamlib`) |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`، `ip-trx-ctrl-….armv7hl.rpm` أو `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | النسخة المحمولة نعم | ARM بـ 32 بت؛ Hamlib من مدير الحزم |
| **FreeBSD amd64** | — | — | غير متاح: لا يوجد لـ .NET 8 إصدار رسمي لـ FreeBSD (فقط بُنى مجتمعية، غير مناسبة لبرنامج يتحكم بجهاز إرسال) |
| **macOS** | `…-osx-arm64.dmg` ‏(Apple Silicon) أو `…-osx-x64.dmg` ‏(Intel)؛ التطبيق فقط: `…-app.zip` | نعم، إذا كان التطبيق في Applications أو في مجلد آخر قابل للكتابة | Hamlib عبر `brew install hamlib`؛ عند التشغيل الأول انقر بالزر الأيمن على التطبيق › فتح |

### التثبيت عبر مدير حزم

**macOS — Homebrew** ‏(Apple Silicon وIntel، [ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)):

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget**: `winget install ic8tem.IP-TRX-CTRL` ‏(x64 وx86 وARM64)، بمجرد أن تقبل Microsoft الحزمة ([الطلب](https://github.com/microsoft/winget-pkgs/pull/494933)).

## التحديثات التلقائية

منذ **0.3.2** يحدّث البرنامج نفسه. عند بدء التشغيل ثم كل 6 ساعات يتحقق من أحدث إصدار منشور هنا على GitHub؛ إذا كان أحدث، ينزّل الحزمة الخاصة بالحاسوب، ويتحقق من حجمها وبصمة SHA-256 الخاصة بها ويعيد التشغيل بالإصدار الجديد. يفعل ذلك **فقط عندما لا تكون هناك جلسة جارية ولا يجري أي إرسال**: إذا كانت هناك جلسة مفتوحة، ينتظر الإصدار الجديد ويُثبَّت فور انتهائها. الخادم الذي يُترك قيد التشغيل يحدّث نفسه ويعيد تشغيل نفسه بنفسه، بنفس الإعدادات. لا تُمس الإعدادات والمفاتيح وعمليات الاقتران والسجلات.

هذه تحدّث نفسها: برنامج التثبيت لـ Windows وملف zip المحمول، وأرشيفات tar.gz المحمولة (Linux، Raspberry Pi، Alpine)، وAppImage، وIP-TRX-CTRL.app على Mac (عند نقله إلى Applications أو إلى مجلد آخر يستطيع المستخدم الكتابة فيه).

حزم مديري الحزم في النظام **لا** تحدّث نفسها: **.deb** ‏(Debian، Ubuntu، Mint، Raspberry Pi OS)، و**.rpm** ‏(Fedora، openSUSE)، و**Arch** و**Slackware**. تُثبَّت بواسطة root في `/opt` وتتبع مدير الحزم: يكتفي البرنامج بعرض إشعار الإصدار الجديد، وتثبّته أنت بنفس الأمر المستخدم في المرة الأولى. إذا أردت التحديثات التلقائية، استخدم AppImage أو tar.gz المحمول.

يمكن إيقافها من **الإعدادات › النافذة الرئيسية** (خانة «التحديثات التلقائية»): يبقى الإشعار، مع زر «حدّث الآن». الإصداران 0.3.0 و0.3.1 لا يحدّثان نفسيهما: ثبّت 0.3.2 يدويًا مرة واحدة، والإصدارات اللاحقة تصل وحدها. الإصدارات الجديدة من نفس البروتوكول تتواصل مع الأقدم؛ وإذا تغيّر البروتوكول يومًا ما، يتوافق الحاسوبان تلقائيًا عند أول تحقق (عند بدء التشغيل أو خلال 6 ساعات).

يمكنك أيضًا استخدام **المتصفح** دون تثبيت أي شيء (منذ 0.3.1): انظر [docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md).

## الأخطاء والسجلات

يكتب البرنامج الأخطاء في `errori.log` وسجل الاتصالات في `sessioni.log`، في مجلد البيانات:

- Windows: `%APPDATA%\IP-TRX-CTRL` ‏(Win+R، اكتب المسار واضغط Enter)
- Linux وRaspberry Pi: `~/.config/IP-TRX-CTRL`
- macOS: `~/.config/IP-TRX-CTRL`

من البرنامج: **الإعدادات › فتح مجلد البيانات**. للإبلاغ عن مشكلة افتح **Issue** وأرفق `errori.log` (و`sessioni.log` لمشاكل الاتصال). التفاصيل في `docs/Registri-e-risoluzione-problemi.md`.

الوثائق موجودة في مجلد `docs`. ملاحظات تراخيص مكونات الأطراف الثالثة موجودة في `THIRD-PARTY-NOTICES.txt` وفي نافذة «حول البرنامج والتراخيص».

الاستخدام المُعلَن: نشاط هواة الراديو.

## الإصدارات المتوافقة

يجب أن يكون للخادم والعميل إصدارات من نفس البروتوكول:

| الإصدارات | البروتوكول | متوافق مع |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | 0.1.x فقط |
| 0.2.0 – 0.2.8 | 2 | جميع 0.2.x (بعض الوظائف تتطلب إصدارًا أدنى على كلا الحاسوبين) |
| 0.3.0 – 0.3.9 | 3 | 0.3.x فقط (رقم من 10 خانات، رمز خادم ثابت، عدة عملاء على الخادم، أمان الإرسال، panadapter؛ منذ 0.3.1 الوصول عبر المتصفح؛ منذ 0.3.2 التحديثات التلقائية) |

التفاصيل والتحقق التلقائي: [docs/Versioni-compatibili.md](docs/Versioni-compatibili.md).

## ادعم المشروع

IP-TRX-CTRL مجاني. إذا وجدته مفيدًا وأردت دعم تطويره: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem).

## الترخيص

IP-TRX-CTRL برنامج حر، Copyright (C) 2026 Costantino Cerrotta IC8TEM، يُوزَّع بموجب **GNU Affero General Public License الإصدار 3 أو أي إصدار لاحق** (AGPL-3.0-or-later، الملف [`LICENSE`](LICENSE))، دون أي ضمان. إنها رخصة GPL 3 مع بند إضافي للبرامج المستخدمة عبر الشبكة: من يعدّل البرنامج ويتيح للآخرين استخدام نسخته عبر الشبكة (مثلًا صفحة «الوصول عبر المتصفح») يجب أن يقدّم لهم الشيفرة المصدرية أيضًا. منذ 0.3.6؛ تبقى الإصدارات حتى 0.3.5 بموجب GPL 3.0 أو أي إصدار لاحق. لا يزال بالإمكان استخدام شيفرة GPL 3 من مشاريع أخرى (مثلًا wfview)، لأنه يمكن الجمع بين الرخصتين. تراخيص مكونات الأطراف الثالثة موجودة في `THIRD-PARTY-NOTICES.txt`.
