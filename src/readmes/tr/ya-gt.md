<!-- src: 66179f479ff2 -->
# YA-GT

![YA-GT](assets/screenshot-linux.jpg)

YA-GT, bir dünya haritası üzerinde çağrı işaretinizi kimin duyduğunu ve sizin kimi duyduğunuzu, her istasyon için **açıkça görünen bir SNR balonuyla** gösterir; bunlarla birlikte LoTW, QLog ve diğer istasyon loglarındaki QSO'larınızı, UDP çözümlerinizi, greyline'ı, KC2G yayılımını ve NOAA aurorasını da gösterir. **Her özellik**, açılıp kapatılabilen **bir harita katmanıdır**.

Arayüz **37 dilde** (tüm IC8TEM programlarıyla aynı): ilk açılışta sistem dili, ardından *Ayarlar > Dil* bölümünden seçilir.

Hazırlayan: **Costantino Cerrotta • IC8TEM** — ccerrotta@gmail.com · ic8tem@gmail.com · [qrz.com/db/ic8tem](https://www.qrz.com/db/ic8tem) · [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)

- **Başlangıç penceresi**: çağrı işareti ve 6 karakterli lokatör (azimutal haritanın merkezi, her spotun mesafesi ve yönü).
- **Harita**: Mercator veya lokatörünüzü merkez alan azimutal eşit uzaklıklı; tekerlekle yakınlaştırma, kaydırmak için sürükleme, tüm görünüm için çift tıklama; ayrıntılar için fareyi bir balonun üzerine getirin. **Veri yenileme** açılır listesi: 1, 3, 5, 10, 15 veya 30 dakika.
- **Katmanlar**: beni duyanlar (dikdörtgen SNR balonları, mavi kenarlık) · benim duyduklarım (mor kenarlık) · UDP çözümlerim (oval düşünce balonu, farklı bir şekil) · büyük daire hatları · Maidenhead ızgarası · greyline · KC2G MUF/foF2 · NOAA aurorası (OVATION) · LoTW kareleri · QLog'dan ve diğer loglardan QSO'lar.
- **Kaynaklar**: PSKReporter MQTT (artı son bir saatin HTTP geçmişi), Reverse Beacon Network (portlar 7000/7001), DM4X telnet cluster `dm4x.ddns.net:8500`, açılıp kapatılabilir skimmer ağına sahip ikinci telnet cluster DXMAPS `dxmaps.com:7300`, bir veya daha fazla `host:port` hedefine **çift yönlü UDP aktarımlı** WSJT-X UDP protokolü: paketler değişmeden geçer (loglanan QSO'lar dahil, böylece QSO'yu QLog'un kendisi loglar) ve yanıtlar dijital mod programına geri döner.
- **İstasyon konumları**: pakete dahil ~18 MB'lık **CALL3.TXT** (MSHV-IC8TEM lokatör veritabanlarıyla birleştirilmiş LIVETROPOVHF), tek bir evrensel dosya; web düzeltmeleri içine yazılır; her 6 saatte bir otomatik sorgulamalar (G7VRD); son çare olarak cty.dat ülke konumu.
- **LoTW** (LoTW Grid Map v2'den): turuncu = çalışılmış, yeşil = LoTW onaylı, mavi = yalnızca QSL, gri = 80, 40, 30, 20, 17, 15, 12 ve 10 m bantlarının **her birinde** onaylı (60 m hariç); Tümü, HF 80-10 m, VHF, UHF grupları ve tek bantlar. Parola asla saklanmaz.
- **QLog**: `qlog.db` dosyasının bir kopyasını okur (`contacts` tablosu), QLog'un dosyasını asla değiştirmez.
- **UDP denetimi**: WSJT-X, JTDX, MSHV, MadModem, Aurora, N1MM Logger+, CQRLOG ve QLog'un UDP ayarlarını okur ve istek üzerine düzeltir (yalnızca kapalıyken, bir yedek kopya aldıktan sonra); açılışta da.
- **Diğer istasyon logları**: ADIF/ADX (WSJT-X, JTDX, MSHV, Logger32…), Cabrillo, SQLite (Log4OM 2/1, N1MM Logger+, KLog, MacLoggerDX), Windows'ta Access (DXKeeper, ACLog, Swisslog, HRD), MySQL/MariaDB (CQRLOG, HRD), Wavelog/Cloudlog ve QRZ Logbook API'leri. Diğer programların dosyaları asla değiştirilmez: veritabanları bir kopyadan okunur.
- **Yayılım (deneysel) sekmesi**: o istasyona yönelik bir **VOACAP** tahmini için bir balona tıklayın (veya bir lokatör yazın); VE3NEA'nın DVOACAP'ının (MIT) test senaryolarıyla doğrulanmış bir C# aktarımı kullanılır. 24 UTC saati × 160-10 m bantları (renk = güvenilirlik, sayı = 2500 Hz'de medyan SNR), devre MUF'u, saat başına en iyi bant; kısa veya uzun yol, ben gönderiyorum veya ben alıyorum, gerekli SNR ile mod, güç, yerel gürültü; KC2G'den günlük eSSN (yedek olarak NOAA öngörülen SSN veya elle) ve NOAA Kp; **tahmin ve duyulanlar**: son bir saatin spotları şimdiki zamanın çevresindeki saatleri düzeltir; seçilen toprak üzerinde hazır modellerden anteniniz (dipol, ters V, λ/4 ve 5/8 λ dikeyler, karşılıklı empedans akımlarıyla 2-6 elemanlı Yagiler, Moxon, quad, delta loop), VOACAP anten dosyaları (11, 13, 14 tipleri), bant başına bir anten veya **gerçek arazi üzerinde** (istasyona doğru bir Copernicus GLO-30 profili üzerinde YA-NEC'in HFTA tarzı hesabı); **voacapl için dışa aktarım** (`voacapx.dat`) ve Windows için VOACAP (`.voa`), anteniniz tip 14 dosyası olarak (`ya-gt.ant`). Aylık medyan modeli: Es, scatter, aurora, TEP, greyline artışı veya mevcut fırtınalar yok.
- GitHub'dan her 3 dakikada bir **otomatik güncellemeler** (imzalı paketler; YA-GT.ini, CALL3.TXT ve Dati'ye asla dokunulmaz).
- **Kurulum**: Windows 10/11 kurulumu veya taşınabilir zip; Linux x86_64/aarch64 tar.gz veya Flatpak paketi (`flatpak install --user ./YA-GT-…-linux-x86_64.flatpak`); Mac (macOS 14+, Apple Silicon veya Intel) dmg/zip veya Homebrew `brew install --cask ic8tem/tap/ya-gt`; .NET Framework 4.8 için Windows 7 SP1/8.1 paketleri. Tüm veriler programın yanında kalır, AppData'da hiçbir şey yok.

Teşekkürler yukarıda listelendiği gibidir.
