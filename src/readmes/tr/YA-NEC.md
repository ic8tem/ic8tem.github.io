<!-- src: 403c441b1598 -->
[Italiano](README.md) · **English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# YA-NEC

Windows, Linux ve macOS için **NEC-2 tel anten simülatörü** (C#, .NET 8, Avalonia).
Hazırlayan: Costantino Cerrotta **IC8TEM**.

> *Bu programın hikâyesini siz yazacaksınız: projelerinizle, fikirlerinizle, yaratıcılığınızla, keşiflerinizle ve kesin bildiklerinizle.*

Motor, **nec2c**'nin (Lawrence Livermore National Laboratory'nin NEC-2'si) C# çevirisidir ve her sürümde nec2c ve EZNEC ile karşılaştırılarak doğrulanır. **NEC (.nec)**, **MMANA (.maa)**, **AutoEZ (.weq)**, **EZNEC (.ez)**, **K6STI YO/AO (.yag, .ant)** modellerini ve kendi **.yanec** biçimini açar.

Özellikler: empedans, SWR, kazanç, 2D ve 3D ışıma diyagramları, frekans taraması ve Smith abağı; EZNEC'teki gibi teleskopik (kademeli çaplı) borular için Leeson düzeltmesi; topraklar (mükemmel, yansıma katsayısı, Sommerfeld, radyal ağ); değişkenler, formüller ve optimizasyon aracı; 40'tan fazla hesaplayıcı (DL6WU uzun Yagi, Quagi, LPDA, Moxon, hexbeam, çok bantlı dipoller ve Yagiler, four-square, dikey antenler, çanaklar ve besleyiciler, eleman braketleri ve dahası); alıcı antenler ve RDF; gürültü, G/T ve istifleme (stack); koaksiyel kablo abağı, uygunlaştırma hatları ve balunlar; giriş verisi denetimleri. Her hesaplama seçimi ve her onay kutusu [kılavuzda](doc/Manuale_d_uso.pdf) açıklanmıştır; kılavuz programın içinde de mevcuttur (Kılavuz sekmesi). Daha fazlası [Wiki](https://github.com/ic8tem/YA-NEC/wiki)'de.

**Dil:** arayüz 37 dilde mevcuttur (sağ üstteki Dil menüsü); Wiki de öyle. Kılavuz İtalyancadır.

## Ekran görüntüleri

<table><tr><td width="50%" align="center"><a href="docs/screenshots/struttura-3d.png"><img src="docs/screenshots/struttura-3d.png" alt="Akımlar ve lob ile 3D yapı"></a><br><sub>Akımlar ve lob ile 3D yapı</sub></td><td width="50%" align="center"><a href="docs/screenshots/terreno-reale.png"><img src="docs/screenshots/terreno-reale.png" alt="DEM profili üzerinde HFTA tarzı gerçek arazi"></a><br><sub>DEM profili üzerinde HFTA tarzı gerçek arazi</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/ricezione-rdf.png"><img src="docs/screenshots/ricezione-rdf.png" alt="Alım: RDF, DMF ve gürültü"></a><br><sub>Alım: RDF, DMF ve gürültü</sub></td><td width="50%" align="center"><a href="docs/screenshots/tolleranze.png"><img src="docs/screenshots/tolleranze.png" alt="Yapım toleransları (Monte Carlo)"></a><br><sub>Yapım toleransları (Monte Carlo)</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/cavo-balun.png"><img src="docs/screenshots/cavo-balun.png" alt="Kablo ve balun: ortak mod akımı"></a><br><sub>Kablo ve balun: ortak mod akımı</sub></td><td width="50%" align="center"><a href="docs/screenshots/yagi-incrociate.png"><img src="docs/screenshots/yagi-incrociate.png" alt="Çapraz Yagiler: RHCP, LHCP, eksenel oran"></a><br><sub>Çapraz Yagiler: RHCP, LHCP, eksenel oran</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/vento.png"><img src="docs/screenshots/vento.png" alt="Mekanik hesaplar: rüzgâr (NTC 2018)"></a><br><sub>Mekanik hesaplar: rüzgâr (NTC 2018)</sub></td><td width="50%" align="center"><a href="docs/screenshots/divisori.png"><img src="docs/screenshots/divisori.png" alt="Güç bölücüler ve fazlama hatları"></a><br><sub>Güç bölücüler ve fazlama hatları</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/carichi-hf.png"><img src="docs/screenshots/carichi-hf.png" alt="HF yükleri: trapler ve bobinler"></a><br><sub>HF yükleri: trapler ve bobinler</sub></td><td width="50%" align="center"><a href="docs/screenshots/smith.png"><img src="docs/screenshots/smith.png" alt="Smith abağı"></a><br><sub>Smith abağı</sub></td></tr></table>

## 1.7'deki yenilikler

- **Yeni hesaplayıcılar**: ayar kılavuzlu 2-3 elemanlı HF Yagi, iç içe çift bantlı Yagi, trapli çok bantlı dikey anten, 160 m için ters L / T, kule üzerinde half-sloper, geniş bantlı dipol, röleli çok bantlı dipol, lineer yükleme, harmoniklerde rezonans yapan tel, Smith abağı ile gamma match ve stub uygunlaştırma.
- Beslenmeyen bantların hatları ve ayırma hatlarıyla **çok bantlı quad**; dikdörtgen, paralel sarımlı, transformatörlü ve L devreli **manyetik loop**; tel malzemesi ve FT-82-43 ile **Tel antenler**.
- Etkin alan ile **Stack**; R'nin hangi tarafta olduğunu gösteren **SWR**; bir lokatöre doğru kalkış açılarıyla **Gerçek arazi**; bobinli ve trapli hesaplayıcılarda verim; yeni **İpuçları** sekmesi.
- **1.7.1**: 3D yapıda tıklanabilir yükseklikler; Diyagramlar'da bir stack'in aralığı canlı olarak değişir.
- **1.7.2 (güvenlik)**: otomatik güncelleme yalnızca YA-NEC tarafından imzalanmış paketleri kurar; kasıtlı olarak hazırlanmış dosyalar artık programı kapatmaz.

Önceki sürümlerdeki (1.1 - 1.6) yenilikler [sürüm notlarında](https://github.com/ic8tem/YA-NEC/releases), [Wiki](https://github.com/ic8tem/YA-NEC/wiki)'de ve kılavuzdadır.

## İndirme

**[Releases](https://github.com/ic8tem/YA-NEC/releases)** sayfasından platformunuza uygun zip dosyasını indirin, **yazılabilir bir klasöre** (örneğin `C:\YA-NEC` veya `~/YA-NEC`) açın ve `YA-NEC.exe`'yi çalıştırın (Linux ve macOS: `YA-NEC`). .NET kurulumu gerekmez. Ayarlar ve veriler programın yanındaki `data` klasöründe kalır: AppData yok, kayıt defteri yok.

| Sistem | Paket |
|---|---|
| Windows 10/11 64-bit | `YA-NEC-<version>-windows-x64-portatile.zip` |
| Windows 10/11 32-bit | `YA-NEC-<version>-windows-x86-portatile.zip` |
| ARM üzerinde Windows (Snapdragon) | `YA-NEC-<version>-windows-arm64-portatile.zip` |
| Windows 7 SP1, 8, 8.1 (.NET 6) | `YA-NEC-<version>-windows7-x64-portatile.zip`, `-windows7-x86-portatile.zip` (KB2533623 ve KB2999226 güncellemeleri gereklidir) |
| Linux x86_64 | `YA-NEC-<version>-linux-x64.tar.gz` |
| Linux ARM64 (Raspberry Pi OS 64-bit, diğer aarch64) | `YA-NEC-<version>-linux-arm64.tar.gz` |
| Linux ARM 32-bit (Raspberry Pi OS 32-bit, armv7l) | `YA-NEC-<version>-linux-armv7l.tar.gz` |
| Alpine ve diğer musl Linux | `YA-NEC-<version>-alpine-x64.tar.gz`, `-alpine-arm64.tar.gz` |
| macOS Apple Silicon (M1-M4) | `YA-NEC-<version>-mac-apple-silicon-app.zip` |
| macOS Intel | `YA-NEC-<version>-mac-intel-app.zip` |

Her zip, kendi `.sha256` sağlama toplamıyla gelir.

- **Linux**: açtıktan sonra gerekirse `chmod +x YA-NEC`; `libfontconfig1` ve `libicu` gereklidir (masaüstü dağıtımlarında zaten mevcuttur).
- **macOS**: program Apple tarafından imzalanmamıştır. Açtıktan sonra Terminal'de: `xattr -dr com.apple.quarantine ~/YA-NEC` (açılan klasör), ardından `~/YA-NEC/YA-NEC`.

## Otomatik güncelleme

Program, açılıştan 10 saniye sonra ve ardından her 3 dakikada bir burada yeni bir sürüm olup olmadığını denetler. Varsa indirir, SHA-256 sağlama toplamını ve 1.7.2'den itibaren **YA-NEC imzasını** (ECDSA P-256) doğrular: imza yoksa veya yanlışsa hiçbir şey kurulmaz. Yeni sürüm, programın kendiliğinden yaptığı yeniden başlatmada modeli yeniden açarak devreye girer; önceki sürüm `data/aggiornamenti/precedente-<version>` içinde saklanır, ayarlara ve modellere dokunulmaz. **Ayarlar > Güncelleme** bölümünden kapatılabilir.

**İstisna: Debian/Ubuntu (.deb) ve Fedora/openSUSE (.rpm) paketleri.** Mevcut olduklarında yönetici haklarıyla sistem klasörlerine kurulacaklardır; bu nedenle program kendini değiştiremez (ve değiştirmemelidir): bunlar paket yöneticisiyle güncellenecektir. Bu paketlerde otomatik güncelleme kapalıdır ve Ayarlar bunu belirtir.

## Kaynak koddan derleme

.NET 8 SDK gereklidir. Windows: `compila.bat` (program `build\win-x64` içinde), bağımsız (self-contained) sürüm için `compila.bat /distribuzione`, Windows 7 için `compila_win7.bat`. Linux ve macOS: `./compila.sh`. Ayrıntılar [LEGGIMI.txt](LEGGIMI.txt) dosyasında (İtalyanca).

## Teşekkürler ve lisans

Motorun türetildiği nec2c ve xnec2c gibi **GPL-3.0-or-later** ([LICENSE](LICENSE), [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)). YA-NEC, radyo amatörü meslektaşların ve araştırmacıların emeği sayesinde var: tam liste [CREDITI.txt](CREDITI.txt) dosyasında ve **Teşekkürler** sekmesindedir. Web sitesindeki ücretsiz yayınları için Luis IV3PRK'ye teşekkürler. "YA-NEC" adı, logo ve IC8TEM imzası ticari kullanım için lisanslanmamıştır ve değiştirilmiş sürümler başka bir adla dağıtılmalıdır: ek koşullar (GPL bölüm 7) [TERMINI-AGGIUNTIVI.txt](TERMINI-AGGIUNTIVI.txt) dosyasındadır.

## İletişim

ic8tem@gmail.com · [QRZ](https://www.qrz.com/db/ic8tem) · [Facebook grubu](https://www.facebook.com/groups/1675310160982493) · bağışlar: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)
