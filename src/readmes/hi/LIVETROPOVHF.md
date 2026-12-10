<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**रेडियो एमेच्योर के लिए लाइव VHF/UHF ट्रोपोस्फ़ेरिक प्रोपेगेशन — IC8TEM द्वारा**

LIVETROPOVHF एक ही मानचित्र पर ट्रोपो पूर्वानुमान और 144 MHz से ऊपर ऑन-एयर वास्तव में क्या हो रहा है, दोनों दिखाता है।

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## यह क्या करता है
- **पूर्वानुमान** – Hepburn और F5LEN ट्रोपो मानचित्र, विश्वभर में संयुक्त; आइसोबार, 850 hPa आइसोथर्म और थर्मल इनवर्ज़न (Open-Meteo)।
- **लाइव** – DX clusters (ON0DXK, RBN skimmer के साथ DXMAPS, S50CLX), RBN और DM4X, PSKReporter (MQTT) से स्पॉट, आपके अपने WSJT-X / JTDX / MSHV डिकोड (UDP), RR73/73 से अनुमानित QSO।
- **साफ़ डेटा** – केवल 144 MHz और ऊपर (GRAVES 143.050 रखा गया); मीटियोर स्कैटर, EME, QO-100 और नकली श्रोता फ़िल्टर किए जाते हैं; 1000 km से अधिक के पाथ पुष्टि होने तक रोके रखे जाते हैं।
- **लोकेटर** – हमेशा 6 अक्षर: CALL3.TXT, मैनुअल प्रविष्टियाँ, परतदार फ़ाइलें, DM4X/RBN से स्वचालित सुधार, MMMonVHF अपडेट और अंतिम स्रोत के रूप में G7VRD।
- **अपना पूर्वानुमान (प्रायोगिक, 1.2.0)** – GFS ऊर्ध्वाधर प्रोफ़ाइलों से गणना किया गया गेन मानचित्र (Bean & Dutton, Kerr), Copernicus GLO-30 भू-भाग पर (1.3.2 से पहले SRTM1) दो स्टेशनों के बीच सिग्नल का पूर्वानुमान (डिफ़्रैक्शन, ट्रोपोस्कैटर, डक्ट, ITU-R P.372 नॉइज़), वैकल्पिक गेन कंटूर, आइसोबार और इनवर्ज़न रेखाएँ। 1.2.3 से Windows 7 बिल्ड में भी।
- **टैब (पाँच समूह)** – Map; Forecasts (अपना β, Hepburn, F5LEN); GRAVES; Data & sources; Guides। पुरानी सूची: Map, Hepburn, F5LEN, Forecast (प्रायोगिक), GRAVES, Suspicious reports (स्व-शिक्षण), Data collection, स्रोतों के साथ तीन तकनीकी मैनुअल।
- **पोर्टेबल** – सब कुछ प्रोग्राम के पास (LIVETROPOVHF.ini, LIVETROPOVHF.db, Dati\\): न रजिस्ट्री, न AppData। इंटरफ़ेस 36 भाषाओं में।

## डाउनलोड
नवीनतम संस्करण **[Releases](../../releases/latest)** से प्राप्त करें:
- **Windows 10/11**: `LIVETROPOVHF-…-windows-x64-setup.exe` (`C:\LIVETROPOVHF` में इंस्टॉल होता है, एडमिन अधिकारों के बिना) या पोर्टेबल zip; x86 और ARM64 बिल्ड भी।
- **Windows 7 SP1 / 8.1**: `LIVETROPOVHF-…-windows7-x64-setup.exe` (या x86, या पोर्टेबल zip): एक नेटिव .NET Framework 4.8 बिल्ड।
- **Linux**: `.deb`, `.rpm`, Arch `.pkg.tar.zst`, Slackware `.txz`, `AppImage`, `tar.gz`; **Raspberry Pi** 64/32 बिट; **Alpine**।
- **Mac**: Apple Silicon या Intel के लिए `.dmg`।

Windows पर सोर्स से बिल्ड करने के लिए: `build-win64.bat` पर डबल-क्लिक करें (यदि .NET 10 SDK नहीं है तो यह उसे स्थानीय रूप से इंस्टॉल करता है)।

## Windows 7 SP1 / 8.1
मानक Windows बिल्ड .NET 10 का उपयोग करता है, जो Windows 7 पर शुरू नहीं होता (*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*); 1.0.1 के .NET 6 पैकेज भी हर Windows 7 पर शुरू नहीं होते थे।
- **1.0.2** से **`-windows7-x64`** और **`-windows7-x86`** पैकेज (सेटअप या पोर्टेबल zip) **.NET Framework 4.8** के लिए WinForms विंडो के साथ लिखा गया एक अलग प्रोग्राम हैं (सोर्स में `Win7` फ़ोल्डर)। इंजन, मानचित्र और GRAVES दृश्य मानक बिल्ड वाला ही कोड है; विंडो और ड्रॉइंग (GDI+) फिर से लिखे गए हैं। वही टैब, वही 36 भाषाएँ।
- इसके लिए **Microsoft .NET Framework 4.8** आवश्यक है (Windows 10/11 में शामिल, Windows 7 SP1 और 8.1 के लिए निःशुल्क डाउनलोड): सेटअप जाँच करता है और यदि यह नहीं है तो Microsoft डाउनलोड पेज खोलता है।
- Windows 7 पर उपलब्ध नहीं: मानचित्र अक्षों का OCR पठन और मैनुअल कैलिब्रेशन बेंच (Hepburn और F5LEN क्षेत्रों का विस्तार फ़ैक्टरी से तय है, इसलिए व्यवहार में कुछ नहीं बदलता)।
- यदि आपने Windows 7 पर 1.0.0 या 1.0.1 इंस्टॉल किया था, तो `windows7` सेटअप हाथ से डाउनलोड करें और पुराने के ऊपर इंस्टॉल करें। सेटिंग्स और डेटा सुरक्षित रहते हैं; उसके बाद अपडेट स्वचालित होते हैं। विवरण: [Wiki – Windows 7 और 8.1](../../wiki/Windows-7-e-8.1)।

## स्वचालित अपडेट
हर 30 मिनट में प्रोग्राम नवीनतम Release की जाँच करता है और, यदि वह नया है, तो अपने प्लेटफ़ॉर्म के लिए पोर्टेबल पैकेज डाउनलोड करता है और चुपचाप अपनी फ़ाइलें बदल देता है; नया संस्करण अगली बार चलाने पर शुरू होता है। सेटिंग्स, आर्काइव, `Dati\` और `CALL3.TXT` को कभी छुआ नहीं जाता।

## दस्तावेज़ीकरण
- [Wiki](../../wiki) – त्वरित शुरुआत, अस्वीकार करने के मानदंड, मानचित्र के रंग।
- [CHANGELOG.md](CHANGELOG.md) – संस्करण इतिहास।
- प्रोग्राम में: टैब *Funzionamento*, *Costruzione della mappa*, *Come si forma la tropo* (इतालवी, Word में निर्यात योग्य)।

## श्रेय
ट्रोपो मानचित्र: W. R. Hepburn (DX Info Centre), F5LEN। मौसम: NOAA GFS (NOMADS) और Open-Meteo; Open-Meteo के माध्यम से ECMWF ERA5 से रेडियो जलवायु (Copernicus Climate Change Service, CC BY 4.0)। भू-भाग: Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 और © Airbus Defence and Space GmbH 2014–2018, European Union और ESA द्वारा COPERNICUS के तहत प्रदान)। प्रोपेगेशन मॉडल: NTIA/ITS Irregular Terrain Model (U.S. Government work), ITU-R P.452, P.617, P.453, NBS TN101। तटरेखाएँ: Natural Earth। स्पॉट: DX clusters, Reverse Beacon Network, DM4X, PSKReporter। कॉलसाइन डेटाबेस: CALL3.TXT / MMMonVHF, G7VRD locator API। GRAVES डेटा: PE1ITR और YA-MS प्रोजेक्ट।

Windows 7 और Windows 8 पर परीक्षण के लिए **I5MZY Massimo Zannoni** को धन्यवाद।

## लाइसेंस
LIVETROPOVHF **GNU General Public License v3.0** ([LICENSE](LICENSE)) के तहत फ़्री सॉफ़्टवेयर है: आप इसका उपयोग, अध्ययन, साझा और संशोधन कर सकते हैं; आपके द्वारा वितरित संशोधित संस्करण अपने सोर्स कोड के साथ GPL-3.0 के तहत ही रहने चाहिए। कोई वारंटी नहीं।

तृतीय-पक्ष घटक (सभी GPL-3.0 संगत): Avalonia (MIT), MQTTnet (MIT), Microsoft.Data.Sqlite और System.Text.Json (MIT), SQLite (सार्वजनिक डोमेन), NTIA/ITS कोड से ITM पोर्ट (U.S. Government work)। डेटा चलते समय उनके प्रदाताओं से डाउनलोड किया जाता है और यहाँ पुनर्वितरित नहीं किया जाता (ITU-R डेटा, Copernicus DEM, GFS, ERA5, मानचित्र और स्पॉट नेटवर्क अपनी-अपनी शर्तें बनाए रखते हैं)।

---
*एमेच्योर रेडियो उपयोग के लिए सॉफ़्टवेयर। पूर्वानुमान संकेत हैं, गारंटी नहीं।*
