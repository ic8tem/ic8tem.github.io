<!-- src: 66179f479ff2 -->
# YA-GT

![YA-GT](assets/screenshot-linux.jpg)

YA-GT menampilkan pada peta dunia siapa yang mendengar callsign Anda dan siapa yang Anda dengar, dengan **gelembung SNR yang terlihat jelas** untuk setiap stasiun, bersama dengan QSO dari LoTW, QLog dan log stasiun lainnya, dekode UDP Anda, greyline, propagasi KC2G dan aurora NOAA. **Setiap fitur adalah lapisan peta** yang dapat dinyalakan atau dimatikan.

Antarmuka dalam **37 bahasa** (sama seperti semua program IC8TEM): bahasa sistem saat pertama kali dijalankan, lalu pilih di *Settings > Language*.

Oleh **Costantino Cerrotta • IC8TEM** — ccerrotta@gmail.com · ic8tem@gmail.com · [qrz.com/db/ic8tem](https://www.qrz.com/db/ic8tem) · [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)

- **Jendela awal**: callsign dan lokator 6 karakter (pusat peta azimut, jarak dan arah setiap spot).
- **Peta**: Mercator atau azimuthal equidistant yang berpusat pada lokator Anda; zoom dengan roda mouse, seret untuk menggeser, klik dua kali untuk tampilan penuh; arahkan kursor ke gelembung untuk detailnya. Menu tarik-turun **Penyegaran data**: 1, 3, 5, 10, 15 atau 30 menit.
- **Lapisan**: mendengar saya (gelembung SNR persegi, tepi biru) · saya dengar (tepi ungu) · dekode UDP saya (gelembung pikiran oval, bentuk yang berbeda) · lintasan great-circle · grid Maidenhead · greyline · KC2G MUF/foF2 · aurora NOAA (OVATION) · kotak LoTW · QSO dari QLog dan log lainnya.
- **Sumber**: PSKReporter MQTT (ditambah riwayat HTTP satu jam terakhir), Reverse Beacon Network (port 7000/7001), cluster telnet DM4X `dm4x.ddns.net:8500`, cluster telnet kedua DXMAPS `dxmaps.com:7300` dengan jaringan skimmer yang dapat dinyalakan/dimatikan, protokol UDP WSJT-X dengan **relai UDP dua arah** ke satu atau lebih tujuan `host:port`: paket diteruskan tanpa perubahan (termasuk QSO yang dicatat, sehingga QLog mencatat QSO itu sendiri) dan balasan kembali ke program mode digital.
- **Posisi stasiun**: **CALL3.TXT** ~18 MB yang disertakan (LIVETROPOVHF digabung dengan basis data lokator MSHV-IC8TEM), satu file universal; koreksi dari web ditulis ke dalamnya; pencarian otomatis (G7VRD) setiap 6 jam; posisi negara dari cty.dat sebagai pilihan terakhir.
- **LoTW** (dari LoTW Grid Map v2): oranye = sudah dikerjakan, hijau = dikonfirmasi LoTW, biru = hanya QSL, abu-abu = dikonfirmasi di **masing-masing** 80, 40, 30, 20, 17, 15, 12 dan 10 m (60 m tidak termasuk); kelompok Semua, HF 80-10 m, VHF, UHF dan band tunggal. Kata sandi tidak pernah disimpan.
- **QLog**: membaca salinan `qlog.db` (tabel `contacts`), tidak pernah mengubah file QLog.
- **Pemeriksaan UDP**: membaca dan, jika diminta, memperbaiki pengaturan UDP dari WSJT-X, JTDX, MSHV, MadModem, Aurora, N1MM Logger+, CQRLOG dan QLog (hanya saat program-program itu ditutup, setelah membuat salinan cadangan); juga saat program dijalankan.
- **Log stasiun lainnya**: ADIF/ADX (WSJT-X, JTDX, MSHV, Logger32…), Cabrillo, SQLite (Log4OM 2/1, N1MM Logger+, KLog, MacLoggerDX), Access di Windows (DXKeeper, ACLog, Swisslog, HRD), MySQL/MariaDB (CQRLOG, HRD), API Wavelog/Cloudlog dan QRZ Logbook. File program lain tidak pernah diubah: basis data dibaca dari salinan.
- **Tab Propagasi (eksperimental)**: klik sebuah gelembung (atau ketik lokator) untuk prakiraan **VOACAP** ke stasiun tersebut, menggunakan port C# dari DVOACAP milik VE3NEA (MIT), diperiksa terhadap kasus ujinya. 24 jam UTC × band 160-10 m (warna = keandalan, angka = SNR median dalam 2500 Hz), MUF sirkuit, band terbaik per jam; short path atau long path, saya memancar atau saya menerima, mode dengan SNR yang dibutuhkan, daya, noise lokal; eSSN harian dari KC2G (SSN prediksi NOAA atau manual sebagai cadangan) dan Kp NOAA; **prakiraan vs yang terdengar**: spot satu jam terakhir mengoreksi jam-jam di sekitar saat ini; antena Anda dari model siap pakai (dipol, inverted V, vertikal λ/4 dan 5/8 λ, Yagi 2-6 elemen dengan arus impedansi bersama, Moxon, quad, delta loop) di atas ground yang dipilih, file antena VOACAP (tipe 11, 13, 14), satu antena per band, atau **pada medan nyata** (perhitungan gaya HFTA dari YA-NEC pada profil Copernicus GLO-30 ke arah stasiun); **ekspor untuk voacapl** (`voacapx.dat`) dan VOACAP for Windows (`.voa`), dengan antena Anda sebagai file tipe 14 (`ya-gt.ant`). Model median bulanan: tanpa Es, scatter, aurora, TEP, peningkatan greyline atau badai yang sedang berlangsung.
- **Pembaruan otomatis** dari GitHub setiap 3 menit (paket bertanda tangan; YA-GT.ini, CALL3.TXT dan Dati tidak pernah disentuh).
- **Instalasi**: setup Windows 10/11 atau zip portabel; tar.gz Linux x86_64/aarch64 atau bundel Flatpak (`flatpak install --user ./YA-GT-…-linux-x86_64.flatpak`); Mac (macOS 14+, Apple Silicon atau Intel) dmg/zip atau Homebrew `brew install --cask ic8tem/tap/ya-gt`; paket Windows 7 SP1/8.1 untuk .NET Framework 4.8. Semua data tetap berada di samping program, tidak ada apa pun di AppData.

Kredit sebagaimana tercantum di atas.
