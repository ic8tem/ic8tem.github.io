<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – E लेयर से जुड़े VHF प्रोपेगेशन मोड का विश्लेषण: स्पोरेडिक-E (मल्टी-हॉप और अंतरमहाद्वीपीय भी), FAI, मीटियोर स्कैटर (YA-MS प्रोग्राम अंतर्निहित) और रेडियो ऑरोरा।
लेखक: Costantino Cerrotta IC8TEM। .NET 8 + Avalonia, YA-MS जैसा ही रूप।
AppData में कोई डेटा नहीं: सब कुछ प्रोग्राम के पास वाले `data` फ़ोल्डर में रहता है।

## डिस्ट्रीब्यूशन और अपडेट

| सिस्टम | पैकेज (Releases पेज) | स्वचालित अपडेट |
|---|---|---|
| Windows 10 और 11: 64 बिट, 32 बिट, ARM64 (Snapdragon) | `-win-x64-setup.exe`, `-win-x86-`, `-win-arm64-` या पोर्टेबल zip | हाँ |
| Windows 7 SP1, 8 और 8.1 (64 और 32 बिट, .NET 6) | `-win7-x64-setup.exe`, `-win7-x86-` या पोर्टेबल zip `-win7-...` | हाँ |
| Mac Apple Silicon और Intel | `-osx-arm64.dmg`, `-osx-x64.dmg` या `-app.zip` | हाँ |
| कोई भी Linux x86_64 और aarch64 | `.AppImage` या `-linux-x64-portatile.tar.gz`, `-linux-arm64-portatile.tar.gz` | हाँ |
| Raspberry Pi OS 64 और 32 बिट, Linux armv7l | `-linux-arm64-`, `-linux-arm-`, `-linux-armv7l-portatile.tar.gz` | हाँ |
| Alpine Linux (musl) x86_64 और aarch64 | `-alpine-x64-portatile.tar.gz`, `-alpine-arm64-portatile.tar.gz` | हाँ |
| Debian, Ubuntu, Mint, Raspberry Pi OS | `_amd64.deb`, `_arm64.deb`, `_armhf.deb` | **नहीं**: नया `.deb` इंस्टॉल करें |
| Fedora, openSUSE | `.x86_64.rpm`, `.aarch64.rpm`, `.armv7hl.rpm` | **नहीं**: नया `.rpm` इंस्टॉल करें |
| Arch, Manjaro, EndeavourOS, Arch Linux ARM | `-x86_64.pkg.tar.zst`, `-aarch64.pkg.tar.zst` | **नहीं**: नया पैकेज इंस्टॉल करें |
| Slackware x86_64 और ARM64 | `-x86_64-1_ic8tem.txz`, `-aarch64-1_ic8tem.txz` | **नहीं**: नए पैकेज के साथ `upgradepkg` |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**प्रायोगिक, परीक्षण नहीं किया गया**) | हाँ, यदि प्रोग्राम शुरू हो जाए |

स्वचालित, मौन अपडेट हर पैकेज के साथ काम करते हैं **सिवाय सिस्टम पैकेज मैनेजरों वाले पैकेजों के** (`.deb`, `.rpm`, Arch, Slackware): वहाँ प्रोग्राम नए संस्करण की सूचना देता है, जिसे आप पहली बार की तरह नए पैकेज से इंस्टॉल करते हैं।
Linux i686 (32-बिट PC) और OpenBSD के लिए कोई संस्करण नहीं है, क्योंकि उन सिस्टमों के लिए .NET मौजूद नहीं है।

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| टैब | सामग्री |
|---|---|
| SPORADIC-E | अज़ीमुथल मानचित्र (एकल हॉप या अधिकतम दूरी) या आयताकार मानचित्र, दोनों स्टेशनों के पहले हॉप के साथ स्पॉट, Maidenhead वर्गों पर Es बादल, IK3XTV की हॉप तालिका, 144 MHz नियम |
| BENCHMARK Es | एक पूरा ADIF लॉग (अन्य स्टेशनों का भी): दिन और घंटे के अनुसार QSO, सेक्टर के अनुसार स्किप, foEs, मल्टी-हॉप जाँच, बादलों की गति |
| IONOSONDES | GIRO आयनोसोंडों से लाइव foEs, foF2 और MUF(D) (हर 15 मिनट), 24-घंटे का चार्ट, 1000-2400 km पर स्पोरेडिक-E MUF खुलने वाले बैंडों के साथ, स्पॉट से प्राप्त foEs से तुलना |
| Es CLOUDS OVER TIME | 1-4° सेलों पर क़दम-दर-क़दम (5-15 मिनट) Es बादल, Chartier 2022 विधि से न्यूनतम foEs और NmE, सत्र के स्पॉट, किसी ADIF लॉग या CSV स्पॉट से |
| 50 MHz मल्टी-हॉप शृंखलाएँ | SPORADIC-E के अंदर, Multi-hop precursors: लगभग 50 MHz की MUF वाले पहले और अंतिम छोटे हॉप और केंद्रीय हॉप (IC8TEM की शर्तें), आपके QTH से शृंखलाएँ, पूरी दुनिया में गलियारे और «बादल खोजें» (केवल जहाँ स्टेशन हैं), आपके अपने सिग्नल का प्रक्षेपण (गुलाबी बिंदु), ऊपर चेतावनी, CSV स्पॉट के साथ 50 MHz BENCHMARK में जाँच; लगभग 4700 km तक समान डबल हॉप («2 =» हॉप, ITU-R P.534-6) |
| FAI | स्टेशनों की एक जोड़ी के लिए स्कैटर बिंदुओं की स्कैटर ट्रेल और आइसो-रिफ़्लेक्शन वक्र (IGRF-14) |
| METEOR SCATTER | पूरा YA-MS (नवीनतम संस्करण) |
| AURORA | OVATION ओवल, Kp, सौर वायु (NOAA SWPC), ऑरोरल स्कैटर ट्रेल और आइसो-रिफ़्लेक्शन, गणना के साथ <AU>/<AUR> स्पॉट |
| DATA COLLECTION | 3 telnet सत्र (आपकी पसंद का cluster, RBN, PSKReporter के साथ DM4X cluster), PSKReporter MQTT, WSJT-X UDP, एकत्रित स्पॉट, CALL3 आर्काइव |
| SETTINGS | सामान्य विकल्प (स्टेशन, भाषा, रंग, फ़ॉन्ट, महाद्वीप, समय, अपडेट) और टैबों के बीच स्पॉट की छँटाई, फ़िल्टरों और एक-पंक्ति परीक्षण के साथ |
| ADIF LOG | वर्क किए गए और कन्फ़र्म वर्ग, 28 MHz से ऊपर बैंड-दर-बैंड |
| SOURCES | प्रोग्राम द्वारा उद्धृत स्रोत |
| SUMMARY OF CALCULATION CHOICES / USER MANUAL / TECHNICAL REPORT | सूत्र और गणना के विकल्प, विस्तृत उपयोगकर्ता मैनुअल, विकल्पों पर तकनीकी रिपोर्ट (Word में निर्यात योग्य) |
| HOP TABLE | 500 से 12000 km (100 km के क़दम) तक 50 MHz पर कितने हॉप चाहिए, हर हॉप के foEs और स्रोतों के साथ (Word में निर्यात योग्य) |

मुख्य स्रोत: G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011);
https://qsl.net/ic8fax/page4.html; F. Egano IK3XTV की Es हॉप तालिका।

## बिल्ड करना
इंस्टॉलर GitHub Actions (`.github/workflows/build.yml`) द्वारा `release` ब्रांच के हर अपडेट पर बनाए जाते हैं
(संस्करण `VERSION` फ़ाइल से)। `main` पर हर push पर: Linux पर जाँच बिल्ड, `ci-log` ब्रांच पर लॉग
और `ci-screenshots` ब्रांच पर टैबों के स्क्रीनशॉट।
स्थानीय रूप से: `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`; Linux पैकेज `installer/make-deb.sh`, `make-rpm.sh`, `make-arch.sh`, `make-txz.sh`, `make-appimage.sh` से।
Word दस्तावेज़: `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`।

## धन्यवाद
50 MHz स्पोरेडिक-E के विकास के लिए: Johan IW2DNI और Fabio IZ7NLJ।

## लाइसेंस
E-LAYER ANALYZER फ़्री सॉफ़्टवेयर है: आप इसे GNU General Public License संस्करण 3 ([COPYING](COPYING)) की शर्तों के तहत पुनर्वितरित और संशोधित कर सकते हैं, YA-MS की तरह, जो इस प्रोग्राम में शामिल है। यह बिना किसी वारंटी के वितरित किया जाता है। बाहरी स्रोतों का डेटा उनके संबंधित निकायों की संपत्ति बना रहता है, उनकी अपनी शर्तों के तहत (उदाहरण के लिए GIRO आयनोसोंड डेटा, CC BY-NC-SA 4.0, केवल गैर-व्यावसायिक उपयोग); सूची SOURCES टैब में है।

### लाइसेंस जाँच (23/11/2026)
- **कोड**: GNU GPL-3.0; `COPYING` Free Software Foundation का आधिकारिक, अपरिवर्तित पाठ है, और GitHub लाइसेंस को पहचानता है।
- **शामिल लाइब्रेरी**: Avalonia 11.2.3 (MIT), Inter फ़ॉन्ट (SIL Open Font License 1.1), .NET runtime (MIT): सभी GPL-3.0 के साथ संगत।
- **पैकेज में शामिल डेटा**: IGRF-14 गुणांक (IAGA, NOAA NCEI द्वारा कॉपीराइट से मुक्त सरकारी सामग्री के रूप में वितरित); JTDX `call3.txt` (कॉलसाइन → लोकेटर आर्काइव, स्रोत [21])।
- **प्रोग्राम चलते समय डाउनलोड किया गया डेटा** (पैकेज में शामिल नहीं): Natural Earth (सार्वजनिक डोमेन); NOAA SWPC (अमेरिकी सरकारी डेटा, सार्वजनिक डोमेन); GIRO आयनोसोंड (CC BY-NC-SA 4.0, केवल गैर-व्यावसायिक उपयोग); APRS-IS केवल पढ़ने के लिए, बिना पासवर्ड और बिना पैकेट भेजे; सार्वजनिक DX cluster, RBN और PSKReporter स्पॉट। स्पॉट आर्काइव उपयोगकर्ता के कंप्यूटर पर ही रहता है।

## प्रोजेक्ट का समर्थन करें
E-LAYER ANALYZER निःशुल्क है। यदि आपको यह उपयोगी लगे तो आप मुझे **[Ko-fi](https://ko-fi.com/ic8tem)** पर एक कॉफ़ी पिला सकते हैं।
