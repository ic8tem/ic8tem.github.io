<!-- src: f9258e13c14f -->
# IP-TRX-CTRL

Bir HF telsizin internet üzerinden uzaktan kontrolü: AES-256 şifrelemeli çift yönlü ses (0.3.6'dan itibaren Opus, önceki sürümlerde ve tarayıcıda 8 kHz PCM), Hamlib veya TCI ile CAT kontrolü (TCI üzerinden telsizin sesi de, ses kartı ve kablo olmadan), PTT (CAT, RTS, DTR, VOX, TCI), SSB'de WAV mesajlı ve CW'de metin makrolu keyer, CW şelalesi ve çözücü, split ile VFO B, TX gücü, telefon, tablet veya PC tarayıcısından hiçbir şey kurmadan erişim (0.3.1'den itibaren), SWR koruması (uyarı ve gönderme kilidi), azami gönderme süresi, telsizin başındakine öncelik, yalnızca dinleyen istemciler, telsiz kontrolleri (NR, NB, Notch, ATT, preamp, AGC, kompresör, squelch, ALC), bantlar, adım ve hafızalar, telsizin panadaptörü (CI-V üzerinden Icom, TCI üzerinden SDR), sunucunun ses kartlarının susturulması. İstemcide: yerel bir rigctld ve sanal ses kablolarıyla dijital programlar (WSJT-X, JTDX, fldigi…), seri port üzerinde PTT ayak pedalı ve mekanik CW anahtarı, iambic keyer ile USB ve MIDI CW anahtarları (VBand, Vail), UDP ile log programlarına (GridTracker, JTAlert, Log4OM) gönderilen QSO logu ve ADIF dışa aktarımı. Sunucuda: biri çalışırken aynı anda birden çok dinleyici ve wfview gibi USB kablosuz ağa bağlı Icom telsizler (IC-7610, IC-9700, IC-705…) (0.3.6'dan itibaren). 0.3.9'dan itibaren: DeepCW sinir ağıyla CW çözme (gürültünün altında da, otomatik ince ayarla), kontrast ve paletlerle SkyRoof tarzı CW şelalesi (VE3NEA), daha az RAM ve router aramak için boşa harcanmayan CPU. 0.3.8'den itibaren: MQTT broker'larına şifreli (TLS) bağlantı, her oturum için geçici anahtarlar ve kod denemelerine genel bir sınır. 0.3.7'den itibaren: ses ve CW için sinir ağı tabanlı gürültü azaltma (HamNoise), PTT'nin yanındaki düğmeyle VOX, ses squelch'i, operatör ve dinleyiciler arasında notlar, QSO kaydı, PCP ile doğrudan IPv6 bağlantısı, penceresiz sunucu (ekransız Raspberry Pi, systemd hizmeti) ve log programları için WinKeyer emülasyonu. UPnP ile açılan ve dışarıdan denetlenen portlar, mümkün olduğunda ters bağlantı ve UDP üzerinden ses.

Her iki PC için tek bir program: **sunucu** (telsiz buna bağlıdır) ve **istemci** (operatör). Roller ilk açılışta seçilir ve değiştirilebilir.

Sürümler: Windows 10/11 64 ve 32 bit ve ARM, Windows 7 SP1, 8 ve 8.1 (64 ve 32 bit), Linux (Debian ve türevleri, Fedora, openSUSE, Arch, Slackware, Alpine, herkes için AppImage), Raspberry Pi 64 ve 32 bit, macOS Apple Silicon ve Intel.

## İndirme

Dosyalar **Releases** sayfasındadır; her sürümün en üstünde, her pakete doğrudan bağlantı içeren «Sisteminize uygun sürümü indirin» tablosu bulunur.

| Dağıtım | İndirilecek dosya | Kendini günceller | Notlar |
|---|---|---|---|
| **Windows 64 bit** | `IP-TRX-CTRL-…-win-x64-setup.exe` (taşınabilir: `…-win-x64-portatile.zip`) | evet | Hamlib dahil; kurulum, dijital programlar için VB-CABLE sanal ses kablosunu da önerir |
| **Windows 32 bit** | `IP-TRX-CTRL-…-win-x86-setup.exe` (taşınabilir: `…-win-x86-portatile.zip`) | evet | Hamlib dahil |
| **Windows 7 SP1, 8, 8.1** (64 ve 32 bit) | `IP-TRX-CTRL-…-win7-x64-setup.exe` veya `…-win7-x86-setup.exe` (taşınabilir: `…-win7-x64-portatile.zip`, `…-win7-x86-portatile.zip`) | evet | 0.3.5'ten itibaren, .NET 6 ile (bu Windows sürümlerinde çalışan sonuncusu); Hamlib dahil. `-win-` paketleri Windows 10 veya 11 gerektirir |
| **Windows ARM** (Snapdragon) | `IP-TRX-CTRL-…-win-arm64-setup.exe` (taşınabilir: `…-win-arm64-portatile.zip`) | evet | Hamlib dahil (x64 rigctld, Windows 11 emülasyonuyla çalışır) |
| **Debian, Ubuntu, Mint** (x86_64) | `ip-trx-ctrl_…_amd64.deb` | hayır, bildirir | `sudo apt install ./<file>.deb` Hamlib'i de kurar |
| **Fedora, openSUSE, RHEL** | `ip-trx-ctrl-….x86_64.rpm` (veya `.aarch64.rpm`, `.armv7hl.rpm`) | hayır, bildirir | `sudo dnf install ./<file>.rpm` veya `sudo zypper install ./<file>.rpm`; Hamlib önerilir (`hamlib`) |
| **Arch, Manjaro, EndeavourOS, Arch Linux ARM** | `ip-trx-ctrl-…-x86_64.pkg.tar.zst` (veya `-aarch64`) | hayır, bildirir | `sudo pacman -U ./<file>.pkg.tar.zst` Hamlib'i de kurar |
| **Slackware** (x86_64 ve ARM64) | `ip-trx-ctrl-…-x86_64-1_ic8tem.txz` (veya `-aarch64-`) | hayır, bildirir | root olarak `installpkg <file>.txz` (sonraki sürümler: `upgradepkg`); Hamlib SlackBuilds'ten |
| **Her Linux** (x86_64 ve ARM64) | `IP-TRX-CTRL-…-x86_64.AppImage` (veya `-aarch64`) | evet | tek bir dosya: çalıştırılabilir yapın ve çalıştırın; Hamlib ve ALSA sistemden |
| **Linux x86_64 taşınabilir** | `IP-TRX-CTRL-…-linux-x64-portatile.tar.gz` | evet | açın ve çalıştırın; Hamlib paket yöneticisinden |
| **Linux i686** (32 bit) | — | — | mevcut değil: programın üzerine kurulduğu .NET 8, PC'lerde 32 bit Linux için mevcut değildir |
| **Alpine Linux** (musl, x86_64 ve ARM64) | `IP-TRX-CTRL-…-linux-musl-x64-portatile.tar.gz` (veya `-linux-musl-arm64-`) | evet | `apk add libstdc++ fontconfig libx11 libice libsm alsa-lib hamlib` |
| **Raspberry Pi (ARM)** | `ip-trx-ctrl_…_arm64.deb` (Raspberry Pi OS 64 bit) veya `…_armhf.deb` (32 bit) | hayır, bildirir | `sudo apt install ./<file>.deb` Hamlib'i de kurar; otomatik güncellemeler için taşınabilir `…-linux-arm64-` / `…-linux-arm-portatile.tar.gz` vardır |
| **Raspberry Pi Slackware ARM64** | `ip-trx-ctrl-…-aarch64-1_ic8tem.txz` veya `IP-TRX-CTRL-…-linux-arm64-portatile.tar.gz` | taşınabilir olan günceller | Hamlib SlackBuilds'ten (`hamlib`) |
| **Linux armv7l** | `ip-trx-ctrl_…_armhf.deb`, `ip-trx-ctrl-….armv7hl.rpm` veya `IP-TRX-CTRL-…-linux-arm-portatile.tar.gz` | taşınabilir olan günceller | 32 bit ARM; Hamlib paket yöneticisinden |
| **FreeBSD amd64** | — | — | mevcut değil: .NET 8'in resmî bir FreeBSD sürümü yoktur (yalnızca topluluk derlemeleri var, bir vericiyi kontrol eden bir program için uygun değil) |
| **macOS** | `…-osx-arm64.dmg` (Apple Silicon) veya `…-osx-x64.dmg` (Intel); yalnızca uygulama: `…-app.zip` | evet, uygulama Applications'ta veya yazılabilir başka bir klasördeyse | Hamlib `brew install hamlib` ile; ilk açılışta uygulamaya sağ tıklayın › Aç |

### Paket yöneticisiyle kurulum

**macOS — Homebrew** (Apple Silicon ve Intel, [ic8tem/homebrew-tap](https://github.com/ic8tem/homebrew-tap)):

```sh
brew tap ic8tem/tap
brew trust --cask ic8tem/tap/ip-trx-ctrl
brew install --cask ic8tem/tap/ip-trx-ctrl
```

**Windows — winget**: `winget install ic8tem.IP-TRX-CTRL` (x64, x86 ve ARM64), Microsoft paketi kabul eder etmez ([istek](https://github.com/microsoft/winget-pkgs/pull/494933)).

## Otomatik güncellemeler

**0.3.2**'den itibaren program kendini günceller. Açılışta ve ardından her 6 saatte bir, burada GitHub'da yayımlanan en son sürümü denetler; daha yeniyse PC'ye uygun paketi indirir, boyutunu ve SHA-256 parmak izini denetler ve yeni sürümle yeniden başlar. Bunu **yalnızca hiçbir oturum çalışmıyorken ve hiçbir şey gönderilmiyorken** yapar: bir oturum açıksa yeni sürüm bekler ve oturum biter bitmez kurulur. Açık bırakılan bir sunucu aynı ayarlarla kendiliğinden güncellenir ve yeniden başlar. Ayarlara, anahtarlara, eşleştirmelere ve loglara dokunulmaz.

Kendini güncelleyenler: Windows kurulum dosyası ve taşınabilir zip, taşınabilir tar.gz arşivleri (Linux, Raspberry Pi, Alpine), AppImage, Mac'te IP-TRX-CTRL.app (Applications'a veya kullanıcının yazabildiği başka bir klasöre taşınmış).

Sistem paket yöneticilerinin paketleri kendini **güncellemez**: **.deb** (Debian, Ubuntu, Mint, Raspberry Pi OS), **.rpm** (Fedora, openSUSE), **Arch** ve **Slackware**. Bunlar root tarafından `/opt` içine kurulur ve paket yöneticisine aittir: program yalnızca yeni sürüm bildirimini gösterir, siz de onu ilk seferdeki aynı komutla kurarsınız. Otomatik güncelleme istiyorsanız AppImage'ı veya taşınabilir tar.gz'yi kullanın.

**Ayarlar › Ana pencere** («Otomatik güncellemeler» kutusu) bölümünden kapatılabilirler: bildirim, «Şimdi güncelle» düğmesiyle birlikte kalır. 0.3.0 ve 0.3.1 kendini güncellemez: 0.3.2'yi bir kez elle kurun, sonraki sürümler kendiliğinden gelir. Aynı protokolün yeni sürümleri öncekilerle konuşur; bir gün protokol değişirse iki PC ilk denetimde (açılışta veya 6 saat içinde) kendini hizalar.

**Tarayıcıyı** hiçbir şey kurmadan da kullanabilirsiniz (0.3.1'den itibaren): bkz. [docs/Accesso-dal-browser.md](docs/Accesso-dal-browser.md).

## Hatalar ve loglar

Program hataları `errori.log` dosyasına, bağlantı logunu ise `sessioni.log` dosyasına, veri klasöründe yazar:

- Windows: `%APPDATA%\IP-TRX-CTRL` (Win+R, yolu yazın ve Enter'a basın)
- Linux ve Raspberry Pi: `~/.config/IP-TRX-CTRL`
- macOS: `~/.config/IP-TRX-CTRL`

Programdan: **Ayarlar › Veri klasörünü aç**. Bir sorunu bildirmek için bir **Issue** açın ve `errori.log` dosyasını ekleyin (bağlantı sorunları için `sessioni.log` dosyasını da). Ayrıntılar `docs/Registri-e-risoluzione-problemi.md` dosyasında.

Belgeler `docs` klasöründedir. Üçüncü taraf bileşenlerin lisans notları `THIRD-PARTY-NOTICES.txt` dosyasında ve programın «Hakkında ve lisanslar» penceresindedir.

Beyan edilen kullanım: amatör telsiz faaliyeti.

## Uyumlu sürümler

Sunucu ve istemci aynı protokolün sürümlerine sahip olmalıdır:

| Sürümler | Protokol | Uyumlu olduğu |
|---|---|---|
| 0.1.0 – 0.1.3 | 1 | yalnızca 0.1.x |
| 0.2.0 – 0.2.8 | 2 | tüm 0.2.x (bazı işlevler her iki PC'de asgari bir sürüm gerektirir) |
| 0.3.0 – 0.3.9 | 3 | yalnızca 0.3.x (10 haneli numara, sabit sunucu kodu, sunucuda birden çok istemci, gönderme güvenliği, panadaptör; 0.3.1'den itibaren tarayıcı erişimi; 0.3.2'den itibaren otomatik güncellemeler) |

Ayrıntılar ve otomatik denetim: [docs/Versioni-compatibili.md](docs/Versioni-compatibili.md).

## Projeyi destekleyin

IP-TRX-CTRL ücretsizdir. Yararlı bulursanız ve geliştirilmesini desteklemek istiyorsanız: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem).

## Lisans

IP-TRX-CTRL özgür bir yazılımdır, Copyright (C) 2026 Costantino Cerrotta IC8TEM, **GNU Affero General Public License sürüm 3 veya sonrası** (AGPL-3.0-or-later, dosya [`LICENSE`](LICENSE)) altında, hiçbir garanti olmaksızın dağıtılır. Ağ üzerinden kullanılan programlar için bir madde daha eklenmiş GPL 3'tür: programı değiştiren ve kendi sürümünü başkalarının ağ üzerinden kullanmasına izin veren herkes (örneğin «Tarayıcı erişimi» sayfası) onlara kaynak kodunu da sunmalıdır. 0.3.6'dan itibaren; 0.3.5'e kadarki sürümler GPL 3.0 veya sonrası altında kalır. Başka projelerin GPL 3 kodu (örneğin wfview) yine de kullanılabilir, çünkü iki lisans birleştirilebilir. Üçüncü taraf bileşenlerin lisansları `THIRD-PARTY-NOTICES.txt` dosyasındadır.
