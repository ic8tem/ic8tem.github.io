<!-- src: 403c441b1598 -->
[Italiano](README.md) · **English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# YA-NEC

**โปรแกรมจำลองสายอากาศแบบลวด NEC-2** สำหรับ Windows, Linux และ macOS (C#, .NET 8, Avalonia)
โดย Costantino Cerrotta **IC8TEM**

> *เรื่องราวของโปรแกรมนี้จะถูกเขียนขึ้นโดยคุณ: ด้วยโครงการของคุณ ความคิดของคุณ ความเฉลียวฉลาดของคุณ การค้นพบของคุณ และความมั่นใจของคุณ*

เอนจินคำนวณเป็นการแปล **nec2c** (NEC-2 ของ Lawrence Livermore National Laboratory) เป็นภาษา C# และได้รับการตรวจสอบเทียบกับ nec2c และ EZNEC ในทุกรุ่นที่ออก เปิดแบบจำลอง **NEC (.nec)**, **MMANA (.maa)**, **AutoEZ (.weq)**, **EZNEC (.ez)**, **K6STI YO/AO (.yag, .ant)** และรูปแบบไฟล์ของตัวเอง **.yanec** ได้

คุณสมบัติ: อิมพีแดนซ์, SWR, เกน, แพตเทิร์นแบบ 2D และ 3D, การกวาดความถี่และ Smith chart; การแก้ไขแบบ Leeson สำหรับท่อแบบสวมต่อกัน (เส้นผ่านศูนย์กลางเป็นขั้น) เหมือนใน EZNEC; กราวด์ (สมบูรณ์แบบ, สัมประสิทธิ์การสะท้อน, Sommerfeld, ตาข่ายเรเดียล); ตัวแปร สูตร และตัวปรับค่าเหมาะสม (optimizer); เครื่องคำนวณมากกว่า 40 แบบ (Yagi ยาวแบบ DL6WU, Quagi, LPDA, Moxon, hexbeam, ไดโพลและ Yagi หลายแบนด์, four-square, สายอากาศแนวตั้ง, จานและฟีด, ตัวยึดอีลีเมนต์ และอื่น ๆ); สายอากาศรับและ RDF; สัญญาณรบกวน, G/T และการซ้อน (stacking); แผนภูมิสายโคแอกเชียล, สายแมตช์ชิ่งและบาลัน; การตรวจสอบข้อมูลอินพุต ทุกตัวเลือกการคำนวณและทุกช่องทำเครื่องหมายมีคำอธิบายอยู่ใน[คู่มือ](doc/Manuale_d_uso.pdf) ซึ่งเปิดดูได้ภายในโปรแกรมด้วย (แท็บ Manual) ข้อมูลเพิ่มเติมใน [Wiki](https://github.com/ic8tem/YA-NEC/wiki)

**ภาษา:** ส่วนติดต่อผู้ใช้มีให้เลือก 37 ภาษา (เมนู Language มุมขวาบน) Wiki ก็เช่นกัน คู่มือเป็นภาษาอิตาลี

## ภาพหน้าจอ

<table><tr><td width="50%" align="center"><a href="docs/screenshots/struttura-3d.png"><img src="docs/screenshots/struttura-3d.png" alt="โครงสร้าง 3D พร้อมกระแสและโลบ"></a><br><sub>โครงสร้าง 3D พร้อมกระแสและโลบ</sub></td><td width="50%" align="center"><a href="docs/screenshots/terreno-reale.png"><img src="docs/screenshots/terreno-reale.png" alt="ภูมิประเทศจริงแบบ HFTA บนโปรไฟล์ DEM"></a><br><sub>ภูมิประเทศจริงแบบ HFTA บนโปรไฟล์ DEM</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/ricezione-rdf.png"><img src="docs/screenshots/ricezione-rdf.png" alt="การรับ: RDF, DMF และสัญญาณรบกวน"></a><br><sub>การรับ: RDF, DMF และสัญญาณรบกวน</sub></td><td width="50%" align="center"><a href="docs/screenshots/tolleranze.png"><img src="docs/screenshots/tolleranze.png" alt="ค่าความคลาดเคลื่อนในการสร้าง (Monte Carlo)"></a><br><sub>ค่าความคลาดเคลื่อนในการสร้าง (Monte Carlo)</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/cavo-balun.png"><img src="docs/screenshots/cavo-balun.png" alt="สายและบาลัน: กระแสโหมดร่วม"></a><br><sub>สายและบาลัน: กระแสโหมดร่วม</sub></td><td width="50%" align="center"><a href="docs/screenshots/yagi-incrociate.png"><img src="docs/screenshots/yagi-incrociate.png" alt="Yagi ไขว้: RHCP, LHCP, axial ratio"></a><br><sub>Yagi ไขว้: RHCP, LHCP, axial ratio</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/vento.png"><img src="docs/screenshots/vento.png" alt="การคำนวณทางกล: แรงลม (NTC 2018)"></a><br><sub>การคำนวณทางกล: แรงลม (NTC 2018)</sub></td><td width="50%" align="center"><a href="docs/screenshots/divisori.png"><img src="docs/screenshots/divisori.png" alt="ตัวแบ่งกำลังและสายเฟสซิ่ง"></a><br><sub>ตัวแบ่งกำลังและสายเฟสซิ่ง</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/carichi-hf.png"><img src="docs/screenshots/carichi-hf.png" alt="โหลด HF: แทรปและขดลวด"></a><br><sub>โหลด HF: แทรปและขดลวด</sub></td><td width="50%" align="center"><a href="docs/screenshots/smith.png"><img src="docs/screenshots/smith.png" alt="Smith chart"></a><br><sub>Smith chart</sub></td></tr></table>

## มีอะไรใหม่ใน 1.7

- **เครื่องคำนวณใหม่**: Yagi HF 2-3 อีลีเมนต์พร้อมคำแนะนำการปรับจูน, Yagi สองแบนด์แบบสลับอีลีเมนต์ (interlaced), สายอากาศแนวตั้งหลายแบนด์แบบแทรป, inverted L / T สำหรับ 160 m, half-sloper บนเสา, ไดโพลแบนด์กว้าง, ไดโพลหลายแบนด์แบบรีเลย์, linear loading, ลวดเรโซแนนซ์ที่ฮาร์มอนิก, gamma match และ stub matching ด้วย Smith chart
- **Quad หลายแบนด์** พร้อมสายของแบนด์ที่ไม่ได้ป้อนสัญญาณและสายแยกการคัปปลิ้ง; **magnetic loop** แบบสี่เหลี่ยม แบบหลายรอบขนาน แบบมีหม้อแปลง และแบบ L network; **สายอากาศแบบลวด** พร้อมวัสดุของลวดและ FT-82-43
- **Stack** พร้อมพื้นที่ประสิทธิผล; **SWR** แสดงว่า R อยู่ด้านใด; **ภูมิประเทศจริง** พร้อมมุมออก (take-off angle) ไปยังโลเคเตอร์; ประสิทธิภาพในเครื่องคำนวณที่มีขดลวดและแทรป; แท็บใหม่ **Tips**
- **1.7.1**: ความสูงที่คลิกได้ในโครงสร้าง 3D; ใน Patterns ระยะห่างของ stack เปลี่ยนได้แบบสด
- **1.7.2 (ความปลอดภัย)**: การอัปเดตอัตโนมัติติดตั้งเฉพาะแพ็กเกจที่ลงลายเซ็นโดย YA-NEC; ไฟล์ที่จัดเตรียมมาโดยเจตนาจะไม่ทำให้โปรแกรมปิดอีกต่อไป

สิ่งใหม่ในรุ่นก่อนหน้า (1.1 ถึง 1.6) อยู่ใน[บันทึกการออกรุ่น](https://github.com/ic8tem/YA-NEC/releases) ใน [Wiki](https://github.com/ic8tem/YA-NEC/wiki) และในคู่มือ

## ดาวน์โหลด

จากหน้า **[Releases](https://github.com/ic8tem/YA-NEC/releases)** ดาวน์โหลดไฟล์ zip สำหรับแพลตฟอร์มของคุณ แตกไฟล์ลงใน**โฟลเดอร์ที่เขียนได้** (เช่น `C:\YA-NEC` หรือ `~/YA-NEC`) แล้วเรียกใช้ `YA-NEC.exe` (Linux และ macOS: `YA-NEC`) ไม่ต้องติดตั้ง .NET การตั้งค่าและข้อมูลอยู่ในโฟลเดอร์ `data` ข้างโปรแกรม: ไม่ใช้ AppData ไม่ใช้รีจิสทรี

| ระบบ | แพ็กเกจ |
|---|---|
| Windows 10/11 64 บิต | `YA-NEC-<version>-windows-x64-portatile.zip` |
| Windows 10/11 32 บิต | `YA-NEC-<version>-windows-x86-portatile.zip` |
| Windows on ARM (Snapdragon) | `YA-NEC-<version>-windows-arm64-portatile.zip` |
| Windows 7 SP1, 8, 8.1 (.NET 6) | `YA-NEC-<version>-windows7-x64-portatile.zip`, `-windows7-x86-portatile.zip` (ต้องมีอัปเดต KB2533623 และ KB2999226) |
| Linux x86_64 | `YA-NEC-<version>-linux-x64.tar.gz` |
| Linux ARM64 (Raspberry Pi OS 64 บิต, aarch64 อื่น ๆ) | `YA-NEC-<version>-linux-arm64.tar.gz` |
| Linux ARM 32 บิต (Raspberry Pi OS 32 บิต, armv7l) | `YA-NEC-<version>-linux-armv7l.tar.gz` |
| Alpine และ Linux musl อื่น ๆ | `YA-NEC-<version>-alpine-x64.tar.gz`, `-alpine-arm64.tar.gz` |
| macOS Apple Silicon (M1-M4) | `YA-NEC-<version>-mac-apple-silicon-app.zip` |
| macOS Intel | `YA-NEC-<version>-mac-intel-app.zip` |

ทุกไฟล์ zip มาพร้อมไฟล์ตรวจสอบ `.sha256` ของตัวเอง

- **Linux**: หลังแตกไฟล์ ให้ `chmod +x YA-NEC` หากจำเป็น; ต้องมี `libfontconfig1` และ `libicu` (มีอยู่แล้วในดิสทริบิวชันเดสก์ท็อป)
- **macOS**: โปรแกรมไม่ได้ลงลายเซ็นโดย Apple หลังแตกไฟล์ ใน Terminal ให้ใช้: `xattr -dr com.apple.quarantine ~/YA-NEC` (โฟลเดอร์ที่แตกไฟล์แล้ว) จากนั้น `~/YA-NEC/YA-NEC`

## การอัปเดตอัตโนมัติ

โปรแกรมตรวจหารุ่นใหม่ที่นี่ 10 วินาทีหลังเริ่มทำงาน และหลังจากนั้นทุก 3 นาที หากมีรุ่นใหม่ จะดาวน์โหลดและตรวจสอบ checksum SHA-256 และตั้งแต่ 1.7.2 ตรวจสอบ**ลายเซ็นของ YA-NEC** (ECDSA P-256) ด้วย: หากไม่มีลายเซ็นหรือลายเซ็นไม่ถูกต้อง จะไม่ติดตั้งสิ่งใดเลย รุ่นใหม่จะเริ่มทำงานเมื่อรีสตาร์ต ซึ่งโปรแกรมทำเองพร้อมเปิดแบบจำลองเดิมขึ้นมาใหม่ รุ่นก่อนหน้าถูกเก็บไว้ใน `data/aggiornamenti/precedente-<version>` การตั้งค่าและแบบจำลองไม่ถูกแตะต้อง ปิดได้ใน **Settings > Update**

**ข้อยกเว้น: แพ็กเกจ Debian/Ubuntu (.deb) และ Fedora/openSUSE (.rpm)** เมื่อมีให้ใช้ แพ็กเกจเหล่านี้จะติดตั้งลงในโฟลเดอร์ระบบด้วยสิทธิ์ผู้ดูแลระบบ ดังนั้นโปรแกรมจึงไม่สามารถ (และไม่ควร) เปลี่ยนแปลงตัวเองได้: จะอัปเดตผ่านตัวจัดการแพ็กเกจ ในแพ็กเกจเหล่านี้การอัปเดตอัตโนมัติถูกปิดไว้ และ Settings จะแจ้งไว้

## การคอมไพล์จากซอร์สโค้ด

ต้องมี .NET 8 SDK Windows: `compila.bat` (โปรแกรมอยู่ใน `build\win-x64`), `compila.bat /distribuzione` สำหรับรุ่น self-contained, `compila_win7.bat` สำหรับ Windows 7 Linux และ macOS: `./compila.sh` รายละเอียดใน [LEGGIMI.txt](LEGGIMI.txt) (ภาษาอิตาลี)

## เครดิตและสัญญาอนุญาต

**GPL-3.0-or-later** ([LICENSE](LICENSE), [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)) เช่นเดียวกับ nec2c และ xnec2c ที่เป็นที่มาของเอนจิน YA-NEC เกิดขึ้นได้ด้วยผลงานของเพื่อนนักวิทยุสมัครเล่นและนักวิจัย: รายชื่อทั้งหมดอยู่ใน [CREDITI.txt](CREDITI.txt) และในแท็บ **Credits** ขอขอบคุณ Luis IV3PRK สำหรับเอกสารเผยแพร่ฟรีบนเว็บไซต์ของเขา ชื่อ "YA-NEC" โลโก้ และลายมือชื่อ IC8TEM ไม่ได้รับอนุญาตให้ใช้ในเชิงพาณิชย์ และรุ่นที่ดัดแปลงต้องเผยแพร่ภายใต้ชื่ออื่น: เงื่อนไขเพิ่มเติม (GPL มาตรา 7) อยู่ใน [TERMINI-AGGIUNTIVI.txt](TERMINI-AGGIUNTIVI.txt)

## ติดต่อ

ic8tem@gmail.com · [QRZ](https://www.qrz.com/db/ic8tem) · [กลุ่ม Facebook](https://www.facebook.com/groups/1675310160982493) · บริจาค: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)
