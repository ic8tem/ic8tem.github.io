<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

Kendali jarak jauh radio HF melalui internet: audio dua arah dengan enkripsi AES-256 (Opus sejak 0.3.6, PCM 8 kHz pada versi sebelumnya dan pada browser), kontrol CAT dengan Hamlib atau TCI (juga audio radio melalui TCI, tanpa sound card atau kabel), PTT (CAT, RTS, DTR, VOX, TCI), keyer dengan pesan WAV di SSB dan makro teks di CW, waterfall dan dekoder CW, VFO B dengan split, daya TX, akses juga dari browser ponsel, tablet atau PC tanpa memasang apa pun (sejak 0.3.1), proteksi SWR (peringatan dan penguncian pemancar), waktu pancar maksimum, prioritas bagi siapa pun yang berada di depan radio, klien hanya-dengar, kontrol radio (NR, NB, Notch, ATT, preamp, AGC, kompresor, squelch, ALC), band, langkah dan memori, panadapter radio (Icom melalui CI-V, SDR melalui TCI), membisukan sound card server. Di klien: program digital (WSJT-X, JTDX, fldigi…) dengan rigctld lokal dan kabel audio virtual, sakelar kaki PTT dan kunci CW mekanis pada port serial, kunci CW USB dan MIDI (VBand, Vail) dengan keyer iambic, log QSO yang dikirim melalui UDP ke program logging (GridTracker, JTAlert, Log4OM) dan ekspor ADIF. Di server: beberapa pendengar sekaligus sementara satu orang mengoperasikan, dan radio Icom yang terhubung ke jaringan (IC-7610, IC-9700, IC-705…) tanpa kabel USB, seperti wfview (sejak 0.3.6). Sejak 0.3.9: dekode CW dengan jaringan saraf DeepCW (juga di bawah noise, dengan penalaan halus otomatis), waterfall CW gaya SkyRoof (VE3NEA) dengan kontras dan palet warna, RAM lebih sedikit dan tidak ada CPU yang terbuang untuk mencari router. Sejak 0.3.8: tautan terenkripsi (TLS) ke broker MQTT, kunci sementara untuk setiap sesi dan batas global untuk percobaan kode. Sejak 0.3.7: peredam noise berbasis jaringan saraf (HamNoise) untuk suara dan CW, VOX dengan tombol di samping PTT, squelch suara, catatan antara operator dan pendengar, perekaman QSO, koneksi IPv6 langsung dengan PCP, server tanpa jendela (Raspberry Pi headless, layanan systemd) dan emulasi WinKeyer untuk program logging. Port dibuka dengan UPnP dan diperiksa dari luar, koneksi balik dan audio melalui UDP bila memungkinkan.

Satu program untuk kedua PC: **server** (radio terhubung di sini) dan **klien** (operator). Peran dipilih saat pertama kali dijalankan dan dapat ditukar.

Versi: Windows 10/11 64 dan 32 bit dan ARM, Windows 7 SP1, 8 dan 8.1 (64 dan 32 bit), Linux (Debian dan turunannya, Fedora, openSUSE, Arch, Slackware, Alpine, AppImage untuk semuanya), Raspberry Pi 64 dan 32 bit, macOS Apple Silicon dan Intel.

## Unduh

File-file ada di halaman **Releases**; di bagian atas setiap rilis terdapat tabel «Download the version for your system» dengan tautan langsung ke setiap paket.

| Distribusi | File yang diunduh | Memperbarui sendiri | Catatan |
|---|---|---|---|
| **Windows 64 bit** | `IP-TRX-CTRL-…-win-x64-setup.exe` (portabel: `…-win-x64-portatile.zip`) | ya | Hamlib disertakan; setup juga menawarkan kabel audio virtual VB-CABLE untuk program digital |
| **Windows 32 bit** | `IP-TRX-CTRL-…-win-x86-setup.exe` (portabel: `…-win-x86-portatile.zip`) | ya | Hamlib disertakan |
| **Windows 7 SP1, 8, 8.1** (64 dan 32 bit) | `IP-TRX-CTRL-…-win7-x64-setup.exe` atau `…-win7-x86-setup.exe` (portabel: `…-win7-x64-portatile.zip`, `…-win7-x86-portatile.zip`) | ya | sejak 0.3.5, dengan .NET 6 (yang terakhir yang berjalan di versi Windows ini); Hamlib disertakan. Paket `-win-` memerlukan Windows 10 atau 11 |
| **Windows ARM** (Snapdragon) | `IP-TRX-CTRL-…-win-arm64-setup.exe` (portabel: `…-win-arm64-portatile.zip`) | ya | Hamlib disertakan (rigctld x64, dijalankan oleh emulasi Windows 11) |
| **Debian, Ubuntu, Mint** (x86_64) | `ip-trx-ctrl_…_amd64.deb` | tidak, hanya memberi tahu | `sudo apt install ./<file>.deb` juga memasang Hamlib |
| **Fedora, openSUSE, RHEL** | `ip-trx-ctrl-….x86_64.rpm` (atau `.aarch64.rpm`, `.armv7hl.rpm`) | tidak, hanya memberi tahu | `sudo dnf install ./<file>.rpm` atau `sudo zypper install ./<file>.rpm`; Hamlib disarankan (`hamlib`) |
| **Arch, Manjaro, EndeavourOS, Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst` (atau `-aarch64`) | tidak, hanya memberi tahu | `sudo pacman -U ./<file>.pkg.tar.zst` juga memasang Hamlib |
| **Slackware** (x86_64 dan ARM64) | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz` (atau `-aarch64-`) | tidak, hanya memberi tahu | sebagai root `installpkg <file>.txz` (versi berikutnya: `upgradepkg`); Hamlib dari SlackBuilds |
| **Linux apa pun** (x86_64 dan ARM64) | `IP-TRX-CTRL-…-x86_64.AppImage` (atau `-aarch64`) | ya | satu file saja: jadikan dapat dieksekusi lalu jalankan; Hamlib dan ALSA dari sistem |
| **Linux x86_64 portabel** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | ya | ekstrak dan jalankan; Hamlib dari package manager |
| **Linux i686** (32 bit) | — | — | tidak tersedia: .NET 8, yang menjadi dasar program, tidak ada untuk Linux 32-bit di PC |
| **Alpine Linux** (musl, x86_64 dan ARM64) | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz` (atau `-linux-musl-arm64-`) | ya | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi (ARM)** | `ip-trx-ctrl_…_arm64.deb` (Raspberry Pi OS 64 bit) atau `…_armhf.deb` (32 bit) | tidak, hanya memberi tahu | `sudo apt install ./<file>.deb` juga memasang Hamlib; untuk pembaruan otomatis tersedia versi portabel `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` atau `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | yang portabel ya | Hamlib dari SlackBuilds (`hamlib`) |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`, `ip-trx-ctrl-….armv7hl.rpm` atau `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | yang portabel ya | ARM 32-bit; Hamlib dari package manager |
| **FreeBSD amd64** | — | — | tidak tersedia: .NET 8 tidak memiliki versi FreeBSD resmi (hanya build komunitas, tidak cocok untuk program yang mengendalikan pemancar) |
| **macOS** | `…-osx-arm64.dmg` (Apple Silicon) atau `…-osx-x64.dmg` (Intel); hanya aplikasi: `…-app.zip` | ya, jika aplikasi berada di Applications atau folder lain yang dapat ditulisi | Hamlib dengan `brew install hamlib`; saat pertama kali dijalankan klik kanan aplikasi › Open |

### Pasang dengan package manager

**macOS — Homebrew** (Apple Silicon dan Intel, [ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)):

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget**: `winget install ic8tem.IP-TRX-CTRL` (x64, x86 dan ARM64), segera setelah Microsoft menerima paketnya ([permintaan](https://github.com/microsoft/winget-pkgs/pull/494933)).

## Pembaruan otomatis

Sejak **0.3.2** program memperbarui dirinya sendiri. Saat dijalankan dan kemudian setiap 6 jam program memeriksa versi terbaru yang diterbitkan di sini di GitHub; jika lebih baru, program mengunduh paket untuk PC tersebut, memeriksa ukuran dan sidik jari SHA-256-nya lalu memulai ulang dengan versi baru. Hal ini dilakukan **hanya ketika tidak ada sesi yang berjalan dan tidak ada yang sedang dipancarkan**: jika sebuah sesi terbuka, versi baru menunggu dan dipasang segera setelah sesi berakhir. Server yang dibiarkan menyala akan memperbarui dan memulai ulang sendiri, dengan pengaturan yang sama. Pengaturan, kunci, pemasangan (pairing) dan log tidak disentuh.

Yang memperbarui sendiri: installer Windows dan zip portabel, arsip tar.gz portabel (Linux, Raspberry Pi, Alpine), AppImage, IP-TRX-CTRL.app di Mac (dipindahkan ke Applications atau folder lain yang dapat ditulisi pengguna).

Paket milik package manager sistem **tidak** memperbarui sendiri: **.deb** (Debian, Ubuntu, Mint, Raspberry Pi OS), **.rpm** (Fedora, openSUSE), **Arch** dan **Slackware**. Paket-paket ini dipasang oleh root di `/opt` dan menjadi milik package manager: program hanya menampilkan pemberitahuan versi baru, dan Anda memasangnya dengan perintah yang sama seperti pertama kali. Jika Anda menginginkan pembaruan otomatis, gunakan AppImage atau tar.gz portabel.

Pembaruan otomatis dapat dimatikan di **Settings › Main window** (kotak «Automatic updates»): pemberitahuan tetap muncul, dengan tombol «Update now». 0.3.0 dan 0.3.1 tidak memperbarui sendiri: pasang 0.3.2 secara manual sekali, dan versi-versi berikutnya akan datang dengan sendirinya. Versi baru dari protokol yang sama dapat berkomunikasi dengan versi sebelumnya; jika suatu hari protokolnya berubah, kedua PC akan menyelaraskan diri pada pemeriksaan pertama (saat dijalankan atau dalam 6 jam).

Anda juga dapat menggunakan **browser** tanpa memasang apa pun (sejak 0.3.1): lihat [docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md).

## Kesalahan dan log

Program menulis kesalahan ke `errori.log` dan log koneksi ke `sessioni.log`, di folder data:

- Windows: `%APPDATA%\IP-TRX-CTRL` (Win+R, ketik path-nya lalu tekan Enter)
- Linux dan Raspberry Pi: `~/.config/IP-TRX-CTRL`
- macOS: `~/.config/IP-TRX-CTRL`

Dari program: **Settings › Open data folder**. Untuk melaporkan masalah, buka sebuah **Issue** dan lampirkan `errori.log` (dan `sessioni.log` untuk masalah koneksi). Rincian di `docs/Registri-e-risoluzione-problemi.md`.

Dokumentasi ada di folder `docs`. Catatan lisensi komponen pihak ketiga ada di `THIRD-PARTY-NOTICES.txt` dan di jendela «About and licenses» program.

Penggunaan yang dinyatakan: kegiatan radio amatir.

## Versi yang kompatibel

Server dan klien harus memiliki versi dengan protokol yang sama:

| Versi | Protokol | Kompatibel dengan |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | hanya 0.1.x |
| 0.2.0 – 0.2.8 | 2 | semua 0.2.x (beberapa fungsi memerlukan versi minimum di kedua PC) |
| 0.3.0 – 0.3.9 | 3 | hanya 0.3.x (nomor 10 digit, kode server tetap, beberapa klien pada server, keamanan pemancaran, panadapter; sejak 0.3.1 akses browser; sejak 0.3.2 pembaruan otomatis) |

Rincian dan pemeriksaan otomatis: [docs/Versioni-compatibili.md](docs/Versioni-compatibili.md).

## Dukung proyek ini

IP-TRX-CTRL gratis. Jika Anda merasa program ini berguna dan ingin mendukung pengembangannya: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem).

## Lisensi

IP-TRX-CTRL adalah perangkat lunak bebas, Copyright (C) 2026 Costantino Cerrotta IC8TEM, didistribusikan di bawah **GNU Affero General Public License versi 3 atau yang lebih baru** (AGPL-3.0-or-later, file [`LICENSE`](LICENSE)), tanpa jaminan apa pun. Lisensi ini adalah GPL 3 dengan satu klausul tambahan untuk program yang digunakan melalui jaringan: siapa pun yang memodifikasi program dan membiarkan orang lain menggunakan versinya melalui jaringan (misalnya halaman «Browser access») juga harus menawarkan kode sumbernya kepada mereka. Sejak 0.3.6; versi hingga 0.3.5 tetap di bawah GPL 3.0 atau yang lebih baru. Kode GPL 3 dari proyek lain (misalnya wfview) tetap dapat digunakan, karena kedua lisensi dapat digabungkan. Lisensi komponen pihak ketiga ada di `THIRD-PARTY-NOTICES.txt`.
