<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – analisis mode propagasi VHF yang melibatkan lapisan E: sporadic-E (juga multi-hop dan antarbenua), FAI, meteor scatter (dengan program YA-MS terpasang di dalamnya) dan aurora radio.
Oleh Costantino Cerrotta IC8TEM. .NET 8 + Avalonia, tampilan yang sama dengan YA-MS.
Tidak ada data di AppData: semuanya tetap berada di folder `data` di samping program.

## Distribusi dan pembaruan

| Sistem | Paket (halaman Releases) | Pembaruan otomatis |
|---|---|---|
| Windows 10 dan 11: 64 bit, 32 bit, ARM64 (Snapdragon) | `-win-x64-setup.exe`, `-win-x86-`, `-win-arm64-` atau zip portabel | ya |
| Windows 7 SP1, 8 dan 8.1 (64 dan 32 bit, .NET 6) | `-win7-x64-setup.exe`, `-win7-x86-` atau zip portabel `-win7-...` | ya |
| Mac Apple Silicon dan Intel | `-osx-arm64.dmg`, `-osx-x64.dmg` atau `-app.zip` | ya |
| Linux apa pun x86_64 dan aarch64 | `.AppImage` atau `-linux-x64-portatile.tar.gz`, `-linux-arm64-portatile.tar.gz` | ya |
| Raspberry Pi OS 64 dan 32 bit, Linux armv7l | `-linux-arm64-`, `-linux-arm-`, `-linux-armv7l-portatile.tar.gz` | ya |
| Alpine Linux (musl) x86_64 dan aarch64 | `-alpine-x64-portatile.tar.gz`, `-alpine-arm64-portatile.tar.gz` | ya |
| Debian, Ubuntu, Mint, Raspberry Pi OS | `_amd64.deb`, `_arm64.deb`, `_armhf.deb` | **tidak**: pasang `.deb` yang baru |
| Fedora, openSUSE | `.x86_64.rpm`, `.aarch64.rpm`, `.armv7hl.rpm` | **tidak**: pasang `.rpm` yang baru |
| Arch, Manjaro, EndeavourOS, Arch Linux ARM | `-x86_64.pkg.tar.zst`, `-aarch64.pkg.tar.zst` | **tidak**: pasang paket yang baru |
| Slackware x86_64 dan ARM64 | `-x86_64-1_ic8tem.txz`, `-aarch64-1_ic8tem.txz` | **tidak**: `upgradepkg` dengan paket yang baru |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**eksperimental, belum diuji**) | ya, jika program dapat berjalan |

Pembaruan otomatis tanpa interaksi berfungsi pada setiap paket **kecuali paket milik package manager sistem** (`.deb`, `.rpm`, Arch, Slackware): di sana program memberi tahu adanya versi baru, yang Anda pasang dengan paket baru, seperti saat pertama kali.
Tidak ada versi untuk Linux i686 (PC 32-bit) dan OpenBSD, karena .NET tidak tersedia untuk sistem-sistem tersebut.

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| Tab | Isi |
|---|---|
| SPORADIC-E | peta azimut (satu hop atau jarak maksimum) atau peta persegi, spot dengan hop pertama dari kedua stasiun, awan Es pada kotak Maidenhead, tabel hop dari IK3XTV, aturan 144 MHz |
| BENCHMARK Es | seluruh log ADIF (juga dari stasiun lain): QSO per hari dan jam, skip per sektor, foEs, pemeriksaan multi-hop, pergerakan awan |
| IONOSONDES | foEs, foF2 dan MUF(D) secara langsung dari ionosonde GIRO (setiap 15 menit), grafik 24 jam, MUF sporadic-E pada 1000-2400 km dengan band yang terbuka, perbandingan dengan foEs yang diturunkan dari spot |
| Es CLOUDS OVER TIME | awan Es langkah demi langkah (5-15 menit) pada sel 1-4°, foEs minimum dan NmE dengan metode Chartier 2022, dari spot sesi, log ADIF atau spot CSV |
| Rantai multi-hop 50 MHz | di dalam SPORADIC-E, Prekursor multi-hop: hop pendek pertama dan terakhir dengan MUF sekitar 50 MHz dan hop tengah (kondisi menurut IC8TEM), rantai dari QTH Anda, koridor di seluruh dunia dan «temukan awan» (hanya di tempat yang ada stasiunnya), proyeksi sinyal Anda sendiri (titik merah muda), peringatan di bagian atas, pemeriksaan di BENCHMARK 50 MHz dengan spot CSV; hop ganda sama panjang hingga sekitar 4700 km (hop «2 =», ITU-R P.534-6) |
| FAI | jejak scatter dari titik-titik scatter untuk sepasang stasiun dan kurva iso-refleksi (IGRF-14) |
| METEOR SCATTER | YA-MS lengkap (versi terbaru) |
| AURORA | oval OVATION, Kp, angin matahari (NOAA SWPC), jejak scatter aurora dan iso-refleksi, spot <AU>/<AUR> dengan perhitungannya |
| DATA COLLECTION | 3 sesi telnet (cluster pilihan Anda, RBN, cluster DM4X dengan PSKReporter), PSKReporter MQTT, WSJT-X UDP, spot yang terkumpul, arsip CALL3 |
| SETTINGS | opsi umum (stasiun, bahasa, warna, font, benua, waktu, pembaruan) dan pemilahan spot di antara tab, dengan filter dan uji satu baris |
| ADIF LOG | kotak yang telah dikerjakan dan dikonfirmasi, band demi band dari 28 MHz ke atas |
| SOURCES | sumber yang dikutip oleh program |
| SUMMARY OF CALCULATION CHOICES / USER MANUAL / TECHNICAL REPORT | rumus dan pilihan perhitungan, manual pengguna terperinci, laporan teknis tentang pilihan-pilihan tersebut (dapat diekspor ke Word) |
| HOP TABLE | berapa banyak hop yang diperlukan di 50 MHz dari 500 hingga 12000 km (langkah 100 km), dengan foEs setiap hop dan sumbernya (dapat diekspor ke Word) |

Sumber utama: G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011);
https://qsl.net/ic8fax/page4.html; tabel hop Es oleh F. Egano IK3XTV.

## Membangun
Installer dibuat oleh GitHub Actions (`.github/workflows/build.yml`) pada setiap pembaruan branch `release`
(versi dari file `VERSION`). Pada setiap push ke `main`: build pemeriksaan di Linux, log di branch `ci-log`
dan tangkapan layar tab di branch `ci-screenshots`.
Secara lokal: `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`; paket Linux dengan `installer/make-deb.sh`, `make-rpm.sh`, `make-arch.sh`, `make-txz.sh`, `make-appimage.sh`.
Dokumen Word: `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`.

## Terima kasih
Untuk pengembangan sporadic-E 50 MHz: Johan IW2DNI dan Fabio IZ7NLJ.

## Lisensi
E-LAYER ANALYZER adalah perangkat lunak bebas: Anda dapat mendistribusikan ulang dan memodifikasinya di bawah ketentuan GNU General Public License versi 3 ([COPYING](COPYING)), sama seperti YA-MS, yang terdapat di dalam program. Program ini didistribusikan tanpa jaminan apa pun. Data dari sumber eksternal tetap menjadi milik lembaganya masing-masing, di bawah ketentuan mereka sendiri (misalnya data ionosonde GIRO, CC BY-NC-SA 4.0, hanya untuk penggunaan nonkomersial); daftarnya ada di tab SOURCES.

### Pemeriksaan lisensi (23/11/2026)
- **Kode**: GNU GPL-3.0; `COPYING` adalah teks resmi Free Software Foundation tanpa perubahan, dan GitHub mengenali lisensinya.
- **Pustaka yang disertakan**: Avalonia 11.2.3 (MIT), font Inter (SIL Open Font License 1.1), runtime .NET (MIT): semuanya kompatibel dengan GPL-3.0.
- **Data yang disertakan dalam paket**: koefisien IGRF-14 (IAGA, didistribusikan oleh NOAA NCEI sebagai materi pemerintah yang tidak tunduk pada hak cipta); `call3.txt` dari JTDX (arsip callsign → lokator, sumber [21]).
- **Data yang diunduh saat program berjalan** (tidak disertakan dalam paket): Natural Earth (domain publik); NOAA SWPC (data pemerintah AS, domain publik); ionosonde GIRO (CC BY-NC-SA 4.0, hanya untuk penggunaan nonkomersial); APRS-IS hanya-baca, tanpa kata sandi dan tanpa mengirim paket; spot publik DX cluster, RBN dan PSKReporter. Arsip spot tetap berada di komputer pengguna.

## Dukung proyek ini
E-LAYER ANALYZER gratis. Jika Anda merasa program ini berguna, Anda dapat membelikan saya kopi di **[Ko-fi](https://ko-fi.com/ic8tem)**.
