<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**Radyo amatörleri için canlı VHF/UHF troposferik yayılım — IC8TEM**

LIVETROPOVHF, tropo tahminini ve 144 MHz'den yukarıda havada gerçekte olanları tek bir haritada birleştirir.

![sürüm](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platformlar](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## Ne yapar
- **Tahmin** – dünya çapında birleştirilmiş Hepburn ve F5LEN tropo haritaları; izobarlar, 850 hPa izotermleri ve termal inversiyon (Open-Meteo).
- **Canlı** – DX cluster'lardan (ON0DXK, RBN skimmer'lı DXMAPS, S50CLX), RBN ve DM4X'ten, PSKReporter'dan (MQTT) spotlar, kendi WSJT-X / JTDX / MSHV çözümleriniz (UDP), RR73/73'ten çıkarılan QSO'lar.
- **Temiz veriler** – yalnızca 144 MHz ve üstü (GRAVES 143.050 korunur); meteor scatter, EME, QO-100 ve sahte dinleyiciler elenir; 1000 km'yi aşan hatlar doğrulanana kadar bekletilir.
- **Lokatörler** – her zaman 6 karakter: CALL3.TXT, elle girilen kayıtlar, katmanlı dosyalar, DM4X/RBN'den otomatik düzeltmeler, MMMonVHF güncellemeleri ve son kaynak olarak G7VRD.
- **Kendi tahmini (deneysel, 1.2.0)** – GFS dikey profillerinden hesaplanan kazanç haritası (Bean & Dutton, Kerr), Copernicus GLO-30 arazisi (1.3.2'den önce SRTM1) üzerinde iki istasyon arasında sinyal tahmini (kırınım, troposcatter, ductlar, ITU-R P.372 gürültüsü), isteğe bağlı kazanç konturları, izobarlar ve inversiyon çizgileri. 1.2.3'ten itibaren Windows 7 derlemesinde de var.
- **Sekmeler (beş grup)** – Harita; Tahminler (kendi β, Hepburn, F5LEN); GRAVES; Veriler ve kaynaklar; Kılavuzlar. Eski liste: Harita, Hepburn, F5LEN, Tahmin (deneysel), GRAVES, Şüpheli raporlar (kendi kendine öğrenen), Veri toplama, kaynaklarıyla üç teknik kılavuz.
- **Taşınabilir** – her şey programın yanında (LIVETROPOVHF.ini, LIVETROPOVHF.db, Dati\\): kayıt defteri yok, AppData yok. Arayüz 36 dilde.

## İndirme
En son sürümü **[Releases](../../releases/latest)** sayfasından alın:
- **Windows 10/11**: `LIVETROPOVHF-…-windows-x64-setup.exe` (`C:\LIVETROPOVHF` içine kurar, yönetici hakları gerekmez) veya taşınabilir zip; x86 ve ARM64 derlemeleri de var.
- **Windows 7 SP1 / 8.1**: `LIVETROPOVHF-…-windows7-x64-setup.exe` (veya x86, ya da taşınabilir zip): yerel bir .NET Framework 4.8 derlemesi.
- **Linux**: `.deb`, `.rpm`, Arch `.pkg.tar.zst`, Slackware `.txz`, `AppImage`, `tar.gz`; **Raspberry Pi** 64/32 bit; **Alpine**.
- **Mac**: Apple Silicon veya Intel için `.dmg`.

Windows'ta kaynak koddan derlemek için: `build-win64.bat` dosyasına çift tıklayın (eksikse .NET 10 SDK'yı yerel olarak kurar).

## Windows 7 SP1 / 8.1
Standart Windows derlemesi .NET 10 kullanır ve bu Windows 7'de açılmaz (*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*); 1.0.1'in .NET 6 paketleri de her Windows 7'de açılmıyordu.
- **1.0.2**'den itibaren **`-windows7-x64`** ve **`-windows7-x86`** paketleri (kurulum veya taşınabilir zip), WinForms penceresiyle **.NET Framework 4.8** için yazılmış ayrı bir programdır (kaynaklarda `Win7` klasörü). Motor, harita ve GRAVES görünümü standart derlemeyle aynı koddur; pencere ve çizim (GDI+) yeniden yazılmıştır. Aynı sekmeler, aynı 36 dil.
- **Microsoft .NET Framework 4.8** gerektirir (Windows 10/11'e dahil, Windows 7 SP1 ve 8.1 için ücretsiz indirme): kurulum bunu denetler ve eksikse Microsoft indirme sayfasını açar.
- Windows 7'de eksik olanlar: harita eksenlerinin OCR ile okunması ve elle kalibrasyon tezgâhı (Hepburn ve F5LEN bölgelerinin fabrika ayarlı sınırları vardır, bu yüzden pratikte hiçbir şey değişmez).
- Windows 7'ye 1.0.0 veya 1.0.1 kurduysanız, `windows7` kurulumunu elle indirin ve eskisinin üzerine kurun. Ayarlar ve veriler korunur; bundan sonra güncellemeler otomatiktir. Ayrıntılar: [Wiki – Windows 7 e 8.1](../../wiki/Windows-7-e-8.1).

## Otomatik güncellemeler
Program her 30 dakikada bir en son Release'i denetler ve daha yeniyse platformuna uygun taşınabilir paketi indirip kendi dosyalarını sessizce değiştirir; yeni sürüm bir sonraki açılışta başlar. Ayarlara, arşive, `Dati\` klasörüne ve `CALL3.TXT` dosyasına asla dokunulmaz.

## Belgeler
- [Wiki](../../wiki) – hızlı başlangıç, eleme ölçütleri, harita renkleri.
- [CHANGELOG.md](CHANGELOG.md) – sürüm geçmişi.
- Programda: *Funzionamento*, *Costruzione della mappa*, *Come si forma la tropo* sekmeleri (İtalyanca, Word'e aktarılabilir).

## Teşekkürler
Tropo haritaları: W. R. Hepburn (DX Info Centre), F5LEN. Hava durumu: NOAA GFS (NOMADS) ve Open-Meteo; Open-Meteo üzerinden ECMWF ERA5'ten radyo iklimi (Copernicus Climate Change Service, CC BY 4.0). Arazi: Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 ve © Airbus Defence and Space GmbH 2014–2018, Avrupa Birliği ve ESA tarafından COPERNICUS kapsamında sağlanmıştır). Yayılım modelleri: NTIA/ITS Irregular Terrain Model (ABD Hükümeti çalışması), ITU-R P.452, P.617, P.453, NBS TN101. Kıyı çizgileri: Natural Earth. Spotlar: DX cluster'lar, Reverse Beacon Network, DM4X, PSKReporter. Çağrı işareti veritabanı: CALL3.TXT / MMMonVHF, G7VRD lokatör API'si. GRAVES verileri: PE1ITR ve YA-MS projesi.

Windows 7 ve Windows 8'deki testleri için **I5MZY Massimo Zannoni**'ye teşekkürler.

## Lisans
LIVETROPOVHF, **GNU General Public License v3.0** ([LICENSE](LICENSE)) altında özgür bir yazılımdır: onu kullanabilir, inceleyebilir, paylaşabilir ve değiştirebilirsiniz; dağıttığınız değiştirilmiş sürümler kaynak kodlarıyla birlikte GPL-3.0 altında kalmalıdır. Garanti yoktur.

Üçüncü taraf bileşenler (hepsi GPL-3.0 uyumlu): Avalonia (MIT), MQTTnet (MIT), Microsoft.Data.Sqlite ve System.Text.Json (MIT), SQLite (kamu malı), NTIA/ITS kodundan ITM aktarımı (ABD Hükümeti çalışması). Veriler çalışma sırasında sağlayıcılarından indirilir ve burada yeniden dağıtılmaz (ITU-R verileri, Copernicus DEM, GFS, ERA5, haritalar ve spot ağları kendi koşullarını korur).

---
*Amatör telsiz kullanımı için yazılım. Tahminler birer göstergedir, garanti değildir.*
