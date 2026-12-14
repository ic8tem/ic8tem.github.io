<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT, peta kontinental](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

Kontrol rotator antena dengan peta azimut, untuk Windows (juga 7), Linux, Raspberry Pi dan Mac.
Oleh Costantino Cerrotta IC8TEM, lisensi GPL-3.0-or-later. Versi publik pertama 0.1.0, **eksperimental**.

## Apa yang dilakukannya

- **Peta azimuthal equidistant** yang berpusat pada lokator Anda, dalam dua tata letak umum: **kontinental** (radius sesuai pilihan Anda, zoom dengan roda mouse, kotak grid) dan **seluruh dunia**. Peta menampilkan daratan, garis pantai dan perbatasan (Natural Earth), lingkaran jarak, greyline, Matahari dan Bulan, lobe antena dengan beamwidth yang Anda pilih dan arah yang diperintahkan. Klik pada sebuah titik memberikan lokator, jarak dan arahnya; klik dua kali memutar antena.
- **Rotator**: Prosistel (D dan Combi-Track), Yaesu GS-232A/B (juga k3ng, ERC dan sejenisnya), SPID Rot1Prog/Rot2Prog, EasyComm I/II, Hy-Gain DCU-1 / Rotor-EZ, dan rotator Hamlib apa pun melalui **rotctld**. Protokolnya ditulis ulang dari driver Hamlib.
- **Jangkauan putar dan overlap**: jangkauan bawaan adalah milik driver (0–360°, 0–450°, −180…540°); dengan rotctld nilainya dibaca dari rotator yang dikonfigurasi. Nilainya juga dapat diketik secara manual (450, 500, 540°…). Dengan overlap, program memilih putaran terpendek dan, ketika rotator melewati 360°, menampilkan peringatan **OVERLAP**.
- **Sektor terlarang**: antena tidak pernah diarahkan ke sana atau melewatinya. Perintah yang memerlukannya ditolak dengan sebuah peringatan.
- **Cakrawala medan** (opsional, hanya untuk informasi). Menggunakan ketinggian Copernicus DEM GLO-90 melalui Open-Meteo. Program memperingatkan Anda ketika mengarah ke tempat yang cakrawalanya tertutup, tetapi tidak menghentikan Anda.
- **Pelacakan** Bulan (efemeris YAEC), Matahari, satelit dan sumber radio (tabel YAEC).
  - Satelit menggunakan SGP4 (SGP.NET), dengan elemen Kepler dari CelesTrak yang diperbarui secara otomatis dan frekuensi SatNOGS yang dikoreksi untuk Doppler.
  - Tanpa rotator elevasi, pelacakan dilakukan hanya dalam azimut.
- **Perintah dari program lain**:
  - PstRotator UDP (port 12000)
  - N1MM Logger+ (12040)
  - Win-Test (9871)
  - AirScout (9872): pelacakan pesawat juga berfungsi tanpa elevasi
  - WSJT-X/JTDX/MSHV melalui UDP (2237)
  - file status `wsjtx_status.txt` (WSJT-X, JTDX, NBMODES-IC8TEM) dan `mshv_status.txt` (MSHV): saat Anda memilih sebuah stasiun di program FT8 Anda, antena berputar ke arahnya, jika batasnya memungkinkan.
- **CALL3.TXT**: pencarian callsign → lokator, diperbarui dari sumber yang sama dengan LIVETROPOVHF. Entri buatan tangan tetap berada di atas.

![YA-ROT, peta dunia dengan pelacakan Bulan](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## Manual

Manual (dalam bahasa Italia) ada di [wiki](https://github.com/ic8tem/YA-ROT/wiki): instalasi, menjalankan pertama kali, rotator, batas dan overlap, peta, pelacakan, program lain, CALL3.TXT, data dan file.

📄 [Panduan Raspberry (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Panduan Arduino/ESP32 (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## Membangun

Anda memerlukan [.NET 8 SDK](https://dotnet.microsoft.com/download).

- Windows 10/11: `compila.bat` (atau `avvia.bat`, yang melakukan build saat pertama kali dijalankan)
- Windows 7/8: `compila_win7.bat`
- Linux, Raspberry Pi, Mac: `./compila.sh`

Semua data (pengaturan, peta, CALL3.TXT, TLE, cakrawala, log) berada di folder `Dati` di samping program, tidak pernah di AppData.

## Kredit

- Protokol rotator: [Hamlib](https://github.com/Hamlib/Hamlib) (driver Prosistel oleh IZ7CRX, gs232a, spid, easycomm, rotorez).
- Satelit: [SGP.NET](https://github.com/parzivail/SGP.NET) (MIT), [CelesTrak](https://celestrak.org), [SatNOGS DB](https://db.satnogs.org).
- Peta: [Natural Earth](https://www.naturalearthdata.com) (domain publik).
- Ketinggian: Copernicus DEM GLO-90 (© DLR dan Airbus, disediakan di bawah Copernicus) melalui [Open-Meteo](https://open-meteo.com).
- Pesan Win-Test/AirScout: [AirScout](https://github.com/dl2alf/AirScout) oleh DL2ALF.
- Bulan, Matahari dan sumber radio: YAEC oleh IC8TEM.

## Terima kasih

- IU6PPX Cristian dan IC8FAX Giacobbe atas ide dan permintaan programnya.
- IK7FPV Giuseppe (Pino) dan IK7IMK Nicola atas pengujian paling awal dan bantuannya.
- IU5HIU Simona atas pengujian di Linux dan bantuannya: berkat dia, YA-ROT punya daftar port serial yang memperbarui diri, host dan port rotctld di pengaturan pertama, opsi baris perintah (--help, --version, --view-cfg, --force-setup), peringatan saat pengaturan tidak bisa disimpan, dan uji otomatis dengan klik mouse sungguhan.
