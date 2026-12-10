<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**Propagasi troposferik VHF/UHF secara langsung untuk radio amatir — oleh IC8TEM**

LIVETROPOVHF menampilkan dalam satu peta prakiraan tropo dan apa yang benar-benar terjadi di udara dari 144 MHz ke atas.

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## Apa yang dilakukannya
- **Prakiraan** – peta tropo Hepburn dan F5LEN, digabungkan untuk seluruh dunia; isobar, isoterm 850 hPa dan inversi suhu (Open-Meteo).
- **Langsung** – spot dari DX cluster (ON0DXK, DXMAPS dengan skimmer RBN, S50CLX), RBN dan DM4X, PSKReporter (MQTT), dekode WSJT-X / JTDX / MSHV milik Anda sendiri (UDP), QSO yang disimpulkan dari RR73/73.
- **Data bersih** – hanya 144 MHz ke atas (GRAVES 143.050 tetap dipertahankan); meteor scatter, EME, QO-100 dan pendengar palsu disaring; lintasan di atas 1000 km ditahan sampai dikonfirmasi.
- **Lokator** – selalu 6 karakter: CALL3.TXT, entri manual, file berlapis, koreksi otomatis dari DM4X/RBN, pembaruan MMMonVHF dan G7VRD sebagai sumber terakhir.
- **Prakiraan sendiri (eksperimental, 1.2.0)** – peta gain yang dihitung dari profil vertikal GFS (Bean & Dutton, Kerr), prediksi sinyal antara dua stasiun di atas medan Copernicus GLO-30 (SRTM1 sebelum 1.3.2) (difraksi, troposcatter, ducting, noise ITU-R P.372), kontur gain opsional, isobar dan garis inversi. Juga tersedia di build Windows 7 sejak 1.2.3.
- **Tab (lima kelompok)** – Peta; Prakiraan (β sendiri, Hepburn, F5LEN); GRAVES; Data & sumber; Panduan. Daftar lama: Peta, Hepburn, F5LEN, Prakiraan (eksperimental), GRAVES, Laporan mencurigakan (belajar sendiri), Pengumpulan data, tiga manual teknis dengan sumbernya.
- **Portabel** – semuanya di samping program (LIVETROPOVHF.ini, LIVETROPOVHF.db, Dati\\): tanpa registry, tanpa AppData. Antarmuka dalam 36 bahasa.

## Unduh
Dapatkan versi terbaru dari **[Releases](../../releases/latest)**:
- **Windows 10/11**: `LIVETROPOVHF-…-windows-x64-setup.exe` (terpasang di `C:\LIVETROPOVHF`, tanpa hak admin) atau zip portabel; juga tersedia build x86 dan ARM64.
- **Windows 7 SP1 / 8.1**: `LIVETROPOVHF-…-windows7-x64-setup.exe` (atau x86, atau zip portabel): build native .NET Framework 4.8.
- **Linux**: `.deb`, `.rpm`, Arch `.pkg.tar.zst`, Slackware `.txz`, `AppImage`, `tar.gz`; **Raspberry Pi** 64/32 bit; **Alpine**.
- **Mac**: `.dmg` untuk Apple Silicon atau Intel.

Untuk membangun dari kode sumber di Windows: klik dua kali `build-win64.bat` (akan memasang .NET 10 SDK secara lokal jika belum ada).

## Windows 7 SP1 / 8.1
Build Windows standar menggunakan .NET 10, yang tidak dapat berjalan di Windows 7 (*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*); paket .NET 6 dari 1.0.1 juga tidak berjalan di semua Windows 7.
- Sejak **1.0.2** paket **`-windows7-x64`** dan **`-windows7-x86`** (setup atau zip portabel) adalah program terpisah yang ditulis untuk **.NET Framework 4.8** dengan jendela WinForms (folder `Win7` dalam kode sumber). Mesin, peta dan tampilan GRAVES menggunakan kode yang sama dengan build standar; jendela dan penggambarannya (GDI+) ditulis ulang. Tab yang sama, 36 bahasa yang sama.
- Memerlukan **Microsoft .NET Framework 4.8** (sudah ada di Windows 10/11, unduhan gratis untuk Windows 7 SP1 dan 8.1): setup memeriksanya dan membuka halaman unduhan Microsoft jika belum ada.
- Yang tidak ada di Windows 7: pembacaan OCR sumbu peta dan bangku kalibrasi manual (wilayah Hepburn dan F5LEN memiliki batas bawaan pabrik, jadi dalam praktiknya tidak ada yang berubah).
- Jika Anda memasang 1.0.0 atau 1.0.1 di Windows 7, unduh setup `windows7` secara manual dan pasang di atas yang lama. Pengaturan dan data dipertahankan; sejak saat itu pembaruan berjalan otomatis. Rincian: [Wiki – Windows 7 e 8.1](../../wiki/Windows-7-e-8.1).

## Pembaruan otomatis
Setiap 30 menit program memeriksa Release terbaru dan, jika lebih baru, mengunduh paket portabel untuk platformnya dan mengganti file-filenya sendiri tanpa interaksi; versi baru berjalan pada peluncuran berikutnya. Pengaturan, arsip, `Dati\` dan `CALL3.TXT` tidak pernah disentuh.

## Dokumentasi
- [Wiki](../../wiki) – mulai cepat, kriteria penolakan, warna peta.
- [CHANGELOG.md](CHANGELOG.md) – riwayat versi.
- Di dalam program: tab *Funzionamento*, *Costruzione della mappa*, *Come si forma la tropo* (bahasa Italia, dapat diekspor ke Word).

## Kredit
Peta tropo: W. R. Hepburn (DX Info Centre), F5LEN. Cuaca: NOAA GFS (NOMADS) dan Open-Meteo; iklim radio dari ECMWF ERA5 melalui Open-Meteo (Copernicus Climate Change Service, CC BY 4.0). Medan: Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 dan © Airbus Defence and Space GmbH 2014–2018, disediakan di bawah COPERNICUS oleh Uni Eropa dan ESA). Model propagasi: NTIA/ITS Irregular Terrain Model (karya Pemerintah AS), ITU-R P.452, P.617, P.453, NBS TN101. Garis pantai: Natural Earth. Spot: DX cluster, Reverse Beacon Network, DM4X, PSKReporter. Basis data callsign: CALL3.TXT / MMMonVHF, API lokator G7VRD. Data GRAVES: PE1ITR dan proyek YA-MS.

Terima kasih kepada **I5MZY Massimo Zannoni** atas pengujian di Windows 7 dan Windows 8.

## Lisensi
LIVETROPOVHF adalah perangkat lunak bebas di bawah **GNU General Public License v3.0** ([LICENSE](LICENSE)): Anda boleh menggunakan, mempelajari, membagikan dan memodifikasinya; versi modifikasi yang Anda distribusikan harus tetap di bawah GPL-3.0 beserta kode sumbernya. Tanpa jaminan.

Komponen pihak ketiga (semuanya kompatibel dengan GPL-3.0): Avalonia (MIT), MQTTnet (MIT), Microsoft.Data.Sqlite dan System.Text.Json (MIT), SQLite (domain publik), port ITM dari kode NTIA/ITS (karya Pemerintah AS). Data diunduh saat program berjalan dari penyedianya dan tidak didistribusikan ulang di sini (data ITU-R, Copernicus DEM, GFS, ERA5, peta dan jaringan spot tetap tunduk pada ketentuan masing-masing).

---
*Perangkat lunak untuk penggunaan radio amatir. Prakiraan adalah indikasi, bukan jaminan.*
