<!-- src: 403c441b1598 -->
[Italiano](README.md) · **English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# YA-NEC

Windows, Linux और macOS के लिए **NEC-2 वायर एंटीना सिम्युलेटर** (C#, .NET 8, Avalonia)।
लेखक: Costantino Cerrotta **IC8TEM**।

> *इस प्रोग्राम की कहानी आप लिखेंगे: अपने प्रोजेक्ट्स, अपने विचारों, अपनी सूझ-बूझ, अपनी खोजों और अपनी निश्चितताओं से।*

इसका इंजन **nec2c** (Lawrence Livermore National Laboratory का NEC-2) का C# अनुवाद है, जिसे हर रिलीज़ पर nec2c और EZNEC से जाँचा जाता है। यह **NEC (.nec)**, **MMANA (.maa)**, **AutoEZ (.weq)**, **EZNEC (.ez)**, **K6STI YO/AO (.yag, .ant)** मॉडल और अपना **.yanec** फ़ॉर्मैट खोलता है।

विशेषताएँ: इम्पीडेंस, SWR, गेन, 2D और 3D पैटर्न, फ़्रीक्वेंसी स्वीप और Smith चार्ट; EZNEC की तरह टेलीस्कोपिक (स्टेप्ड-डायमीटर) ट्यूबिंग के लिए Leeson करेक्शन; ग्राउंड (परफ़ेक्ट, रिफ़्लेक्शन कोएफ़िशिएंट, Sommerfeld, रेडियल स्क्रीन); वेरिएबल, फ़ॉर्मूले और ऑप्टिमाइज़र; 40 से अधिक कैलकुलेटर (DL6WU लंबी Yagi, Quagi, LPDA, Moxon, हेक्सबीम, मल्टीबैंड डाइपोल और Yagi, फ़ोर-स्क्वेयर, वर्टिकल, डिश और फ़ीड, एलिमेंट ब्रैकेट और भी बहुत कुछ); रिसीविंग एंटीना और RDF; नॉइज़, G/T और स्टैकिंग; कोएक्स चार्ट, मैचिंग लाइनें और बैलन; इनपुट डेटा की जाँच। हर गणना का विकल्प और हर चेकबॉक्स [मैनुअल](doc/Manuale_d_uso.pdf) में समझाया गया है, जो प्रोग्राम के अंदर भी उपलब्ध है (Manual टैब)। अधिक जानकारी [Wiki](https://github.com/ic8tem/YA-NEC/wiki) में।

**भाषा:** इंटरफ़ेस 37 भाषाओं में उपलब्ध है (Language मेन्यू, ऊपर दाईं ओर); Wiki भी। मैनुअल इतालवी में है।

## स्क्रीनशॉट

<table><tr><td width="50%" align="center"><a href="docs/screenshots/struttura-3d.png"><img src="docs/screenshots/struttura-3d.png" alt="करंट और लोब के साथ 3D संरचना"></a><br><sub>करंट और लोब के साथ 3D संरचना</sub></td><td width="50%" align="center"><a href="docs/screenshots/terreno-reale.png"><img src="docs/screenshots/terreno-reale.png" alt="DEM प्रोफ़ाइल पर HFTA-शैली का वास्तविक भू-भाग"></a><br><sub>DEM प्रोफ़ाइल पर HFTA-शैली का वास्तविक भू-भाग</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/ricezione-rdf.png"><img src="docs/screenshots/ricezione-rdf.png" alt="रिसेप्शन: RDF, DMF और नॉइज़"></a><br><sub>रिसेप्शन: RDF, DMF और नॉइज़</sub></td><td width="50%" align="center"><a href="docs/screenshots/tolleranze.png"><img src="docs/screenshots/tolleranze.png" alt="निर्माण टॉलरेंस (Monte Carlo)"></a><br><sub>निर्माण टॉलरेंस (Monte Carlo)</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/cavo-balun.png"><img src="docs/screenshots/cavo-balun.png" alt="केबल और बैलन: कॉमन-मोड करंट"></a><br><sub>केबल और बैलन: कॉमन-मोड करंट</sub></td><td width="50%" align="center"><a href="docs/screenshots/yagi-incrociate.png"><img src="docs/screenshots/yagi-incrociate.png" alt="क्रॉस्ड Yagi: RHCP, LHCP, एक्सियल रेशियो"></a><br><sub>क्रॉस्ड Yagi: RHCP, LHCP, एक्सियल रेशियो</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/vento.png"><img src="docs/screenshots/vento.png" alt="यांत्रिक गणनाएँ: हवा (NTC 2018)"></a><br><sub>यांत्रिक गणनाएँ: हवा (NTC 2018)</sub></td><td width="50%" align="center"><a href="docs/screenshots/divisori.png"><img src="docs/screenshots/divisori.png" alt="पावर डिवाइडर और फ़ेज़िंग लाइनें"></a><br><sub>पावर डिवाइडर और फ़ेज़िंग लाइनें</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/carichi-hf.png"><img src="docs/screenshots/carichi-hf.png" alt="HF लोड: ट्रैप और कॉइल"></a><br><sub>HF लोड: ट्रैप और कॉइल</sub></td><td width="50%" align="center"><a href="docs/screenshots/smith.png"><img src="docs/screenshots/smith.png" alt="Smith चार्ट"></a><br><sub>Smith चार्ट</sub></td></tr></table>

## 1.7 में नया क्या है

- **नए कैलकुलेटर**: ट्यूनिंग गाइड के साथ 2-3 एलिमेंट HF Yagi, इंटरलेस्ड डुअल-बैंड Yagi, ट्रैप मल्टीबैंड वर्टिकल, 160 m के लिए इनवर्टेड L / T, टावर पर हाफ़-स्लोपर, ब्रॉडबैंड डाइपोल, रिले मल्टीबैंड डाइपोल, लीनियर लोडिंग, हार्मोनिक्स पर रेज़ोनेंट वायर, Smith चार्ट के साथ गामा मैच और स्टब मैचिंग।
- बिना फ़ीड वाले बैंडों की लाइनों और डीकपलिंग लाइनों के साथ **मल्टीबैंड क्वाड**; **मैग्नेटिक लूप** आयताकार, समानांतर टर्न्स के साथ, ट्रांसफ़ॉर्मर के साथ और L नेटवर्क के साथ; वायर सामग्री और FT-82-43 के साथ **वायर एंटीना**।
- प्रभावी क्षेत्रफल (effective area) के साथ **स्टैक**; **SWR** जो दिखाता है कि R किस ओर है; किसी लोकेटर की ओर टेक-ऑफ़ एंगल के साथ **वास्तविक भू-भाग**; कॉइल और ट्रैप वाले कैलकुलेटरों में एफ़िशिएंसी; नया **Tips** टैब।
- **1.7.1**: 3D संरचना में क्लिक करने योग्य ऊँचाइयाँ; Patterns में स्टैक की स्पेसिंग लाइव बदलती है।
- **1.7.2 (सुरक्षा)**: स्वचालित अपडेट केवल YA-NEC द्वारा हस्ताक्षरित पैकेज ही इंस्टॉल करता है; जानबूझकर तैयार की गई फ़ाइलें अब प्रोग्राम को बंद नहीं करतीं।

पिछले संस्करणों (1.1 से 1.6) में क्या नया था, यह [रिलीज़ नोट्स](https://github.com/ic8tem/YA-NEC/releases), [Wiki](https://github.com/ic8tem/YA-NEC/wiki) और मैनुअल में है।

## डाउनलोड

**[Releases](https://github.com/ic8tem/YA-NEC/releases)** पेज से अपने प्लेटफ़ॉर्म के लिए zip डाउनलोड करें, उसे किसी **लिखने योग्य फ़ोल्डर** में निकालें (उदाहरण के लिए `C:\YA-NEC` या `~/YA-NEC`) और `YA-NEC.exe` चलाएँ (Linux और macOS: `YA-NEC`)। .NET इंस्टॉल करने की आवश्यकता नहीं है। सेटिंग्स और डेटा प्रोग्राम के पास वाले `data` फ़ोल्डर में रहते हैं: न AppData, न रजिस्ट्री।

| सिस्टम | पैकेज |
|---|---|
| Windows 10/11 64-बिट | `YA-NEC-<version>-windows-x64-portatile.zip` |
| Windows 10/11 32-बिट | `YA-NEC-<version>-windows-x86-portatile.zip` |
| Windows on ARM (Snapdragon) | `YA-NEC-<version>-windows-arm64-portatile.zip` |
| Windows 7 SP1, 8, 8.1 (.NET 6) | `YA-NEC-<version>-windows7-x64-portatile.zip`, `-windows7-x86-portatile.zip` (अपडेट KB2533623 और KB2999226 आवश्यक) |
| Linux x86_64 | `YA-NEC-<version>-linux-x64.tar.gz` |
| Linux ARM64 (Raspberry Pi OS 64-बिट, अन्य aarch64) | `YA-NEC-<version>-linux-arm64.tar.gz` |
| Linux ARM 32-बिट (Raspberry Pi OS 32-बिट, armv7l) | `YA-NEC-<version>-linux-armv7l.tar.gz` |
| Alpine और अन्य musl Linux | `YA-NEC-<version>-alpine-x64.tar.gz`, `-alpine-arm64.tar.gz` |
| macOS Apple Silicon (M1-M4) | `YA-NEC-<version>-mac-apple-silicon-app.zip` |
| macOS Intel | `YA-NEC-<version>-mac-intel-app.zip` |

हर zip के साथ उसका `.sha256` चेकसम आता है।

- **Linux**: निकालने के बाद, यदि आवश्यक हो तो `chmod +x YA-NEC`; `libfontconfig1` और `libicu` आवश्यक हैं (डेस्कटॉप डिस्ट्रीब्यूशन में पहले से मौजूद)।
- **macOS**: प्रोग्राम Apple द्वारा हस्ताक्षरित नहीं है। निकालने के बाद, Terminal में: `xattr -dr com.apple.quarantine ~/YA-NEC` (निकाला गया फ़ोल्डर), फिर `~/YA-NEC/YA-NEC`।

## स्वचालित अपडेट

प्रोग्राम शुरू होने के 10 सेकंड बाद और फिर हर 3 मिनट में यहाँ नए संस्करण की जाँच करता है। यदि कोई नया संस्करण हो, तो वह उसे डाउनलोड करता है और उसका SHA-256 चेकसम तथा, 1.7.2 से, **YA-NEC हस्ताक्षर** (ECDSA P-256) सत्यापित करता है: हस्ताक्षर के बिना, या गलत हस्ताक्षर होने पर, कुछ भी इंस्टॉल नहीं होता। नया संस्करण रीस्टार्ट पर शुरू होता है, जिसे प्रोग्राम स्वयं करता है और मॉडल को फिर से खोलता है; पिछला संस्करण `data/aggiornamenti/precedente-<version>` में रखा जाता है, सेटिंग्स और मॉडलों को छुआ नहीं जाता। इसे **Settings > Update** में बंद किया जा सकता है।

**अपवाद: Debian/Ubuntu (.deb) और Fedora/openSUSE (.rpm) पैकेज।** जब ये उपलब्ध होंगे, तो ये एडमिनिस्ट्रेटर अधिकारों के साथ सिस्टम फ़ोल्डरों में इंस्टॉल होंगे, इसलिए प्रोग्राम स्वयं को बदल नहीं सकता (और उसे बदलना भी नहीं चाहिए): इन्हें पैकेज मैनेजर से अपडेट किया जाएगा। इन पैकेजों में स्वचालित अपडेट बंद है, और Settings में यह बताया जाता है।

## सोर्स से बिल्ड करना

.NET 8 SDK आवश्यक है। Windows: `compila.bat` (प्रोग्राम `build\win-x64` में), सेल्फ़-कंटेन्ड संस्करण के लिए `compila.bat /distribuzione`, Windows 7 के लिए `compila_win7.bat`। Linux और macOS: `./compila.sh`। विवरण [LEGGIMI.txt](LEGGIMI.txt) (इतालवी) में।

## श्रेय और लाइसेंस

**GPL-3.0-or-later** ([LICENSE](LICENSE), [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)), nec2c और xnec2c की तरह, जिनसे इंजन व्युत्पन्न है। YA-NEC साथी रेडियो एमेच्योर और शोधकर्ताओं के काम की बदौलत अस्तित्व में है: पूरी सूची [CREDITI.txt](CREDITI.txt) में और **Credits** टैब में है। Luis IV3PRK को उनकी वेबसाइट पर निःशुल्क प्रकाशनों के लिए धन्यवाद। "YA-NEC" नाम, लोगो और IC8TEM हस्ताक्षर व्यावसायिक उपयोग के लिए लाइसेंस प्राप्त नहीं हैं, और संशोधित संस्करण किसी अन्य नाम से वितरित किए जाने चाहिए: अतिरिक्त शर्तें (GPL सेक्शन 7) [TERMINI-AGGIUNTIVI.txt](TERMINI-AGGIUNTIVI.txt) में।

## संपर्क

ic8tem@gmail.com · [QRZ](https://www.qrz.com/db/ic8tem) · [Facebook समूह](https://www.facebook.com/groups/1675310160982493) · दान: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)
