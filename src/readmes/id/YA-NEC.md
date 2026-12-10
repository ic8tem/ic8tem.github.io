<!-- src: 403c441b1598 -->
[Italiano](README.md) · **English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# YA-NEC

**Simulator antena kawat NEC-2** untuk Windows, Linux dan macOS (C#, .NET 8, Avalonia).
Oleh Costantino Cerrotta **IC8TEM**.

> *Kisah program ini akan ditulis oleh Anda: dengan proyek-proyek Anda, ide-ide Anda, kecerdikan Anda, penemuan-penemuan Anda dan keyakinan-keyakinan Anda.*

Mesinnya adalah terjemahan C# dari **nec2c** (NEC-2 dari Lawrence Livermore National Laboratory), yang diperiksa pada setiap rilis terhadap nec2c dan EZNEC. Program ini membuka model **NEC (.nec)**, **MMANA (.maa)**, **AutoEZ (.weq)**, **EZNEC (.ez)**, **K6STI YO/AO (.yag, .ant)** serta format miliknya sendiri **.yanec**.

Fitur: impedansi, SWR, gain, pola radiasi 2D dan 3D, sapuan frekuensi dan Smith chart; koreksi Leeson untuk pipa teleskopik (diameter bertingkat), seperti pada EZNEC; ground (sempurna, koefisien refleksi, Sommerfeld, layar radial); variabel, rumus dan optimizer; lebih dari 40 kalkulator (Yagi panjang DL6WU, Quagi, LPDA, Moxon, hexbeam, dipol dan Yagi multiband, four-square, antena vertikal, parabola dan feed, braket elemen dan lainnya); antena penerima dan RDF; noise, G/T dan stacking; grafik coax, saluran penyesuai (matching) dan balun; pemeriksaan data masukan. Setiap pilihan perhitungan dan setiap kotak centang dijelaskan dalam [manual](doc/Manuale_d_uso.pdf), yang juga tersedia di dalam program (tab Manual). Selengkapnya di [Wiki](https://github.com/ic8tem/YA-NEC/wiki).

**Bahasa:** antarmuka tersedia dalam 37 bahasa (menu Bahasa, kanan atas); Wiki juga. Manualnya berbahasa Italia.

## Tangkapan layar

<table><tr><td width="50%" align="center"><a href="docs/screenshots/struttura-3d.png"><img src="docs/screenshots/struttura-3d.png" alt="Struktur 3D dengan arus dan lobe"></a><br><sub>Struktur 3D dengan arus dan lobe</sub></td><td width="50%" align="center"><a href="docs/screenshots/terreno-reale.png"><img src="docs/screenshots/terreno-reale.png" alt="Medan nyata gaya HFTA pada profil DEM"></a><br><sub>Medan nyata gaya HFTA pada profil DEM</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/ricezione-rdf.png"><img src="docs/screenshots/ricezione-rdf.png" alt="Penerimaan: RDF, DMF dan noise"></a><br><sub>Penerimaan: RDF, DMF dan noise</sub></td><td width="50%" align="center"><a href="docs/screenshots/tolleranze.png"><img src="docs/screenshots/tolleranze.png" alt="Toleransi pembuatan (Monte Carlo)"></a><br><sub>Toleransi pembuatan (Monte Carlo)</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/cavo-balun.png"><img src="docs/screenshots/cavo-balun.png" alt="Kabel dan balun: arus common-mode"></a><br><sub>Kabel dan balun: arus common-mode</sub></td><td width="50%" align="center"><a href="docs/screenshots/yagi-incrociate.png"><img src="docs/screenshots/yagi-incrociate.png" alt="Yagi bersilang: RHCP, LHCP, rasio aksial"></a><br><sub>Yagi bersilang: RHCP, LHCP, rasio aksial</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/vento.png"><img src="docs/screenshots/vento.png" alt="Perhitungan mekanis: angin (NTC 2018)"></a><br><sub>Perhitungan mekanis: angin (NTC 2018)</sub></td><td width="50%" align="center"><a href="docs/screenshots/divisori.png"><img src="docs/screenshots/divisori.png" alt="Pembagi daya dan saluran phasing"></a><br><sub>Pembagi daya dan saluran phasing</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/carichi-hf.png"><img src="docs/screenshots/carichi-hf.png" alt="Beban HF: trap dan kumparan"></a><br><sub>Beban HF: trap dan kumparan</sub></td><td width="50%" align="center"><a href="docs/screenshots/smith.png"><img src="docs/screenshots/smith.png" alt="Smith chart"></a><br><sub>Smith chart</sub></td></tr></table>

## Yang baru di 1.7

- **Kalkulator baru**: Yagi HF 2-3 elemen dengan panduan penalaan, Yagi dual-band interlaced, vertikal multiband dengan trap, inverted L / T untuk 160 m, half-sloper pada menara, dipol broadband, dipol multiband dengan relai, linear loading, kawat yang beresonansi pada harmonik, gamma match dan stub matching dengan Smith chart.
- **Quad multiband** dengan saluran pita yang tidak dicatu dan saluran decoupling; **magnetic loop** persegi panjang, dengan lilitan paralel, dengan transformator dan jaringan L; **Antena kawat** dengan bahan kawat dan FT-82-43.
- **Stack** dengan luas efektif; **SWR** yang menunjukkan di sisi mana R berada; **Medan nyata** dengan sudut take-off ke arah sebuah lokator; efisiensi pada kalkulator dengan kumparan dan trap; tab **Tips** baru.
- **1.7.1**: ketinggian yang dapat diklik pada struktur 3D; di Pola radiasi, jarak antar-antena sebuah stack berubah secara langsung.
- **1.7.2 (keamanan)**: pembaruan otomatis hanya memasang paket yang ditandatangani oleh YA-NEC; file yang sengaja dibuat untuk itu tidak lagi menutup program.

Yang baru di versi-versi sebelumnya (1.1 hingga 1.6) ada di [catatan rilis](https://github.com/ic8tem/YA-NEC/releases), di [Wiki](https://github.com/ic8tem/YA-NEC/wiki) dan di manual.

## Unduh

Dari halaman **[Releases](https://github.com/ic8tem/YA-NEC/releases)** unduh zip untuk platform Anda, ekstrak ke **folder yang dapat ditulisi** (misalnya `C:\YA-NEC` atau `~/YA-NEC`) dan jalankan `YA-NEC.exe` (Linux dan macOS: `YA-NEC`). Tidak perlu memasang .NET. Pengaturan dan data tetap berada di folder `data` di samping program: tanpa AppData, tanpa registry.

| Sistem | Paket |
|---|---|
| Windows 10/11 64-bit | `YA-NEC-<version>-windows-x64-portatile.zip` |
| Windows 10/11 32-bit | `YA-NEC-<version>-windows-x86-portatile.zip` |
| Windows on ARM (Snapdragon) | `YA-NEC-<version>-windows-arm64-portatile.zip` |
| Windows 7 SP1, 8, 8.1 (.NET 6) | `YA-NEC-<version>-windows7-x64-portatile.zip`, `-windows7-x86-portatile.zip` (memerlukan pembaruan KB2533623 dan KB2999226) |
| Linux x86_64 | `YA-NEC-<version>-linux-x64.tar.gz` |
| Linux ARM64 (Raspberry Pi OS 64-bit, aarch64 lainnya) | `YA-NEC-<version>-linux-arm64.tar.gz` |
| Linux ARM 32-bit (Raspberry Pi OS 32-bit, armv7l) | `YA-NEC-<version>-linux-armv7l.tar.gz` |
| Alpine dan Linux musl lainnya | `YA-NEC-<version>-alpine-x64.tar.gz`, `-alpine-arm64.tar.gz` |
| macOS Apple Silicon (M1-M4) | `YA-NEC-<version>-mac-apple-silicon-app.zip` |
| macOS Intel | `YA-NEC-<version>-mac-intel-app.zip` |

Setiap zip disertai checksum `.sha256`-nya.

- **Linux**: setelah mengekstrak, jalankan `chmod +x YA-NEC` jika perlu; `libfontconfig1` dan `libicu` diperlukan (sudah ada pada distribusi desktop).
- **macOS**: program ini tidak ditandatangani oleh Apple. Setelah mengekstrak, di Terminal: `xattr -dr com.apple.quarantine ~/YA-NEC` (folder hasil ekstrak), lalu `~/YA-NEC/YA-NEC`.

## Pembaruan otomatis

Program memeriksa versi baru di sini 10 detik setelah dijalankan dan kemudian setiap 3 menit. Jika ada, program mengunduhnya dan memverifikasi checksum SHA-256-nya serta, sejak 1.7.2, **tanda tangan YA-NEC** (ECDSA P-256): tanpa tanda tangan, atau dengan tanda tangan yang salah, tidak ada yang dipasang. Versi baru berjalan saat restart, yang dilakukan program sendiri sambil membuka kembali modelnya; versi sebelumnya disimpan di `data/aggiornamenti/precedente-<version>`, pengaturan dan model tidak disentuh. Fitur ini dapat dimatikan di **Settings > Update**.

**Pengecualian: paket Debian/Ubuntu (.deb) dan Fedora/openSUSE (.rpm).** Jika tersedia, paket-paket ini akan dipasang ke folder sistem dengan hak administrator, sehingga program tidak dapat (dan tidak boleh) mengubah dirinya sendiri: paket-paket itu akan diperbarui dengan package manager. Pada paket-paket tersebut pembaruan otomatis dimatikan, dan Settings menyatakannya.

## Membangun dari kode sumber

Memerlukan .NET 8 SDK. Windows: `compila.bat` (program di `build\win-x64`), `compila.bat /distribuzione` untuk versi self-contained, `compila_win7.bat` untuk Windows 7. Linux dan macOS: `./compila.sh`. Rincian di [LEGGIMI.txt](LEGGIMI.txt) (bahasa Italia).

## Kredit dan lisensi

**GPL-3.0-or-later** ([LICENSE](LICENSE), [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)), seperti nec2c dan xnec2c yang menjadi asal mesinnya. YA-NEC ada berkat kerja sesama radio amatir dan para peneliti: daftar lengkapnya ada di [CREDITI.txt](CREDITI.txt) dan di tab **Credits**. Terima kasih kepada Luis IV3PRK atas publikasi gratis di situs webnya. Nama "YA-NEC", logo dan tanda tangan IC8TEM tidak dilisensikan untuk penggunaan komersial, dan versi yang dimodifikasi harus didistribusikan dengan nama lain: ketentuan tambahan (GPL bagian 7) di [TERMINI-AGGIUNTIVI.txt](TERMINI-AGGIUNTIVI.txt).

## Kontak

ic8tem@gmail.com · [QRZ](https://www.qrz.com/db/ic8tem) · [Grup Facebook](https://www.facebook.com/groups/1675310160982493) · donasi: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)
