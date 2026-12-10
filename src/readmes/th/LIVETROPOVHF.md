<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**การแพร่กระจายคลื่นแบบโทรโพสเฟียร์ VHF/UHF แบบเรียลไทม์สำหรับนักวิทยุสมัครเล่น — โดย IC8TEM**

LIVETROPOVHF รวมพยากรณ์ tropo และสิ่งที่เกิดขึ้นจริงบนอากาศตั้งแต่ 144 MHz ขึ้นไปไว้บนแผนที่เดียว

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## ทำอะไรได้บ้าง
- **พยากรณ์** – แผนที่ tropo ของ Hepburn และ F5LEN รวมกันทั่วโลก; ไอโซบาร์, ไอโซเทิร์มที่ 850 hPa และการผกผันของอุณหภูมิ (Open-Meteo)
- **สด** – สปอตจาก DX cluster (ON0DXK, DXMAPS พร้อม RBN skimmer, S50CLX), RBN และ DM4X, PSKReporter (MQTT), การถอดรหัส WSJT-X / JTDX / MSHV ของคุณเอง (UDP), QSO ที่อนุมานจาก RR73/73
- **ข้อมูลสะอาด** – เฉพาะ 144 MHz ขึ้นไป (เก็บ GRAVES 143.050 ไว้); กรอง meteor scatter, EME, QO-100 และผู้ฟังปลอมออก; เส้นทางเกิน 1000 km ถูกพักไว้จนกว่าจะได้รับการยืนยัน
- **โลเคเตอร์** – 6 ตัวอักษรเสมอ: CALL3.TXT, รายการที่ป้อนเอง, ไฟล์แบบเป็นชั้น, การแก้ไขอัตโนมัติจาก DM4X/RBN, การอัปเดต MMMonVHF และ G7VRD เป็นแหล่งสุดท้าย
- **พยากรณ์ของตัวเอง (ทดลอง, 1.2.0)** – แผนที่เกนที่คำนวณจากโปรไฟล์แนวตั้งของ GFS (Bean & Dutton, Kerr), การทำนายสัญญาณระหว่างสองสถานีบนภูมิประเทศ Copernicus GLO-30 (SRTM1 ก่อน 1.3.2) (การเลี้ยวเบน, troposcatter, ท่อนำคลื่น (duct), สัญญาณรบกวนตาม ITU-R P.372), เส้นชั้นเกนแบบเลือกได้, ไอโซบาร์ และเส้นการผกผัน มีในบิลด์ Windows 7 ด้วยตั้งแต่ 1.2.3
- **แท็บ (ห้ากลุ่ม)** – Map; Forecasts (own β, Hepburn, F5LEN); GRAVES; Data & sources; Guides รายการเดิม: Map, Hepburn, F5LEN, Forecast (ทดลอง), GRAVES, Suspicious reports (เรียนรู้ด้วยตนเอง), Data collection, คู่มือทางเทคนิคสามเล่มพร้อมแหล่งอ้างอิง
- **แบบพกพา** – ทุกอย่างอยู่ข้างโปรแกรม (LIVETROPOVHF.ini, LIVETROPOVHF.db, Dati\\): ไม่ใช้รีจิสทรี ไม่ใช้ AppData ส่วนติดต่อผู้ใช้ 36 ภาษา

## ดาวน์โหลด
ดาวน์โหลดรุ่นล่าสุดจาก **[Releases](../../releases/latest)**:
- **Windows 10/11**: `LIVETROPOVHF-…-windows-x64-setup.exe` (ติดตั้งใน `C:\LIVETROPOVHF` ไม่ต้องใช้สิทธิ์ผู้ดูแลระบบ) หรือ zip แบบพกพา; มีบิลด์ x86 และ ARM64 ด้วย
- **Windows 7 SP1 / 8.1**: `LIVETROPOVHF-…-windows7-x64-setup.exe` (หรือ x86 หรือ zip แบบพกพา): บิลด์เนทีฟสำหรับ .NET Framework 4.8
- **Linux**: `.deb`, `.rpm`, Arch `.pkg.tar.zst`, Slackware `.txz`, `AppImage`, `tar.gz`; **Raspberry Pi** 64/32 บิต; **Alpine**
- **Mac**: `.dmg` สำหรับ Apple Silicon หรือ Intel

หากต้องการคอมไพล์จากซอร์สบน Windows: ดับเบิลคลิก `build-win64.bat` (จะติดตั้ง .NET 10 SDK ในเครื่องให้หากยังไม่มี)

## Windows 7 SP1 / 8.1
บิลด์ Windows มาตรฐานใช้ .NET 10 ซึ่งไม่เริ่มทำงานบน Windows 7 (*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*); แพ็กเกจ .NET 6 ของ 1.0.1 ก็ไม่เริ่มทำงานบน Windows 7 ทุกเครื่องเช่นกัน
- ตั้งแต่ **1.0.2** แพ็กเกจ **`-windows7-x64`** และ **`-windows7-x86`** (ตัวติดตั้งหรือ zip แบบพกพา) เป็นโปรแกรมแยกที่เขียนสำหรับ **.NET Framework 4.8** พร้อมหน้าต่าง WinForms (โฟลเดอร์ `Win7` ในซอร์ส) เอนจิน แผนที่ และมุมมอง GRAVES ใช้โค้ดเดียวกับบิลด์มาตรฐาน; หน้าต่างและการวาด (GDI+) เขียนใหม่ แท็บเหมือนกัน 36 ภาษาเหมือนกัน
- ต้องมี **Microsoft .NET Framework 4.8** (มีใน Windows 10/11, ดาวน์โหลดฟรีสำหรับ Windows 7 SP1 และ 8.1): ตัวติดตั้งจะตรวจสอบและเปิดหน้าดาวน์โหลดของ Microsoft หากยังไม่มี
- สิ่งที่ไม่มีบน Windows 7: การอ่านแกนแผนที่ด้วย OCR และเครื่องมือปรับเทียบด้วยตนเอง (ภูมิภาคของ Hepburn และ F5LEN มีขอบเขตจากโรงงาน ดังนั้นในทางปฏิบัติไม่มีอะไรเปลี่ยน)
- หากคุณติดตั้ง 1.0.0 หรือ 1.0.1 บน Windows 7 ให้ดาวน์โหลดตัวติดตั้ง `windows7` ด้วยตนเองแล้วติดตั้งทับรุ่นเก่า การตั้งค่าและข้อมูลจะถูกเก็บไว้; จากนั้นการอัปเดตจะเป็นแบบอัตโนมัติ รายละเอียด: [Wiki – Windows 7 e 8.1](../../wiki/Windows-7-e-8.1)

## การอัปเดตอัตโนมัติ
ทุก 30 นาทีโปรแกรมจะตรวจสอบ Release ล่าสุด และหากใหม่กว่า จะดาวน์โหลดแพ็กเกจแบบพกพาสำหรับแพลตฟอร์มของตนและแทนที่ไฟล์ของตัวเองแบบเงียบ ๆ; รุ่นใหม่จะเริ่มทำงานในการเปิดครั้งถัดไป การตั้งค่า คลังข้อมูล `Dati\` และ `CALL3.TXT` จะไม่ถูกแตะต้องเลย

## เอกสาร
- [Wiki](../../wiki) – เริ่มต้นอย่างรวดเร็ว, เกณฑ์การคัดทิ้ง, สีของแผนที่
- [CHANGELOG.md](CHANGELOG.md) – ประวัติรุ่น
- ในโปรแกรม: แท็บ *Funzionamento*, *Costruzione della mappa*, *Come si forma la tropo* (ภาษาอิตาลี ส่งออกเป็น Word ได้)

## เครดิต
แผนที่ tropo: W. R. Hepburn (DX Info Centre), F5LEN สภาพอากาศ: NOAA GFS (NOMADS) และ Open-Meteo; ภูมิอากาศวิทยุจาก ECMWF ERA5 ผ่าน Open-Meteo (Copernicus Climate Change Service, CC BY 4.0) ภูมิประเทศ: Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 และ © Airbus Defence and Space GmbH 2014–2018 จัดให้ภายใต้ COPERNICUS โดยสหภาพยุโรปและ ESA) แบบจำลองการแพร่กระจายคลื่น: NTIA/ITS Irregular Terrain Model (U.S. Government work), ITU-R P.452, P.617, P.453, NBS TN101 แนวชายฝั่ง: Natural Earth สปอต: DX cluster, Reverse Beacon Network, DM4X, PSKReporter ฐานข้อมูลนามเรียกขาน: CALL3.TXT / MMMonVHF, G7VRD locator API ข้อมูล GRAVES: PE1ITR และโครงการ YA-MS

ขอบคุณ **I5MZY Massimo Zannoni** สำหรับการทดสอบบน Windows 7 และ Windows 8

## สัญญาอนุญาต
LIVETROPOVHF เป็นซอฟต์แวร์เสรีภายใต้ **GNU General Public License v3.0** ([LICENSE](LICENSE)): คุณสามารถใช้ ศึกษา แบ่งปัน และดัดแปลงได้; รุ่นที่ดัดแปลงซึ่งคุณเผยแพร่ต้องอยู่ภายใต้ GPL-3.0 พร้อมซอร์สโค้ด ไม่มีการรับประกัน

ส่วนประกอบจากบุคคลที่สาม (ทั้งหมดเข้ากันได้กับ GPL-3.0): Avalonia (MIT), MQTTnet (MIT), Microsoft.Data.Sqlite และ System.Text.Json (MIT), SQLite (สาธารณสมบัติ), ITM ที่พอร์ตจากโค้ดของ NTIA/ITS (U.S. Government work) ข้อมูลถูกดาวน์โหลดขณะทำงานจากผู้ให้บริการ และไม่ได้เผยแพร่ซ้ำที่นี่ (ข้อมูล ITU-R, Copernicus DEM, GFS, ERA5, แผนที่และเครือข่ายสปอตยังคงมีเงื่อนไขของตนเอง)

---
*ซอฟต์แวร์สำหรับการใช้งานวิทยุสมัครเล่น พยากรณ์เป็นเพียงข้อบ่งชี้ ไม่ใช่การรับประกัน*
