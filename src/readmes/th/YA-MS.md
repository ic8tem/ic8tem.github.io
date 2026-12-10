<!-- src: 48edb74d944c -->
# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

**YA-MS** คำนวณประสิทธิภาพของฝนดาวตกสำหรับการติดต่อแบบ **meteor scatter** ของวิทยุสมัครเล่น (50–432 MHz) ทั้งแบบสดและแบบพยากรณ์: เรเดียนต์อยู่ที่ไหน ควรใช้ hot spot ใด เส้นทางทำงานได้ดีที่สุดเมื่อไร และสัญญาณมาถึงมากเพียงใด
โดย Costantino Cerrotta IC8TEM ฟรี สำหรับ Windows, Linux, Raspberry Pi และ Mac ส่วนติดต่อผู้ใช้ 37 ภาษา (เพิ่มภาษาสโลวักเมื่อ 27/11/2026) วิกิและคู่มือ 36 ภาษา

![การคำนวณพยากรณ์: มุมมองท้องฟ้า แผนที่เส้นทาง และ hot spot](docs/screenshots/readme/en-1.png)

## ทำอะไรได้บ้าง
- **การคำนวณพยากรณ์**: มุมมองท้องฟ้าพร้อมเรเดียนต์ แผนที่เส้นทางพร้อม Hot A / Hot B โลบของสายอากาศ โซน PREV และทิศทางที่ดีที่สุด; แถบสรุปพร้อมประสิทธิภาพ ณ เวลาที่เลือก (วันที่และชั่วโมงตั้งแต่ −12 ถึง +36 h)
- **การคำนวณประสิทธิภาพ** รายชั่วโมงสำหรับฝนดาวตกทุกกลุ่ม เปรียบเทียบกับสูตรของ DH9GCD พร้อมการตั้งค่าสำเร็จรูป *Cautious* (ค่าเริ่มต้น) และ *As DJ5HG*
- **เรขาคณิตและการสูญเสียตามเส้นทาง**: path loss (McKinley, ITU-R P.843) และ link budget ด้วยค่าแบบระมัดระวัง
- **ข้อมูลสด**: ฟลักซ์จากเรดาร์ดาวตก SKiYMET (Collm, Sodankylä) พร้อมค่าประมาณที่ 50/144/432 MHz, เรดาร์ GRAVES, การรวบรวมสปอต MS จาก DX cluster, Reverse Beacon Network และ PSKReporter (รวมถึง MQTT), การจราจรสดบนแผนที่
- **เอกสารทางเทคนิค**: แหล่งอ้างอิงพร้อมการเปรียบเทียบ คู่มือการคำนวณ และคำอธิบายประสิทธิภาพพร้อมสมการทั้งหมด

![การคำนวณประสิทธิภาพรายชั่วโมง](docs/screenshots/readme/en-2.png)

![ฟลักซ์เรดาร์ดาวตก](docs/screenshots/readme/en-3.png)

## การติดตั้ง
จากหน้า **[Releases](https://github.com/ic8tem/YA-MS/releases/latest)**:
- **Windows**: `...-windows-x64-setup.exe` (32 บิต: `...-windows-x86-setup.exe`, ARM/Snapdragon: `...-windows-arm64-setup.exe`) หรือ zip แบบพกพา;
- **Linux**: `ya-ms_..._amd64.deb` หรือ `...-linux-x64.tar.gz`;
- **Fedora, openSUSE**: `ya-ms-....x86_64.rpm` หรือ `.aarch64.rpm` / `.armv7hl.rpm` (`sudo dnf install` / `sudo zypper install`);
- **Arch, Manjaro, Arch Linux ARM**: `ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst` (`sudo pacman -U`);
- **Slackware64, Slackware ARM64**: `ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz` (`installpkg`);
- **AppImage**: `YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`;
- **Flatpak** (Linux x86_64): `YA-MS-...-linux-x86_64.flatpak` (`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`; อัปเดตโดยติดตั้งแพ็กเกจใหม่);
- **FreeBSD amd64** (ทดลอง ยังไม่ได้ทดสอบ): `YA-MS-...-freebsd-amd64-sperimentale.tar.gz` (ดู `LEGGIMI-FREEBSD.txt`);
- **Alpine Linux** (musl): `YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`;
- **Raspberry Pi**: `ya-ms_..._arm64.deb` / `_armhf.deb` หรือ tar.gz แบบ 64 และ 32 บิต;
- **Linux ARM** (เช่น Slackware ARM64, บอร์ด armv7l): `...-linux-arm64.tar.gz` หรือ `...-linux-armv7l.tar.gz`;
- **Mac**: `...-mac-apple-silicon.dmg` หรือ `...-mac-intel.dmg` (หรือ app.zip) หาก macOS บล็อกการเปิดครั้งแรก: System Settings > Privacy & Security > **Open Anyway** บน macOS 11-13: ใช้แพ็กเกจ `...-mac-legacy-...` (.NET 8)
- **Mac พร้อม Homebrew**: `brew tap ic8tem/tap`, `brew trust --cask ic8tem/tap/ya-ms`, `brew install --cask ic8tem/tap/ya-ms` (ติดตั้งไปที่ Applications/YA-MS);

ข้อมูลอยู่ในโฟลเดอร์ `data` ข้างโปรแกรม คำแนะนำฉบับเต็มอยู่ใน **[วิกิ](https://github.com/ic8tem/YA-MS/wiki)** และใน `LEGGIMI.txt`

ตั้งแต่ 1.8.0 YA-MS ตรวจหารุ่นใหม่บน GitHub เองและอัปเดตได้ในคลิกเดียว (ปุ่ม **Updates** ด้านล่าง) โดยเก็บโฟลเดอร์ `data` ไว้; หากไฟล์ของโปรแกรมหายไป จะเสนอให้ดาวน์โหลดใหม่

## แหล่งอ้างอิงหลัก
C. Cerrotta IC8TEM, G. Sartori IV3GTH, «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026 (Meteor scatter: วิธีติดต่อได้ทั่วยุโรปบน VHF ตลอดทั้งปีโดยไม่ต้องใช้อุปกรณ์มากมาย) แหล่งอ้างอิงอื่น ๆ มีรายการอยู่ในโปรแกรมและในวิกิ

## การคอมไพล์
ตัวติดตั้งถูกสร้างโดย GitHub Actions (`.github/workflows/build.yml`) ทุกครั้งที่สาขา `release` ได้รับการอัปเดต (หมายเลขรุ่นจากไฟล์ `VERSION`) ในเครื่อง: `dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true` เอกสารในทุกภาษาสร้างใหม่ได้ด้วย `tools/build_documenti.sh`

ข้อมูลเรดาร์เป็นของเจ้าของ (University of Leipzig / IAP Kühlungsborn, Sodankylä Geophysical Observatory)

## สัญญาอนุญาต
YA-MS ใช้ได้ฟรีสำหรับการใช้งานที่ไม่ใช่เชิงพาณิชย์ทุกรูปแบบ (ส่วนตัว วิทยุสมัครเล่น การศึกษาและการวิจัย รวมถึงโรงเรียน สมาคม และหน่วยงานรัฐ) ภายใต้ PolyForm Noncommercial License 1.0.0 (ไฟล์ [LICENSE.md](LICENSE.md); ข้อความภาษาอังกฤษเป็นฉบับที่มีผลบังคับ) ไม่อนุญาตให้ใช้ในเชิงพาณิชย์โดยไม่ได้รับอนุญาตจากผู้เขียน เผยแพร่โดยไม่มีการรับประกันใด ๆ รุ่นจนถึง 1.8.27 ยังคงอยู่ภายใต้ GNU GPL-3.0 ประกาศและส่วนประกอบของบุคคลที่สาม: [NOTICE.md](NOTICE.md)

## สนับสนุนโครงการ
YA-MS ใช้ได้ฟรี หากคุณเห็นว่ามีประโยชน์ สามารถเลี้ยงกาแฟผมได้ที่ **[Ko-fi](https://ko-fi.com/ic8tem)**
