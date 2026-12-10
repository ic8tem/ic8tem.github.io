<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – تحليل أنماط انتشار VHF التي تشمل الطبقة E: الطبقة E المتقطعة sporadic-E (بما فيها متعددة القفزات والعابرة للقارات)، وFAI، والـ meteor scatter (مع برنامج YA-MS مدمجًا) والشفق الراديوي (aurora).
من إعداد Costantino Cerrotta IC8TEM. ‏.NET 8 + Avalonia، بنفس مظهر YA-MS.
لا بيانات في AppData: كل شيء يبقى في مجلد `data` بجوار البرنامج.

## التوزيعات والتحديثات

| النظام | الحزمة (صفحة Releases) | التحديث التلقائي |
|---|---|---|
| Windows 10 و11: ‏64 بت، 32 بت، ARM64 (Snapdragon) | `-win-x64-setup.exe`، `-win-x86-`، `-win-arm64-` أو ملفات zip المحمولة | نعم |
| Windows 7 SP1 و8 و8.1 (‏64 و32 بت، .NET 6) | `-win7-x64-setup.exe`، `-win7-x86-` أو ملفات zip المحمولة `-win7-...` | نعم |
| Mac Apple Silicon وIntel | `-osx-arm64.dmg`، `-osx-x64.dmg` أو `-app.zip` | نعم |
| أي Linux بمعمارية x86_64 وaarch64 | `.AppImage` أو `-linux-x64-portatile.tar.gz`، `-linux-arm64-portatile.tar.gz` | نعم |
| Raspberry Pi OS ‏64 و32 بت، Linux armv7l | `-linux-arm64-`، `-linux-arm-`، `-linux-armv7l-portatile.tar.gz` | نعم |
| Alpine Linux (musl) ‏x86_64 وaarch64 | `-alpine-x64-portatile.tar.gz`، `-alpine-arm64-portatile.tar.gz` | نعم |
| Debian، Ubuntu، Mint، Raspberry Pi OS | `_amd64.deb`، `_arm64.deb`، `_armhf.deb` | **لا**: ثبّت ملف `.deb` الجديد |
| Fedora، openSUSE | `.x86_64.rpm`، `.aarch64.rpm`، `.armv7hl.rpm` | **لا**: ثبّت ملف `.rpm` الجديد |
| Arch، Manjaro، EndeavourOS، Arch Linux ARM | `-x86_64.pkg.tar.zst`، `-aarch64.pkg.tar.zst` | **لا**: ثبّت الحزمة الجديدة |
| Slackware ‏x86_64 وARM64 | `-x86_64-1_ic8tem.txz`، `-aarch64-1_ic8tem.txz` | **لا**: `upgradepkg` مع الحزمة الجديدة |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**تجريبي، غير مُختبَر**) | نعم، إذا اشتغل البرنامج |

تعمل التحديثات التلقائية الصامتة مع كل الحزم **باستثناء حزم مديري الحزم في النظام** (`.deb`، `.rpm`، Arch، Slackware): هناك يعلن البرنامج عن الإصدار الجديد، الذي تثبّته بالحزمة الجديدة كما في المرة الأولى.
لا توجد إصدارات لـ Linux i686 (حواسيب 32 بت) وOpenBSD، لأن .NET غير موجود لهذه الأنظمة.

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| التبويب | المحتوى |
|---|---|
| SPORADIC-E | خريطة سمتية (قفزة واحدة أو أقصى مسافة) أو خريطة مستطيلة، إشارات (spots) مع القفزات الأولى لكلتا المحطتين، سحب Es على مربعات Maidenhead، جدول القفزات لـ IK3XTV، قاعدة 144 MHz |
| BENCHMARK Es | سجل ADIF كامل (ولو لمحطات أخرى): الاتصالات QSO حسب اليوم والساعة، مسافة القفز (skip) حسب القطاع، foEs، فحص تعدد القفزات، حركة السحب |
| أجهزة السبر الأيونوسفيري (IONOSONDES) | foEs وfoF2 وMUF(D) مباشرة من أجهزة السبر الأيونوسفيري GIRO (كل 15 دقيقة)، مخطط 24 ساعة، MUF الطبقة sporadic-E عند 1000-2400 km مع النطاقات التي تنفتح، مقارنة مع foEs المستنتج من الإشارات |
| سحب Es عبر الزمن | سحب Es خطوة بخطوة (5-15 دقيقة) على خلايا 1-4°، الحد الأدنى لـ foEs وNmE بطريقة Chartier 2022، من إشارات الجلسة أو سجل ADIF أو إشارات CSV |
| سلاسل القفزات المتعددة على 50 MHz | داخل SPORADIC-E، مؤشرات القفزات المتعددة: قفزة قصيرة أولى وأخيرة مع MUF حول 50 MHz وقفزات مركزية (شروط IC8TEM)، سلاسل من موقعك QTH، ممرات في كل أنحاء العالم و«ابحث عن السحابة» (فقط حيث توجد محطات)، إسقاط إشارتك الخاصة (نقاط وردية)، تنبيه في الأعلى، تحقق في BENCHMARK على 50 MHz مع إشارات CSV؛ قفزة مزدوجة متساوية حتى نحو 4700 km (قفزات «2 =»، ITU-R P.534-6) |
| FAI | مسار التبعثر لنقاط التبعثر لزوج من المحطات ومنحنيات تساوي الانعكاس (IGRF-14) |
| METEOR SCATTER | برنامج YA-MS الكامل (أحدث إصدار) |
| الشفق (AURORA) | البيضاوي OVATION، مؤشر Kp، الرياح الشمسية (NOAA SWPC)، مسار التبعثر الشفقي وتساوي الانعكاس، إشارات <AU>/<AUR> مع الحساب |
| جمع البيانات | 3 جلسات telnet (cluster من اختيارك، RBN، كلستر DM4X مع PSKReporter)، PSKReporter MQTT، WSJT-X UDP، الإشارات المجمّعة، أرشيف CALL3 |
| الإعدادات | خيارات عامة (المحطة، اللغة، الألوان، الخط، القارة، الوقت، التحديثات) وفرز الإشارات بين التبويبات، مع المرشحات واختبار في سطر واحد |
| سجل ADIF | المربعات المُتصل بها والمؤكدة، نطاقًا بنطاق من 28 MHz فما فوق |
| المصادر | المصادر التي يستشهد بها البرنامج |
| ملخص خيارات الحساب / دليل المستخدم / التقرير التقني | الصيغ وخيارات الحساب، دليل مستخدم مفصّل، تقرير تقني عن الخيارات (قابل للتصدير إلى Word) |
| جدول القفزات | كم قفزة يلزم على 50 MHz من 500 إلى 12000 km (بخطوات 100 km)، مع foEs لكل قفزة والمصادر (قابل للتصدير إلى Word) |

المصادر الرئيسية: G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011);
https://qsl.net/ic8fax/page4.html؛ جدول قفزات Es من إعداد F. Egano IK3XTV.

## البناء
تُنتَج برامج التثبيت بواسطة GitHub Actions (`.github/workflows/build.yml`) عند كل تحديث لفرع `release`
(الإصدار من ملف `VERSION`). عند كل push إلى `main`: بناء تحققي على Linux، والسجل في فرع `ci-log`
ولقطات شاشة التبويبات في فرع `ci-screenshots`.
محليًا: `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`؛ حزم Linux باستخدام `installer/make-deb.sh`، `make-rpm.sh`، `make-arch.sh`، `make-txz.sh`، `make-appimage.sh`.
مستندات Word: `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`.

## شكر
على تطوير الطبقة sporadic-E على 50 MHz: ‏Johan IW2DNI وFabio IZ7NLJ.

## الترخيص
E-LAYER ANALYZER برنامج حر: يمكنك إعادة توزيعه وتعديله وفق شروط رخصة GNU General Public License الإصدار 3 ([COPYING](COPYING))، نفس رخصة YA-MS الذي يتضمنه البرنامج. يُوزَّع دون أي ضمان. تبقى بيانات المصادر الخارجية ملكًا للجهات المعنية، وفق شروطها الخاصة (مثلًا بيانات أجهزة السبر GIRO، ‏CC BY-NC-SA 4.0، للاستخدام غير التجاري فقط)؛ القائمة في تبويب المصادر.

### التحقق من الترخيص (23/11/2026)
- **الشيفرة**: GNU GPL-3.0؛ الملف `COPYING` هو النص الرسمي غير المعدّل لـ Free Software Foundation، ويتعرّف GitHub على الرخصة.
- **المكتبات المضمّنة**: Avalonia 11.2.3 (MIT)، خط Inter ‏(SIL Open Font License 1.1)، بيئة تشغيل .NET ‏(MIT): جميعها متوافقة مع GPL-3.0.
- **البيانات المضمّنة في الحزمة**: معاملات IGRF-14 ‏(IAGA، توزعها NOAA NCEI كمواد حكومية غير خاضعة لحقوق النشر)؛ ملف JTDX `call3.txt` (أرشيف نداء → محدد موقع، المصدر [21]).
- **البيانات المنزّلة أثناء تشغيل البرنامج** (غير مضمّنة في الحزمة): Natural Earth (ملكية عامة)؛ NOAA SWPC (بيانات حكومة الولايات المتحدة، ملكية عامة)؛ أجهزة السبر GIRO ‏(CC BY-NC-SA 4.0، للاستخدام غير التجاري فقط)؛ APRS-IS للقراءة فقط، دون كلمة مرور ودون إرسال حزم؛ إشارات DX cluster العامة وRBN وPSKReporter. يبقى أرشيف الإشارات على حاسوب المستخدم.

## ادعم المشروع
E-LAYER ANALYZER مجاني. إذا وجدته مفيدًا يمكنك أن تشتري لي قهوة على **[Ko-fi](https://ko-fi.com/ic8tem)**.
