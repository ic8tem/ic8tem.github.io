<!-- src: 48edb74d944c -->
# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

**YA-MS** menghitung, secara langsung maupun sebagai prakiraan, efisiensi hujan meteor untuk kontak **meteor scatter** radio amatir (50–432 MHz): di mana letak radian, hot spot mana yang digunakan, kapan lintasan bekerja paling baik dan berapa banyak sinyal yang sampai.
Oleh Costantino Cerrotta IC8TEM. Gratis, untuk Windows, Linux, Raspberry Pi dan Mac. Antarmuka dalam 37 bahasa (bahasa Slovakia ditambahkan pada 27/11/2026), wiki dan manual dalam 36 bahasa.

![Perhitungan prakiraan: tampilan langit, peta lintasan dan hot spot](docs/screenshots/readme/en-1.png)

## Apa yang dilakukannya
- **Perhitungan prakiraan**: tampilan langit dengan radian, peta lintasan dengan Hot A / Hot B, lobe antena, zona PREV dan arah beam terbaik; strip ringkasan dengan efisiensi pada saat yang dipilih (tanggal dan jam dari −12 hingga +36 jam).
- **Perhitungan efisiensi** jam demi jam untuk setiap hujan meteor, dibandingkan dengan rumus DH9GCD, dengan pengaturan siap pakai *Hati-hati* (bawaan) dan *Seperti DJ5HG*.
- **Geometri dan path loss**: path loss (McKinley, ITU-R P.843) dan link budget dengan nilai yang hati-hati.
- **Data langsung**: fluks radar meteor SKiYMET (Collm, Sodankylä) dengan perkiraan pada 50/144/432 MHz, radar GRAVES, pengumpulan spot MS dari DX cluster, Reverse Beacon Network dan PSKReporter (juga MQTT), lalu lintas langsung pada peta.
- **Dokumen teknis**: sumber dengan perbandingan, manual perhitungan dan penjelasan efisiensi dengan semua persamaannya.

![Perhitungan efisiensi per jam](docs/screenshots/readme/en-2.png)

![Fluks radar meteor](docs/screenshots/readme/en-3.png)

## Instalasi
Dari halaman **[Releases](https://github.com/ic8tem/YA-MS/releases/latest)**:
- **Windows**: `...-windows-x64-setup.exe` (32-bit: `...-windows-x86-setup.exe`, ARM/Snapdragon: `...-windows-arm64-setup.exe`) atau zip portabel;
- **Linux**: `ya-ms_..._amd64.deb` atau `...-linux-x64.tar.gz`;
- **Fedora, openSUSE**: `ya-ms-....x86_64.rpm` atau `.aarch64.rpm` / `.armv7hl.rpm` (`sudo dnf install` / `sudo zypper install`);
- **Arch, Manjaro, Arch Linux ARM**: `ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst` (`sudo pacman -U`);
- **Slackware64, Slackware ARM64**: `ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz` (`installpkg`);
- **AppImage**: `YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`;
- **Flatpak** (Linux x86_64): `YA-MS-...-linux-x86_64.flatpak` (`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`; perbarui dengan memasang paket yang baru);
- **FreeBSD amd64** (eksperimental, belum diuji): `YA-MS-...-freebsd-amd64-sperimentale.tar.gz` (lihat `LEGGIMI-FREEBSD.txt`);
- **Alpine Linux** (musl): `YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`;
- **Raspberry Pi**: `ya-ms_..._arm64.deb` / `_armhf.deb` atau tar.gz 64- dan 32-bit;
- **Linux ARM** (mis. Slackware ARM64, papan armv7l): `...-linux-arm64.tar.gz` atau `...-linux-armv7l.tar.gz`;
- **Mac**: `...-mac-apple-silicon.dmg` atau `...-mac-intel.dmg` (atau app.zip). Jika macOS memblokir peluncuran pertama: System Settings > Privacy & Security > **Open Anyway**. Pada macOS 11-13: paket `...-mac-legacy-...` (.NET 8).
- **Mac dengan Homebrew**: `brew tap ic8tem/tap`, `brew trust --cask ic8tem/tap/ya-ms`, `brew install --cask ic8tem/tap/ya-ms` (memasang ke Applications/YA-MS);

Data tetap berada di folder `data` di samping program. Petunjuk lengkap ada di **[wiki](https://github.com/ic8tem/YA-MS/wiki)** dan di `LEGGIMI.txt`.

Sejak 1.8.0 YA-MS memeriksa sendiri versi baru di GitHub dan memperbarui dengan satu klik (tombol **Updates** di bagian bawah), sambil mempertahankan folder `data`; jika ada file program yang hilang, program menawarkan untuk mengunduhnya kembali.

## Sumber utama
C. Cerrotta IC8TEM, G. Sartori IV3GTH, «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026 (Meteor scatter: cara menjangkau seluruh Eropa di VHF sepanjang tahun tanpa peralatan besar). Sumber-sumber lainnya tercantum dalam program dan di wiki.

## Membangun
Installer dibuat oleh GitHub Actions (`.github/workflows/build.yml`) setiap kali branch `release` diperbarui (versi dari file `VERSION`). Secara lokal: `dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`. Dokumen dalam semua bahasa dibangun ulang dengan `tools/build_documenti.sh`.

Data radar adalah milik pemiliknya masing-masing (University of Leipzig / IAP Kühlungsborn, Sodankylä Geophysical Observatory).

## Lisensi
YA-MS gratis untuk setiap penggunaan nonkomersial (pribadi, radio amatir, studi dan penelitian, juga oleh sekolah, asosiasi dan lembaga publik) di bawah PolyForm Noncommercial License 1.0.0 (file [LICENSE.md](LICENSE.md); teks bahasa Inggris yang berlaku). Penggunaan komersial tidak diizinkan tanpa izin penulis. Program ini didistribusikan tanpa jaminan apa pun. Versi hingga 1.8.27 tetap di bawah GNU GPL-3.0. Pemberitahuan dan bagian pihak ketiga: [NOTICE.md](NOTICE.md).

## Dukung proyek ini
YA-MS gratis. Jika Anda merasa program ini berguna, Anda dapat membelikan saya kopi di **[Ko-fi](https://ko-fi.com/ic8tem)**.
