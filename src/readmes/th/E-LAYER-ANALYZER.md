<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – การวิเคราะห์โหมดการแพร่กระจายคลื่น VHF ที่เกี่ยวข้องกับชั้น E: sporadic-E (รวมถึงแบบหลายฮอปและข้ามทวีป), FAI, meteor scatter (มีโปรแกรม YA-MS ในตัว) และ radio aurora
โดย Costantino Cerrotta IC8TEM .NET 8 + Avalonia หน้าตาเหมือน YA-MS
ไม่มีข้อมูลใน AppData: ทุกอย่างอยู่ในโฟลเดอร์ `data` ข้างโปรแกรม

## ดิสทริบิวชันและการอัปเดต

| ระบบ | แพ็กเกจ (หน้า Releases) | อัปเดตอัตโนมัติ |
|---|---|---|
| Windows 10 และ 11: 64 บิต, 32 บิต, ARM64 (Snapdragon) | `-win-x64-setup.exe`, `-win-x86-`, `-win-arm64-` หรือ zip แบบพกพา | ใช่ |
| Windows 7 SP1, 8 และ 8.1 (64 และ 32 บิต, .NET 6) | `-win7-x64-setup.exe`, `-win7-x86-` หรือ zip แบบพกพา `-win7-...` | ใช่ |
| Mac Apple Silicon และ Intel | `-osx-arm64.dmg`, `-osx-x64.dmg` หรือ `-app.zip` | ใช่ |
| Linux ใดก็ได้ x86_64 และ aarch64 | `.AppImage` หรือ `-linux-x64-portatile.tar.gz`, `-linux-arm64-portatile.tar.gz` | ใช่ |
| Raspberry Pi OS 64 และ 32 บิต, Linux armv7l | `-linux-arm64-`, `-linux-arm-`, `-linux-armv7l-portatile.tar.gz` | ใช่ |
| Alpine Linux (musl) x86_64 และ aarch64 | `-alpine-x64-portatile.tar.gz`, `-alpine-arm64-portatile.tar.gz` | ใช่ |
| Debian, Ubuntu, Mint, Raspberry Pi OS | `_amd64.deb`, `_arm64.deb`, `_armhf.deb` | **ไม่**: ติดตั้ง `.deb` ตัวใหม่ |
| Fedora, openSUSE | `.x86_64.rpm`, `.aarch64.rpm`, `.armv7hl.rpm` | **ไม่**: ติดตั้ง `.rpm` ตัวใหม่ |
| Arch, Manjaro, EndeavourOS, Arch Linux ARM | `-x86_64.pkg.tar.zst`, `-aarch64.pkg.tar.zst` | **ไม่**: ติดตั้งแพ็กเกจใหม่ |
| Slackware x86_64 และ ARM64 | `-x86_64-1_ic8tem.txz`, `-aarch64-1_ic8tem.txz` | **ไม่**: `upgradepkg` ด้วยแพ็กเกจใหม่ |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**ทดลอง ยังไม่ได้ทดสอบ**) | ใช่ หากโปรแกรมเริ่มทำงานได้ |

การอัปเดตอัตโนมัติแบบเงียบใช้ได้กับทุกแพ็กเกจ **ยกเว้นแพ็กเกจของตัวจัดการแพ็กเกจของระบบ** (`.deb`, `.rpm`, Arch, Slackware): ในกรณีนั้นโปรแกรมจะแจ้งว่ามีรุ่นใหม่ ซึ่งคุณติดตั้งด้วยแพ็กเกจใหม่เหมือนครั้งแรก
ไม่มีรุ่นสำหรับ Linux i686 (พีซี 32 บิต) และ OpenBSD เพราะไม่มี .NET สำหรับระบบเหล่านั้น

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| แท็บ | เนื้อหา |
|---|---|
| SPORADIC-E | แผนที่แบบ azimuthal (ฮอปเดียวหรือระยะทางสูงสุด) หรือแผนที่สี่เหลี่ยม, สปอตพร้อมฮอปแรกของทั้งสองสถานี, เมฆ Es บนตาราง Maidenhead, ตารางฮอปของ IK3XTV, กฎ 144 MHz |
| BENCHMARK Es | log ADIF ทั้งไฟล์ (รวมถึงของสถานีอื่น): QSO ตามวันและชั่วโมง, skip ตามภาค, foEs, การตรวจสอบหลายฮอป, การเคลื่อนที่ของเมฆ |
| IONOSONDES | foEs, foF2 และ MUF(D) แบบสดจากไอโอโนซอนด์ GIRO (ทุก 15 นาที), แผนภูมิ 24 ชั่วโมง, MUF ของ sporadic-E ที่ 1000-2400 km พร้อมแบนด์ที่เปิด, การเปรียบเทียบกับ foEs ที่ได้จากสปอต |
| Es CLOUDS OVER TIME | เมฆ Es ทีละขั้น (5-15 นาที) บนเซลล์ 1-4°, foEs ต่ำสุดและ NmE ด้วยวิธี Chartier 2022 จากสปอตของเซสชัน, log ADIF หรือสปอต CSV |
| สายฮอปหลายช่วงที่ 50 MHz | ภายใน SPORADIC-E, Multi-hop precursors: ฮอปสั้นแรกและสุดท้ายที่มี MUF ราว 50 MHz และฮอปตรงกลาง (เงื่อนไขของ IC8TEM), สายฮอปจาก QTH ของคุณ, คอร์ริดอร์ทั่วโลก และ «find the cloud» (เฉพาะที่มีสถานี), การฉายสัญญาณของคุณเอง (จุดสีชมพู), คำเตือนด้านบน, การตรวจสอบใน BENCHMARK 50 MHz ด้วยสปอต CSV; ฮอปคู่เท่ากันได้ถึงราว 4700 km (ฮอป «2 =», ITU-R P.534-6) |
| FAI | แนวกระเจิงของจุดกระเจิงสำหรับสถานีคู่หนึ่ง และเส้นโค้ง iso-reflection (IGRF-14) |
| METEOR SCATTER | YA-MS ฉบับสมบูรณ์ (รุ่นล่าสุด) |
| AURORA | วงรี OVATION, Kp, ลมสุริยะ (NOAA SWPC), แนวกระเจิงออโรรา และ iso-reflection, สปอต <AU>/<AUR> พร้อมการคำนวณ |
| DATA COLLECTION | เซสชัน telnet 3 ช่อง (cluster ที่คุณเลือก, RBN, cluster DM4X พร้อม PSKReporter), PSKReporter MQTT, WSJT-X UDP, สปอตที่รวบรวมไว้, คลัง CALL3 |
| SETTINGS | ตัวเลือกทั่วไป (สถานี ภาษา สี ฟอนต์ ทวีป เวลา การอัปเดต) และการคัดแยกสปอตระหว่างแท็บ พร้อมตัวกรองและการทดสอบหนึ่งบรรทัด |
| ADIF LOG | ตารางที่ติดต่อแล้วและยืนยันแล้ว แยกตามแบนด์ตั้งแต่ 28 MHz ขึ้นไป |
| SOURCES | แหล่งอ้างอิงที่โปรแกรมอ้างถึง |
| SUMMARY OF CALCULATION CHOICES / USER MANUAL / TECHNICAL REPORT | สูตรและตัวเลือกการคำนวณ, คู่มือผู้ใช้โดยละเอียด, รายงานทางเทคนิคเกี่ยวกับตัวเลือก (ส่งออกเป็น Word ได้) |
| HOP TABLE | ต้องใช้กี่ฮอปบน 50 MHz ตั้งแต่ 500 ถึง 12000 km (ทีละ 100 km) พร้อม foEs ของแต่ละฮอปและแหล่งอ้างอิง (ส่งออกเป็น Word ได้) |

แหล่งอ้างอิงหลัก: G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011);
https://qsl.net/ic8fax/page4.html; ตารางฮอป Es โดย F. Egano IK3XTV

## การคอมไพล์
ตัวติดตั้งถูกสร้างโดย GitHub Actions (`.github/workflows/build.yml`) ทุกครั้งที่สาขา `release` ได้รับการอัปเดต
(หมายเลขรุ่นจากไฟล์ `VERSION`) ทุกครั้งที่ push ไปยัง `main`: ตรวจสอบการคอมไพล์บน Linux, log บนสาขา `ci-log`
และภาพหน้าจอของแท็บบนสาขา `ci-screenshots`
ในเครื่อง: `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`; แพ็กเกจ Linux ด้วย `installer/make-deb.sh`, `make-rpm.sh`, `make-arch.sh`, `make-txz.sh`, `make-appimage.sh`
เอกสาร Word: `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`

## ขอบคุณ
สำหรับการพัฒนา sporadic-E ที่ 50 MHz: Johan IW2DNI และ Fabio IZ7NLJ

## สัญญาอนุญาต
E-LAYER ANALYZER เป็นซอฟต์แวร์เสรี: คุณสามารถเผยแพร่ต่อและดัดแปลงได้ภายใต้เงื่อนไขของ GNU General Public License รุ่น 3 ([COPYING](COPYING)) เช่นเดียวกับ YA-MS ที่อยู่ในโปรแกรม เผยแพร่โดยไม่มีการรับประกันใด ๆ ข้อมูลจากแหล่งภายนอกยังคงเป็นทรัพย์สินของหน่วยงานนั้น ๆ ภายใต้เงื่อนไขของตนเอง (เช่น ข้อมูลไอโอโนซอนด์ GIRO, CC BY-NC-SA 4.0, ใช้เพื่อการที่ไม่ใช่เชิงพาณิชย์เท่านั้น); รายการอยู่ในแท็บ SOURCES

### การตรวจสอบสัญญาอนุญาต (23/11/2026)
- **โค้ด**: GNU GPL-3.0; `COPYING` เป็นข้อความทางการของ Free Software Foundation โดยไม่มีการแก้ไข และ GitHub รับรู้สัญญาอนุญาตนี้
- **ไลบรารีที่รวมมา**: Avalonia 11.2.3 (MIT), ฟอนต์ Inter (SIL Open Font License 1.1), .NET runtime (MIT): ทั้งหมดเข้ากันได้กับ GPL-3.0
- **ข้อมูลที่รวมอยู่ในแพ็กเกจ**: สัมประสิทธิ์ IGRF-14 (IAGA, เผยแพร่โดย NOAA NCEI ในฐานะเอกสารของรัฐบาลที่ไม่มีลิขสิทธิ์); `call3.txt` ของ JTDX (คลังข้อมูล นามเรียกขาน → โลเคเตอร์, แหล่งอ้างอิง [21])
- **ข้อมูลที่ดาวน์โหลดขณะโปรแกรมทำงาน** (ไม่รวมอยู่ในแพ็กเกจ): Natural Earth (สาธารณสมบัติ); NOAA SWPC (ข้อมูลรัฐบาลสหรัฐฯ, สาธารณสมบัติ); ไอโอโนซอนด์ GIRO (CC BY-NC-SA 4.0, ใช้เพื่อการที่ไม่ใช่เชิงพาณิชย์เท่านั้น); APRS-IS แบบอ่านอย่างเดียว ไม่ใช้รหัสผ่านและไม่ส่งแพ็กเก็ต; สปอตสาธารณะจาก DX cluster, RBN และ PSKReporter คลังสปอตอยู่ในคอมพิวเตอร์ของผู้ใช้

## สนับสนุนโครงการ
E-LAYER ANALYZER ใช้ได้ฟรี หากคุณเห็นว่ามีประโยชน์ สามารถเลี้ยงกาแฟผมได้ที่ **[Ko-fi](https://ko-fi.com/ic8tem)**
