<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT, महाद्वीपीय मानचित्र](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

अज़ीमुथल मानचित्र के साथ एंटीना रोटेटर नियंत्रण, Windows (7 भी), Linux, Raspberry Pi और Mac के लिए।
लेखक: Costantino Cerrotta IC8TEM, लाइसेंस GPL-3.0-or-later। पहला सार्वजनिक संस्करण 0.1.0, **प्रायोगिक**।

## यह क्या करता है

- आपके लोकेटर पर केंद्रित **अज़ीमुथल इक्विडिस्टेंट मानचित्र**, दो सामान्य लेआउट में: **महाद्वीपीय** (आपकी पसंद की त्रिज्या, माउस-व्हील ज़ूम, ग्रिड वर्ग) और **विश्वव्यापी**। यह भूमि, तट और सीमाएँ (Natural Earth), दूरी वृत्त, ग्रेलाइन, सूर्य और चंद्रमा, आपके द्वारा चुनी गई बीमविड्थ के साथ एंटीना लोब और आदेशित दिशा दिखाता है। किसी बिंदु पर क्लिक करने से उसका लोकेटर, दूरी और दिशा मिलती है; डबल क्लिक एंटीना को घुमाता है।
- **रोटेटर**: Prosistel (D और Combi-Track), Yaesu GS-232A/B (k3ng, ERC और समान भी), SPID Rot1Prog/Rot2Prog, EasyComm I/II, Hy-Gain DCU-1 / Rotor-EZ, और **rotctld** के माध्यम से कोई भी Hamlib रोटेटर। प्रोटोकॉल Hamlib ड्राइवरों से फिर से लिखे गए हैं।
- **घुमाव सीमा और ओवरलैप**: डिफ़ॉल्ट घुमाव सीमा ड्राइवर वाली है (0–360°, 0–450°, −180…540°); rotctld के साथ इसे कॉन्फ़िगर किए गए रोटेटर से पढ़ा जाता है। इसे हाथ से भी टाइप किया जा सकता है (450, 500, 540°…)। ओवरलैप के साथ प्रोग्राम सबसे छोटा घुमाव चुनता है और, जब रोटेटर 360° से आगे होता है, तो **OVERLAP** चेतावनी दिखाता है।
- **निषिद्ध सेक्टर**: एंटीना कभी उनकी ओर इंगित नहीं करता या उनसे होकर नहीं गुज़रता। जिस आदेश के लिए उनकी आवश्यकता हो, उसे चेतावनी के साथ अस्वीकार कर दिया जाता है।
- **भू-भाग क्षितिज** (वैकल्पिक, केवल जानकारी के लिए)। यह Open-Meteo के माध्यम से Copernicus DEM GLO-90 ऊँचाइयों का उपयोग करता है। जब आप वहाँ इंगित करते हैं जहाँ क्षितिज बंद है तो यह आपको चेतावनी देता है, लेकिन आपको रोकता नहीं।
- चंद्रमा (YAEC एफ़ेमेरिस), सूर्य, उपग्रहों और रेडियो स्रोतों (YAEC तालिका) की **ट्रैकिंग**।
  - उपग्रह SGP4 (SGP.NET) का उपयोग करते हैं, स्वचालित रूप से अपडेट होने वाले CelesTrak केप्लेरियन तत्वों और डॉप्लर के लिए सुधारी गई SatNOGS फ़्रीक्वेंसी के साथ।
  - एलिवेशन रोटेटर के बिना, ट्रैकिंग केवल अज़ीमुथ में की जाती है।
- **अन्य प्रोग्रामों से आदेश**:
  - PstRotator UDP (पोर्ट 12000)
  - N1MM Logger+ (12040)
  - Win-Test (9871)
  - AirScout (9872): विमान ट्रैकिंग एलिवेशन के बिना भी काम करती है
  - UDP पर WSJT-X/JTDX/MSHV (2237)
  - स्थिति फ़ाइलें `wsjtx_status.txt` (WSJT-X, JTDX, NBMODES-IC8TEM) और `mshv_status.txt` (MSHV): जब आप अपने FT8 प्रोग्राम में कोई स्टेशन चुनते हैं, तो सीमाएँ अनुमति दें तो एंटीना उसकी ओर घूम जाता है।
- **CALL3.TXT**: कॉलसाइन → लोकेटर खोज, LIVETROPOVHF वाले ही स्रोतों से अपडेट। हाथ से बनाई गई प्रविष्टियाँ शीर्ष पर रहती हैं।

![YA-ROT, चंद्रमा ट्रैकिंग के साथ विश्व मानचित्र](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## मैनुअल

मैनुअल (इतालवी में) [विकी](https://github.com/ic8tem/YA-ROT/wiki) में है: इंस्टॉलेशन, पहली शुरुआत, रोटेटर, सीमाएँ और ओवरलैप, मानचित्र, ट्रैकिंग, अन्य प्रोग्राम, CALL3.TXT, डेटा और फ़ाइलें।

📄 [Raspberry गाइड (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Arduino/ESP32 गाइड (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## बिल्ड करना

आपको [.NET 8 SDK](https://dotnet.microsoft.com/download) की आवश्यकता है।

- Windows 10/11: `compila.bat` (या `avvia.bat`, जो पहली बार शुरू करने पर बिल्ड करता है)
- Windows 7/8: `compila_win7.bat`
- Linux, Raspberry Pi, Mac: `./compila.sh`

सारा डेटा (सेटिंग्स, मानचित्र, CALL3.TXT, TLE, क्षितिज, लॉग) प्रोग्राम के पास वाले `Dati` फ़ोल्डर में रहता है, कभी AppData में नहीं।

## श्रेय

- रोटेटर प्रोटोकॉल: [Hamlib](https://github.com/Hamlib/Hamlib) (IZ7CRX द्वारा Prosistel ड्राइवर, gs232a, spid, easycomm, rotorez)।
- उपग्रह: [SGP.NET](https://github.com/parzivail/SGP.NET) (MIT), [CelesTrak](https://celestrak.org), [SatNOGS DB](https://db.satnogs.org)।
- मानचित्र: [Natural Earth](https://www.naturalearthdata.com) (सार्वजनिक डोमेन)।
- ऊँचाइयाँ: [Open-Meteo](https://open-meteo.com) के माध्यम से Copernicus DEM GLO-90 (© DLR और Airbus, Copernicus के तहत प्रदान)।
- Win-Test/AirScout संदेश: DL2ALF द्वारा [AirScout](https://github.com/dl2alf/AirScout)।
- चंद्रमा, सूर्य और रेडियो स्रोत: IC8TEM द्वारा YAEC।

## आभार

- IU6PPX Cristian और IC8FAX Giacobbe विचार और प्रोग्राम के अनुरोध के लिए.
- IK7FPV Giuseppe (Pino) और IK7IMK Nicola को सबसे पहले परीक्षणों और मदद के लिए।
- IU5HIU Simona को Linux पर परीक्षण और मदद के लिए: उनकी बदौलत YA-ROT में अपने-आप ताज़ा होने वाली सीरियल पोर्ट सूची, पहली सेटिंग में rotctld का होस्ट और पोर्ट, कमांड-लाइन विकल्प (--help, --version, --view-cfg, --force-setup), सेटिंग्स सहेजी न जा सकने पर चेतावनी और असली माउस क्लिक वाला स्वचालित परीक्षण आया।
