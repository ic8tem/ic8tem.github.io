[English](Home) · [Italiano](Home-it) · [Deutsch](Home-de) · [Nederlands](Home-nl) · [Français](Home-fr) · [Español](Home-es) · [Português](Home-pt) · [Português (Brasil)](Home-pt-br) · [Dansk](Home-da) · [Norsk](Home-nb) · [Svenska](Home-sv) · [Íslenska](Home-is) · [Eesti](Home-et) · [Lietuvių](Home-lt) · [Latviešu](Home-lv) · [Polski](Home-pl) · [Čeština](Home-cs) · [Magyar](Home-hu) · [Română](Home-ro) · [Ελληνικά](Home-el) · [Русский](Home-ru) · [Українська](Home-uk) · [Türkçe](Home-tr) · [Afrikaans](Home-af) · **العربية** · [עברית](Home-he) · [اردو](Home-ur) · [हिन्दी](Home-hi) · [বাংলা](Home-bn) · [ไทย](Home-th) · [Bahasa Indonesia](Home-id) · [Tagalog](Home-tl) · [日本語](Home-ja) · [한국어](Home-ko) · [中文](Home-zh) · [中文 (繁體)](Home-zh-tw)

# YA-MS – تنبؤات التشتت النيزكي وكفاءة الزخات مباشرةً

*إعداد Costantino Cerrotta IC8TEM*

**YA-MS** برنامج مجاني لهواة الراديو الذين يعملون بـ**التشتت النيزكي (MS) على 50 و70 و144 و222 و432 MHz**. يحسب البرنامج، للمسار الحقيقي بين محدد موقعك ومحدد موقع المحطة المقابلة (DX)، ساعةً بساعة مقدار ما تفيد به كل زخة شهب نشطة هذا المسار (**كفاءتها**)، ومن أي جانب من المسار تأتي الانعكاسات (**Hot A / Hot B**)، وإلى أين يجب توجيه الهوائي، إضافة إلى تنبؤ تجريبي بعدد الانعكاسات في الساعة مستمد من **رادار نيزكي يعمل مباشرةً** (Collm، ألمانيا). يعمل على **Windows وLinux، Raspberry Pi وmacOS** (.NET 8 + Avalonia)، بواجهة متاحة بـ36 لغة.

المصدر الرئيسي هو مقال **C. Cerrotta IC8TEM وG. Sartori IV3GTH**، *"METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese"* (Radio Rivista 12/2026, 1/2027). كل صيغة وكل معطى في البرنامج يذكر مصدره؛ انظر [المصادر](Sources-ar).

<table><tr>
<td width="33%" align="center"><a href="https://raw.githubusercontent.com/ic8tem/YA-MS/main/docs/screenshots/en-2_1.png"><img src="https://raw.githubusercontent.com/ic8tem/YA-MS/main/docs/screenshots/en-2_1.png" alt="القبة السماوية"></a><br><sub>القبة السماوية</sub></td>
<td width="33%" align="center"><a href="https://raw.githubusercontent.com/ic8tem/YA-MS/main/docs/screenshots/en-2_3.png"><img src="https://raw.githubusercontent.com/ic8tem/YA-MS/main/docs/screenshots/en-2_3.png" alt="حساب الكفاءة"></a><br><sub>حساب الكفاءة</sub></td>
<td width="33%" align="center"><a href="https://raw.githubusercontent.com/ic8tem/YA-MS/main/docs/screenshots/en-1_3.png"><img src="https://raw.githubusercontent.com/ic8tem/YA-MS/main/docs/screenshots/en-1_3.png" alt="رادار GRAVES"></a><br><sub>رادار GRAVES</sub></td>
</tr></table>

**▶ [فيديو تعريفي](Video-ar)**

## لمن هذا البرنامج

- للمشغّلين الذين يريدون معرفة **متى** يكون مسار التشتت النيزكي مفتوحاً و**إلى أين** يوجّهون الهوائي، بما يتجاوز العبارة العامة "ذروة الزخة الليلة".
- للمحطات التي تعمل على **مسارات طويلة في 144 و432 MHz**، حيث يحدد موضع نقطة الإشعاع ما إذا كانت الزخة مفيدة أم عديمة الجدوى.
- لكل من يريد **التحقق من الأرقام**: دليل الحسابات والشرح المدمج في البرنامج يعرضان كل خطوة مع أصلها: مصدر منشور، أو تحقق أُجري على البرنامج، أو اختيار خاص بالبرنامج.

## علامات التبويب

منذ الإصدار 1.6 أصبحت لعلامات التبويب الرئيسية **علامات تبويب فرعية** (صف أخف تحت الصف الرئيسي). عند بدء التشغيل تعرض شاشة ترحيب لمدة 5 ثوانٍ زخة البرشاويات فوق تلسكوب VLT التابع لـ ESO (صورة ESO/S. Guisard، CC BY 4.0).

| علامة التبويب | علامة التبويب الفرعية | ما تعرضه |
|---|---|---|
| **مباشر وبيانات الوقت الفعلي** | [الحركة مباشرةً](Live-Traffic-ar) | خريطة سمتية لكل حركة MS المجمَّعة، مع سحابة الآثار الأرجح لكل اتصال، وألوان النطاقات، ووميض عندما يردّ عليك مراسل |
| | [تدفق الرادار](Radar-Flux-ar) | أعداد الشهب الساعية وارتفاعات الآثار المقروءة من رادار SKiYMET في Collm، وصورة Sodankylä، والتقدير عند نطاقك |
| | [رادار GRAVES](GRAVES-Radar-ar) | مسار التشتت الأمامي GRAVES → أنت: المنطقة المفيدة في الحزمة، القطاع والخطوة، المرور التالي للحزمة، وكيفية الاستماع |
| | [جمع البيانات](Data-Collection-ar) | ثلاثة تدفقات cluster عبر telnet (DX cluster وRBN وDM4X/PSKReporter) ومرشِّح بلاغات MS |
| **الحساب التنبؤي** | [الحساب التنبؤي](Sky-View-ar) | خريطة مسقط أفقي للمسار مع Hot A / Hot B، وفص الهوائي، ومناطق PREV، وانجراف الزخات؛ قائمة الزخات؛ قبة سماوية صغيرة مع نقاط الإشعاع واتجاهات الهوائي المناسبة؛ مقطع كما يُرى من الهوائي |
| | [الهندسة والتوهين](Geometry-and-Path-Loss-ar) | المسافة، نقطة المنتصف، زاوية الارتفاع، Hot A / Hot B، حدود المنطقة المشتركة، توهين المسار 28–432 MHz، ميزانية الوصلة، الهوائي |
| | [حساب الكفاءة](Efficiency-Calculation-ar) | بطاقات الملخص، الكفاءة الساعية لكل زخة مع الجانب A/B، مؤشر المسار، المقارنة مع DH9GCD، الرسم البياني |
| | [تنبؤات تجريبية](Experimental-Forecasts-ar) | تدفق Collm محوَّلاً إلى 144 MHz (أو أي تردد) بقاعدة λ^k ومعامل المحطة K، تنبؤ لـ 24 ساعة، مقارنة مع RMOB |
| [الزخات مباشرةً](Live-Showers-ar) | – | معدل ZHR المقيس من Global Meteor Network وخرائط نقاط الإشعاع من CMOR |
| [الزخات](Showers-ar) | – | فهرس IMO مع الذروة التالية (تاريخ ووقت IMO أو محسوبان) |
| [خريطة المربعات](Grid-Square-Map-ar) | – | مربعات Maidenhead التي تم الاتصال بها والمؤكدة من ملف ADIF، علامة تبويب لكل نطاق |
| **وثائق تقنية** | [المصادر](Sources-ar) | جميع المصادر؛ الرئيسي منها مقال Cerrotta–Sartori |
| | [خريطة الرادارات الأوروبية](European-Radar-Map-ar) | مواقع Collm وSodankylä وGRAVES وCMOR بالنسبة إلى محطتك |
| | [شرح حساب الكفاءة](Efficiency-Explanation-ar) | وثيقة تشرح خطوة بخطوة كيف تُحسب الكفاءة، قابلة للتصدير إلى Word |

في الأعلى وقت الحساب وتاريخه، وهما صالحان لجميع التبويبات. [البدء](Getting-Started-ar). يطوي زر **عناصر التحكم** هذه الصفوف، وتُختار اللغة ونظام الألوان في أعلى اليمين؛ انظر [الإعدادات ومجلد البيانات](Settings-and-Data-Folder-ar).

## باختصار

- **مسار حقيقي لا اتجاهات ثابتة**: تُحسب الكفاءة لمسار الدائرة العظمى بين محددي الموقع (كانت البرامج الأقدم تستخدم أربعة اتجاهات ثابتة).
- **نموذج الانعكاس المرآوي** (McKinley) على نقاط من الطبقة E كل 15 km، مع ارتفاع الآثار مقروءاً مباشرةً من رادار Collm.
- **Hot A / Hot B** على بعد 150 km من جانبي نقطة المنتصف (قابل للضبط 30–400 km)، الموصى به بالأحمر، والواقع منهما أصلاً داخل فص هوائيك بالرمادي.
- **رادار مباشر**: يُفحص Collm كل 5 دقائق، ولا يُعاد تنزيل إلا المصادر التي تغيرت؛ ودون اتصال يواصل البرنامج العمل بآخر البيانات المحفوظة.
- تنبؤ **تجريبي** عند 50/144/432 MHz بقاعدة λ³ لـ SM6FHZ، قابل للمقارنة مع راصدي RMOB.
- كل شيء في مجلد **`data`** واحد بجانب البرنامج: لا AppData ولا مجلدات نظام.

> الكفاءة نموذج تجريبي (انعكاس مرآوي + آثار منخفضة الكثافة). قارنها مع MCG_MS وMS-Soft ومع خبرتك الخاصة على الهواء.

## من أين تبدأ

1. [التثبيت](Installation-ar)
2. [البدء](Getting-Started-ar)
3. [حل المشكلات والأسئلة الشائعة](Troubleshooting-FAQ-ar) إذا لم يعمل شيء ما.

التنزيلات: **[Releases](https://github.com/ic8tem/YA-MS/releases)** على GitHub.
