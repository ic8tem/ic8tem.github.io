<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT, แผนที่ระดับทวีป](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

การควบคุมโรเตเตอร์สายอากาศพร้อมแผนที่ azimuthal สำหรับ Windows (รวมถึง 7), Linux, Raspberry Pi และ Mac
โดย Costantino Cerrotta IC8TEM สัญญาอนุญาต GPL-3.0-or-later รุ่นสาธารณะแรก 0.1.0 **ทดลอง**

## ทำอะไรได้บ้าง

- **แผนที่ azimuthal equidistant** ที่มีศูนย์กลางที่โลเคเตอร์ของคุณ ในสองรูปแบบหลัก: **ระดับทวีป** (รัศมีตามที่คุณเลือก ซูมด้วยล้อเมาส์ ตาราง grid square) และ **ทั่วโลก** แสดงแผ่นดิน ชายฝั่ง และพรมแดน (Natural Earth), วงระยะทาง, greyline, ดวงอาทิตย์และดวงจันทร์, โลบของสายอากาศพร้อมความกว้างลำคลื่นที่คุณเลือก และทิศทางที่สั่ง คลิกที่จุดหนึ่งจะแสดงโลเคเตอร์ ระยะทาง และทิศทาง; ดับเบิลคลิกจะหมุนสายอากาศ
- **โรเตเตอร์**: Prosistel (D และ Combi-Track), Yaesu GS-232A/B (รวมถึง k3ng, ERC และที่คล้ายกัน), SPID Rot1Prog/Rot2Prog, EasyComm I/II, Hy-Gain DCU-1 / Rotor-EZ และโรเตเตอร์ Hamlib ใด ๆ ผ่าน **rotctld** โปรโตคอลเขียนใหม่จากไดรเวอร์ของ Hamlib
- **ช่วงการหมุนและ overlap**: ช่วงการหมุนเริ่มต้นเป็นของไดรเวอร์ (0–360°, 0–450°, −180…540°); เมื่อใช้ rotctld จะอ่านจากโรเตเตอร์ที่ตั้งค่าไว้ สามารถพิมพ์ค่าเองได้ด้วย (450, 500, 540°…) เมื่อมี overlap โปรแกรมจะเลือกการหมุนที่สั้นที่สุด และเมื่อโรเตเตอร์เลย 360° ไปแล้ว จะแสดงคำเตือน **OVERLAP**
- **ภาคต้องห้าม**: สายอากาศจะไม่ชี้เข้าไปหรือหมุนผ่านภาคเหล่านี้เลย คำสั่งที่ต้องผ่านภาคเหล่านี้จะถูกปฏิเสธพร้อมคำเตือน
- **ขอบฟ้าของภูมิประเทศ** (เลือกได้ เพื่อเป็นข้อมูลเท่านั้น) ใช้ความสูงจาก Copernicus DEM GLO-90 ผ่าน Open-Meteo จะเตือนเมื่อคุณชี้ไปยังทิศที่ขอบฟ้าถูกบัง แต่ไม่ห้ามคุณ
- **การติดตาม (tracking)** ดวงจันทร์ (ephemeris ของ YAEC), ดวงอาทิตย์, ดาวเทียม และแหล่งกำเนิดคลื่นวิทยุ (ตารางของ YAEC)
  - ดาวเทียมใช้ SGP4 (SGP.NET) พร้อม Keplerian elements จาก CelesTrak ที่อัปเดตอัตโนมัติ และความถี่จาก SatNOGS ที่แก้ไข Doppler แล้ว
  - หากไม่มีโรเตเตอร์มุมเงย การติดตามจะทำเฉพาะในแนว azimuth
- **คำสั่งจากโปรแกรมอื่น**:
  - PstRotator UDP (พอร์ต 12000)
  - N1MM Logger+ (12040)
  - Win-Test (9871)
  - AirScout (9872): การติดตามเครื่องบินทำงานได้แม้ไม่มีมุมเงย
  - WSJT-X/JTDX/MSHV ผ่าน UDP (2237)
  - ไฟล์สถานะ `wsjtx_status.txt` (WSJT-X, JTDX, NBMODES-IC8TEM) และ `mshv_status.txt` (MSHV): เมื่อคุณเลือกสถานีในโปรแกรม FT8 สายอากาศจะหมุนไปหาสถานีนั้น หากขีดจำกัดอนุญาต
- **CALL3.TXT**: การค้นหา นามเรียกขาน → โลเคเตอร์ อัปเดตจากแหล่งเดียวกับ LIVETROPOVHF รายการที่ป้อนเองอยู่ด้านบนเสมอ

![YA-ROT, แผนที่ทั่วโลกพร้อมการติดตามดวงจันทร์](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## คู่มือ

คู่มือ (ภาษาอิตาลี) อยู่ใน[วิกิ](https://github.com/ic8tem/YA-ROT/wiki): การติดตั้ง การเริ่มต้นครั้งแรก โรเตเตอร์ ขีดจำกัดและ overlap แผนที่ การติดตาม โปรแกรมอื่น CALL3.TXT ข้อมูลและไฟล์

📄 [คู่มือ Raspberry (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [คู่มือ Arduino/ESP32 (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## การคอมไพล์

ต้องมี [.NET 8 SDK](https://dotnet.microsoft.com/download)

- Windows 10/11: `compila.bat` (หรือ `avvia.bat` ซึ่งคอมไพล์เมื่อเริ่มครั้งแรก)
- Windows 7/8: `compila_win7.bat`
- Linux, Raspberry Pi, Mac: `./compila.sh`

ข้อมูลทั้งหมด (การตั้งค่า แผนที่ CALL3.TXT, TLE, ขอบฟ้า, log) อยู่ในโฟลเดอร์ `Dati` ข้างโปรแกรม ไม่เคยอยู่ใน AppData

## เครดิต

- โปรโตคอลโรเตเตอร์: [Hamlib](https://github.com/Hamlib/Hamlib) (ไดรเวอร์ Prosistel โดย IZ7CRX, gs232a, spid, easycomm, rotorez)
- ดาวเทียม: [SGP.NET](https://github.com/parzivail/SGP.NET) (MIT), [CelesTrak](https://celestrak.org), [SatNOGS DB](https://db.satnogs.org)
- แผนที่: [Natural Earth](https://www.naturalearthdata.com) (สาธารณสมบัติ)
- ความสูง: Copernicus DEM GLO-90 (© DLR และ Airbus จัดให้ภายใต้ Copernicus) ผ่าน [Open-Meteo](https://open-meteo.com)
- ข้อความ Win-Test/AirScout: [AirScout](https://github.com/dl2alf/AirScout) โดย DL2ALF
- ดวงจันทร์ ดวงอาทิตย์ และแหล่งกำเนิดคลื่นวิทยุ: YAEC โดย IC8TEM

## ขอบคุณ

- IU6PPX Cristian และ IC8FAX Giacobbe สำหรับแนวคิดและการขอให้สร้างโปรแกรม.
- IK7FPV Giuseppe (Pino) และ IK7IMK Nicola สำหรับการทดสอบช่วงแรกสุดและความช่วยเหลือ
- IU5HIU Simona สำหรับการทดสอบบน Linux และความช่วยเหลือ: ด้วยเธอ YA-ROT จึงมีรายการพอร์ตอนุกรมที่รีเฟรชเอง โฮสต์และพอร์ต rotctld ในการตั้งค่าครั้งแรก ตัวเลือกบรรทัดคำสั่ง (--help, --version, --view-cfg, --force-setup) คำเตือนเมื่อบันทึกการตั้งค่าไม่ได้ และการทดสอบอัตโนมัติด้วยการคลิกเมาส์จริง
