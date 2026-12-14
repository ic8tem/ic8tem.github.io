<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT, মহাদেশীয় মানচিত্র](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

অ্যাজিমুথাল মানচিত্রসহ অ্যান্টেনা রোটেটর নিয়ন্ত্রণ, Windows (7-ও), Linux, Raspberry Pi ও Mac-এর জন্য।
নির্মাতা Costantino Cerrotta IC8TEM, লাইসেন্স GPL-3.0-or-later। প্রথম পাবলিক সংস্করণ 0.1.0, **পরীক্ষামূলক**।

## এটি কী করে

- আপনার লোকেটর-কেন্দ্রিক **অ্যাজিমুথাল ইকুইডিস্ট্যান্ট মানচিত্র**, দুটি সাধারণ বিন্যাসে: **মহাদেশীয়** (আপনার পছন্দের ব্যাসার্ধ, মাউস-হুইলে জুম, গ্রিড স্কোয়ার) এবং **বিশ্বব্যাপী**। এটি দেখায় স্থলভাগ, উপকূল ও সীমান্ত (Natural Earth), দূরত্বের বৃত্ত, গ্রেলাইন, সূর্য ও চাঁদ, আপনার বেছে নেওয়া বিমউইডথসহ অ্যান্টেনার লোব এবং নির্দেশিত দিক। কোনো বিন্দুতে ক্লিক করলে তার লোকেটর, দূরত্ব ও দিক পাওয়া যায়; ডাবল ক্লিকে অ্যান্টেনা ঘোরে।
- **রোটেটর**: Prosistel (D ও Combi-Track), Yaesu GS-232A/B (k3ng, ERC ও অনুরূপও), SPID Rot1Prog/Rot2Prog, EasyComm I/II, Hy-Gain DCU-1 / Rotor-EZ, এবং **rotctld**-এর মাধ্যমে যেকোনো Hamlib রোটেটর। প্রোটোকলগুলো Hamlib ড্রাইভার থেকে নতুন করে লেখা।
- **ঘোরার পরিসর ও ওভারল্যাপ**: ডিফল্ট পরিসর ড্রাইভারেরটি (0–360°, 0–450°, −180…540°); rotctld-এ এটি কনফিগার করা রোটেটর থেকে পড়া হয়। হাতেও লেখা যায় (450, 500, 540°…)। ওভারল্যাপ থাকলে প্রোগ্রাম সবচেয়ে ছোট ঘোরা বেছে নেয় এবং রোটেটর 360° পেরিয়ে গেলে **OVERLAP** সতর্কবার্তা দেখায়।
- **নিষিদ্ধ সেক্টর**: অ্যান্টেনা কখনো সেগুলোর দিকে তাক করে না বা সেগুলোর ভেতর দিয়ে যায় না। যে কমান্ডে সেগুলো লাগে তা সতর্কবার্তাসহ প্রত্যাখ্যান করা হয়।
- **ভূমির দিগন্ত** (ঐচ্ছিক, কেবল তথ্যের জন্য)। এটি Open-Meteo-র মাধ্যমে Copernicus DEM GLO-90 উচ্চতা ব্যবহার করে। দিগন্ত যেখানে বন্ধ সেদিকে তাক করলে সতর্ক করে, কিন্তু থামায় না।
- চাঁদ (YAEC ইফেমেরিস), সূর্য, স্যাটেলাইট ও রেডিও উৎসের (YAEC টেবিল) **ট্র্যাকিং**।
  - স্যাটেলাইটের জন্য SGP4 (SGP.NET) ব্যবহৃত হয়, স্বয়ংক্রিয়ভাবে আপডেট হওয়া CelesTrak কেপলারীয় উপাদান এবং Doppler-সংশোধিত SatNOGS ফ্রিকোয়েন্সিসহ।
  - এলিভেশন রোটেটর না থাকলে ট্র্যাকিং কেবল অ্যাজিমুথে হয়।
- **অন্য প্রোগ্রাম থেকে কমান্ড**:
  - PstRotator UDP (পোর্ট 12000)
  - N1MM Logger+ (12040)
  - Win-Test (9871)
  - AirScout (9872): বিমান ট্র্যাকিং এলিভেশন ছাড়াও কাজ করে
  - UDP-তে WSJT-X/JTDX/MSHV (2237)
  - স্ট্যাটাস ফাইল `wsjtx_status.txt` (WSJT-X, JTDX, NBMODES-IC8TEM) ও `mshv_status.txt` (MSHV): আপনার FT8 প্রোগ্রামে কোনো স্টেশন বাছলে, সীমা অনুমতি দিলে অ্যান্টেনা সেদিকে ঘোরে।
- **CALL3.TXT**: কলসাইন → লোকেটর অনুসন্ধান, LIVETROPOVHF-এর একই উৎস থেকে আপডেট হয়। হাতে তৈরি এন্ট্রিগুলো শীর্ষে থাকে।

![YA-ROT, চাঁদ ট্র্যাকিংসহ বিশ্ব মানচিত্র](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## ম্যানুয়াল

ম্যানুয়ালটি (ইতালীয় ভাষায়) [উইকিতে](https://github.com/ic8tem/YA-ROT/wiki) আছে: ইনস্টলেশন, প্রথমবার চালু, রোটেটর, সীমা ও ওভারল্যাপ, মানচিত্র, ট্র্যাকিং, অন্য প্রোগ্রাম, CALL3.TXT, ডেটা ও ফাইল।

📄 [Raspberry নির্দেশিকা (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Arduino/ESP32 নির্দেশিকা (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## বিল্ড

আপনার প্রয়োজন [.NET 8 SDK](https://dotnet.microsoft.com/download)।

- Windows 10/11: `compila.bat` (অথবা `avvia.bat`, যা প্রথমবার চালু করলে বিল্ড করে)
- Windows 7/8: `compila_win7.bat`
- Linux, Raspberry Pi, Mac: `./compila.sh`

সব ডেটা (সেটিংস, মানচিত্র, CALL3.TXT, TLE, দিগন্ত, লগ) প্রোগ্রামের পাশের `Dati` ফোল্ডারে থাকে, কখনো AppData-তে নয়।

## কৃতজ্ঞতা

- রোটেটর প্রোটোকল: [Hamlib](https://github.com/Hamlib/Hamlib) (IZ7CRX-এর Prosistel ড্রাইভার, gs232a, spid, easycomm, rotorez)।
- স্যাটেলাইট: [SGP.NET](https://github.com/parzivail/SGP.NET) (MIT), [CelesTrak](https://celestrak.org), [SatNOGS DB](https://db.satnogs.org)।
- মানচিত্র: [Natural Earth](https://www.naturalearthdata.com) (পাবলিক ডোমেইন)।
- উচ্চতা: Copernicus DEM GLO-90 (© DLR ও Airbus, Copernicus-এর অধীনে প্রদত্ত) [Open-Meteo](https://open-meteo.com)-র মাধ্যমে।
- Win-Test/AirScout বার্তা: DL2ALF-এর [AirScout](https://github.com/dl2alf/AirScout)।
- চাঁদ, সূর্য ও রেডিও উৎস: IC8TEM-এর YAEC।

## কৃতজ্ঞতা

- IU6PPX Cristian ও IC8FAX Giacobbe ধারণা ও প্রোগ্রামের অনুরোধের জন্য.
- IK7FPV Giuseppe (Pino) ও IK7IMK Nicola-কে একেবারে প্রথম পরীক্ষা ও সাহায্যের জন্য।
- IU5HIU Simona-কে Linux-এ পরীক্ষা ও সাহায্যের জন্য: তাঁর কল্যাণে YA-ROT-এ এসেছে নিজে থেকে হালনাগাদ হওয়া সিরিয়াল পোর্ট তালিকা, প্রথম সেটআপে rotctld হোস্ট ও পোর্ট, কমান্ড-লাইন অপশন (--help, --version, --view-cfg, --force-setup), সেটিংস সংরক্ষণ না হলে সতর্কবার্তা এবং আসল মাউস ক্লিকসহ স্বয়ংক্রিয় পরীক্ষা।
