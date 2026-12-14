<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT، الخريطة القارية](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

التحكم بدوّار الهوائي (rotator) مع خريطة سمتية، لأنظمة Windows (بما فيها 7) وLinux وRaspberry Pi وMac.
من إعداد Costantino Cerrotta IC8TEM، الترخيص GPL-3.0-or-later. أول إصدار عام 0.1.0، **تجريبي**.

## ماذا يفعل

- **خريطة سمتية متساوية المسافات** متمركزة على محدد موقعك (locator)، بتخطيطين عامين: **قاري** (نصف قطر من اختيارك، تكبير بعجلة الفأرة، مربعات الشبكة) و**عالمي**. تعرض اليابسة والسواحل والحدود (Natural Earth)، ودوائر المسافة، وخط الشفق greyline، والشمس والقمر، وفص الهوائي بعرض الحزمة الذي تختاره والاتجاه المطلوب. النقر على نقطة يعطي محدد موقعها ومسافتها واتجاهها؛ النقر المزدوج يدير الهوائي.
- **الدوّارات**: Prosistel ‏(D وCombi-Track)، Yaesu GS-232A/B (وكذلك k3ng وERC وما شابهها)، SPID Rot1Prog/Rot2Prog، EasyComm I/II، Hy-Gain DCU-1 / Rotor-EZ، وأي دوّار يدعمه Hamlib عبر **rotctld**. أُعيدت كتابة البروتوكولات انطلاقًا من مشغّلات Hamlib.
- **مدى الدوران والتداخل (overlap)**: مدى الدوران الافتراضي هو مدى المشغّل (0–360°، 0–450°، −180…540°)؛ ومع rotctld يُقرأ من الدوّار المُعدّ. يمكن أيضًا كتابته يدويًا (450، 500، 540°…). مع التداخل يختار البرنامج أقصر دوران، وعندما يتجاوز الدوّار 360° يعرض تحذير **OVERLAP**.
- **القطاعات المحظورة**: لا يتجه الهوائي إليها أبدًا ولا يمر عبرها. يُرفض أي أمر يتطلبها مع تحذير.
- **أفق التضاريس** (اختياري، للعلم فقط). يستخدم ارتفاعات Copernicus DEM GLO-90 عبر Open-Meteo. ينبّهك عندما توجّه الهوائي حيث يكون الأفق مسدودًا، لكنه لا يمنعك.
- **تتبّع** القمر (تقويم YAEC الفلكي)، والشمس، والأقمار الصناعية والمصادر الراديوية (جدول YAEC).
  - تستخدم الأقمار الصناعية SGP4 ‏(SGP.NET)، مع عناصر Kepler من CelesTrak تُحدَّث تلقائيًا وترددات SatNOGS مصحّحة لظاهرة دوبلر.
  - بدون دوّار للارتفاع، يتم التتبع بالسمت فقط.
- **أوامر من برامج أخرى**:
  - PstRotator UDP (المنفذ 12000)
  - N1MM Logger+ ‏(12040)
  - Win-Test ‏(9871)
  - AirScout ‏(9872): تتبع الطائرات يعمل أيضًا بدون الارتفاع
  - WSJT-X/JTDX/MSHV عبر UDP ‏(2237)
  - ملفات الحالة `wsjtx_status.txt` ‏(WSJT-X، JTDX، NBMODES-IC8TEM) و`mshv_status.txt` ‏(MSHV): عندما تختار محطة في برنامج FT8 الخاص بك، يدور الهوائي نحوها، إذا سمحت الحدود.
- **CALL3.TXT**: البحث نداء → محدد موقع، يُحدَّث من نفس مصادر LIVETROPOVHF. الإدخالات اليدوية تبقى في الأعلى.

![YA-ROT، الخريطة العالمية مع تتبع القمر](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## الدليل

الدليل (بالإيطالية) موجود في [الويكي](https://github.com/ic8tem/YA-ROT/wiki): التثبيت، التشغيل الأول، الدوّارات، الحدود والتداخل، الخريطة، التتبع، البرامج الأخرى، CALL3.TXT، البيانات والملفات.

📄 [دليل Raspberry ‏(PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [دليل Arduino/ESP32 ‏(PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## البناء

تحتاج إلى [.NET 8 SDK](https://dotnet.microsoft.com/download).

- Windows 10/11: `compila.bat` (أو `avvia.bat`، الذي يبني البرنامج عند التشغيل الأول)
- Windows 7/8: `compila_win7.bat`
- Linux، Raspberry Pi، Mac: `./compila.sh`

جميع البيانات (الإعدادات، الخرائط، CALL3.TXT، ملفات TLE، الأفق، السجل) موجودة في مجلد `Dati` بجوار البرنامج، وليس في AppData أبدًا.

## الشكر والمصادر

- بروتوكولات الدوّارات: [Hamlib](https://github.com/Hamlib/Hamlib) (مشغّل Prosistel من IZ7CRX، gs232a، spid، easycomm، rotorez).
- الأقمار الصناعية: [SGP.NET](https://github.com/parzivail/SGP.NET) ‏(MIT)، [CelesTrak](https://celestrak.org)، [SatNOGS DB](https://db.satnogs.org).
- الخرائط: [Natural Earth](https://www.naturalearthdata.com) (ملكية عامة).
- الارتفاعات: Copernicus DEM GLO-90 ‏(© DLR وAirbus، مقدَّمة في إطار Copernicus) عبر [Open-Meteo](https://open-meteo.com).
- رسائل Win-Test/AirScout: ‏[AirScout](https://github.com/dl2alf/AirScout) من DL2ALF.
- القمر والشمس والمصادر الراديوية: YAEC من IC8TEM.

## شكر وتقدير

- IU6PPX Cristian و IC8FAX Giacobbe على الفكرة وطلب البرنامج.
- IK7FPV Giuseppe (Pino) وIK7IMK Nicola على الاختبارات الأولى وعلى مساعدتهما.
- IU5HIU Simona على الاختبارات على لينكس وعلى مساعدتها: بفضلها أصبح في YA-ROT قائمة منافذ تسلسلية تتحدّث تلقائيًا، وعنوان ومنفذ rotctld في الإعداد الأول، وخيارات سطر الأوامر (--help, --version, --view-cfg, --force-setup)، وتنبيه عند تعذّر حفظ الإعدادات، واختبار آلي بنقرات فأرة حقيقية.
