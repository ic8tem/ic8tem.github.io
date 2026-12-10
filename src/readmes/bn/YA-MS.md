<!-- src: 48edb74d944c -->
# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

**YA-MS** অ্যামেচার রেডিও **meteor scatter** যোগাযোগের (50–432 MHz) জন্য উল্কাবৃষ্টির দক্ষতা সরাসরি (লাইভ) ও পূর্বাভাস হিসেবে গণনা করে: রেডিয়েন্টগুলো কোথায়, কোন হট স্পট ব্যবহার করতে হবে, পাথ কখন সবচেয়ে ভালো কাজ করে এবং কতটা সিগন্যাল পৌঁছায়।
নির্মাতা Costantino Cerrotta IC8TEM। বিনামূল্যে, Windows, Linux, Raspberry Pi ও Mac-এর জন্য। ইন্টারফেস ৩৭টি ভাষায় (স্লোভাক যোগ হয়েছে 27/11/2026-এ), উইকি ও ম্যানুয়াল ৩৬টি ভাষায়।

![পূর্বাভাস গণনা: আকাশের দৃশ্য, পাথ মানচিত্র ও হট স্পট](docs/screenshots/readme/en-1.png)

## এটি কী করে
- **পূর্বাভাস গণনা**: রেডিয়েন্টসহ আকাশের দৃশ্য, Hot A / Hot B সহ পাথ মানচিত্র, অ্যান্টেনার লোব, PREV জোন ও সেরা দিক (হেডিং); নির্বাচিত মুহূর্তের দক্ষতাসহ একটি সারাংশ স্ট্রিপ (তারিখ ও ঘণ্টা −12 থেকে +36 h)।
- প্রতিটি উল্কাবৃষ্টির জন্য ঘণ্টা-ভিত্তিক **দক্ষতা গণনা**, DH9GCD সূত্রের সঙ্গে তুলনা করে, তৈরি সেটিংস *Cautious* (ডিফল্ট) ও *As DJ5HG* সহ।
- **জ্যামিতি ও পাথ লস**: পাথ লস (McKinley, ITU-R P.843) এবং সতর্ক মান দিয়ে লিংক বাজেট।
- **লাইভ ডেটা**: SKiYMET উল্কা রাডারের (Collm, Sodankylä) ফ্লাক্স, 50/144/432 MHz-এ আনুমানিক মানসহ, GRAVES রাডার, DX cluster, Reverse Beacon Network ও PSKReporter (MQTT-ও) থেকে MS স্পট সংগ্রহ, মানচিত্রে লাইভ ট্র্যাফিক।
- **প্রযুক্তিগত নথি**: তুলনাসহ উৎস, গণনার ম্যানুয়াল এবং সমস্ত সমীকরণসহ দক্ষতার ব্যাখ্যা।

![ঘণ্টা-ভিত্তিক দক্ষতা গণনা](docs/screenshots/readme/en-2.png)

![উল্কা রাডারের ফ্লাক্স](docs/screenshots/readme/en-3.png)

## ইনস্টলেশন
**[Releases](https://github.com/ic8tem/YA-MS/releases/latest)** পাতা থেকে:
- **Windows**: `...-windows-x64-setup.exe` (32-bit: `...-windows-x86-setup.exe`, ARM/Snapdragon: `...-windows-arm64-setup.exe`) অথবা পোর্টেবল zip;
- **Linux**: `ya-ms_..._amd64.deb` অথবা `...-linux-x64.tar.gz`;
- **Fedora, openSUSE**: `ya-ms-....x86_64.rpm` অথবা `.aarch64.rpm` / `.armv7hl.rpm` (`sudo dnf install` / `sudo zypper install`);
- **Arch, Manjaro, Arch Linux ARM**: `ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst` (`sudo pacman -U`);
- **Slackware64, Slackware ARM64**: `ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz` (`installpkg`);
- **AppImage**: `YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`;
- **Flatpak** (Linux x86_64): `YA-MS-...-linux-x86_64.flatpak` (`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`; নতুন প্যাকেজ ইনস্টল করে আপডেট করুন);
- **FreeBSD amd64** (পরীক্ষামূলক, পরীক্ষা করা হয়নি): `YA-MS-...-freebsd-amd64-sperimentale.tar.gz` (দেখুন `LEGGIMI-FREEBSD.txt`);
- **Alpine Linux** (musl): `YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`;
- **Raspberry Pi**: `ya-ms_..._arm64.deb` / `_armhf.deb` অথবা 64- ও 32-bit tar.gz;
- **Linux ARM** (যেমন Slackware ARM64, armv7l বোর্ড): `...-linux-arm64.tar.gz` অথবা `...-linux-armv7l.tar.gz`;
- **Mac**: `...-mac-apple-silicon.dmg` অথবা `...-mac-intel.dmg` (অথবা app.zip)। macOS প্রথমবার চালু হতে বাধা দিলে: System Settings > Privacy & Security > **Open Anyway**। macOS 11-13-এ: `...-mac-legacy-...` প্যাকেজ (.NET 8)।
- **Homebrew সহ Mac**: `brew tap ic8tem/tap`, `brew trust --cask ic8tem/tap/ya-ms`, `brew install --cask ic8tem/tap/ya-ms` (Applications/YA-MS-এ ইনস্টল হয়);

ডেটা প্রোগ্রামের পাশের `data` ফোল্ডারে থাকে। পূর্ণ নির্দেশনা **[উইকিতে](https://github.com/ic8tem/YA-MS/wiki)** এবং `LEGGIMI.txt`-এ।

1.8.0 থেকে YA-MS নিজেই GitHub-এ নতুন সংস্করণ খোঁজে এবং এক ক্লিকে আপডেট হয় (নিচে **Updates** বোতাম), `data` ফোল্ডার অক্ষত রেখে; প্রোগ্রামের কোনো ফাইল না থাকলে সেগুলো আবার ডাউনলোড করার প্রস্তাব দেয়।

## প্রধান উৎস
C. Cerrotta IC8TEM, G. Sartori IV3GTH, «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026 (Meteor scatter: বড় আয়োজন ছাড়াই সারা বছর VHF-এ পুরো ইউরোপের সঙ্গে কীভাবে যোগাযোগ করা যায়)। অন্যান্য উৎসের তালিকা প্রোগ্রামে ও উইকিতে আছে।

## বিল্ড
ইনস্টলারগুলো GitHub Actions (`.github/workflows/build.yml`) তৈরি করে যখনই `release` ব্রাঞ্চ আপডেট হয় (সংস্করণ `VERSION` ফাইল থেকে)। লোকালি: `dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`। সব ভাষার নথি আবার তৈরি হয় `tools/build_documenti.sh` দিয়ে।

রাডার ডেটা তাদের মালিকদের (University of Leipzig / IAP Kühlungsborn, Sodankylä Geophysical Observatory)।

## লাইসেন্স
YA-MS যেকোনো অবাণিজ্যিক ব্যবহারের জন্য বিনামূল্যে (ব্যক্তিগত, অ্যামেচার রেডিও, পড়াশোনা ও গবেষণা, স্কুল, সংগঠন ও সরকারি প্রতিষ্ঠানের জন্যও), PolyForm Noncommercial License 1.0.0-এর অধীনে (ফাইল [LICENSE.md](LICENSE.md); ইংরেজি পাঠটিই প্রামাণ্য)। লেখকের অনুমতি ছাড়া বাণিজ্যিক ব্যবহার অনুমোদিত নয়। এটি কোনো ওয়ারেন্টি ছাড়াই বিতরণ করা হয়। 1.8.27 পর্যন্ত সংস্করণগুলো GNU GPL-3.0-এর অধীনেই থাকে। নোটিশ ও তৃতীয় পক্ষের অংশ: [NOTICE.md](NOTICE.md)।

## প্রকল্পকে সহায়তা করুন
YA-MS বিনামূল্যে। যদি এটি আপনার কাজে লাগে, **[Ko-fi](https://ko-fi.com/ic8tem)**-এ আমাকে এক কাপ কফি কিনে দিতে পারেন।
