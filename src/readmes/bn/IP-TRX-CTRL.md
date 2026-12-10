<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

ইন্টারনেটের মাধ্যমে একটি HF রেডিওর রিমোট কন্ট্রোল: AES-256 এনক্রিপশনসহ দ্বিমুখী অডিও (0.3.6 থেকে Opus, আগের সংস্করণ ও ব্রাউজারে 8 kHz PCM), Hamlib বা TCI দিয়ে CAT কন্ট্রোল (TCI-র মাধ্যমে রেডিওর অডিওও, সাউন্ড কার্ড বা কেবল ছাড়াই), PTT (CAT, RTS, DTR, VOX, TCI), SSB-তে WAV বার্তা ও CW-তে টেক্সট ম্যাক্রোসহ কিয়ার, CW ওয়াটারফল ও ডিকোডার, স্প্লিটসহ VFO B, TX পাওয়ার, কিছু ইনস্টল না করেই ফোন, ট্যাবলেট বা PC-র ব্রাউজার থেকেও অ্যাক্সেস (0.3.1 থেকে), SWR সুরক্ষা (সতর্কবার্তা ও ট্রান্সমিট লক), সর্বোচ্চ ট্রান্সমিট সময়, রেডিওর সামনে যিনি আছেন তাঁর অগ্রাধিকার, কেবল-শোনার ক্লায়েন্ট, রেডিওর কন্ট্রোল (NR, NB, Notch, ATT, প্রিঅ্যাম্প, AGC, কম্প্রেসর, স্কোয়েলচ, ALC), ব্যান্ড, স্টেপ ও মেমোরি, রেডিওর প্যানঅ্যাডাপ্টার (CI-V দিয়ে Icom, TCI দিয়ে SDR), সার্ভারের সাউন্ড কার্ড মিউট। ক্লায়েন্টে: লোকাল rigctld ও ভার্চুয়াল অডিও কেবল দিয়ে ডিজিটাল প্রোগ্রাম (WSJT-X, JTDX, fldigi…), সিরিয়াল পোর্টে PTT ফুট সুইচ ও যান্ত্রিক CW কি, ইয়াম্বিক কিয়ারসহ USB ও MIDI CW কি (VBand, Vail), লগিং প্রোগ্রামে (GridTracker, JTAlert, Log4OM) UDP-র মাধ্যমে পাঠানো QSO লগ এবং ADIF এক্সপোর্ট। সার্ভারে: একজন অপারেট করার সময় একসঙ্গে একাধিক শ্রোতা, এবং USB কেবল ছাড়াই নেটওয়ার্কে যুক্ত Icom রেডিও (IC-7610, IC-9700, IC-705…), wfview-এর মতো (0.3.6 থেকে)। 0.3.9 থেকে: DeepCW নিউরাল নেটওয়ার্ক দিয়ে CW ডিকোডিং (নয়েজের নিচেও, স্বয়ংক্রিয় ফাইন টিউনিংসহ), কনট্রাস্ট ও প্যালেটসহ SkyRoof-ধাঁচের CW ওয়াটারফল (VE3NEA), কম RAM এবং রাউটার খুঁজতে CPU অপচয় নেই। 0.3.8 থেকে: MQTT ব্রোকারের সঙ্গে এনক্রিপ্টেড (TLS) সংযোগ, প্রতিটি সেশনের জন্য ক্ষণস্থায়ী কি এবং কোড প্রচেষ্টার ওপর সামগ্রিক সীমা। 0.3.7 থেকে: ভয়েস ও CW-এর জন্য নিউরাল নয়েজ রিডাকশন (HamNoise), PTT-র পাশে বোতামসহ VOX, ভয়েস স্কোয়েলচ, অপারেটর ও শ্রোতাদের মধ্যে নোট, QSO রেকর্ডিং, PCP দিয়ে সরাসরি IPv6 সংযোগ, উইন্ডোবিহীন সার্ভার (headless Raspberry Pi, systemd সার্ভিস) এবং লগিং প্রোগ্রামের জন্য WinKeyer এমুলেশন। UPnP দিয়ে পোর্ট খোলা ও বাইরে থেকে যাচাই, সম্ভব হলে রিভার্স সংযোগ ও UDP-তে অডিও।

দুই PC-র জন্য একটিই প্রোগ্রাম: **সার্ভার** (রেডিও এখানে যুক্ত থাকে) এবং **ক্লায়েন্ট** (অপারেটর)। প্রথমবার চালু করার সময় ভূমিকা বেছে নেওয়া হয় এবং পরে অদলবদল করা যায়।

সংস্করণ: Windows 10/11 64 ও 32 bit এবং ARM, Windows 7 SP1, 8 ও 8.1 (64 ও 32 bit), Linux (Debian ও তার থেকে উদ্ভূত, Fedora, openSUSE, Arch, Slackware, Alpine, সবার জন্য AppImage), Raspberry Pi 64 ও 32 bit, macOS Apple Silicon ও Intel।

## ডাউনলোড

ফাইলগুলো **Releases** পাতায় আছে; প্রতিটি রিলিজের শীর্ষে «আপনার সিস্টেমের সংস্করণ ডাউনলোড করুন» টেবিল আছে, প্রতিটি প্যাকেজের সরাসরি লিংকসহ।

| ডিস্ট্রিবিউশন | ডাউনলোড করার ফাইল | নিজে আপডেট হয় | মন্তব্য |
|---|---|---|---|
| **Windows 64 bit** | `IP-TRX-CTRL-…-win-x64-setup.exe` (পোর্টেবল: `…-win-x64-portatile.zip`) | হ্যাঁ | Hamlib অন্তর্ভুক্ত; সেটআপ ডিজিটাল প্রোগ্রামের জন্য VB-CABLE ভার্চুয়াল অডিও কেবলও প্রস্তাব করে |
| **Windows 32 bit** | `IP-TRX-CTRL-…-win-x86-setup.exe` (পোর্টেবল: `…-win-x86-portatile.zip`) | হ্যাঁ | Hamlib অন্তর্ভুক্ত |
| **Windows 7 SP1, 8, 8.1** (64 ও 32 bit) | `IP-TRX-CTRL-…-win7-x64-setup.exe` অথবা `…-win7-x86-setup.exe` (পোর্টেবল: `…-win7-x64-portatile.zip`, `…-win7-x86-portatile.zip`) | হ্যাঁ | 0.3.5 থেকে, .NET 6 সহ (এই Windows সংস্করণগুলোতে চলা শেষ সংস্করণ); Hamlib অন্তর্ভুক্ত। `-win-` প্যাকেজের জন্য Windows 10 বা 11 প্রয়োজন |
| **Windows ARM** (Snapdragon) | `IP-TRX-CTRL-…-win-arm64-setup.exe` (পোর্টেবল: `…-win-arm64-portatile.zip`) | হ্যাঁ | Hamlib অন্তর্ভুক্ত (x64 rigctld, Windows 11 এমুলেশনে চলে) |
| **Debian, Ubuntu, Mint** (x86_64) | `ip-trx-ctrl_…_amd64.deb` | না, জানিয়ে দেয় | `sudo apt install ./<file>.deb` Hamlib-ও ইনস্টল করে |
| **Fedora, openSUSE, RHEL** | `ip-trx-ctrl-….x86_64.rpm` (অথবা `.aarch64.rpm`, `.armv7hl.rpm`) | না, জানিয়ে দেয় | `sudo dnf install ./<file>.rpm` অথবা `sudo zypper install ./<file>.rpm`; Hamlib সুপারিশকৃত (`hamlib`) |
| **Arch, Manjaro, EndeavourOS, Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst` (অথবা `-aarch64`) | না, জানিয়ে দেয় | `sudo pacman -U ./<file>.pkg.tar.zst` Hamlib-ও ইনস্টল করে |
| **Slackware** (x86_64 ও ARM64) | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz` (অথবা `-aarch64-`) | না, জানিয়ে দেয় | root হিসেবে `installpkg <file>.txz` (পরের সংস্করণে: `upgradepkg`); Hamlib SlackBuilds থেকে |
| **যেকোনো Linux** (x86_64 ও ARM64) | `IP-TRX-CTRL-…-x86_64.AppImage` (অথবা `-aarch64`) | হ্যাঁ | একটিমাত্র ফাইল: এক্সিকিউটেবল করে চালান; Hamlib ও ALSA সিস্টেম থেকে |
| **Linux x86_64 পোর্টেবল** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | হ্যাঁ | আনপ্যাক করে চালান; Hamlib প্যাকেজ ম্যানেজার থেকে |
| **Linux i686** (32 bit) | — | — | পাওয়া যায় না: যে .NET 8-এর ওপর প্রোগ্রামটি তৈরি, তা PC-র 32-bit Linux-এর জন্য নেই |
| **Alpine Linux** (musl, x86_64 ও ARM64) | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz` (অথবা `-linux-musl-arm64-`) | হ্যাঁ | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi (ARM)** | `ip-trx-ctrl_…_arm64.deb` (Raspberry Pi OS 64 bit) অথবা `…_armhf.deb` (32 bit) | না, জানিয়ে দেয় | `sudo apt install ./<file>.deb` Hamlib-ও ইনস্টল করে; স্বয়ংক্রিয় আপডেটের জন্য আছে পোর্টেবল `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` অথবা `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | পোর্টেবলটি হয় | Hamlib SlackBuilds থেকে (`hamlib`) |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`, `ip-trx-ctrl-….armv7hl.rpm` অথবা `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | পোর্টেবলটি হয় | 32-bit ARM; Hamlib প্যাকেজ ম্যানেজার থেকে |
| **FreeBSD amd64** | — | — | পাওয়া যায় না: .NET 8-এর কোনো অফিসিয়াল FreeBSD সংস্করণ নেই (কেবল কমিউনিটি বিল্ড, যা ট্রান্সমিটার নিয়ন্ত্রণকারী প্রোগ্রামের জন্য উপযুক্ত নয়) |
| **macOS** | `…-osx-arm64.dmg` (Apple Silicon) অথবা `…-osx-x64.dmg` (Intel); কেবল অ্যাপ: `…-app.zip` | হ্যাঁ, যদি অ্যাপটি Applications-এ বা লেখার অনুমতিযুক্ত অন্য ফোল্ডারে থাকে | `brew install hamlib` দিয়ে Hamlib; প্রথমবার চালু করার সময় অ্যাপে রাইট-ক্লিক › Open |

### প্যাকেজ ম্যানেজার দিয়ে ইনস্টল

**macOS — Homebrew** (Apple Silicon ও Intel, [ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)):

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget**: `winget install ic8tem.IP-TRX-CTRL` (x64, x86 ও ARM64), Microsoft প্যাকেজটি গ্রহণ করার সঙ্গে সঙ্গেই ([অনুরোধ](https://github.com/microsoft/winget-pkgs/pull/494933))।

## স্বয়ংক্রিয় আপডেট

**0.3.2** থেকে প্রোগ্রামটি নিজেকে আপডেট করে। চালু হওয়ার সময় এবং তারপর প্রতি ৬ ঘণ্টায় এটি এখানে GitHub-এ প্রকাশিত সর্বশেষ সংস্করণ দেখে; সেটি নতুন হলে PC-র জন্য প্যাকেজ ডাউনলোড করে, তার আকার ও SHA-256 ফিঙ্গারপ্রিন্ট যাচাই করে এবং নতুন সংস্করণে রিস্টার্ট হয়। এটি তা করে **কেবল যখন কোনো সেশন চলছে না এবং কিছু ট্রান্সমিট হচ্ছে না**: কোনো সেশন খোলা থাকলে নতুন সংস্করণ অপেক্ষা করে এবং সেশন শেষ হওয়ামাত্র ইনস্টল হয়। চালু রাখা সার্ভার একই সেটিংসে নিজেই আপডেট ও রিস্টার্ট হয়। সেটিংস, কি, পেয়ারিং ও লগে হাত দেওয়া হয় না।

যেগুলো নিজে আপডেট হয়: Windows ইনস্টলার ও পোর্টেবল zip, পোর্টেবল tar.gz আর্কাইভ (Linux, Raspberry Pi, Alpine), AppImage, Mac-এ IP-TRX-CTRL.app (Applications-এ বা ব্যবহারকারী লিখতে পারেন এমন অন্য ফোল্ডারে সরানো)।

সিস্টেম প্যাকেজ ম্যানেজারের প্যাকেজগুলো নিজে আপডেট **হয় না**: **.deb** (Debian, Ubuntu, Mint, Raspberry Pi OS), **.rpm** (Fedora, openSUSE), **Arch** ও **Slackware**। এগুলো root দ্বারা `/opt`-এ ইনস্টল হয় এবং প্যাকেজ ম্যানেজারের অধীন: প্রোগ্রাম কেবল নতুন সংস্করণের নোটিশ দেখায়, আর আপনি প্রথমবারের মতো একই কমান্ড দিয়ে তা ইনস্টল করেন। স্বয়ংক্রিয় আপডেট চাইলে AppImage বা পোর্টেবল tar.gz ব্যবহার করুন।

এগুলো **Settings › Main window**-এ বন্ধ করা যায় («Automatic updates» বক্স): নোটিশ থেকে যায়, «Update now» বোতামসহ। 0.3.0 ও 0.3.1 নিজে আপডেট হয় না: একবার হাতে 0.3.2 ইনস্টল করুন, পরের সংস্করণগুলো নিজেই আসবে। একই প্রোটোকলের নতুন সংস্করণ আগেরগুলোর সঙ্গে কথা বলতে পারে; কোনোদিন প্রোটোকল বদলালে দুই PC প্রথম যাচাইয়েই (চালু হওয়ার সময় বা ৬ ঘণ্টার মধ্যে) নিজেদের মিলিয়ে নেয়।

কিছু ইনস্টল না করে **ব্রাউজারও** ব্যবহার করতে পারেন (0.3.1 থেকে): দেখুন [docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md)।

## ত্রুটি ও লগ

প্রোগ্রামটি ডেটা ফোল্ডারে ত্রুটিগুলো `errori.log`-এ এবং সংযোগের লগ `sessioni.log`-এ লেখে:

- Windows: `%APPDATA%\IP-TRX-CTRL` (Win+R, পাথটি লিখে Enter চাপুন)
- Linux ও Raspberry Pi: `~/.config/IP-TRX-CTRL`
- macOS: `~/.config/IP-TRX-CTRL`

প্রোগ্রাম থেকে: **Settings › Open data folder**। কোনো সমস্যা জানাতে একটি **Issue** খুলুন এবং `errori.log` সংযুক্ত করুন (সংযোগ সমস্যার জন্য `sessioni.log`-ও)। বিস্তারিত `docs/Registri-e-risoluzione-problemi.md`-এ।

ডকুমেন্টেশন `docs` ফোল্ডারে আছে। তৃতীয় পক্ষের উপাদানগুলোর লাইসেন্স নোট আছে `THIRD-PARTY-NOTICES.txt`-এ এবং প্রোগ্রামের «About and licenses» উইন্ডোতে।

ঘোষিত ব্যবহার: অ্যামেচার রেডিও কার্যক্রম।

## সামঞ্জস্যপূর্ণ সংস্করণ

সার্ভার ও ক্লায়েন্টের সংস্করণ একই প্রোটোকলের হতে হবে:

| সংস্করণ | প্রোটোকল | যার সঙ্গে সামঞ্জস্যপূর্ণ |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | কেবল 0.1.x |
| 0.2.0 – 0.2.8 | 2 | সব 0.2.x (কিছু ফাংশনের জন্য দুই PC-তেই ন্যূনতম একটি সংস্করণ প্রয়োজন) |
| 0.3.0 – 0.3.9 | 3 | কেবল 0.3.x (১০ অঙ্কের নম্বর, নির্দিষ্ট সার্ভার কোড, সার্ভারে একাধিক ক্লায়েন্ট, ট্রান্সমিট সুরক্ষা, প্যানঅ্যাডাপ্টার; 0.3.1 থেকে ব্রাউজার অ্যাক্সেস; 0.3.2 থেকে স্বয়ংক্রিয় আপডেট) |

বিস্তারিত ও স্বয়ংক্রিয় যাচাই: [docs/Versioni-compatibili.md](docs/Versioni-compatibili.md)।

## প্রকল্পকে সহায়তা করুন

IP-TRX-CTRL বিনামূল্যে। যদি এটি আপনার কাজে লাগে এবং এর উন্নয়নে সহায়তা করতে চান: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)।

## লাইসেন্স

IP-TRX-CTRL একটি মুক্ত সফটওয়্যার, Copyright (C) 2026 Costantino Cerrotta IC8TEM, **GNU Affero General Public License version 3 or later**-এর অধীনে বিতরণকৃত (AGPL-3.0-or-later, ফাইল [`LICENSE`](LICENSE)), কোনো ওয়ারেন্টি ছাড়াই। এটি হলো নেটওয়ার্কে ব্যবহৃত প্রোগ্রামের জন্য একটি অতিরিক্ত ধারাসহ GPL 3: যিনি প্রোগ্রামটি পরিবর্তন করেন এবং অন্যদের নেটওয়ার্কের মাধ্যমে তাঁর সংস্করণ ব্যবহার করতে দেন (যেমন «Browser access» পাতা), তাঁকে তাদের সোর্স কোডও দিতে হবে। 0.3.6 থেকে; 0.3.5 পর্যন্ত সংস্করণগুলো GPL 3.0 or later-এর অধীনেই থাকে। অন্য প্রকল্পের GPL 3 কোড (যেমন wfview) এখনও ব্যবহার করা যায়, কারণ দুটি লাইসেন্স একসঙ্গে মেলানো যায়। তৃতীয় পক্ষের উপাদানগুলোর লাইসেন্স আছে `THIRD-PARTY-NOTICES.txt`-এ।
