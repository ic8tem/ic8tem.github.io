<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

การควบคุมวิทยุ HF ระยะไกลผ่านอินเทอร์เน็ต: เสียงสองทางพร้อมการเข้ารหัส AES-256 (Opus ตั้งแต่ 0.3.6, PCM 8 kHz ในรุ่นก่อนหน้าและในเบราว์เซอร์), การควบคุม CAT ด้วย Hamlib หรือ TCI (รวมถึงเสียงของวิทยุผ่าน TCI โดยไม่ต้องใช้การ์ดเสียงหรือสายเคเบิล), PTT (CAT, RTS, DTR, VOX, TCI), คีย์เยอร์พร้อมข้อความ WAV ใน SSB และมาโครข้อความใน CW, waterfall และตัวถอดรหัส CW, VFO B พร้อม split, กำลังส่ง, การเข้าถึงจากเบราว์เซอร์ของโทรศัพท์ แท็บเล็ต หรือพีซีโดยไม่ต้องติดตั้งสิ่งใด (ตั้งแต่ 0.3.1), การป้องกัน SWR (คำเตือนและล็อกการส่ง), เวลาส่งสูงสุด, ลำดับความสำคัญให้ผู้ที่อยู่ที่วิทยุ, ไคลเอนต์แบบฟังอย่างเดียว, ปุ่มควบคุมวิทยุ (NR, NB, Notch, ATT, preamp, AGC, compressor, squelch, ALC), แบนด์ สเต็ป และหน่วยความจำ, panadapter ของวิทยุ (Icom ผ่าน CI-V, SDR ผ่าน TCI), ปิดเสียงการ์ดเสียงของเซิร์ฟเวอร์ ฝั่งไคลเอนต์: โปรแกรมดิจิทัล (WSJT-X, JTDX, fldigi…) ด้วย rigctld ในเครื่องและสายสัญญาณเสียงเสมือน, สวิตช์เท้า PTT และคีย์ CW แบบกลไกบนพอร์ตอนุกรม, คีย์ CW แบบ USB และ MIDI (VBand, Vail) พร้อมคีย์เยอร์ iambic, log QSO ส่งผ่าน UDP ไปยังโปรแกรม log (GridTracker, JTAlert, Log4OM) และการส่งออก ADIF ฝั่งเซิร์ฟเวอร์: ผู้ฟังหลายคนพร้อมกันขณะที่มีคนหนึ่งใช้งาน และวิทยุ Icom ที่เชื่อมต่อเครือข่าย (IC-7610, IC-9700, IC-705…) โดยไม่ต้องใช้สาย USB เหมือน wfview (ตั้งแต่ 0.3.6) ตั้งแต่ 0.3.9: การถอดรหัส CW ด้วยโครงข่ายประสาทเทียม DeepCW (แม้อยู่ใต้ระดับสัญญาณรบกวน พร้อมการปรับจูนละเอียดอัตโนมัติ), waterfall CW แบบ SkyRoof (VE3NEA) พร้อมคอนทราสต์และชุดสี, ใช้ RAM น้อยลงและไม่เปลือง CPU ในการค้นหาเราเตอร์ ตั้งแต่ 0.3.8: ลิงก์เข้ารหัส (TLS) ไปยัง MQTT broker, คีย์ชั่วคราวสำหรับทุกเซสชัน และการจำกัดจำนวนครั้งในการลองรหัสโดยรวม ตั้งแต่ 0.3.7: การลดสัญญาณรบกวนด้วยโครงข่ายประสาทเทียม (HamNoise) สำหรับเสียงพูดและ CW, VOX พร้อมปุ่มข้าง PTT, squelch เสียงพูด, บันทึกข้อความระหว่างผู้ใช้งานและผู้ฟัง, การบันทึก QSO, การเชื่อมต่อ IPv6 โดยตรงด้วย PCP, เซิร์ฟเวอร์แบบไม่มีหน้าต่าง (Raspberry Pi แบบ headless, บริการ systemd) และการจำลอง WinKeyer สำหรับโปรแกรม log พอร์ตเปิดด้วย UPnP และตรวจสอบจากภายนอก, การเชื่อมต่อย้อนกลับ และเสียงผ่าน UDP เมื่อเป็นไปได้

โปรแกรมเดียวสำหรับพีซีทั้งสองเครื่อง: **เซิร์ฟเวอร์** (วิทยุเชื่อมต่ออยู่ที่นี่) และ **ไคลเอนต์** (ผู้ใช้งาน) เลือกบทบาทเมื่อเริ่มใช้งานครั้งแรกและสลับกันได้

รุ่นที่มี: Windows 10/11 64 และ 32 บิต และ ARM, Windows 7 SP1, 8 และ 8.1 (64 และ 32 บิต), Linux (Debian และดิสทริบิวชันที่สืบทอด, Fedora, openSUSE, Arch, Slackware, Alpine, AppImage สำหรับทุกระบบ), Raspberry Pi 64 และ 32 บิต, macOS Apple Silicon และ Intel

## ดาวน์โหลด

ไฟล์อยู่ในหน้า **Releases**; ที่ด้านบนของทุกรุ่นมีตาราง «ดาวน์โหลดรุ่นสำหรับระบบของคุณ» พร้อมลิงก์ตรงไปยังทุกแพ็กเกจ

| ดิสทริบิวชัน | ไฟล์ที่ต้องดาวน์โหลด | อัปเดตตัวเอง | หมายเหตุ |
|---|---|---|---|
| **Windows 64 บิต** | `IP-TRX-CTRL-…-win-x64-setup.exe` (แบบพกพา: `…-win-x64-portatile.zip`) | ใช่ | รวม Hamlib; ตัวติดตั้งเสนอสายสัญญาณเสียงเสมือน VB-CABLE สำหรับโปรแกรมดิจิทัลด้วย |
| **Windows 32 บิต** | `IP-TRX-CTRL-…-win-x86-setup.exe` (แบบพกพา: `…-win-x86-portatile.zip`) | ใช่ | รวม Hamlib |
| **Windows 7 SP1, 8, 8.1** (64 และ 32 บิต) | `IP-TRX-CTRL-…-win7-x64-setup.exe` หรือ `…-win7-x86-setup.exe` (แบบพกพา: `…-win7-x64-portatile.zip`, `…-win7-x86-portatile.zip`) | ใช่ | ตั้งแต่ 0.3.5 ด้วย .NET 6 (รุ่นสุดท้ายที่ทำงานบน Windows รุ่นเหล่านี้); รวม Hamlib แพ็กเกจ `-win-` ต้องใช้ Windows 10 หรือ 11 |
| **Windows ARM** (Snapdragon) | `IP-TRX-CTRL-…-win-arm64-setup.exe` (แบบพกพา: `…-win-arm64-portatile.zip`) | ใช่ | รวม Hamlib (rigctld แบบ x64 ทำงานผ่านการจำลองของ Windows 11) |
| **Debian, Ubuntu, Mint** (x86_64) | `ip-trx-ctrl_…_amd64.deb` | ไม่ จะแจ้งเตือน | `sudo apt install ./<file>.deb` ติดตั้ง Hamlib ด้วย |
| **Fedora, openSUSE, RHEL** | `ip-trx-ctrl-….x86_64.rpm` (หรือ `.aarch64.rpm`, `.armv7hl.rpm`) | ไม่ จะแจ้งเตือน | `sudo dnf install ./<file>.rpm` หรือ `sudo zypper install ./<file>.rpm`; แนะนำ Hamlib (`hamlib`) |
| **Arch, Manjaro, EndeavourOS, Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst` (หรือ `-aarch64`) | ไม่ จะแจ้งเตือน | `sudo pacman -U ./<file>.pkg.tar.zst` ติดตั้ง Hamlib ด้วย |
| **Slackware** (x86_64 และ ARM64) | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz` (หรือ `-aarch64-`) | ไม่ จะแจ้งเตือน | ในฐานะ root `installpkg <file>.txz` (รุ่นถัดไป: `upgradepkg`); Hamlib จาก SlackBuilds |
| **Linux ใดก็ได้** (x86_64 และ ARM64) | `IP-TRX-CTRL-…-x86_64.AppImage` (หรือ `-aarch64`) | ใช่ | ไฟล์เดียว: ทำให้เรียกใช้ได้แล้วรัน; Hamlib และ ALSA จากระบบ |
| **Linux x86_64 แบบพกพา** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | ใช่ | แตกไฟล์แล้วรัน; Hamlib จากตัวจัดการแพ็กเกจ |
| **Linux i686** (32 บิต) | — | — | ไม่มีให้: .NET 8 ซึ่งเป็นพื้นฐานของโปรแกรม ไม่มีสำหรับ Linux 32 บิตบนพีซี |
| **Alpine Linux** (musl, x86_64 และ ARM64) | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz` (หรือ `-linux-musl-arm64-`) | ใช่ | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi (ARM)** | `ip-trx-ctrl_…_arm64.deb` (Raspberry Pi OS 64 บิต) หรือ `…_armhf.deb` (32 บิต) | ไม่ จะแจ้งเตือน | `sudo apt install ./<file>.deb` ติดตั้ง Hamlib ด้วย; สำหรับการอัปเดตอัตโนมัติมีแบบพกพา `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` หรือ `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | แบบพกพาอัปเดตได้ | Hamlib จาก SlackBuilds (`hamlib`) |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`, `ip-trx-ctrl-….armv7hl.rpm` หรือ `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | แบบพกพาอัปเดตได้ | ARM 32 บิต; Hamlib จากตัวจัดการแพ็กเกจ |
| **FreeBSD amd64** | — | — | ไม่มีให้: .NET 8 ไม่มีรุ่นทางการสำหรับ FreeBSD (มีเพียงบิลด์จากชุมชน ซึ่งไม่เหมาะกับโปรแกรมที่ควบคุมเครื่องส่ง) |
| **macOS** | `…-osx-arm64.dmg` (Apple Silicon) หรือ `…-osx-x64.dmg` (Intel); เฉพาะแอป: `…-app.zip` | ใช่ หากแอปอยู่ใน Applications หรือโฟลเดอร์อื่นที่เขียนได้ | Hamlib ด้วย `brew install hamlib`; เมื่อเปิดครั้งแรกให้คลิกขวาที่แอป › Open |

### ติดตั้งด้วยตัวจัดการแพ็กเกจ

**macOS — Homebrew** (Apple Silicon และ Intel, [ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)):

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget**: `winget install ic8tem.IP-TRX-CTRL` (x64, x86 และ ARM64) ทันทีที่ Microsoft ยอมรับแพ็กเกจ ([คำขอ](https://github.com/microsoft/winget-pkgs/pull/494933))

## การอัปเดตอัตโนมัติ

ตั้งแต่ **0.3.2** โปรแกรมอัปเดตตัวเองได้ เมื่อเริ่มทำงานและหลังจากนั้นทุก 6 ชั่วโมง จะตรวจสอบรุ่นล่าสุดที่เผยแพร่ที่นี่บน GitHub; หากใหม่กว่า จะดาวน์โหลดแพ็กเกจสำหรับพีซี ตรวจสอบขนาดและลายนิ้วมือ SHA-256 แล้วรีสตาร์ตเป็นรุ่นใหม่ โดยทำเช่นนั้น**เฉพาะเมื่อไม่มีเซสชันทำงานอยู่และไม่มีการส่งสัญญาณ**: หากมีเซสชันเปิดอยู่ รุ่นใหม่จะรอและติดตั้งทันทีที่เซสชันสิ้นสุด เซิร์ฟเวอร์ที่เปิดทิ้งไว้จะอัปเดตและรีสตาร์ตเองด้วยการตั้งค่าเดิม การตั้งค่า คีย์ การจับคู่ และ log จะไม่ถูกแตะต้อง

สิ่งที่อัปเดตตัวเองได้: ตัวติดตั้งและ zip แบบพกพาของ Windows, ไฟล์ tar.gz แบบพกพา (Linux, Raspberry Pi, Alpine), AppImage, IP-TRX-CTRL.app บน Mac (ที่ย้ายไปไว้ใน Applications หรือโฟลเดอร์อื่นที่ผู้ใช้เขียนได้)

แพ็กเกจของตัวจัดการแพ็กเกจของระบบ**ไม่**อัปเดตตัวเอง: **.deb** (Debian, Ubuntu, Mint, Raspberry Pi OS), **.rpm** (Fedora, openSUSE), **Arch** และ **Slackware** แพ็กเกจเหล่านี้ติดตั้งโดย root ใน `/opt` และเป็นของตัวจัดการแพ็กเกจ: โปรแกรมจะแสดงเพียงการแจ้งเตือนรุ่นใหม่ และคุณติดตั้งด้วยคำสั่งเดียวกับครั้งแรก หากต้องการการอัปเดตอัตโนมัติ ให้ใช้ AppImage หรือ tar.gz แบบพกพา

ปิดได้ใน **Settings › Main window** (ช่อง «Automatic updates»): การแจ้งเตือนยังคงอยู่ พร้อมปุ่ม «Update now» รุ่น 0.3.0 และ 0.3.1 ไม่อัปเดตตัวเอง: ติดตั้ง 0.3.2 ด้วยตนเองหนึ่งครั้ง แล้วรุ่นถัดไปจะมาเอง รุ่นใหม่ของโปรโตคอลเดียวกันสื่อสารกับรุ่นก่อนหน้าได้; หากวันหนึ่งโปรโตคอลเปลี่ยน พีซีทั้งสองเครื่องจะปรับให้ตรงกันเองในการตรวจสอบครั้งแรก (เมื่อเริ่มทำงานหรือภายใน 6 ชั่วโมง)

คุณยังสามารถใช้**เบราว์เซอร์**ได้โดยไม่ต้องติดตั้งสิ่งใด (ตั้งแต่ 0.3.1): ดู [docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md)

## ข้อผิดพลาดและ log

โปรแกรมเขียนข้อผิดพลาดลงใน `errori.log` และ log การเชื่อมต่อลงใน `sessioni.log` ในโฟลเดอร์ข้อมูล:

- Windows: `%APPDATA%\IP-TRX-CTRL` (Win+R พิมพ์พาธแล้วกด Enter)
- Linux และ Raspberry Pi: `~/.config/IP-TRX-CTRL`
- macOS: `~/.config/IP-TRX-CTRL`

จากโปรแกรม: **Settings › Open data folder** หากต้องการรายงานปัญหา ให้เปิด **Issue** และแนบ `errori.log` (และ `sessioni.log` สำหรับปัญหาการเชื่อมต่อ) รายละเอียดใน `docs/Registri-e-risoluzione-problemi.md`

เอกสารอยู่ในโฟลเดอร์ `docs` หมายเหตุสัญญาอนุญาตของส่วนประกอบจากบุคคลที่สามอยู่ใน `THIRD-PARTY-NOTICES.txt` และในหน้าต่าง «About and licenses» ของโปรแกรม

การใช้งานที่ประกาศ: กิจกรรมวิทยุสมัครเล่น

## รุ่นที่เข้ากันได้

เซิร์ฟเวอร์และไคลเอนต์ต้องมีรุ่นที่ใช้โปรโตคอลเดียวกัน:

| รุ่น | โปรโตคอล | เข้ากันได้กับ |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | เฉพาะ 0.1.x |
| 0.2.0 – 0.2.8 | 2 | ทุก 0.2.x (บางฟังก์ชันต้องการรุ่นขั้นต่ำบนพีซีทั้งสองเครื่อง) |
| 0.3.0 – 0.3.9 | 3 | เฉพาะ 0.3.x (หมายเลข 10 หลัก, รหัสเซิร์ฟเวอร์คงที่, ไคลเอนต์หลายตัวบนเซิร์ฟเวอร์, ความปลอดภัยในการส่ง, panadapter; ตั้งแต่ 0.3.1 การเข้าถึงผ่านเบราว์เซอร์; ตั้งแต่ 0.3.2 การอัปเดตอัตโนมัติ) |

รายละเอียดและการตรวจสอบอัตโนมัติ: [docs/Versioni-compatibili.md](docs/Versioni-compatibili.md)

## สนับสนุนโครงการ

IP-TRX-CTRL ใช้ได้ฟรี หากคุณเห็นว่ามีประโยชน์และต้องการสนับสนุนการพัฒนา: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)

## สัญญาอนุญาต

IP-TRX-CTRL เป็นซอฟต์แวร์เสรี, Copyright (C) 2026 Costantino Cerrotta IC8TEM เผยแพร่ภายใต้ **GNU Affero General Public License รุ่น 3 หรือใหม่กว่า** (AGPL-3.0-or-later, ไฟล์ [`LICENSE`](LICENSE)) โดยไม่มีการรับประกันใด ๆ เป็น GPL 3 ที่มีข้อกำหนดเพิ่มอีกหนึ่งข้อสำหรับโปรแกรมที่ใช้ผ่านเครือข่าย: ผู้ที่ดัดแปลงโปรแกรมและให้ผู้อื่นใช้รุ่นของตนผ่านเครือข่าย (เช่น หน้า «Browser access») ต้องเสนอซอร์สโค้ดให้พวกเขาด้วย ตั้งแต่ 0.3.6; รุ่นจนถึง 0.3.5 ยังคงอยู่ภายใต้ GPL 3.0 หรือใหม่กว่า โค้ด GPL 3 จากโครงการอื่น (เช่น wfview) ยังคงนำมาใช้ได้ เพราะสัญญาอนุญาตทั้งสองรวมกันได้ สัญญาอนุญาตของส่วนประกอบจากบุคคลที่สามอยู่ใน `THIRD-PARTY-NOTICES.txt`
