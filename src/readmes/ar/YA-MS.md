<!-- src: 48edb74d944c -->
# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

يحسب **YA-MS**، مباشرة وكتوقّع، كفاءة زخات الشهب لاتصالات هواة الراديو عبر **meteor scatter** (‏50–432 MHz): أين تقع نقاط الإشعاع (radiants)، وأي النقاط الساخنة (hot spots) تُستخدم، ومتى يعمل المسار على أفضل وجه وكم من الإشارة يصل.
من إعداد Costantino Cerrotta IC8TEM. مجاني، لأنظمة Windows وLinux وRaspberry Pi وMac. الواجهة بـ 37 لغة (أُضيفت السلوفاكية في 27/11/2026)، والويكي والأدلة بـ 36 لغة.

![حساب التوقع: منظر السماء وخريطة المسار والنقاط الساخنة](docs/screenshots/readme/en-1.png)

## ماذا يفعل
- **حساب التوقع**: منظر السماء مع نقاط الإشعاع، خريطة المسار مع Hot A / Hot B، فص الهوائي، مناطق PREV وأفضل الاتجاهات؛ شريط ملخّص بالكفاءة في اللحظة المختارة (التاريخ والساعات من −12 إلى +36 h).
- **حساب الكفاءة** ساعة بساعة لكل زخة، مقارنةً بصيغة DH9GCD، مع الإعدادات الجاهزة *حذر* (الافتراضي) و*على طريقة DJ5HG*.
- **الهندسة وفقد المسار**: فقد المسار (McKinley، ITU-R P.843) وميزانية الوصلة بقيم حذرة.
- **البيانات المباشرة**: تدفق رادارات الشهب SKiYMET (Collm، Sodankylä) مع تقدير عند 50/144/432 MHz، رادار GRAVES، جمع إشارات (spots) الـ MS من DX cluster وReverse Beacon Network وPSKReporter (وأيضًا عبر MQTT)، الحركة المباشرة على خريطة.
- **الوثائق التقنية**: المصادر مع المقارنات، دليل الحسابات وشرح الكفاءة مع جميع المعادلات.

![حساب الكفاءة الساعية](docs/screenshots/readme/en-2.png)

![تدفق رادارات الشهب](docs/screenshots/readme/en-3.png)

## التثبيت
من صفحة **[Releases](https://github.com/ic8tem/YA-MS/releases/latest)**:
- **Windows**: `...-windows-x64-setup.exe` (32-bit: `...-windows-x86-setup.exe`، ARM/Snapdragon: `...-windows-arm64-setup.exe`) أو ملف zip المحمول؛
- **Linux**: `ya-ms_..._amd64.deb` أو `...-linux-x64.tar.gz`؛
- **Fedora, openSUSE**: `ya-ms-....x86_64.rpm` أو `.aarch64.rpm` / `.armv7hl.rpm` (`sudo dnf install` / `sudo zypper install`)؛
- **Arch, Manjaro, Arch Linux ARM**: `ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst` (`sudo pacman -U`)؛
- **Slackware64, Slackware ARM64**: `ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz` (`installpkg`)؛
- **AppImage**: `YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`؛
- **Flatpak** (Linux x86_64): `YA-MS-...-linux-x86_64.flatpak` (`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`؛ التحديث بتثبيت الحزمة الجديدة)؛
- **FreeBSD amd64** (تجريبي، غير مُختبَر): `YA-MS-...-freebsd-amd64-sperimentale.tar.gz` (انظر `LEGGIMI-FREEBSD.txt`)؛
- **Alpine Linux** (musl): `YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`؛
- **Raspberry Pi**: `ya-ms_..._arm64.deb` / `_armhf.deb` أو ملفات tar.gz بنسختي 64 و32 بت؛
- **Linux ARM** (مثل Slackware ARM64 ولوحات armv7l): `...-linux-arm64.tar.gz` أو `...-linux-armv7l.tar.gz`؛
- **Mac**: `...-mac-apple-silicon.dmg` أو `...-mac-intel.dmg` (أو app.zip). إذا منع macOS التشغيل الأول: إعدادات النظام > الخصوصية والأمان > **فتح على أي حال**. على macOS 11-13: حزم `...-mac-legacy-...` (.NET 8).
- **Mac مع Homebrew**: `brew tap ic8tem/tap`، `brew trust --cask ic8tem/tap/ya-ms`، `brew install --cask ic8tem/tap/ya-ms` (يُثبَّت في Applications/YA-MS)؛

تبقى البيانات في مجلد `data` بجوار البرنامج. التعليمات الكاملة في **[الويكي](https://github.com/ic8tem/YA-MS/wiki)** وفي `LEGGIMI.txt`.

منذ 1.8.0 يتحقق YA-MS بنفسه من GitHub بحثًا عن إصدار جديد ويُحدِّث بنقرة واحدة (زر **التحديثات** في الأسفل)، مع الحفاظ على مجلد `data`؛ وإذا كانت ملفات البرنامج ناقصة يعرض تنزيلها من جديد.

## المصدر الرئيسي
C. Cerrotta IC8TEM, G. Sartori IV3GTH, «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026 (الـ Meteor scatter: كيف تصل إلى كل أوروبا على VHF طوال العام دون إمكانات كبيرة). المصادر الأخرى مذكورة في البرنامج وفي الويكي.

## البناء
تُنتَج برامج التثبيت بواسطة GitHub Actions (`.github/workflows/build.yml`) كلما حُدِّث فرع `release` (الإصدار من ملف `VERSION`). محليًا: `dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`. يُعاد بناء الوثائق بجميع اللغات باستخدام `tools/build_documenti.sh`.

بيانات الرادار ملك لأصحابها (University of Leipzig / IAP Kühlungsborn، Sodankylä Geophysical Observatory).

## الترخيص
YA-MS مجاني لأي استخدام غير تجاري (شخصي، هواية الراديو، الدراسة والبحث، وكذلك من قِبل المدارس والجمعيات والهيئات العامة) بموجب PolyForm Noncommercial License 1.0.0 (الملف [LICENSE.md](LICENSE.md)؛ النص الإنجليزي هو المعتمد). لا يُسمح بالاستخدام التجاري دون إذن المؤلف. يُوزَّع دون أي ضمان. تبقى الإصدارات حتى 1.8.27 بموجب GNU GPL-3.0. الإشعار والأجزاء الخاصة بأطراف ثالثة: [NOTICE.md](NOTICE.md).

## ادعم المشروع
YA-MS مجاني. إذا وجدته مفيدًا، يمكنك أن تشتري لي قهوة على **[Ko-fi](https://ko-fi.com/ic8tem)**.
