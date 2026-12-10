<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**রেডিও অ্যামেচারদের জন্য লাইভ VHF/UHF ট্রপোস্ফেরিক প্রোপাগেশন — IC8TEM-এর তৈরি**

LIVETROPOVHF একটি মানচিত্রেই দেখায় ট্রপো পূর্বাভাস এবং 144 MHz থেকে উপরে বাতাসে আসলে কী ঘটছে।

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## এটি কী করে
- **পূর্বাভাস** – Hepburn ও F5LEN-এর ট্রপো মানচিত্র, সারা বিশ্বজুড়ে একত্রিত; আইসোবার, 850 hPa আইসোথার্ম ও তাপীয় ইনভার্শন (Open-Meteo)।
- **লাইভ** – DX cluster (ON0DXK, RBN skimmer সহ DXMAPS, S50CLX), RBN ও DM4X, PSKReporter (MQTT) থেকে স্পট, আপনার নিজের WSJT-X / JTDX / MSHV ডিকোড (UDP), RR73/73 থেকে অনুমিত QSO।
- **পরিচ্ছন্ন ডেটা** – কেবল 144 MHz ও তার ওপরে (GRAVES 143.050 রাখা হয়); meteor scatter, EME, QO-100 ও ভুয়া শ্রোতা বাদ দেওয়া হয়; 1000 km-এর বেশি পাথ কনফার্ম না হওয়া পর্যন্ত আটকে রাখা হয়।
- **লোকেটর** – সবসময় ৬ অক্ষরের: CALL3.TXT, হাতে দেওয়া এন্ট্রি, স্তরভিত্তিক ফাইল, DM4X/RBN থেকে স্বয়ংক্রিয় সংশোধন, MMMonVHF আপডেট এবং শেষ উৎস হিসেবে G7VRD।
- **নিজস্ব পূর্বাভাস (পরীক্ষামূলক, 1.2.0)** – GFS উল্লম্ব প্রোফাইল থেকে গণনা করা গেইন মানচিত্র (Bean & Dutton, Kerr), Copernicus GLO-30 ভূমির ওপর (1.3.2-এর আগে SRTM1) দুই স্টেশনের মধ্যে সিগন্যাল পূর্বাভাস (ডিফ্র্যাকশন, ট্রপোস্ক্যাটার, ডাক্ট, ITU-R P.372 নয়েজ), ঐচ্ছিক গেইন কনট্যুর, আইসোবার ও ইনভার্শন রেখা। 1.2.3 থেকে Windows 7 বিল্ডেও।
- **ট্যাব (পাঁচটি গ্রুপ)** – মানচিত্র; পূর্বাভাস (নিজস্ব β, Hepburn, F5LEN); GRAVES; ডেটা ও উৎস; নির্দেশিকা। পুরোনো তালিকা: মানচিত্র, Hepburn, F5LEN, পূর্বাভাস (পরীক্ষামূলক), GRAVES, সন্দেহজনক রিপোর্ট (স্ব-শিক্ষণ), ডেটা সংগ্রহ, উৎসসহ তিনটি প্রযুক্তিগত ম্যানুয়াল।
- **পোর্টেবল** – সবকিছু প্রোগ্রামের পাশে (LIVETROPOVHF.ini, LIVETROPOVHF.db, Dati\\): কোনো রেজিস্ট্রি নয়, কোনো AppData নয়। ইন্টারফেস ৩৬টি ভাষায়।

## ডাউনলোড
সর্বশেষ সংস্করণ নিন **[Releases](../../releases/latest)** থেকে:
- **Windows 10/11**: `LIVETROPOVHF-…-windows-x64-setup.exe` (`C:\LIVETROPOVHF`-এ ইনস্টল হয়, অ্যাডমিন অধিকার ছাড়াই) অথবা পোর্টেবল zip; x86 ও ARM64 বিল্ডও আছে।
- **Windows 7 SP1 / 8.1**: `LIVETROPOVHF-…-windows7-x64-setup.exe` (অথবা x86, অথবা পোর্টেবল zip): একটি নেটিভ .NET Framework 4.8 বিল্ড।
- **Linux**: `.deb`, `.rpm`, Arch `.pkg.tar.zst`, Slackware `.txz`, `AppImage`, `tar.gz`; **Raspberry Pi** 64/32 bit; **Alpine**।
- **Mac**: Apple Silicon বা Intel-এর জন্য `.dmg`।

Windows-এ সোর্স থেকে বিল্ড করতে: `build-win64.bat`-এ ডাবল-ক্লিক করুন (না থাকলে এটি লোকালি .NET 10 SDK ইনস্টল করে)।

## Windows 7 SP1 / 8.1
সাধারণ Windows বিল্ড .NET 10 ব্যবহার করে, যা Windows 7-এ চালু হয় না (*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*); 1.0.1-এর .NET 6 প্যাকেজও সব Windows 7-এ চালু হতো না।
- **1.0.2** থেকে **`-windows7-x64`** ও **`-windows7-x86`** প্যাকেজ (সেটআপ বা পোর্টেবল zip) একটি আলাদা প্রোগ্রাম, যা **.NET Framework 4.8**-এর জন্য WinForms উইন্ডোসহ লেখা (সোর্সে `Win7` ফোল্ডার)। ইঞ্জিন, মানচিত্র ও GRAVES ভিউ সাধারণ বিল্ডের একই কোড; উইন্ডো ও অঙ্কন (GDI+) নতুন করে লেখা। একই ট্যাব, একই ৩৬টি ভাষা।
- এর জন্য **Microsoft .NET Framework 4.8** প্রয়োজন (Windows 10/11-এ অন্তর্ভুক্ত, Windows 7 SP1 ও 8.1-এর জন্য বিনামূল্যে ডাউনলোড): সেটআপ যাচাই করে এবং না থাকলে Microsoft-এর ডাউনলোড পাতা খোলে।
- Windows 7-এ যা নেই: মানচিত্রের অক্ষের OCR পাঠ এবং হাতে ক্যালিব্রেশনের বেঞ্চ (Hepburn ও F5LEN অঞ্চলের কারখানা-নির্ধারিত সীমা আছে, তাই কার্যত কিছুই বদলায় না)।
- যদি Windows 7-এ 1.0.0 বা 1.0.1 ইনস্টল করে থাকেন, `windows7` সেটআপ হাতে ডাউনলোড করে পুরোনোটির ওপর ইনস্টল করুন। সেটিংস ও ডেটা রাখা থাকে; এরপর থেকে আপডেট স্বয়ংক্রিয়। বিস্তারিত: [Wiki – Windows 7 e 8.1](../../wiki/Windows-7-e-8.1)।

## স্বয়ংক্রিয় আপডেট
প্রতি ৩০ মিনিটে প্রোগ্রামটি সর্বশেষ Release দেখে এবং নতুন হলে তার প্ল্যাটফর্মের পোর্টেবল প্যাকেজ ডাউনলোড করে নীরবে নিজের ফাইলগুলো বদলে দেয়; নতুন সংস্করণ পরের বার চালু করলে শুরু হয়। সেটিংস, আর্কাইভ, `Dati\` ও `CALL3.TXT`-এ কখনো হাত দেওয়া হয় না।

## ডকুমেন্টেশন
- [উইকি](../../wiki) – দ্রুত শুরু, বাদ দেওয়ার মানদণ্ড, মানচিত্রের রং।
- [CHANGELOG.md](CHANGELOG.md) – সংস্করণের ইতিহাস।
- প্রোগ্রামে: *Funzionamento*, *Costruzione della mappa*, *Come si forma la tropo* ট্যাব (ইতালীয়, Word-এ এক্সপোর্টযোগ্য)।

## কৃতজ্ঞতা
ট্রপো মানচিত্র: W. R. Hepburn (DX Info Centre), F5LEN। আবহাওয়া: NOAA GFS (NOMADS) ও Open-Meteo; Open-Meteo-র মাধ্যমে ECMWF ERA5 থেকে রেডিও জলবায়ু (Copernicus Climate Change Service, CC BY 4.0)। ভূমি: Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 ও © Airbus Defence and Space GmbH 2014–2018, ইউরোপীয় ইউনিয়ন ও ESA কর্তৃক COPERNICUS-এর অধীনে প্রদত্ত)। প্রোপাগেশন মডেল: NTIA/ITS Irregular Terrain Model (U.S. Government work), ITU-R P.452, P.617, P.453, NBS TN101। উপকূলরেখা: Natural Earth। স্পট: DX cluster, Reverse Beacon Network, DM4X, PSKReporter। কলসাইন ডেটাবেস: CALL3.TXT / MMMonVHF, G7VRD লোকেটর API। GRAVES ডেটা: PE1ITR ও YA-MS প্রকল্প।

Windows 7 ও Windows 8-এ পরীক্ষার জন্য **I5MZY Massimo Zannoni**-কে ধন্যবাদ।

## লাইসেন্স
LIVETROPOVHF একটি মুক্ত সফটওয়্যার, **GNU General Public License v3.0**-এর অধীনে ([LICENSE](LICENSE)): আপনি এটি ব্যবহার, অধ্যয়ন, শেয়ার ও পরিবর্তন করতে পারেন; আপনার বিতরণ করা পরিবর্তিত সংস্করণ অবশ্যই সোর্স কোডসহ GPL-3.0-এর অধীনে থাকবে। কোনো ওয়ারেন্টি নেই।

তৃতীয় পক্ষের উপাদান (সবগুলো GPL-3.0-এর সঙ্গে সামঞ্জস্যপূর্ণ): Avalonia (MIT), MQTTnet (MIT), Microsoft.Data.Sqlite ও System.Text.Json (MIT), SQLite (পাবলিক ডোমেইন), NTIA/ITS কোড থেকে ITM পোর্ট (U.S. Government work)। ডেটা চলার সময় তাদের সরবরাহকারীদের কাছ থেকে ডাউনলোড হয় এবং এখানে পুনর্বিতরণ করা হয় না (ITU-R ডেটা, Copernicus DEM, GFS, ERA5, মানচিত্র ও স্পট নেটওয়ার্ক তাদের নিজস্ব শর্ত বজায় রাখে)।

---
*অ্যামেচার রেডিও ব্যবহারের জন্য সফটওয়্যার। পূর্বাভাস কেবল ইঙ্গিত, নিশ্চয়তা নয়।*
