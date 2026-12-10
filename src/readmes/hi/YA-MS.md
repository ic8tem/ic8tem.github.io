<!-- src: 48edb74d944c -->
# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

**YA-MS** एमेच्योर रेडियो **मीटियोर स्कैटर** संपर्कों (50–432 MHz) के लिए उल्का बौछारों (meteor showers) की एफ़िशिएंसी की गणना लाइव और पूर्वानुमान के रूप में करता है: रेडिएंट कहाँ हैं, कौन से हॉट स्पॉट उपयोग करने हैं, पाथ कब सबसे अच्छा काम करता है और कितना सिग्नल पहुँचता है।
लेखक: Costantino Cerrotta IC8TEM। निःशुल्क, Windows, Linux, Raspberry Pi और Mac के लिए। इंटरफ़ेस 37 भाषाओं में (27/11/2026 को स्लोवाक जोड़ी गई), विकी और मैनुअल 36 भाषाओं में।

![पूर्वानुमान गणना: आकाश दृश्य, पाथ मानचित्र और हॉट स्पॉट](docs/screenshots/readme/en-1.png)

## यह क्या करता है
- **पूर्वानुमान गणना**: रेडिएंट के साथ आकाश दृश्य, Hot A / Hot B के साथ पाथ मानचित्र, एंटीना लोब, PREV ज़ोन और सबसे अच्छी दिशाएँ (headings); चुने गए क्षण पर एफ़िशिएंसी के साथ एक सारांश पट्टी (तारीख और −12 से +36 h तक के घंटे)।
- हर बौछार के लिए घंटे-दर-घंटे **एफ़िशिएंसी गणना**, DH9GCD सूत्र से तुलना के साथ, तैयार सेटिंग्स *Cautious* (डिफ़ॉल्ट) और *As DJ5HG* के साथ।
- **ज्यामिति और पाथ लॉस**: पाथ लॉस (McKinley, ITU-R P.843) और सतर्क मानों के साथ लिंक बजट।
- **लाइव डेटा**: SKiYMET मीटियोर रडारों (Collm, Sodankylä) का फ़्लक्स 50/144/432 MHz पर अनुमान के साथ, GRAVES रडार, DX cluster, Reverse Beacon Network और PSKReporter (MQTT भी) से MS स्पॉट का संग्रह, मानचित्र पर लाइव ट्रैफ़िक।
- **तकनीकी दस्तावेज़**: तुलनाओं के साथ स्रोत, गणना मैनुअल और सभी समीकरणों के साथ एफ़िशिएंसी की व्याख्या।

![घंटेवार एफ़िशिएंसी गणना](docs/screenshots/readme/en-2.png)

![मीटियोर रडार फ़्लक्स](docs/screenshots/readme/en-3.png)

## इंस्टॉलेशन
**[Releases](https://github.com/ic8tem/YA-MS/releases/latest)** पेज से:
- **Windows**: `...-windows-x64-setup.exe` (32-बिट: `...-windows-x86-setup.exe`, ARM/Snapdragon: `...-windows-arm64-setup.exe`) या पोर्टेबल zip;
- **Linux**: `ya-ms_..._amd64.deb` या `...-linux-x64.tar.gz`;
- **Fedora, openSUSE**: `ya-ms-....x86_64.rpm` या `.aarch64.rpm` / `.armv7hl.rpm` (`sudo dnf install` / `sudo zypper install`);
- **Arch, Manjaro, Arch Linux ARM**: `ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst` (`sudo pacman -U`);
- **Slackware64, Slackware ARM64**: `ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz` (`installpkg`);
- **AppImage**: `YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`;
- **Flatpak** (Linux x86_64): `YA-MS-...-linux-x86_64.flatpak` (`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`; अपडेट करने के लिए नया पैकेज इंस्टॉल करें);
- **FreeBSD amd64** (प्रायोगिक, परीक्षण नहीं किया गया): `YA-MS-...-freebsd-amd64-sperimentale.tar.gz` (देखें `LEGGIMI-FREEBSD.txt`);
- **Alpine Linux** (musl): `YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`;
- **Raspberry Pi**: `ya-ms_..._arm64.deb` / `_armhf.deb` या 64- और 32-बिट tar.gz;
- **Linux ARM** (उदा. Slackware ARM64, armv7l बोर्ड): `...-linux-arm64.tar.gz` या `...-linux-armv7l.tar.gz`;
- **Mac**: `...-mac-apple-silicon.dmg` या `...-mac-intel.dmg` (या app.zip)। यदि macOS पहली बार चलाने को रोकता है: System Settings > Privacy & Security > **Open Anyway**। macOS 11-13 पर: `...-mac-legacy-...` पैकेज (.NET 8)।
- **Homebrew के साथ Mac**: `brew tap ic8tem/tap`, `brew trust --cask ic8tem/tap/ya-ms`, `brew install --cask ic8tem/tap/ya-ms` (Applications/YA-MS में इंस्टॉल होता है);

डेटा प्रोग्राम के पास वाले `data` फ़ोल्डर में रहता है। पूरे निर्देश **[विकी](https://github.com/ic8tem/YA-MS/wiki)** में और `LEGGIMI.txt` में।

1.8.0 से YA-MS स्वयं GitHub पर नए संस्करण की जाँच करता है और एक क्लिक से अपडेट होता है (नीचे **Updates** बटन), `data` फ़ोल्डर को सुरक्षित रखते हुए; यदि प्रोग्राम फ़ाइलें गायब हों तो वह उन्हें फिर से डाउनलोड करने की पेशकश करता है।

## मुख्य स्रोत
C. Cerrotta IC8TEM, G. Sartori IV3GTH, «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026 (मीटियोर स्कैटर: बिना बड़े साधनों के पूरे साल VHF पर पूरे यूरोप तक कैसे पहुँचें)। अन्य स्रोत प्रोग्राम में और विकी में सूचीबद्ध हैं।

## बिल्ड करना
इंस्टॉलर GitHub Actions (`.github/workflows/build.yml`) द्वारा बनाए जाते हैं जब भी `release` ब्रांच अपडेट होती है (संस्करण `VERSION` फ़ाइल से)। स्थानीय रूप से: `dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`। सभी भाषाओं के दस्तावेज़ `tools/build_documenti.sh` से फिर से बनाए जाते हैं।

रडार डेटा उनके स्वामियों का है (University of Leipzig / IAP Kühlungsborn, Sodankylä Geophysical Observatory)।

## लाइसेंस
YA-MS किसी भी गैर-व्यावसायिक उपयोग (व्यक्तिगत, एमेच्योर रेडियो, अध्ययन और शोध, स्कूलों, संघों और सार्वजनिक निकायों द्वारा भी) के लिए PolyForm Noncommercial License 1.0.0 के तहत निःशुल्क है (फ़ाइल [LICENSE.md](LICENSE.md); अंग्रेज़ी पाठ प्रामाणिक है)। लेखक की अनुमति के बिना व्यावसायिक उपयोग की अनुमति नहीं है। यह बिना किसी वारंटी के वितरित किया जाता है। 1.8.27 तक के संस्करण GNU GPL-3.0 के तहत बने रहते हैं। सूचना और तृतीय-पक्ष भाग: [NOTICE.md](NOTICE.md)।

## प्रोजेक्ट का समर्थन करें
YA-MS निःशुल्क है। यदि आपको यह उपयोगी लगे, तो आप मुझे **[Ko-fi](https://ko-fi.com/ic8tem)** पर एक कॉफ़ी पिला सकते हैं।
