<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – E স্তর জড়িত VHF প্রোপাগেশন মোডগুলোর বিশ্লেষণ: স্পোরাডিক-E (মাল্টি-হপ ও আন্তঃমহাদেশীয়ও), FAI, meteor scatter (YA-MS প্রোগ্রাম অন্তর্ভুক্ত) এবং রেডিও অরোরা।
নির্মাতা Costantino Cerrotta IC8TEM। .NET 8 + Avalonia, YA-MS-এর মতোই চেহারা।
AppData-তে কোনো ডেটা নেই: সবকিছু প্রোগ্রামের পাশের `data` ফোল্ডারে থাকে।

## ডিস্ট্রিবিউশন ও আপডেট

| সিস্টেম | প্যাকেজ (Releases পাতা) | স্বয়ংক্রিয় আপডেট |
|---|---|---|
| Windows 10 ও 11: 64 bit, 32 bit, ARM64 (Snapdragon) | `-win-x64-setup.exe`, `-win-x86-`, `-win-arm64-` অথবা পোর্টেবল zip | হ্যাঁ |
| Windows 7 SP1, 8 ও 8.1 (64 ও 32 bit, .NET 6) | `-win7-x64-setup.exe`, `-win7-x86-` অথবা পোর্টেবল zip `-win7-...` | হ্যাঁ |
| Mac Apple Silicon ও Intel | `-osx-arm64.dmg`, `-osx-x64.dmg` অথবা `-app.zip` | হ্যাঁ |
| যেকোনো Linux x86_64 ও aarch64 | `.AppImage` অথবা `-linux-x64-portatile.tar.gz`, `-linux-arm64-portatile.tar.gz` | হ্যাঁ |
| Raspberry Pi OS 64 ও 32 bit, Linux armv7l | `-linux-arm64-`, `-linux-arm-`, `-linux-armv7l-portatile.tar.gz` | হ্যাঁ |
| Alpine Linux (musl) x86_64 ও aarch64 | `-alpine-x64-portatile.tar.gz`, `-alpine-arm64-portatile.tar.gz` | হ্যাঁ |
| Debian, Ubuntu, Mint, Raspberry Pi OS | `_amd64.deb`, `_arm64.deb`, `_armhf.deb` | **না**: নতুন `.deb` ইনস্টল করুন |
| Fedora, openSUSE | `.x86_64.rpm`, `.aarch64.rpm`, `.armv7hl.rpm` | **না**: নতুন `.rpm` ইনস্টল করুন |
| Arch, Manjaro, EndeavourOS, Arch Linux ARM | `-x86_64.pkg.tar.zst`, `-aarch64.pkg.tar.zst` | **না**: নতুন প্যাকেজ ইনস্টল করুন |
| Slackware x86_64 ও ARM64 | `-x86_64-1_ic8tem.txz`, `-aarch64-1_ic8tem.txz` | **না**: নতুন প্যাকেজ দিয়ে `upgradepkg` |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**পরীক্ষামূলক, পরীক্ষা করা হয়নি**) | হ্যাঁ, যদি প্রোগ্রাম চালু হয় |

স্বয়ংক্রিয়, নীরব আপডেট সব প্যাকেজেই কাজ করে, **সিস্টেম প্যাকেজ ম্যানেজারের প্যাকেজগুলো বাদে** (`.deb`, `.rpm`, Arch, Slackware): সেখানে প্রোগ্রাম নতুন সংস্করণের ঘোষণা দেয়, যা আপনি প্রথমবারের মতোই নতুন প্যাকেজ দিয়ে ইনস্টল করেন।
Linux i686 (32-bit PC) ও OpenBSD-এর জন্য কোনো সংস্করণ নেই, কারণ ওই সিস্টেমগুলোর জন্য .NET নেই।

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| ট্যাব | বিষয়বস্তু |
|---|---|
| SPORADIC-E | অ্যাজিমুথাল মানচিত্র (একক হপ বা সর্বোচ্চ দূরত্ব) অথবা আয়তাকার মানচিত্র, দুই স্টেশনেরই প্রথম হপসহ স্পট, Maidenhead স্কোয়ারে Es মেঘ, IK3XTV-র হপ টেবিল, 144 MHz নিয়ম |
| BENCHMARK Es | একটি সম্পূর্ণ ADIF লগ (অন্য স্টেশনেরও): দিন ও ঘণ্টা অনুযায়ী QSO, সেক্টর অনুযায়ী স্কিপ, foEs, মাল্টি-হপ যাচাই, মেঘের গতিবিধি |
| IONOSONDES | GIRO আয়নোসোন্ড থেকে লাইভ foEs, foF2 ও MUF(D) (প্রতি ১৫ মিনিটে), ২৪ ঘণ্টার চার্ট, 1000-2400 km-এ স্পোরাডিক-E MUF ও যে ব্যান্ডগুলো খোলে, স্পট থেকে পাওয়া foEs-এর সঙ্গে তুলনা |
| Es CLOUDS OVER TIME | ধাপে ধাপে Es মেঘ (5-15 মিনিট) 1-4° সেলে, Chartier 2022 পদ্ধতিতে সর্বনিম্ন foEs ও NmE, সেশনের স্পট, ADIF লগ বা CSV স্পট থেকে |
| 50 MHz মাল্টি-হপ চেইন | SPORADIC-E-এর ভেতরে, Multi-hop precursors: 50 MHz-এর কাছাকাছি MUF সহ প্রথম ও শেষ ছোট হপ এবং মধ্যবর্তী হপ (IC8TEM-এর শর্ত), আপনার QTH থেকে চেইন, সারা বিশ্বের করিডোর এবং «মেঘ খুঁজুন» (কেবল যেখানে স্টেশন আছে), আপনার নিজের সিগন্যালের প্রক্ষেপণ (গোলাপি বিন্দু), উপরে সতর্কবার্তা, CSV স্পটসহ 50 MHz BENCHMARK-এ যাচাই; প্রায় 4700 km পর্যন্ত সমান ডাবল হপ («2 =» হপ, ITU-R P.534-6) |
| FAI | এক জোড়া স্টেশনের জন্য স্ক্যাটার পয়েন্টগুলোর স্ক্যাটার ট্রেইল এবং আইসো-রিফ্লেকশন বক্ররেখা (IGRF-14) |
| METEOR SCATTER | সম্পূর্ণ YA-MS (সর্বশেষ সংস্করণ) |
| AURORA | OVATION ডিম্বাকৃতি অঞ্চল, Kp, সৌর বায়ু (NOAA SWPC), অরোরাল স্ক্যাটার ট্রেইল ও আইসো-রিফ্লেকশন, গণনাসহ <AU>/<AUR> স্পট |
| DATA COLLECTION | ৩টি telnet সেশন (আপনার পছন্দের cluster, RBN, PSKReporter সহ DM4X cluster), PSKReporter MQTT, WSJT-X UDP, সংগৃহীত স্পট, CALL3 আর্কাইভ |
| SETTINGS | সাধারণ অপশন (স্টেশন, ভাষা, রং, ফন্ট, মহাদেশ, সময়, আপডেট) এবং ট্যাবগুলোর মধ্যে স্পট বাছাই, ফিল্টার ও এক লাইনের পরীক্ষাসহ |
| ADIF LOG | কাজ করা ও কনফার্ম হওয়া স্কোয়ার, 28 MHz থেকে উপরে ব্যান্ড অনুযায়ী |
| SOURCES | প্রোগ্রামে উদ্ধৃত উৎসসমূহ |
| SUMMARY OF CALCULATION CHOICES / USER MANUAL / TECHNICAL REPORT | সূত্র ও গণনার পছন্দ, বিস্তারিত ব্যবহারকারী ম্যানুয়াল, পছন্দগুলোর ওপর প্রযুক্তিগত প্রতিবেদন (Word-এ এক্সপোর্টযোগ্য) |
| HOP TABLE | 500 থেকে 12000 km পর্যন্ত (100 km ধাপে) 50 MHz-এ কতগুলো হপ লাগে, প্রতিটি হপের foEs ও উৎসসহ (Word-এ এক্সপোর্টযোগ্য) |

প্রধান উৎস: G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011);
https://qsl.net/ic8fax/page4.html; F. Egano IK3XTV-র Es হপ টেবিল।

## বিল্ড
ইনস্টলারগুলো GitHub Actions (`.github/workflows/build.yml`) তৈরি করে `release` ব্রাঞ্চের প্রতিটি আপডেটে
(সংস্করণ `VERSION` ফাইল থেকে)। `main`-এ প্রতিটি push-এ: Linux-এ বিল্ড যাচাই, `ci-log` ব্রাঞ্চে লগ
এবং `ci-screenshots` ব্রাঞ্চে ট্যাবগুলোর স্ক্রিনশট।
লোকালি: `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`; Linux প্যাকেজ `installer/make-deb.sh`, `make-rpm.sh`, `make-arch.sh`, `make-txz.sh`, `make-appimage.sh` দিয়ে।
Word নথি: `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`।

## ধন্যবাদ
50 MHz স্পোরাডিক-E-এর উন্নয়নের জন্য: Johan IW2DNI ও Fabio IZ7NLJ।

## লাইসেন্স
E-LAYER ANALYZER একটি মুক্ত সফটওয়্যার: আপনি GNU General Public License version 3 ([COPYING](COPYING))-এর শর্তাবলি অনুযায়ী এটি পুনর্বিতরণ ও পরিবর্তন করতে পারেন, YA-MS-এর মতোই, যা প্রোগ্রামের ভেতরে আছে। এটি কোনো ওয়ারেন্টি ছাড়াই বিতরণ করা হয়। বাহ্যিক উৎসের ডেটা তাদের নিজ নিজ প্রতিষ্ঠানের সম্পত্তি হিসেবে থাকে, তাদের নিজস্ব শর্তে (যেমন GIRO আয়নোসোন্ড ডেটা, CC BY-NC-SA 4.0, কেবল অবাণিজ্যিক ব্যবহার); তালিকা আছে SOURCES ট্যাবে।

### লাইসেন্স যাচাই (23/11/2026)
- **কোড**: GNU GPL-3.0; `COPYING` হলো Free Software Foundation-এর অফিসিয়াল, অপরিবর্তিত পাঠ, এবং GitHub লাইসেন্সটি চিনতে পারে।
- **অন্তর্ভুক্ত লাইব্রেরি**: Avalonia 11.2.3 (MIT), Inter ফন্ট (SIL Open Font License 1.1), .NET runtime (MIT): সবগুলোই GPL-3.0-এর সঙ্গে সামঞ্জস্যপূর্ণ।
- **প্যাকেজে অন্তর্ভুক্ত ডেটা**: IGRF-14 সহগ (IAGA, NOAA NCEI দ্বারা কপিরাইটের আওতাবহির্ভূত সরকারি উপাদান হিসেবে বিতরণকৃত); JTDX `call3.txt` (কলসাইন → লোকেটর আর্কাইভ, উৎস [21])।
- **প্রোগ্রাম চলার সময় ডাউনলোড হওয়া ডেটা** (প্যাকেজে অন্তর্ভুক্ত নয়): Natural Earth (পাবলিক ডোমেইন); NOAA SWPC (মার্কিন সরকারি ডেটা, পাবলিক ডোমেইন); GIRO আয়নোসোন্ড (CC BY-NC-SA 4.0, কেবল অবাণিজ্যিক ব্যবহার); APRS-IS কেবল পড়ার জন্য, পাসওয়ার্ড ছাড়া এবং কোনো প্যাকেট না পাঠিয়ে; পাবলিক DX cluster, RBN ও PSKReporter স্পট। স্পট আর্কাইভ ব্যবহারকারীর কম্পিউটারেই থাকে।

## প্রকল্পকে সহায়তা করুন
E-LAYER ANALYZER বিনামূল্যে। যদি এটি আপনার কাজে লাগে, **[Ko-fi](https://ko-fi.com/ic8tem)**-এ আমাকে এক কাপ কফি কিনে দিতে পারেন।
