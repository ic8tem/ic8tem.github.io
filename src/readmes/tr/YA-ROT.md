<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT, kıtasal harita](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

Windows (7 dahil), Linux, Raspberry Pi ve Mac için azimutal haritalı anten rotoru kontrolü.
Hazırlayan: Costantino Cerrotta IC8TEM, lisans GPL-3.0-or-later. İlk genel sürüm 0.1.0, **deneysel**.

## Ne yapar

- Lokatörünüzü merkez alan **azimutal eşit uzaklıklı harita**, iki genel düzende: **kıtasal** (seçtiğiniz yarıçap, fare tekerleğiyle yakınlaştırma, grid kareleri) ve **dünya çapında**. Karaları, kıyıları ve sınırları (Natural Earth), mesafe çemberlerini, greyline'ı, Güneş'i ve Ay'ı, seçtiğiniz hüzme genişliğiyle anten lobunu ve komut verilen yönü gösterir. Bir noktaya tıklamak onun lokatörünü, mesafesini ve yönünü verir; çift tıklama anteni döndürür.
- **Rotorlar**: Prosistel (D ve Combi-Track), Yaesu GS-232A/B (k3ng, ERC ve benzerleri de), SPID Rot1Prog/Rot2Prog, EasyComm I/II, Hy-Gain DCU-1 / Rotor-EZ ve **rotctld** üzerinden her Hamlib rotoru. Protokoller Hamlib sürücülerinden yeniden yazılmıştır.
- **Dönüş aralığı ve overlap**: varsayılan dönüş aralığı sürücününkidir (0–360°, 0–450°, −180…540°); rotctld ile yapılandırılmış rotordan okunur. Elle de yazılabilir (450, 500, 540°…). Overlap ile program en kısa dönüşü seçer ve rotor 360°'yi geçtiğinde **OVERLAP** uyarısını gösterir.
- **Yasak sektörler**: anten asla bunlara yönelmez veya bunların içinden geçmez. Bunları gerektiren bir komut bir uyarıyla reddedilir.
- **Arazi ufku** (isteğe bağlı, yalnızca bilgi amaçlı). Open-Meteo üzerinden Copernicus DEM GLO-90 yüksekliklerini kullanır. Ufkun kapalı olduğu yere yöneldiğinizde sizi uyarır, ama durdurmaz.
- Ay'ın (YAEC efemerisi), Güneş'in, uyduların ve radyo kaynaklarının (YAEC tablosu) **takibi**.
  - Uydular SGP4 (SGP.NET) kullanır; CelesTrak Kepler elemanları otomatik güncellenir ve SatNOGS frekansları Doppler için düzeltilir.
  - Elevasyon rotoru olmadan takip yalnızca azimutta yapılır.
- **Diğer programlardan komutlar**:
  - PstRotator UDP (port 12000)
  - N1MM Logger+ (12040)
  - Win-Test (9871)
  - AirScout (9872): uçak takibi elevasyon olmadan da çalışır
  - UDP üzerinden WSJT-X/JTDX/MSHV (2237)
  - durum dosyaları `wsjtx_status.txt` (WSJT-X, JTDX, NBMODES-IC8TEM) ve `mshv_status.txt` (MSHV): FT8 programınızda bir istasyon seçtiğinizde, sınırlar izin veriyorsa anten ona döner.
- **CALL3.TXT**: çağrı işareti → lokatör sorgusu, LIVETROPOVHF ile aynı kaynaklardan güncellenir. Elle girilen kayıtlar en üstte kalır.

![YA-ROT, Ay takipli dünya haritası](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## Kılavuz

Kılavuz (İtalyanca) [wiki](https://github.com/ic8tem/YA-ROT/wiki)'dedir: kurulum, ilk açılış, rotorlar, sınırlar ve overlap, harita, takip, diğer programlar, CALL3.TXT, veriler ve dosyalar.

📄 [Raspberry kılavuzu (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Arduino/ESP32 kılavuzu (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## Derleme

[.NET 8 SDK](https://dotnet.microsoft.com/download) gerekir.

- Windows 10/11: `compila.bat` (veya ilk açılışta derleyen `avvia.bat`)
- Windows 7/8: `compila_win7.bat`
- Linux, Raspberry Pi, Mac: `./compila.sh`

Tüm veriler (ayarlar, haritalar, CALL3.TXT, TLE'ler, ufuk, log) programın yanındaki `Dati` klasöründe bulunur, asla AppData'da değil.

## Teşekkürler

- Rotor protokolleri: [Hamlib](https://github.com/Hamlib/Hamlib) (IZ7CRX'in Prosistel sürücüsü, gs232a, spid, easycomm, rotorez).
- Uydular: [SGP.NET](https://github.com/parzivail/SGP.NET) (MIT), [CelesTrak](https://celestrak.org), [SatNOGS DB](https://db.satnogs.org).
- Haritalar: [Natural Earth](https://www.naturalearthdata.com) (kamu malı).
- Yükseklikler: Copernicus DEM GLO-90 (© DLR ve Airbus, Copernicus kapsamında sağlanmıştır), [Open-Meteo](https://open-meteo.com) üzerinden.
- Win-Test/AirScout mesajları: DL2ALF'nin [AirScout](https://github.com/dl2alf/AirScout) programı.
- Ay, Güneş ve radyo kaynakları: IC8TEM'in YAEC programı.

## Teşekkürler

- IU6PPX Cristian ve IC8FAX Giacobbe fikir ve program isteği için.
- IK7FPV Giuseppe (Pino) ve IK7IMK Nicola'ya ilk testler ve yardımları için.
- IU5HIU Simona'ya Linux testleri ve yardımı için: onun sayesinde YA-ROT'ta kendini yenileyen seri port listesi, ilk kurulumda rotctld sunucu ve portu, komut satırı seçenekleri (--help, --version, --view-cfg, --force-setup), ayarlar kaydedilemediğinde uyarı ve gerçek fare tıklamalarıyla otomatik test var.
