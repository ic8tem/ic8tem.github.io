<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – E tabakasını içeren VHF yayılım modlarının analizi: sporadik-E (çoklu sekme ve kıtalararası dahil), FAI, meteor scatter (YA-MS programı yerleşik) ve radyo aurora.
Hazırlayan: Costantino Cerrotta IC8TEM. .NET 8 + Avalonia, YA-MS ile aynı görünüm.
AppData'da veri yok: her şey programın yanındaki `data` klasöründe kalır.

## Dağıtımlar ve güncellemeler

| Sistem | Paket (Releases sayfası) | Otomatik güncelleme |
|---|---|---|
| Windows 10 ve 11: 64 bit, 32 bit, ARM64 (Snapdragon) | `-win-x64-setup.exe`, `-win-x86-`, `-win-arm64-` veya taşınabilir zip'ler | evet |
| Windows 7 SP1, 8 ve 8.1 (64 ve 32 bit, .NET 6) | `-win7-x64-setup.exe`, `-win7-x86-` veya taşınabilir zip'ler `-win7-...` | evet |
| Mac Apple Silicon ve Intel | `-osx-arm64.dmg`, `-osx-x64.dmg` veya `-app.zip` | evet |
| Her Linux x86_64 ve aarch64 | `.AppImage` veya `-linux-x64-portatile.tar.gz`, `-linux-arm64-portatile.tar.gz` | evet |
| Raspberry Pi OS 64 ve 32 bit, Linux armv7l | `-linux-arm64-`, `-linux-arm-`, `-linux-armv7l-portatile.tar.gz` | evet |
| Alpine Linux (musl) x86_64 ve aarch64 | `-alpine-x64-portatile.tar.gz`, `-alpine-arm64-portatile.tar.gz` | evet |
| Debian, Ubuntu, Mint, Raspberry Pi OS | `_amd64.deb`, `_arm64.deb`, `_armhf.deb` | **hayır**: yeni `.deb`'i kurun |
| Fedora, openSUSE | `.x86_64.rpm`, `.aarch64.rpm`, `.armv7hl.rpm` | **hayır**: yeni `.rpm`'i kurun |
| Arch, Manjaro, EndeavourOS, Arch Linux ARM | `-x86_64.pkg.tar.zst`, `-aarch64.pkg.tar.zst` | **hayır**: yeni paketi kurun |
| Slackware x86_64 ve ARM64 | `-x86_64-1_ic8tem.txz`, `-aarch64-1_ic8tem.txz` | **hayır**: yeni paketle `upgradepkg` |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**deneysel, test edilmedi**) | evet, program açılırsa |

Otomatik, sessiz güncellemeler **sistem paket yöneticilerininkiler** (`.deb`, `.rpm`, Arch, Slackware) **dışındaki** tüm paketlerle çalışır: onlarda program yeni sürümü duyurur ve siz onu ilk seferdeki gibi yeni paketle kurarsınız.
Linux i686 (32 bit PC'ler) ve OpenBSD için sürüm yoktur, çünkü bu sistemler için .NET mevcut değildir.

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| Sekme | İçerik |
|---|---|
| SPORADIC-E | azimutal harita (tek sekme veya azami mesafe) ya da dikdörtgen harita, her iki istasyonun ilk sekmeleriyle spotlar, Maidenhead kareleri üzerinde Es bulutları, IK3XTV'nin sekme tablosu, 144 MHz kuralı |
| BENCHMARK Es | tüm bir ADIF logu (başka istasyonlarınki de): güne ve saate göre QSO'lar, sektöre göre skip, foEs, çoklu sekme denetimi, bulutların hareketi |
| IONOSONDES | GIRO iyonosondalarından canlı foEs, foF2 ve MUF(D) (her 15 dakikada bir), 24 saatlik grafik, açılan bantlarla 1000-2400 km'de sporadik-E MUF'u, spotlardan türetilen foEs ile karşılaştırma |
| Es CLOUDS OVER TIME | 1-4°'lik hücrelerde adım adım (5-15 dakika) Es bulutları, Chartier 2022 yöntemiyle asgari foEs ve NmE; oturum spotlarından, bir ADIF logundan veya CSV spotlarından |
| 50 MHz çoklu sekme zincirleri | SPORADIC-E içinde, Çoklu sekme öncüleri: MUF'u 50 MHz civarında olan ilk ve son kısa sekme ile orta sekmeler (IC8TEM'in koşulları), QTH'nizden zincirler, dünyanın her yerinde koridorlar ve «bulutu bul» (yalnızca istasyon olan yerlerde), kendi sinyalinizin izdüşümü (pembe noktalar), üstte uyarı, CSV spotlarıyla 50 MHz BENCHMARK'ta denetim; yaklaşık 4700 km'ye kadar eşit çift sekme («2 =» sekmeleri, ITU-R P.534-6) |
| FAI | bir istasyon çifti için saçılma noktalarının saçılma izi ve eş-yansıma eğrileri (IGRF-14) |
| METEOR SCATTER | eksiksiz YA-MS (en son sürüm) |
| AURORA | OVATION ovali, Kp, güneş rüzgârı (NOAA SWPC), auroral saçılma izi ve eş-yansıma, hesaplamalı <AU>/<AUR> spotları |
| DATA COLLECTION | 3 telnet oturumu (seçtiğiniz cluster, RBN, PSKReporter'lı DM4X cluster), PSKReporter MQTT, WSJT-X UDP, toplanan spotlar, CALL3 arşivi |
| SETTINGS | genel seçenekler (istasyon, dil, renkler, yazı tipi, kıta, saat, güncellemeler) ve filtreler ve tek satırlık bir testle spotların sekmeler arasında dağıtılması |
| ADIF LOG | 28 MHz'den yukarıya bant bant çalışılmış ve onaylanmış kareler |
| SOURCES | programın atıfta bulunduğu kaynaklar |
| SUMMARY OF CALCULATION CHOICES / USER MANUAL / TECHNICAL REPORT | formüller ve hesaplama seçimleri, ayrıntılı kullanım kılavuzu, seçimler üzerine teknik rapor (Word'e aktarılabilir) |
| HOP TABLE | 50 MHz'de 500 ile 12000 km arasında (100 km adımlarla) kaç sekme gerektiği, her sekmenin foEs değeri ve kaynaklarıyla (Word'e aktarılabilir) |

Ana kaynaklar: G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011);
https://qsl.net/ic8fax/page4.html; F. Egano IK3XTV'nin Es sekme tablosu.

## Derleme
Kurulum dosyaları, `release` dalının her güncellenmesinde GitHub Actions (`.github/workflows/build.yml`) tarafından üretilir
(sürüm `VERSION` dosyasından). `main`'e her push'ta: Linux'ta denetim derlemesi, `ci-log` dalında log
ve `ci-screenshots` dalında sekmelerin ekran görüntüleri.
Yerel olarak: `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`; Linux paketleri `installer/make-deb.sh`, `make-rpm.sh`, `make-arch.sh`, `make-txz.sh`, `make-appimage.sh` ile.
Word belgeleri: `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`.

## Teşekkürler
50 MHz sporadik-E'nin geliştirilmesi için: Johan IW2DNI ve Fabio IZ7NLJ.

## Lisans
E-LAYER ANALYZER özgür bir yazılımdır: onu GNU General Public License sürüm 3 ([COPYING](COPYING)) koşulları altında yeniden dağıtabilir ve değiştirebilirsiniz; programın içerdiği YA-MS ile aynı lisans. Hiçbir garanti olmaksızın dağıtılır. Dış kaynakların verileri, kendi koşulları altında ilgili kuruluşların mülkiyetinde kalır (örneğin GIRO iyonosonda verileri, CC BY-NC-SA 4.0, yalnızca ticari olmayan kullanım); liste SOURCES sekmesindedir.

### Lisans denetimi (23/11/2026)
- **Kod**: GNU GPL-3.0; `COPYING`, Free Software Foundation'ın resmî, değiştirilmemiş metnidir ve GitHub lisansı tanır.
- **Dahil edilen kütüphaneler**: Avalonia 11.2.3 (MIT), Inter yazı tipi (SIL Open Font License 1.1), .NET çalışma zamanı (MIT): hepsi GPL-3.0 ile uyumlu.
- **Pakete dahil veriler**: IGRF-14 katsayıları (IAGA; NOAA NCEI tarafından telif hakkına tabi olmayan devlet materyali olarak dağıtılır); JTDX `call3.txt` (çağrı işareti → lokatör arşivi, kaynak [21]).
- **Program çalışırken indirilen veriler** (pakete dahil değil): Natural Earth (kamu malı); NOAA SWPC (ABD hükümeti verileri, kamu malı); GIRO iyonosondaları (CC BY-NC-SA 4.0, yalnızca ticari olmayan kullanım); APRS-IS salt okunur, parolasız ve paket göndermeden; herkese açık DX cluster, RBN ve PSKReporter spotları. Spot arşivi kullanıcının bilgisayarında kalır.

## Projeyi destekleyin
E-LAYER ANALYZER ücretsizdir. Yararlı bulursanız bana **[Ko-fi](https://ko-fi.com/ic8tem)** üzerinden bir kahve ısmarlayabilirsiniz.
