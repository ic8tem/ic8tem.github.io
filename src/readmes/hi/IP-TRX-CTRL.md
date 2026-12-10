<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

इंटरनेट के माध्यम से HF रेडियो का रिमोट कंट्रोल: AES-256 एन्क्रिप्शन के साथ दो-तरफ़ा ऑडियो (0.3.6 से Opus, पिछले संस्करणों और ब्राउज़र के साथ 8 kHz PCM), Hamlib या TCI के साथ CAT कंट्रोल (TCI पर रेडियो का ऑडियो भी, बिना साउंड कार्ड या केबल के), PTT (CAT, RTS, DTR, VOX, TCI), SSB में WAV संदेशों और CW में टेक्स्ट मैक्रो के साथ कीयर, CW वॉटरफ़ॉल और डिकोडर, split के साथ VFO B, TX पावर, कुछ भी इंस्टॉल किए बिना फ़ोन, टैबलेट या PC के ब्राउज़र से भी पहुँच (0.3.1 से), SWR सुरक्षा (चेतावनी और ट्रांसमिट लॉक), अधिकतम ट्रांसमिट समय, रेडियो के पास मौजूद व्यक्ति को प्राथमिकता, केवल सुनने वाले क्लाइंट, रेडियो नियंत्रण (NR, NB, Notch, ATT, प्रीएम्प, AGC, कंप्रेसर, स्क्वेल्च, ALC), बैंड, स्टेप और मेमोरी, रेडियो का पैनएडैप्टर (CI-V के माध्यम से Icom, TCI के माध्यम से SDR), सर्वर के साउंड कार्डों का म्यूट। क्लाइंट पर: स्थानीय rigctld और वर्चुअल ऑडियो केबल के साथ डिजिटल प्रोग्राम (WSJT-X, JTDX, fldigi…), सीरियल पोर्ट पर PTT फ़ुट स्विच और मैकेनिकल CW की, iambic कीयर के साथ USB और MIDI CW की (VBand, Vail), लॉगिंग प्रोग्रामों (GridTracker, JTAlert, Log4OM) को UDP पर भेजा गया QSO लॉग और ADIF निर्यात। सर्वर पर: एक व्यक्ति के ऑपरेट करते समय एक साथ कई श्रोता, और नेटवर्क से जुड़े Icom रेडियो (IC-7610, IC-9700, IC-705…) बिना USB केबल के, wfview की तरह (0.3.6 से)। 0.3.9 से: DeepCW न्यूरल नेटवर्क के साथ CW डिकोडिंग (नॉइज़ के नीचे भी, स्वचालित फ़ाइन ट्यूनिंग के साथ), कंट्रास्ट और पैलेट के साथ SkyRoof-शैली (VE3NEA) CW वॉटरफ़ॉल, कम RAM और राउटर खोजने में CPU की कोई बर्बादी नहीं। 0.3.8 से: MQTT ब्रोकरों से एन्क्रिप्टेड (TLS) लिंक, हर सत्र के लिए अस्थायी (ephemeral) कुंजियाँ और कोड प्रयासों पर एक वैश्विक सीमा। 0.3.7 से: आवाज़ और CW के लिए न्यूरल नॉइज़ रिडक्शन (HamNoise), PTT के बगल वाले बटन से VOX, वॉइस स्क्वेल्च, ऑपरेटर और श्रोताओं के बीच नोट्स, QSO रिकॉर्डिंग, PCP के साथ सीधा IPv6 कनेक्शन, बिना विंडो वाला सर्वर (headless Raspberry Pi, systemd सेवा) और लॉगिंग प्रोग्रामों के लिए WinKeyer एम्युलेशन। UPnP से खोले गए और बाहर से जाँचे गए पोर्ट, रिवर्स कनेक्शन और जहाँ संभव हो UDP पर ऑडियो।

दोनों PC के लिए एक ही प्रोग्राम: **सर्वर** (रेडियो यहाँ जुड़ा है) और **क्लाइंट** (ऑपरेटर)। भूमिकाएँ पहली बार शुरू करने पर चुनी जाती हैं और बदली जा सकती हैं।

संस्करण: Windows 10/11 64 और 32 बिट और ARM, Windows 7 SP1, 8 और 8.1 (64 और 32 बिट), Linux (Debian और व्युत्पन्न, Fedora, openSUSE, Arch, Slackware, Alpine, सभी के लिए AppImage), Raspberry Pi 64 और 32 बिट, macOS Apple Silicon और Intel।

## डाउनलोड

फ़ाइलें **Releases** पेज पर हैं; हर रिलीज़ के शीर्ष पर «अपने सिस्टम के लिए संस्करण डाउनलोड करें» तालिका है जिसमें हर पैकेज का सीधा लिंक है।

| डिस्ट्रीब्यूशन | डाउनलोड करने के लिए फ़ाइल | स्वयं अपडेट होता है | टिप्पणियाँ |
|---|---|---|---|
| **Windows 64 बिट** | `IP-TRX-CTRL-…-win-x64-setup.exe` (पोर्टेबल: `…-win-x64-portatile.zip`) | हाँ | Hamlib शामिल; सेटअप डिजिटल प्रोग्रामों के लिए VB-CABLE वर्चुअल ऑडियो केबल भी प्रदान करता है |
| **Windows 32 बिट** | `IP-TRX-CTRL-…-win-x86-setup.exe` (पोर्टेबल: `…-win-x86-portatile.zip`) | हाँ | Hamlib शामिल |
| **Windows 7 SP1, 8, 8.1** (64 और 32 बिट) | `IP-TRX-CTRL-…-win7-x64-setup.exe` या `…-win7-x86-setup.exe` (पोर्टेबल: `…-win7-x64-portatile.zip`, `…-win7-x86-portatile.zip`) | हाँ | 0.3.5 से, .NET 6 के साथ (इन Windows संस्करणों पर चलने वाला अंतिम); Hamlib शामिल। `-win-` पैकेजों के लिए Windows 10 या 11 आवश्यक है |
| **Windows ARM** (Snapdragon) | `IP-TRX-CTRL-…-win-arm64-setup.exe` (पोर्टेबल: `…-win-arm64-portatile.zip`) | हाँ | Hamlib शामिल (x64 rigctld, Windows 11 एम्युलेशन द्वारा चलाया जाता है) |
| **Debian, Ubuntu, Mint** (x86_64) | `ip-trx-ctrl_…_amd64.deb` | नहीं, सूचना देता है | `sudo apt install ./<file>.deb` Hamlib भी इंस्टॉल करता है |
| **Fedora, openSUSE, RHEL** | `ip-trx-ctrl-….x86_64.rpm` (या `.aarch64.rpm`, `.armv7hl.rpm`) | नहीं, सूचना देता है | `sudo dnf install ./<file>.rpm` या `sudo zypper install ./<file>.rpm`; Hamlib अनुशंसित (`hamlib`) |
| **Arch, Manjaro, EndeavourOS, Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst` (या `-aarch64`) | नहीं, सूचना देता है | `sudo pacman -U ./<file>.pkg.tar.zst` Hamlib भी इंस्टॉल करता है |
| **Slackware** (x86_64 और ARM64) | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz` (या `-aarch64-`) | नहीं, सूचना देता है | root के रूप में `installpkg <file>.txz` (बाद के संस्करण: `upgradepkg`); Hamlib SlackBuilds से |
| **कोई भी Linux** (x86_64 और ARM64) | `IP-TRX-CTRL-…-x86_64.AppImage` (या `-aarch64`) | हाँ | एक ही फ़ाइल: इसे executable बनाएँ और चलाएँ; Hamlib और ALSA सिस्टम से |
| **Linux x86_64 पोर्टेबल** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | हाँ | अनपैक करें और चलाएँ; Hamlib पैकेज मैनेजर से |
| **Linux i686** (32 बिट) | — | — | उपलब्ध नहीं: .NET 8, जिस पर प्रोग्राम बना है, PC पर 32-बिट Linux के लिए मौजूद नहीं है |
| **Alpine Linux** (musl, x86_64 और ARM64) | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz` (या `-linux-musl-arm64-`) | हाँ | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi (ARM)** | `ip-trx-ctrl_…_arm64.deb` (Raspberry Pi OS 64 बिट) या `…_armhf.deb` (32 बिट) | नहीं, सूचना देता है | `sudo apt install ./<file>.deb` Hamlib भी इंस्टॉल करता है; स्वचालित अपडेट के लिए पोर्टेबल `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` है |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` या `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | पोर्टेबल वाला होता है | Hamlib SlackBuilds से (`hamlib`) |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`, `ip-trx-ctrl-….armv7hl.rpm` या `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | पोर्टेबल वाला होता है | 32-बिट ARM; Hamlib पैकेज मैनेजर से |
| **FreeBSD amd64** | — | — | उपलब्ध नहीं: .NET 8 का कोई आधिकारिक FreeBSD संस्करण नहीं है (केवल समुदाय बिल्ड, जो ट्रांसमीटर को नियंत्रित करने वाले प्रोग्राम के लिए उपयुक्त नहीं हैं) |
| **macOS** | `…-osx-arm64.dmg` (Apple Silicon) या `…-osx-x64.dmg` (Intel); केवल ऐप: `…-app.zip` | हाँ, यदि ऐप Applications या किसी अन्य लिखने योग्य फ़ोल्डर में है | Hamlib `brew install hamlib` से; पहली बार शुरू करने पर ऐप पर राइट-क्लिक › Open |

### पैकेज मैनेजर से इंस्टॉल करें

**macOS — Homebrew** (Apple Silicon और Intel, [ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)):

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget**: `winget install ic8tem.IP-TRX-CTRL` (x64, x86 और ARM64), जैसे ही Microsoft पैकेज स्वीकार कर ले ([अनुरोध](https://github.com/microsoft/winget-pkgs/pull/494933))।

## स्वचालित अपडेट

**0.3.2** से प्रोग्राम स्वयं अपडेट होता है। शुरू होने पर और फिर हर 6 घंटे में यह यहाँ GitHub पर प्रकाशित नवीनतम संस्करण की जाँच करता है; यदि वह नया है, तो PC के लिए पैकेज डाउनलोड करता है, उसका आकार और SHA-256 फ़िंगरप्रिंट जाँचता है और नए संस्करण में रीस्टार्ट होता है। यह ऐसा **केवल तब करता है जब कोई सत्र नहीं चल रहा हो और कुछ भी ट्रांसमिट नहीं हो रहा हो**: यदि कोई सत्र खुला है, तो नया संस्करण प्रतीक्षा करता है और सत्र समाप्त होते ही इंस्टॉल हो जाता है। चालू छोड़ा गया सर्वर उन्हीं सेटिंग्स के साथ स्वयं अपडेट और रीस्टार्ट होता है। सेटिंग्स, कुंजियाँ, पेयरिंग और लॉग को छुआ नहीं जाता।

ये स्वयं अपडेट होते हैं: Windows इंस्टॉलर और पोर्टेबल zip, पोर्टेबल tar.gz आर्काइव (Linux, Raspberry Pi, Alpine), AppImage, Mac पर IP-TRX-CTRL.app (Applications या किसी अन्य फ़ोल्डर में ले जाया गया जिसमें उपयोगकर्ता लिख सकता है)।

सिस्टम पैकेज मैनेजरों के पैकेज स्वयं अपडेट **नहीं** होते: **.deb** (Debian, Ubuntu, Mint, Raspberry Pi OS), **.rpm** (Fedora, openSUSE), **Arch** और **Slackware**। ये root द्वारा `/opt` में इंस्टॉल किए जाते हैं और पैकेज मैनेजर के होते हैं: प्रोग्राम केवल नए संस्करण की सूचना दिखाता है, और आप उसे पहली बार वाले उसी कमांड से इंस्टॉल करते हैं। यदि आप स्वचालित अपडेट चाहते हैं, तो AppImage या पोर्टेबल tar.gz का उपयोग करें।

इन्हें **Settings › Main window** («Automatic updates» बॉक्स) में बंद किया जा सकता है: सूचना बनी रहती है, «Update now» बटन के साथ। 0.3.0 और 0.3.1 स्वयं अपडेट नहीं होते: 0.3.2 को एक बार हाथ से इंस्टॉल करें, और बाद के संस्करण अपने आप आ जाएँगे। एक ही प्रोटोकॉल के नए संस्करण पुराने संस्करणों से बात करते हैं; यदि किसी दिन प्रोटोकॉल बदलता है, तो दोनों PC पहली जाँच पर (शुरू होने पर या 6 घंटे के भीतर) स्वयं को एक जैसा कर लेते हैं।

आप कुछ भी इंस्टॉल किए बिना **ब्राउज़र** का भी उपयोग कर सकते हैं (0.3.1 से): देखें [docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md)।

## त्रुटियाँ और लॉग

प्रोग्राम त्रुटियाँ `errori.log` में और कनेक्शन लॉग `sessioni.log` में लिखता है, डेटा फ़ोल्डर में:

- Windows: `%APPDATA%\IP-TRX-CTRL` (Win+R, पाथ टाइप करें और Enter दबाएँ)
- Linux और Raspberry Pi: `~/.config/IP-TRX-CTRL`
- macOS: `~/.config/IP-TRX-CTRL`

प्रोग्राम से: **Settings › Open data folder**। किसी समस्या की रिपोर्ट करने के लिए एक **Issue** खोलें और `errori.log` संलग्न करें (और कनेक्शन समस्याओं के लिए `sessioni.log`)। विवरण `docs/Registri-e-risoluzione-problemi.md` में।

दस्तावेज़ीकरण `docs` फ़ोल्डर में है। तृतीय-पक्ष घटकों के लाइसेंस नोट `THIRD-PARTY-NOTICES.txt` में और प्रोग्राम की «About and licenses» विंडो में हैं।

घोषित उपयोग: एमेच्योर रेडियो गतिविधि।

## संगत संस्करण

सर्वर और क्लाइंट के संस्करण एक ही प्रोटोकॉल के होने चाहिए:

| संस्करण | प्रोटोकॉल | किसके साथ संगत |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | केवल 0.1.x |
| 0.2.0 – 0.2.8 | 2 | सभी 0.2.x (कुछ फ़ंक्शनों के लिए दोनों PC पर न्यूनतम संस्करण आवश्यक है) |
| 0.3.0 – 0.3.9 | 3 | केवल 0.3.x (10-अंकीय संख्या, स्थिर सर्वर कोड, सर्वर पर कई क्लाइंट, ट्रांसमिट सुरक्षा, पैनएडैप्टर; 0.3.1 से ब्राउज़र पहुँच; 0.3.2 से स्वचालित अपडेट) |

विवरण और स्वचालित जाँच: [docs/Versioni-compatibili.md](docs/Versioni-compatibili.md)।

## प्रोजेक्ट का समर्थन करें

IP-TRX-CTRL निःशुल्क है। यदि आपको यह उपयोगी लगे और आप इसके विकास का समर्थन करना चाहें: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)।

## लाइसेंस

IP-TRX-CTRL फ़्री सॉफ़्टवेयर है, Copyright (C) 2026 Costantino Cerrotta IC8TEM, **GNU Affero General Public License संस्करण 3 या बाद के** (AGPL-3.0-or-later, फ़ाइल [`LICENSE`](LICENSE)) के तहत वितरित, बिना किसी वारंटी के। यह नेटवर्क पर उपयोग किए जाने वाले प्रोग्रामों के लिए एक अतिरिक्त धारा के साथ GPL 3 है: जो कोई प्रोग्राम को संशोधित करता है और दूसरों को अपना संस्करण नेटवर्क पर उपयोग करने देता है (उदाहरण के लिए «Browser access» पेज), उसे उन्हें सोर्स कोड भी देना होगा। 0.3.6 से; 0.3.5 तक के संस्करण GPL 3.0 या बाद के तहत बने रहते हैं। अन्य प्रोजेक्टों का GPL 3 कोड (उदाहरण के लिए wfview) अब भी उपयोग किया जा सकता है, क्योंकि दोनों लाइसेंसों को मिलाया जा सकता है। तृतीय-पक्ष घटकों के लाइसेंस `THIRD-PARTY-NOTICES.txt` में हैं।
