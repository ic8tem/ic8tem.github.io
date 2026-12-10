<!-- src: 403c441b1598 -->
[Italiano](README.md) · **English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# YA-NEC

Windows, Linux ও macOS-এর জন্য **NEC-2 তার-অ্যান্টেনা সিমুলেটর** (C#, .NET 8, Avalonia)।
নির্মাতা Costantino Cerrotta **IC8TEM**।

> *এই প্রোগ্রামের ইতিহাস লিখবেন আপনারাই: আপনাদের প্রকল্প, আপনাদের ধারণা, আপনাদের উদ্ভাবনী বুদ্ধি, আপনাদের আবিষ্কার আর আপনাদের নিশ্চিত জ্ঞান দিয়ে।*

ইঞ্জিনটি **nec2c**-এর (Lawrence Livermore National Laboratory-র NEC-2) একটি C# অনুবাদ, যা প্রতিটি রিলিজে nec2c ও EZNEC-এর সঙ্গে মিলিয়ে যাচাই করা হয়। এটি **NEC (.nec)**, **MMANA (.maa)**, **AutoEZ (.weq)**, **EZNEC (.ez)**, **K6STI YO/AO (.yag, .ant)** মডেল এবং নিজস্ব **.yanec** ফরম্যাট খুলতে পারে।

বৈশিষ্ট্য: ইম্পিডান্স, SWR, গেইন, 2D ও 3D রেডিয়েশন প্যাটার্ন, ফ্রিকোয়েন্সি সুইপ ও স্মিথ চার্ট; টেলিস্কোপিক (ধাপে ধাপে ব্যাস বদলানো) টিউবের জন্য Leeson সংশোধন, EZNEC-এর মতো; গ্রাউন্ড (পারফেক্ট, প্রতিফলন সহগ, Sommerfeld, রেডিয়াল স্ক্রিন); ভেরিয়েবল, সূত্র ও অপটিমাইজার; ৪০টিরও বেশি ক্যালকুলেটর (DL6WU লং Yagi, Quagi, LPDA, Moxon, হেক্সবিম, মাল্টিব্যান্ড ডাইপোল ও Yagi, ফোর-স্কোয়ার, ভার্টিক্যাল, ডিশ ও ফিড, এলিমেন্ট ব্র্যাকেট এবং আরও অনেক); রিসিভিং অ্যান্টেনা ও RDF; নয়েজ, G/T ও স্ট্যাকিং; কোঅ্যাক্স চার্ট, ম্যাচিং লাইন ও বালুন; ইনপুট ডেটা যাচাই। প্রতিটি গণনার পছন্দ এবং প্রতিটি চেকবক্সের ব্যাখ্যা আছে [ম্যানুয়ালে](doc/Manuale_d_uso.pdf), যা প্রোগ্রামের ভেতরেও পাওয়া যায় (Manual ট্যাব)। আরও তথ্য [উইকিতে](https://github.com/ic8tem/YA-NEC/wiki)।

**ভাষা:** ইন্টারফেস ৩৭টি ভাষায় পাওয়া যায় (Language মেনু, উপরে ডানদিকে); উইকিও তাই। ম্যানুয়ালটি ইতালীয় ভাষায়।

## স্ক্রিনশট

<table><tr><td width="50%" align="center"><a href="docs/screenshots/struttura-3d.png"><img src="docs/screenshots/struttura-3d.png" alt="কারেন্ট ও লোবসহ 3D কাঠামো"></a><br><sub>কারেন্ট ও লোবসহ 3D কাঠামো</sub></td><td width="50%" align="center"><a href="docs/screenshots/terreno-reale.png"><img src="docs/screenshots/terreno-reale.png" alt="DEM প্রোফাইলে HFTA-ধাঁচের বাস্তব ভূমি"></a><br><sub>DEM প্রোফাইলে HFTA-ধাঁচের বাস্তব ভূমি</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/ricezione-rdf.png"><img src="docs/screenshots/ricezione-rdf.png" alt="রিসেপশন: RDF, DMF ও নয়েজ"></a><br><sub>রিসেপশন: RDF, DMF ও নয়েজ</sub></td><td width="50%" align="center"><a href="docs/screenshots/tolleranze.png"><img src="docs/screenshots/tolleranze.png" alt="নির্মাণ টলারেন্স (Monte Carlo)"></a><br><sub>নির্মাণ টলারেন্স (Monte Carlo)</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/cavo-balun.png"><img src="docs/screenshots/cavo-balun.png" alt="কেবল ও বালুন: কমন-মোড কারেন্ট"></a><br><sub>কেবল ও বালুন: কমন-মোড কারেন্ট</sub></td><td width="50%" align="center"><a href="docs/screenshots/yagi-incrociate.png"><img src="docs/screenshots/yagi-incrociate.png" alt="ক্রসড Yagi: RHCP, LHCP, অক্ষীয় অনুপাত"></a><br><sub>ক্রসড Yagi: RHCP, LHCP, অক্ষীয় অনুপাত</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/vento.png"><img src="docs/screenshots/vento.png" alt="যান্ত্রিক গণনা: বাতাস (NTC 2018)"></a><br><sub>যান্ত্রিক গণনা: বাতাস (NTC 2018)</sub></td><td width="50%" align="center"><a href="docs/screenshots/divisori.png"><img src="docs/screenshots/divisori.png" alt="পাওয়ার ডিভাইডার ও ফেজিং লাইন"></a><br><sub>পাওয়ার ডিভাইডার ও ফেজিং লাইন</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/carichi-hf.png"><img src="docs/screenshots/carichi-hf.png" alt="HF লোড: ট্র্যাপ ও কয়েল"></a><br><sub>HF লোড: ট্র্যাপ ও কয়েল</sub></td><td width="50%" align="center"><a href="docs/screenshots/smith.png"><img src="docs/screenshots/smith.png" alt="স্মিথ চার্ট"></a><br><sub>স্মিথ চার্ট</sub></td></tr></table>

## 1.7-এ নতুন কী

- **নতুন ক্যালকুলেটর**: টিউনিং নির্দেশিকাসহ ২-৩ এলিমেন্টের HF Yagi, ইন্টারলেসড ডুয়াল-ব্যান্ড Yagi, ট্র্যাপ মাল্টিব্যান্ড ভার্টিক্যাল, 160 m-এর জন্য ইনভার্টেড L / T, টাওয়ারে হাফ-স্লোপার, ব্রডব্যান্ড ডাইপোল, রিলে মাল্টিব্যান্ড ডাইপোল, লিনিয়ার লোডিং, হারমোনিকে রেজোন্যান্ট তার, স্মিথ চার্টসহ গামা ম্যাচ ও স্টাব ম্যাচিং।
- ফিড-না-করা ব্যান্ডগুলোর লাইন ও ডিকাপলিং লাইনসহ **মাল্টিব্যান্ড কোয়াড**; আয়তাকার **ম্যাগনেটিক লুপ**, সমান্তরাল টার্ন, ট্রান্সফর্মার ও L নেটওয়ার্কসহ; তারের উপাদান ও FT-82-43 সহ **তার-অ্যান্টেনা**।
- কার্যকর ক্ষেত্রফলসহ **স্ট্যাক**; R কোন দিকে আছে তা দেখানো **SWR**; কোনো লোকেটরের দিকে টেক-অফ কোণসহ **বাস্তব ভূমি**; কয়েল ও ট্র্যাপযুক্ত ক্যালকুলেটরে দক্ষতা; নতুন **Tips** ট্যাব।
- **1.7.1**: 3D কাঠামোতে উচ্চতাগুলো ক্লিক করা যায়; Patterns-এ স্ট্যাকের দূরত্ব সরাসরি বদলায়।
- **1.7.2 (নিরাপত্তা)**: স্বয়ংক্রিয় আপডেট কেবল YA-NEC-স্বাক্ষরিত প্যাকেজই ইনস্টল করে; ইচ্ছাকৃতভাবে তৈরি ফাইল আর প্রোগ্রাম বন্ধ করে দেয় না।

আগের সংস্করণগুলোর (1.1 থেকে 1.6) নতুন বিষয়গুলো আছে [রিলিজ নোটে](https://github.com/ic8tem/YA-NEC/releases), [উইকিতে](https://github.com/ic8tem/YA-NEC/wiki) এবং ম্যানুয়ালে।

## ডাউনলোড

**[Releases](https://github.com/ic8tem/YA-NEC/releases)** পাতা থেকে আপনার প্ল্যাটফর্মের zip ডাউনলোড করুন, একটি **লেখার অনুমতিযুক্ত ফোল্ডারে** (যেমন `C:\YA-NEC` বা `~/YA-NEC`) এক্সট্র্যাক্ট করুন এবং `YA-NEC.exe` চালান (Linux ও macOS: `YA-NEC`)। .NET ইনস্টল করার দরকার নেই। সেটিংস ও ডেটা প্রোগ্রামের পাশের `data` ফোল্ডারেই থাকে: কোনো AppData নয়, কোনো রেজিস্ট্রি নয়।

| সিস্টেম | প্যাকেজ |
|---|---|
| Windows 10/11 64-bit | `YA-NEC-<version>-windows-x64-portatile.zip` |
| Windows 10/11 32-bit | `YA-NEC-<version>-windows-x86-portatile.zip` |
| Windows on ARM (Snapdragon) | `YA-NEC-<version>-windows-arm64-portatile.zip` |
| Windows 7 SP1, 8, 8.1 (.NET 6) | `YA-NEC-<version>-windows7-x64-portatile.zip`, `-windows7-x86-portatile.zip` (KB2533623 ও KB2999226 আপডেট আবশ্যক) |
| Linux x86_64 | `YA-NEC-<version>-linux-x64.tar.gz` |
| Linux ARM64 (Raspberry Pi OS 64-bit, অন্যান্য aarch64) | `YA-NEC-<version>-linux-arm64.tar.gz` |
| Linux ARM 32-bit (Raspberry Pi OS 32-bit, armv7l) | `YA-NEC-<version>-linux-armv7l.tar.gz` |
| Alpine ও অন্যান্য musl Linux | `YA-NEC-<version>-alpine-x64.tar.gz`, `-alpine-arm64.tar.gz` |
| macOS Apple Silicon (M1-M4) | `YA-NEC-<version>-mac-apple-silicon-app.zip` |
| macOS Intel | `YA-NEC-<version>-mac-intel-app.zip` |

প্রতিটি zip-এর সঙ্গে তার `.sha256` চেকসাম দেওয়া থাকে।

- **Linux**: এক্সট্র্যাক্ট করার পর দরকার হলে `chmod +x YA-NEC`; `libfontconfig1` ও `libicu` প্রয়োজন (ডেস্কটপ ডিস্ট্রিবিউশনে আগে থেকেই থাকে)।
- **macOS**: প্রোগ্রামটি Apple দ্বারা স্বাক্ষরিত নয়। এক্সট্র্যাক্ট করার পর Terminal-এ: `xattr -dr com.apple.quarantine ~/YA-NEC` (এক্সট্র্যাক্ট করা ফোল্ডার), তারপর `~/YA-NEC/YA-NEC`।

## স্বয়ংক্রিয় আপডেট

প্রোগ্রামটি চালু হওয়ার ১০ সেকেন্ড পরে এবং তারপর প্রতি ৩ মিনিটে এখানে নতুন সংস্করণ আছে কি না দেখে। থাকলে সেটি ডাউনলোড করে, তার SHA-256 চেকসাম এবং 1.7.2 থেকে **YA-NEC স্বাক্ষর** (ECDSA P-256) যাচাই করে: স্বাক্ষর না থাকলে বা ভুল হলে কিছুই ইনস্টল হয় না। নতুন সংস্করণ চালু হয় রিস্টার্টে, যা প্রোগ্রাম নিজেই করে এবং মডেলটি আবার খোলে; আগের সংস্করণটি `data/aggiornamenti/precedente-<version>`-এ রাখা থাকে, সেটিংস ও মডেলে হাত দেওয়া হয় না। এটি **Settings > Update**-এ বন্ধ করা যায়।

**ব্যতিক্রম: Debian/Ubuntu (.deb) এবং Fedora/openSUSE (.rpm) প্যাকেজ।** এগুলো পাওয়া গেলে অ্যাডমিনিস্ট্রেটর অধিকার নিয়ে সিস্টেম ফোল্ডারে ইনস্টল হবে, তাই প্রোগ্রাম নিজেকে বদলাতে পারে না (এবং বদলানো উচিতও নয়): এগুলো প্যাকেজ ম্যানেজার দিয়ে আপডেট হবে। ওই প্যাকেজগুলোতে স্বয়ংক্রিয় আপডেট বন্ধ থাকে, এবং Settings-এ তা জানানো হয়।

## সোর্স থেকে বিল্ড

.NET 8 SDK প্রয়োজন। Windows: `compila.bat` (প্রোগ্রাম থাকে `build\win-x64`-এ), স্বয়ংসম্পূর্ণ সংস্করণের জন্য `compila.bat /distribuzione`, Windows 7-এর জন্য `compila_win7.bat`। Linux ও macOS: `./compila.sh`। বিস্তারিত [LEGGIMI.txt](LEGGIMI.txt)-এ (ইতালীয়)।

## কৃতজ্ঞতা ও লাইসেন্স

**GPL-3.0-or-later** ([LICENSE](LICENSE), [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)), nec2c ও xnec2c-এর মতোই, যেগুলো থেকে ইঞ্জিনটি এসেছে। YA-NEC সম্ভব হয়েছে সহ-রেডিও অ্যামেচার ও গবেষকদের কাজের কল্যাণে: পূর্ণ তালিকা আছে [CREDITI.txt](CREDITI.txt)-এ এবং **Credits** ট্যাবে। Luis IV3PRK-কে ধন্যবাদ তাঁর ওয়েবসাইটে বিনামূল্যে প্রকাশনার জন্য। "YA-NEC" নাম, লোগো ও IC8TEM স্বাক্ষর বাণিজ্যিক ব্যবহারের জন্য লাইসেন্সপ্রাপ্ত নয়, এবং পরিবর্তিত সংস্করণ অন্য নামে বিতরণ করতে হবে: অতিরিক্ত শর্তাবলি (GPL ধারা 7) [TERMINI-AGGIUNTIVI.txt](TERMINI-AGGIUNTIVI.txt)-এ।

## যোগাযোগ

ic8tem@gmail.com · [QRZ](https://www.qrz.com/db/ic8tem) · [Facebook গ্রুপ](https://www.facebook.com/groups/1675310160982493) · অনুদান: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)
