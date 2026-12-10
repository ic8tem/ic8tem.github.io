<!-- src: 403c441b1598 -->
[Italiano](README.md) · **English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# YA-NEC

**محاكي هوائيات سلكية NEC-2** لأنظمة Windows وLinux وmacOS (C#، .NET 8، Avalonia).
من إعداد Costantino Cerrotta **IC8TEM**.

> *قصة هذا البرنامج ستكتبونها أنتم: بمشاريعكم وأفكاركم وبراعتكم واكتشافاتكم وقناعاتكم.*

المحرك ترجمة بلغة C# لـ **nec2c** (برنامج NEC-2 الخاص بمختبر Lawrence Livermore National Laboratory)، ويُتحقق منه في كل إصدار بالمقارنة مع nec2c وEZNEC. يفتح نماذج **NEC (.nec)** و**MMANA (.maa)** و**AutoEZ (.weq)** و**EZNEC (.ez)** و**K6STI YO/AO (.yag, .ant)** وصيغته الخاصة **.yanec**.

الميزات: الممانعة، نسبة الموجة الواقفة SWR، الكسب، مخططات الإشعاع ثنائية وثلاثية الأبعاد، المسح الترددي ومخطط سميث؛ تصحيح Leeson للأنابيب التلسكوبية (متدرجة القطر) كما في EZNEC؛ الأرضيات (مثالية، معامل الانعكاس، Sommerfeld، شبكة نصف قطرية)؛ المتغيرات والصيغ والمُحسِّن (optimizer)؛ أكثر من 40 حاسبة (ياغي DL6WU الطويلة، Quagi، LPDA، Moxon، hexbeam، ثنائيات القطب والياغي متعددة النطاقات، four-square، الهوائيات الرأسية، الأطباق ومغذياتها، حوامل العناصر وغير ذلك)؛ هوائيات الاستقبال وRDF؛ الضوضاء وG/T والتكديس (stacking)؛ مخطط الكابل المحوري وخطوط المواءمة والبالونات؛ التحقق من بيانات الإدخال. كل خيار حسابي وكل خانة اختيار مشروح في [الدليل](doc/Manuale_d_uso.pdf)، المتاح أيضًا داخل البرنامج (تبويب الدليل). المزيد في [الويكي](https://github.com/ic8tem/YA-NEC/wiki).

**اللغة:** الواجهة متاحة بـ 37 لغة (قائمة اللغة، أعلى اليمين)؛ وكذلك الويكي. الدليل باللغة الإيطالية.

## لقطات الشاشة

<table><tr><td width="50%" align="center"><a href="docs/screenshots/struttura-3d.png"><img src="docs/screenshots/struttura-3d.png" alt="البنية ثلاثية الأبعاد مع التيارات والفص"></a><br><sub>البنية ثلاثية الأبعاد مع التيارات والفص</sub></td><td width="50%" align="center"><a href="docs/screenshots/terreno-reale.png"><img src="docs/screenshots/terreno-reale.png" alt="التضاريس الحقيقية على نمط HFTA على مقطع DEM"></a><br><sub>التضاريس الحقيقية على نمط HFTA على مقطع DEM</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/ricezione-rdf.png"><img src="docs/screenshots/ricezione-rdf.png" alt="الاستقبال: RDF وDMF والضوضاء"></a><br><sub>الاستقبال: RDF وDMF والضوضاء</sub></td><td width="50%" align="center"><a href="docs/screenshots/tolleranze.png"><img src="docs/screenshots/tolleranze.png" alt="تفاوتات التصنيع (مونت كارلو)"></a><br><sub>تفاوتات التصنيع (مونت كارلو)</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/cavo-balun.png"><img src="docs/screenshots/cavo-balun.png" alt="الكابل والبالون: تيار النمط المشترك"></a><br><sub>الكابل والبالون: تيار النمط المشترك</sub></td><td width="50%" align="center"><a href="docs/screenshots/yagi-incrociate.png"><img src="docs/screenshots/yagi-incrociate.png" alt="هوائيات ياغي متقاطعة: RHCP وLHCP والنسبة المحورية"></a><br><sub>هوائيات ياغي متقاطعة: RHCP وLHCP والنسبة المحورية</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/vento.png"><img src="docs/screenshots/vento.png" alt="الحسابات الميكانيكية: الرياح (NTC 2018)"></a><br><sub>الحسابات الميكانيكية: الرياح (NTC 2018)</sub></td><td width="50%" align="center"><a href="docs/screenshots/divisori.png"><img src="docs/screenshots/divisori.png" alt="مقسمات القدرة وخطوط الطور"></a><br><sub>مقسمات القدرة وخطوط الطور</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/carichi-hf.png"><img src="docs/screenshots/carichi-hf.png" alt="أحمال HF: المصائد (traps) والملفات"></a><br><sub>أحمال HF: المصائد (traps) والملفات</sub></td><td width="50%" align="center"><a href="docs/screenshots/smith.png"><img src="docs/screenshots/smith.png" alt="مخطط سميث"></a><br><sub>مخطط سميث</sub></td></tr></table>

## الجديد في 1.7

- **حاسبات جديدة**: ياغي HF من 2-3 عناصر مع دليل للضبط، ياغي ثنائية النطاق متداخلة، هوائي رأسي متعدد النطاقات بالمصائد، L / T مقلوب لنطاق 160 m، half-sloper على البرج، ثنائي قطب عريض النطاق، ثنائي قطب متعدد النطاقات بالمرحلات، التحميل الخطي، سلك رنان على التوافقيات، مواءمة gamma match ومواءمة stub مع مخطط سميث.
- **Quad متعدد النطاقات** مع خطوط النطاقات غير المغذاة وخطوط فك الاقتران؛ **حلقة مغناطيسية** مستطيلة، بلفات على التوازي، بمحول وبشبكة L؛ **هوائيات سلكية** مع مادة السلك وFT-82-43.
- **التكديس (Stack)** مع المساحة الفعالة؛ **SWR** مع بيان الجانب الذي تقع فيه R؛ **التضاريس الحقيقية** مع زوايا الإقلاع نحو محدد موقع (locator)؛ الكفاءة في الحاسبات التي تتضمن ملفات ومصائد؛ تبويب **نصائح** جديد.
- **1.7.1**: ارتفاعات قابلة للنقر في البنية ثلاثية الأبعاد؛ في مخططات الإشعاع تتغير المسافة بين هوائيات التكديس مباشرة.
- **1.7.2 (الأمان)**: التحديث التلقائي يثبّت فقط الحزم الموقّعة من YA-NEC؛ الملفات المُعدّة عمدًا لم تعد تغلق البرنامج.

الجديد في الإصدارات السابقة (من 1.1 إلى 1.6) موجود في [ملاحظات الإصدار](https://github.com/ic8tem/YA-NEC/releases)، وفي [الويكي](https://github.com/ic8tem/YA-NEC/wiki) وفي الدليل.

## التنزيل

من صفحة **[Releases](https://github.com/ic8tem/YA-NEC/releases)** نزّل ملف zip الخاص بمنصتك، وفك ضغطه في **مجلد قابل للكتابة** (مثلًا `C:\YA-NEC` أو `~/YA-NEC`) وشغّل `YA-NEC.exe` (في Linux وmacOS: `YA-NEC`). لا حاجة لتثبيت .NET. تبقى الإعدادات والبيانات في مجلد `data` بجوار البرنامج: لا AppData ولا سجل النظام (registry).

| النظام | الحزمة |
|---|---|
| Windows 10/11 64-bit | `YA-NEC-<version>-windows-x64-portatile.zip` |
| Windows 10/11 32-bit | `YA-NEC-<version>-windows-x86-portatile.zip` |
| Windows on ARM (Snapdragon) | `YA-NEC-<version>-windows-arm64-portatile.zip` |
| Windows 7 SP1, 8, 8.1 (.NET 6) | `YA-NEC-<version>-windows7-x64-portatile.zip`، `-windows7-x86-portatile.zip` (يلزم التحديثان KB2533623 وKB2999226) |
| Linux x86_64 | `YA-NEC-<version>-linux-x64.tar.gz` |
| Linux ARM64 (Raspberry Pi OS 64-bit، وأنظمة aarch64 الأخرى) | `YA-NEC-<version>-linux-arm64.tar.gz` |
| Linux ARM 32-bit (Raspberry Pi OS 32-bit، armv7l) | `YA-NEC-<version>-linux-armv7l.tar.gz` |
| Alpine وأنظمة Linux الأخرى المبنية على musl | `YA-NEC-<version>-alpine-x64.tar.gz`، `-alpine-arm64.tar.gz` |
| macOS Apple Silicon (M1-M4) | `YA-NEC-<version>-mac-apple-silicon-app.zip` |
| macOS Intel | `YA-NEC-<version>-mac-intel-app.zip` |

يأتي كل ملف zip مع مجموع التحقق `.sha256` الخاص به.

- **Linux**: بعد فك الضغط، نفّذ `chmod +x YA-NEC` عند الحاجة؛ يلزم `libfontconfig1` و`libicu` (موجودان مسبقًا في توزيعات سطح المكتب).
- **macOS**: البرنامج غير موقّع من Apple. بعد فك الضغط، في الطرفية (Terminal): `xattr -dr com.apple.quarantine ~/YA-NEC` (المجلد المستخرج)، ثم `~/YA-NEC/YA-NEC`.

## التحديث التلقائي

يتحقق البرنامج بعد 10 ثوانٍ من بدء التشغيل ثم كل 3 دقائق من وجود إصدار جديد هنا. إن وُجد، ينزّله ويتحقق من مجموع SHA-256 الخاص به، ومنذ 1.7.2 من **توقيع YA-NEC** (ECDSA P-256): بدون توقيع، أو بتوقيع خاطئ، لا يُثبَّت شيء. يبدأ الإصدار الجديد عند إعادة التشغيل، التي يقوم بها البرنامج بنفسه مع إعادة فتح النموذج؛ ويُحتفظ بالإصدار السابق في `data/aggiornamenti/precedente-<version>`، ولا تُمس الإعدادات والنماذج. يمكن إيقافه من **الإعدادات > التحديث**.

**استثناء: حزم Debian/Ubuntu (.deb) وFedora/openSUSE (.rpm).** عند توفرها، ستُثبَّت في مجلدات النظام بصلاحيات المسؤول، لذا لا يستطيع البرنامج (ولا يجب عليه) تعديل نفسه: ستُحدَّث عبر مدير الحزم. في هذه الحزم يكون التحديث التلقائي متوقفًا، وتذكر الإعدادات ذلك.

## البناء من الشيفرة المصدرية

يلزم .NET 8 SDK. في Windows: `compila.bat` (البرنامج في `build\win-x64`)، و`compila.bat /distribuzione` للنسخة المستقلة (self-contained)، و`compila_win7.bat` لـ Windows 7. في Linux وmacOS: `./compila.sh`. التفاصيل في [LEGGIMI.txt](LEGGIMI.txt) (بالإيطالية).

## الشكر والترخيص

**GPL-3.0-or-later** ([LICENSE](LICENSE)، [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt))، مثل nec2c وxnec2c اللذين اشتُق منهما المحرك. يوجد YA-NEC بفضل عمل زملاء من هواة الراديو والباحثين: القائمة الكاملة في [CREDITI.txt](CREDITI.txt) وفي تبويب **الشكر**. شكرًا لـ Luis IV3PRK على المنشورات المجانية في موقعه. الاسم "YA-NEC" والشعار وتوقيع IC8TEM غير مرخّصة للاستخدام التجاري، ويجب توزيع النسخ المعدّلة باسم آخر: الشروط الإضافية (القسم 7 من GPL) في [TERMINI-AGGIUNTIVI.txt](TERMINI-AGGIUNTIVI.txt).

## جهات الاتصال

ic8tem@gmail.com · [QRZ](https://www.qrz.com/db/ic8tem) · [مجموعة Facebook](https://www.facebook.com/groups/1675310160982493) · التبرعات: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)
