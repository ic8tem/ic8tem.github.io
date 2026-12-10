<!-- src: 48edb74d944c -->
# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

**YA-MS**, amatör telsiz **meteor scatter** bağlantıları (50–432 MHz) için meteor yağmurlarının verimini canlı olarak ve tahmin şeklinde hesaplar: radyantların nerede olduğu, hangi hot spot'ların kullanılacağı, hattın en iyi ne zaman çalıştığı ve ne kadar sinyal ulaştığı.
Hazırlayan: Costantino Cerrotta IC8TEM. Ücretsiz; Windows, Linux, Raspberry Pi ve Mac için. Arayüz 37 dilde (Slovakça 27/11/2026'da eklendi), wiki ve kılavuzlar 36 dilde.

![Tahmin hesabı: gökyüzü görünümü, hat haritası ve hot spot'lar](docs/screenshots/readme/en-1.png)

## Ne yapar
- **Tahmin hesabı**: radyantlarla gökyüzü görünümü, Hot A / Hot B ile hat haritası, anten lobu, PREV bölgeleri ve en iyi yönler; seçilen andaki verimi gösteren bir özet şeridi (tarih ve −12 ile +36 saat arası).
- Her yağmur için saat saat **verim hesabı**, DH9GCD formülüyle karşılaştırmalı, hazır *Temkinli* (varsayılan) ve *DJ5HG gibi* ayarlarıyla.
- **Geometri ve yol kaybı**: yol kaybı (McKinley, ITU-R P.843) ve temkinli değerlerle bağlantı bütçesi.
- **Canlı veriler**: SKiYMET meteor radarlarının (Collm, Sodankylä) akısı ve 50/144/432 MHz için tahmini, GRAVES radarı, DX cluster, Reverse Beacon Network ve PSKReporter'dan (MQTT dahil) MS spotlarının toplanması, haritada canlı trafik.
- **Teknik belgeler**: karşılaştırmalı kaynaklar, hesaplama kılavuzu ve tüm denklemleriyle verim açıklaması.

![Saatlik verim hesabı](docs/screenshots/readme/en-2.png)

![Meteor radarı akısı](docs/screenshots/readme/en-3.png)

## Kurulum
**[Releases](https://github.com/ic8tem/YA-MS/releases/latest)** sayfasından:
- **Windows**: `...-windows-x64-setup.exe` (32-bit: `...-windows-x86-setup.exe`, ARM/Snapdragon: `...-windows-arm64-setup.exe`) veya taşınabilir zip;
- **Linux**: `ya-ms_..._amd64.deb` veya `...-linux-x64.tar.gz`;
- **Fedora, openSUSE**: `ya-ms-....x86_64.rpm` veya `.aarch64.rpm` / `.armv7hl.rpm` (`sudo dnf install` / `sudo zypper install`);
- **Arch, Manjaro, Arch Linux ARM**: `ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst` (`sudo pacman -U`);
- **Slackware64, Slackware ARM64**: `ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz` (`installpkg`);
- **AppImage**: `YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`;
- **Flatpak** (Linux x86_64): `YA-MS-...-linux-x86_64.flatpak` (`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`; güncellemek için yeni paketi kurun);
- **FreeBSD amd64** (deneysel, test edilmedi): `YA-MS-...-freebsd-amd64-sperimentale.tar.gz` (bkz. `LEGGIMI-FREEBSD.txt`);
- **Alpine Linux** (musl): `YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`;
- **Raspberry Pi**: `ya-ms_..._arm64.deb` / `_armhf.deb` veya 64 ve 32 bit tar.gz;
- **Linux ARM** (ör. Slackware ARM64, armv7l kartlar): `...-linux-arm64.tar.gz` veya `...-linux-armv7l.tar.gz`;
- **Mac**: `...-mac-apple-silicon.dmg` veya `...-mac-intel.dmg` (ya da app.zip). macOS ilk açılışı engellerse: Sistem Ayarları > Gizlilik ve Güvenlik > **Yine de Aç**. macOS 11-13'te: `...-mac-legacy-...` paketleri (.NET 8).
- **Homebrew ile Mac**: `brew tap ic8tem/tap`, `brew trust --cask ic8tem/tap/ya-ms`, `brew install --cask ic8tem/tap/ya-ms` (Applications/YA-MS içine kurar);

Veriler programın yanındaki `data` klasöründe kalır. Tam talimatlar **[wiki](https://github.com/ic8tem/YA-MS/wiki)**'de ve `LEGGIMI.txt` dosyasındadır.

1.8.0'dan itibaren YA-MS, GitHub'da yeni sürüm olup olmadığını kendisi denetler ve tek tıkla güncellenir (alttaki **Güncellemeler** düğmesi), `data` klasörünü korur; program dosyaları eksikse yeniden indirmeyi önerir.

## Ana kaynak
C. Cerrotta IC8TEM, G. Sartori IV3GTH, «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026 (Meteor scatter: büyük olanaklar olmadan tüm yıl boyunca VHF'te tüm Avrupa'ya nasıl ulaşılır). Diğer kaynaklar programda ve wiki'de listelenmiştir.

## Derleme
Kurulum dosyaları, `release` dalı her güncellendiğinde GitHub Actions (`.github/workflows/build.yml`) tarafından üretilir (sürüm `VERSION` dosyasından). Yerel olarak: `dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`. Tüm dillerdeki belgeler `tools/build_documenti.sh` ile yeniden oluşturulur.

Radar verileri sahiplerine aittir (University of Leipzig / IAP Kühlungsborn, Sodankylä Geophysical Observatory).

## Lisans
YA-MS, PolyForm Noncommercial License 1.0.0 kapsamında (dosya [LICENSE.md](LICENSE.md); İngilizce metin esastır) ticari olmayan her türlü kullanım için (kişisel, amatör telsiz, öğrenim ve araştırma; okullar, dernekler ve kamu kurumları dahil) ücretsizdir. Yazarın izni olmadan ticari kullanıma izin verilmez. Hiçbir garanti olmaksızın dağıtılır. 1.8.27'ye kadarki sürümler GNU GPL-3.0 altında kalır. Bildirim ve üçüncü taraf bileşenler: [NOTICE.md](NOTICE.md).

## Projeyi destekleyin
YA-MS ücretsizdir. Yararlı bulursanız bana **[Ko-fi](https://ko-fi.com/ic8tem)** üzerinden bir kahve ısmarlayabilirsiniz.
