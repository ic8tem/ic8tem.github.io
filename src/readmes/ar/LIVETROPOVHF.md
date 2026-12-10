<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**الانتشار التروبوسفيري على VHF/UHF مباشرةً لهواة الراديو — من إعداد IC8TEM**

يجمع LIVETROPOVHF على خريطة واحدة توقّع التروبو (tropo) وما يحدث فعلًا على الهواء من 144 MHz فما فوق.

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## ماذا يفعل
- **التوقع** – خرائط التروبو لـ Hepburn وF5LEN، مدموجة على مستوى العالم؛ خطوط تساوي الضغط (isobars)، وخطوط تساوي الحرارة عند 850 hPa والانقلاب الحراري (Open-Meteo).
- **مباشر** – إشارات (spots) من DX clusters ‏(ON0DXK، DXMAPS مع RBN skimmer، S50CLX)، وRBN وDM4X، وPSKReporter ‏(MQTT)، وما تفكّه أنت من WSJT-X / JTDX / MSHV ‏(UDP)، واتصالات QSO مستنتجة من RR73/73.
- **بيانات نظيفة** – 144 MHz فما فوق فقط (مع الإبقاء على GRAVES 143.050)؛ تُستبعد إشارات meteor scatter وEME وQO-100 والمستمعين الزائفين؛ المسارات التي تتجاوز 1000 km تُحتجز حتى تتأكد.
- **محددات الموقع (Locators)** – دائمًا من 6 أحرف: CALL3.TXT، إدخالات يدوية، ملفات متعددة الطبقات، تصحيحات تلقائية من DM4X/RBN، تحديثات MMMonVHF وG7VRD كمصدر أخير.
- **توقّع خاص (تجريبي، 1.2.0)** – خريطة الكسب محسوبة من المقاطع الرأسية لـ GFS ‏(Bean & Dutton، Kerr)، توقّع الإشارة بين محطتين فوق تضاريس Copernicus GLO-30 ‏(SRTM1 قبل 1.3.2) (الحيود، التبعثر التروبوسفيري troposcatter، القنوات ducts، ضوضاء ITU-R P.372)، خطوط كفاف الكسب الاختيارية، خطوط تساوي الضغط وخطوط الانقلاب. متاح أيضًا في نسخة Windows 7 منذ 1.2.3.
- **التبويبات (خمس مجموعات)** – الخريطة؛ التوقعات (الخاص β، Hepburn، F5LEN)؛ GRAVES؛ البيانات والمصادر؛ الأدلة. القائمة الأقدم: الخريطة، Hepburn، F5LEN، التوقع (تجريبي)، GRAVES، التقارير المشبوهة (ذاتية التعلم)، جمع البيانات، ثلاثة أدلة تقنية مع المصادر.
- **محمول** – كل شيء بجوار البرنامج (LIVETROPOVHF.ini، LIVETROPOVHF.db، Dati\\): لا سجل نظام (registry)، ولا AppData. الواجهة بـ 36 لغة.

## التنزيل
احصل على أحدث إصدار من **[Releases](../../releases/latest)**:
- **Windows 10/11**: `LIVETROPOVHF-…-windows-x64-setup.exe` (يُثبَّت في `C:\LIVETROPOVHF`، دون صلاحيات المسؤول) أو ملف zip المحمول؛ وتوجد أيضًا نسختا x86 وARM64.
- **Windows 7 SP1 / 8.1**: `LIVETROPOVHF-…-windows7-x64-setup.exe` (أو x86، أو ملف zip المحمول): نسخة أصلية مبنية على .NET Framework 4.8.
- **Linux**: `.deb`، `.rpm`، Arch `.pkg.tar.zst`، Slackware `.txz`، `AppImage`، `tar.gz`؛ **Raspberry Pi** ‏64/32 بت؛ **Alpine**.
- **Mac**: `.dmg` لـ Apple Silicon أو Intel.

للبناء من الشيفرة المصدرية على Windows: انقر نقرًا مزدوجًا على `build-win64.bat` (يثبّت .NET 10 SDK محليًا إذا كان مفقودًا).

## Windows 7 SP1 / 8.1
تستخدم نسخة Windows القياسية .NET 10، الذي لا يعمل على Windows 7 (*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*)؛ كما أن حزم .NET 6 في الإصدار 1.0.1 لم تكن تعمل على كل أنظمة Windows 7.
- منذ **1.0.2** فإن حزم **`-windows7-x64`** و**`-windows7-x86`** (برنامج الإعداد أو ملف zip المحمول) هي برنامج مستقل مكتوب لـ **.NET Framework 4.8** بنافذة WinForms (المجلد `Win7` في الشيفرة المصدرية). المحرك والخريطة وعرض GRAVES هي نفس شيفرة النسخة القياسية؛ أما النافذة والرسم (GDI+) فأُعيدت كتابتهما. نفس التبويبات، ونفس اللغات الـ 36.
- يحتاج إلى **Microsoft .NET Framework 4.8** (مضمّن في Windows 10/11، وتنزيل مجاني لـ Windows 7 SP1 و8.1): يتحقق برنامج الإعداد ويفتح صفحة التنزيل من Microsoft إذا كان مفقودًا.
- غير متوفر على Windows 7: قراءة محاور الخريطة بالتعرف الضوئي OCR ومنصة المعايرة اليدوية (لمناطق Hepburn وF5LEN امتدادات مضبوطة من المصنع، لذا عمليًا لا شيء يتغير).
- إذا كنت قد ثبّت 1.0.0 أو 1.0.1 على Windows 7، نزّل برنامج إعداد `windows7` يدويًا وثبّته فوق القديم. تُحفظ الإعدادات والبيانات؛ ومن ثم تصبح التحديثات تلقائية. التفاصيل: [الويكي – Windows 7 e 8.1](../../wiki/Windows-7-e-8.1).

## التحديثات التلقائية
كل 30 دقيقة يتحقق البرنامج من أحدث إصدار (Release)، وإذا كان أحدث، ينزّل الحزمة المحمولة لمنصته ويستبدل ملفاته بصمت؛ يبدأ الإصدار الجديد عند التشغيل التالي. لا تُمس أبدًا الإعدادات والأرشيف و`Dati\` و`CALL3.TXT`.

## الوثائق
- [الويكي](../../wiki) – بداية سريعة، معايير الاستبعاد، ألوان الخريطة.
- [CHANGELOG.md](CHANGELOG.md) – سجل الإصدارات.
- في البرنامج: التبويبات *Funzionamento*، *Costruzione della mappa*، *Come si forma la tropo* (بالإيطالية، قابلة للتصدير إلى Word).

## الشكر والمصادر
خرائط التروبو: W. R. Hepburn ‏(DX Info Centre)، F5LEN. الطقس: NOAA GFS ‏(NOMADS) وOpen-Meteo؛ المناخ الراديوي من ECMWF ERA5 عبر Open-Meteo ‏(Copernicus Climate Change Service، CC BY 4.0). التضاريس: Copernicus DEM GLO-30 ‏(© DLR e.V. 2010–2014 و© Airbus Defence and Space GmbH 2014–2018، مقدَّمة في إطار COPERNICUS من الاتحاد الأوروبي وESA). نماذج الانتشار: NTIA/ITS Irregular Terrain Model (عمل لحكومة الولايات المتحدة)، ITU-R P.452، P.617، P.453، NBS TN101. السواحل: Natural Earth. الإشارات: DX clusters، Reverse Beacon Network، DM4X، PSKReporter. قاعدة بيانات النداءات: CALL3.TXT / MMMonVHF، واجهة G7VRD لمحددات الموقع. بيانات GRAVES: ‏PE1ITR ومشروع YA-MS.

شكرًا لـ **I5MZY Massimo Zannoni** على الاختبار على Windows 7 وWindows 8.

## الترخيص
LIVETROPOVHF برنامج حر بموجب **GNU General Public License v3.0** ([LICENSE](LICENSE)): يمكنك استخدامه ودراسته ومشاركته وتعديله؛ النسخ المعدّلة التي توزّعها يجب أن تبقى تحت GPL-3.0 مع شيفرتها المصدرية. دون أي ضمان.

مكونات الأطراف الثالثة (جميعها متوافقة مع GPL-3.0): Avalonia ‏(MIT)، MQTTnet ‏(MIT)، Microsoft.Data.Sqlite وSystem.Text.Json ‏(MIT)، SQLite (ملكية عامة)، منفذ ITM من شيفرة NTIA/ITS (عمل لحكومة الولايات المتحدة). تُنزَّل البيانات أثناء التشغيل من مزوديها ولا يُعاد توزيعها هنا (بيانات ITU-R، وCopernicus DEM، وGFS، وERA5، والخرائط وشبكات الإشارات تحتفظ بشروطها الخاصة).

---
*برنامج لاستخدام هواة الراديو. التوقعات مؤشرات، وليست ضمانات.*
