[English](Getting-Started) · [Italiano](Getting-Started-it) · [Deutsch](Getting-Started-de) · [Nederlands](Getting-Started-nl) · [Français](Getting-Started-fr) · [Español](Getting-Started-es) · [Português](Getting-Started-pt) · [Português (Brasil)](Getting-Started-pt-br) · [Dansk](Getting-Started-da) · [Norsk](Getting-Started-nb) · [Svenska](Getting-Started-sv) · [Íslenska](Getting-Started-is) · [Eesti](Getting-Started-et) · [Lietuvių](Getting-Started-lt) · [Latviešu](Getting-Started-lv) · [Polski](Getting-Started-pl) · [Čeština](Getting-Started-cs) · [Magyar](Getting-Started-hu) · [Română](Getting-Started-ro) · [Ελληνικά](Getting-Started-el) · [Русский](Getting-Started-ru) · [Українська](Getting-Started-uk) · [Türkçe](Getting-Started-tr) · [Afrikaans](Getting-Started-af) · [العربية](Getting-Started-ar) · [עברית](Getting-Started-he) · [اردو](Getting-Started-ur) · [हिन्दी](Getting-Started-hi) · [বাংলা](Getting-Started-bn) · [ไทย](Getting-Started-th) · **Bahasa Indonesia** · [Tagalog](Getting-Started-tl) · [日本語](Getting-Started-ja) · [한국어](Getting-Started-ko) · [中文](Getting-Started-zh) · [中文 (繁體)](Getting-Started-zh-tw)

# Memulai

Pada start pertama YA-MS menampilkan lintasan contoh (JN70CN → JO62QM di 144 MHz). Lima menit cukup untuk menyesuaikannya dengan stasiun Anda.

## 1. Kontrol

Di bagian atas terdapat waktu dan tanggal perhitungan, berlaku untuk semua tab. Tombol **Kontrol** di kanan atas melipat dan membukanya (berguna dengan huruf besar); pilihan ini diingat. Stasiun Anda (lokator, ketinggian, pita, dan Hitung) ada di kanan atas Lalu lintas langsung.

**Stasiun saya – Lalu lintas langsung**

| Kontrol | Fungsinya |
|---|---|
| **Locator saya** / **ketinggian m** | Locator Maidenhead Anda (4, 6 atau 8 karakter; yang dipakai adalah pusat kotak) dan ketinggian stasiun di atas permukaan laut. |
| **Stasiun DX** / **ketinggian m** | Di samping peta, di kanan, ada kotak stasiun lawan: ketik callsign dan tekan Enter, lokator diambil dari basis data CALL3 (seperti di YAEC dan LIVETROPOVHF); di bawahnya ada lokator dan ketinggian. Callsign juga bisa diketik di kotak lokator. |
| **Band MHz** | 28, 50, 70, 144, 222 atau 432 MHz: dipakai untuk penguatan dan lobus antena, perkiraan fluks dan anggaran link. |
| **Hitung** | Menghitung ulang lintasan (pengambilan sampel lapisan E: beberapa detik). |
| **Az antena** | Di bagian atas kotak koresponden, di samping peta: azimut antena Anda, selalu **ke arah DX** (azimut lintasan). Di bawahnya, di kolom yang sama, ada legenda peta. |

**Pengaturan › Opsi perhitungan umum**

Pengaturan umum yang dulu Anda lihat di baris atas (ketinggian jejak, lobus, antena, refraksi troposfer, hot spot) dan opsi di jendela Perhitungan efisiensi (gaya prakiraan, sudut β, jejak lebih panjang, penilaian klasik, ping menyerempet, radian di bawah cakrawala, indeks massa) sekarang ada di tab Pengaturan, pada subtab «Opsi perhitungan umum» dan «Opsi efisiensi».

| Kontrol | Fungsinya |
|---|---|
| **Ketinggian jejak km** + **dari radar** | Ketinggian jejak meteor (bawaan 90 km). Jika *dari radar* dicentang, dipakai ketinggian yang paling sering (modus) yang diukur radar Collm; lihat [Fluks radar](Radar-Flux-id). |
| **Elevasi lobus °** | Elevasi puncak lobus vertikal antena Anda: antena terarah yang dipasang tetap pada 0° tetap memiliki lobus beberapa derajat di atas cakrawala karena pantulan tanah (biasanya 3-8°). Dengan kotak **pola antena** aktif (bawaan) titik-titik lapisan E diberi bobot dengan pola vertikal kedua antena; jika nonaktif, hanya titik yang dilihat kedua stasiun di atas elevasi ini yang dipakai. |
| **Antena Yagi: boom m** | Panjang boom Yagi Anda. Program menampilkan panjangnya dalam λ, penguatan (kurva VE7BQH) dan lobus −3 dB, horizontal dan vertikal; lihat [Geometri dan redaman](Geometry-and-Path-Loss-id#penguatan-dan-lobus-antena). Di bawah 2 λ perkiraannya kasar. |
| **Hot spot dari titik tengah km** + **auto (AMS)** | Jarak Hot A dan Hot B dari titik tengah. Dengan *auto (AMS)* dicentang (bawaan), jarak mengikuti tabel offset antena J. Richardson (AMS) yang dikutip DJ5HG: 13° pada 1000 km, 11° pada 1250 km, 10° pada 1500 dan 2000 km (sekitar 115, 121, 132, dan 176 km dari titik tengah). Hapus centang untuk memasukkan 30–400 km secara manual (MSHV memakai 150 km). |

**Tanggal perhitungan (UTC)**

| Kontrol | Fungsinya |
|---|---|
| **Jam** | Jam UTC. |
| **Tanggal perhitungan (UTC)** | Hari perhitungan untuk [Perhitungan prakiraan](Sky-View-id) dan [Radar GRAVES](GRAVES-Radar-id) (bawaan hari ini), pada jam saat ini. Juga: hari yang ditampilkan di [Perhitungan efisiensi](Efficiency-Calculation-id) dan di kronologi GRAVES. |
| **Jam (−12 hingga +36 h)** | Menggeser saat perhitungan dari 12 jam sebelum hingga 36 jam sesudah waktu tersebut, dengan langkah 15 menit. Di sampingnya: *Perhitungan untuk: sekarang* atau *Perhitungan untuk: dd/mm hh:mm UTC*. |
| **Waktu nyata** | Kembali ke saat ini. |

Garis waktu («Jam (−12 hingga +36 h)» dan «Waktu nyata») ada di bagian atas tab Perhitungan prakiraan, karena hanya berlaku untuk perhitungan itu.

## 2. Stasiun Anda dan DX

1. Isi **Locator saya** dan **ketinggian m**.
2. Isi locator dan ketinggian **Stasiun DX** – atau klik peta di [Kubah langit](Sky-View-id): **klik kiri = locator stasiun DX**, **klik kanan = locator stasiun saya**.
3. Pilih **Band MHz** lalu tekan **Hitung**.

Bilah status di bawah mengonfirmasi: *Lintasan dihitung: … km, … titik pantul disampel dalam … s*.

## 3. Antena Anda

Masukkan **panjang boom** Yagi Anda. Program menurunkan penguatan dan lobus, lalu memberi peringatan jika Hot A atau Hot B sudah jatuh **di dalam lobus** saat antena diarahkan ke DX (maka keduanya digambar abu-abu: antena tidak perlu diputar).

## 4. Membaca hasil

| Pertanyaan | Di mana melihatnya |
|---|---|
| Hujan meteor mana yang membantu lintasan saya sekarang, dan dari sisi mana? | [Kubah langit](Sky-View-id): daftar hujan meteor, Hot yang disarankan berwarna merah, zona PREV |
| Jam berapa yang terbaik hari ini? | [Perhitungan efisiensi](Efficiency-Calculation-id): kartu ringkas dan tabel per jam |
| Berapa meteor yang dihitung radar? | [Fluks radar](Radar-Flux-id) |
| Berapa ping yang bisa saya harapkan di 144 MHz? | [Prakiraan eksperimental](Experimental-Forecasts-id) (eksperimental) |
| Apakah stasiun saya sanggup menutup lintasan ini? | [Geometri dan redaman](Geometry-and-Path-Loss-id): redaman lintasan dan margin |
| Kapan puncak berikutnya? | [Hujan meteor](Showers-id) |
| Bisakah saya mencoba dengan GRAVES? | [Radar GRAVES](GRAVES-Radar-id) |

## Aturan praktis (dari sumber)

- **Arahkan tegak lurus terhadap hujan meteor**: lintasan terbaik tegak lurus terhadap azimut radian; arah terbaik = azimut radian ±90°, toleransi ±40–50° (SM6FHZ).
- **Side scatter**: putar antena 10–30° ke arah sisi (A atau B) dari mana sebagian besar pantulan datang (artikel Cerrotta–Sartori).
- **Radian terlalu tinggi** (di atas 70°) atau terlalu rendah (di bawah 20°) menghasilkan sedikit jejak yang berguna (DF5HC, DH9GCD).
- Meteor sporadis mencapai puncak sekitar **06 UTC** (artikel; dikonfirmasi oleh fluks Collm).
- Jarak berguna di 432 MHz: 800–2000 km, terbaik sekitar 1400 km (SM6FHZ); jarak terbaik secara umum 1300–1500 km (DF5HC).

Berikutnya: [Kubah langit](Sky-View-id).
