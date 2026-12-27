[English](Home) · [Italiano](Home-it) · [Deutsch](Home-de) · [Nederlands](Home-nl) · [Français](Home-fr) · [Español](Home-es) · [Português](Home-pt) · [Português (Brasil)](Home-pt-br) · [Dansk](Home-da) · [Norsk](Home-nb) · [Svenska](Home-sv) · [Íslenska](Home-is) · [Eesti](Home-et) · [Lietuvių](Home-lt) · [Latviešu](Home-lv) · [Polski](Home-pl) · [Čeština](Home-cs) · [Magyar](Home-hu) · [Română](Home-ro) · [Ελληνικά](Home-el) · [Русский](Home-ru) · [Українська](Home-uk) · [Türkçe](Home-tr) · [Afrikaans](Home-af) · [العربية](Home-ar) · [עברית](Home-he) · [اردو](Home-ur) · **हिन्दी** · [বাংলা](Home-bn) · [ไทย](Home-th) · [Bahasa Indonesia](Home-id) · [Tagalog](Home-tl) · [日本語](Home-ja) · [한국어](Home-ko) · [中文](Home-zh) · [中文 (繁體)](Home-zh-tw)

# YA-MS – मीटियोर स्कैटर पूर्वानुमान और उल्का वर्षाओं की लाइव दक्षता

*Costantino Cerrotta IC8TEM द्वारा*

**YA-MS** रेडियो शौकीनों (हैम) के लिए एक निःशुल्क प्रोग्राम है, जो **50, 70, 144, 222 और 432 MHz पर मीटियोर स्कैटर (MS)** करते हैं। आपके लोकेटर और DX स्टेशन के लोकेटर के बीच के वास्तविक पथ के लिए यह घंटे-दर-घंटे गणना करता है कि हर सक्रिय उल्का वर्षा उस पथ में कितनी मदद करती है (उसकी **दक्षता**), परावर्तन पथ के किस ओर से आते हैं (**Hot A / Hot B**), ऐंटेना को कहाँ घुमाना है, और एक **लाइव उल्का रडार** (Collm, जर्मनी) से निकाला गया प्रति घंटा परावर्तनों का प्रायोगिक पूर्वानुमान। यह **Windows, Linux, Raspberry Pi और macOS** (.NET 8 + Avalonia) पर चलता है, और इसका इंटरफ़ेस 36 भाषाओं में है।

मुख्य स्रोत **C. Cerrotta IC8TEM और G. Sartori IV3GTH** का लेख *"METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese"* (Radio Rivista 12/2026, 1/2027) है। प्रोग्राम का हर सूत्र और हर डेटा अपना स्रोत बताता है; देखें [स्रोत](Sources-hi)।

<table><tr>
<td width="33%" align="center"><a href="https://raw.githubusercontent.com/ic8tem/YA-MS/main/docs/screenshots/en-2_1.png"><img src="https://raw.githubusercontent.com/ic8tem/YA-MS/main/docs/screenshots/en-2_1.png" alt="आकाश गुंबद"></a><br><sub>आकाश गुंबद</sub></td>
<td width="33%" align="center"><a href="https://raw.githubusercontent.com/ic8tem/YA-MS/main/docs/screenshots/en-2_3.png"><img src="https://raw.githubusercontent.com/ic8tem/YA-MS/main/docs/screenshots/en-2_3.png" alt="दक्षता की गणना"></a><br><sub>दक्षता की गणना</sub></td>
<td width="33%" align="center"><a href="https://raw.githubusercontent.com/ic8tem/YA-MS/main/docs/screenshots/en-1_3.png"><img src="https://raw.githubusercontent.com/ic8tem/YA-MS/main/docs/screenshots/en-1_3.png" alt="GRAVES रडार"></a><br><sub>GRAVES रडार</sub></td>
</tr></table>

**▶ [परिचय वीडियो](Video-hi)**

## यह किसके लिए है

- वे ऑपरेटर जो "आज रात उल्का वर्षा का शिखर है" जैसी सामान्य जानकारी से आगे जाकर यह जानना चाहते हैं कि मीटियोर स्कैटर पथ **कब** खुला है और ऐंटेना **कहाँ** घुमाना है।
- **144 और 432 MHz पर लंबे पथों** पर काम करने वाले स्टेशन, जहाँ रेडिएंट की स्थिति ही तय करती है कि कोई उल्का वर्षा उपयोगी है या बेकार।
- हर वह व्यक्ति जो **आँकड़ों की जाँच** करना चाहता है: गणना पुस्तिका और प्रोग्राम के भीतर की व्याख्या हर चरण को उसके मूल के साथ देती हैं: कोई प्रकाशित स्रोत, प्रोग्राम पर की गई जाँच, या प्रोग्राम का अपना चयन।

## टैब

संस्करण 1.6 से मुख्य टैबों में **उप-टैब** हैं (मुख्य पंक्ति के नीचे हल्के रंग की एक पंक्ति)। शुरू होने पर 5 सेकंड की एक स्प्लैश स्क्रीन ESO के VLT के ऊपर पर्सिड्स दिखाती है (फ़ोटो ESO/S. Guisard, CC BY 4.0)।

| टैब | उप-टैब | क्या दिखाता है |
|---|---|---|
| **लाइव और रियल-टाइम डेटा** | [लाइव ट्रैफ़िक](Live-Traffic-hi) | एकत्र किए गए सारे MS ट्रैफ़िक का दिगंशीय मानचित्र, हर संपर्क के लिए सबसे संभावित ट्रेलों का बादल, बैंड के अनुसार रंग, कोई साथी उत्तर दे तो टिमटिमाहट |
| | [रडार फ्लक्स](Radar-Flux-hi) | Collm SKiYMET रडार से पढ़ी गई प्रति घंटा उल्का गणनाएँ और ट्रेल ऊँचाइयाँ, Sodankylä की छवि, आपके बैंड पर अनुमान |
| | [GRAVES रडार](GRAVES-Radar-hi) | GRAVES → आप फ़ॉरवर्ड-स्कैटर पथ: बीम में उपयोगी क्षेत्र, सेक्टर और चरण, बीम का अगला गुज़रना, कैसे सुनें |
| | [डेटा संग्रह](Data-Collection-hi) | तीन टेलनेट क्लस्टर स्ट्रीम (DX cluster, RBN, DM4X/PSKReporter) और MS स्पॉट फ़िल्टर |
| **पूर्वानुमान गणना** | [पूर्वानुमान गणना](Sky-View-hi) | Hot A / Hot B, ऐंटेना लोब, PREV क्षेत्र और उल्का वर्षा के खिसकाव सहित पथ का ऊपरी मानचित्र; उल्का वर्षाओं की सूची; रेडिएंट और सही ऐंटेना दिशाओं वाला छोटा आकाश गुंबद; ऐंटेना से दिखता अनुभाग |
| | [ज्यामिति और क्षीणन](Geometry-and-Path-Loss-hi) | दूरी, मध्य बिंदु, उन्नयन, Hot A / Hot B, साझा क्षेत्र की सीमाएँ, 28–432 MHz पर पथ क्षीणन, लिंक बजट, ऐंटेना |
| | [दक्षता की गणना](Efficiency-Calculation-hi) | सारांश कार्ड, A/B पक्ष सहित हर उल्का वर्षा की प्रति घंटा दक्षता, पथ सूचकांक, DH9GCD से तुलना, ग्राफ़ |
| | [प्रायोगिक पूर्वानुमान](Experimental-Forecasts-hi) | λ^k और स्टेशन गुणांक K के साथ 144 MHz (या किसी भी आवृत्ति) पर स्केल किया गया Collm फ्लक्स, 24 घंटे का पूर्वानुमान, RMOB से तुलना |
| [लाइव उल्का वर्षाएँ](Live-Showers-hi) | – | Global Meteor Network द्वारा मापे गए ZHR और CMOR के रेडिएंट मानचित्र |
| [उल्का वर्षाएँ](Showers-hi) | – | अगले शिखर (IMO की तिथि और समय या परिकलित) सहित IMO सूची |
| [वर्ग मानचित्र](Grid-Square-Map-hi) | – | ADIF फ़ाइल से संपर्कित और पुष्ट Maidenhead वर्ग, हर बैंड के लिए एक टैब |
| **तकनीकी दस्तावेज़** | [स्रोत](Sources-hi) | सभी स्रोत; मुख्य स्रोत Cerrotta–Sartori लेख है |
| | [यूरोपीय रडारों का मानचित्र](European-Radar-Map-hi) | आपके स्टेशन के सापेक्ष Collm, Sodankylä, GRAVES और CMOR कहाँ हैं |
| | [दक्षता की गणना की व्याख्या](Efficiency-Explanation-hi) | दक्षता की गणना कैसे होती है, इसका चरण-दर-चरण दस्तावेज़, Word में निर्यात योग्य |

ऊपर गणना का समय और तारीख हैं, जो सभी टैब पर लागू होते हैं। [शुरुआत](Getting-Started-hi)। **नियंत्रण** बटन इन्हें समेट देता है, और भाषा व रंग योजना ऊपर दाईं ओर चुनी जाती हैं; देखें [सेटिंग्स और डेटा फ़ोल्डर](Settings-and-Data-Folder-hi)।

## संक्षेप में

- **वास्तविक पथ, न कि निश्चित दिशाएँ**: दक्षता दोनों लोकेटरों के बीच के ग्रेट-सर्कल पथ के लिए गणना की जाती है (पुराने प्रोग्राम चार निश्चित दिशाएँ उपयोग करते थे)।
- E परत पर हर 15 km के बिंदुओं पर **दर्पणी (स्पेक्युलर) परावर्तन मॉडल** (McKinley), ट्रेल ऊँचाई Collm रडार से लाइव पढ़ी जाती है।
- मध्य बिंदु के दोनों ओर 150 km पर **Hot A / Hot B** (30–400 km के बीच समायोज्य), अनुशंसित वाला लाल में, जो पहले से आपके ऐंटेना लोब के भीतर हैं वे धूसर में।
- **लाइव रडार**: Collm हर 5 मिनट में जाँचा जाता है, केवल बदले हुए स्रोत फिर से डाउनलोड होते हैं; ऑफ़लाइन होने पर प्रोग्राम अंतिम सहेजे गए डेटा से काम करता रहता है।
- SM6FHZ के λ³ नियम के साथ 50/144/432 MHz पर **प्रायोगिक** पूर्वानुमान, RMOB पर्यवेक्षकों से तुलना योग्य।
- सब कुछ प्रोग्राम के बगल में एक ही **`data`** फ़ोल्डर में: न AppData, न सिस्टम फ़ोल्डर।

> दक्षता एक प्रायोगिक मॉडल है (दर्पणी परावर्तन + अल्प-घनत्व ट्रेल)। इसकी तुलना MCG_MS, MS-Soft और बैंड पर अपने अनुभव से करें।

## कहाँ से शुरू करें

1. [इंस्टॉलेशन](Installation-hi)
2. [शुरुआत](Getting-Started-hi)
3. यदि कुछ काम न करे तो [समस्या निवारण और FAQ](Troubleshooting-FAQ-hi)।

डाउनलोड: GitHub पर **[Releases](https://github.com/ic8tem/YA-MS/releases)**।
