<!-- src: 48edb74d944c -->
# YA-MS

[Italiano](README.md) · **English** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Español](README.es.md) · [Português](README.pt.md)

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

Το **YA-MS** υπολογίζει, σε πραγματικό χρόνο και ως πρόβλεψη, την αποδοτικότητα των βροχών μετεωριτών για ραδιοερασιτεχνικές επαφές **meteor scatter** (50–432 MHz): πού βρίσκονται τα ακτινοβόλα σημεία (radiants), ποια hot spots να χρησιμοποιήσετε, πότε η διαδρομή λειτουργεί καλύτερα και πόσο σήμα φτάνει.
Από τον Costantino Cerrotta IC8TEM. Δωρεάν, για Windows, Linux, Raspberry Pi και Mac. Διεπαφή σε 37 γλώσσες (τα σλοβακικά προστέθηκαν στις 27/11/2026), wiki και εγχειρίδια σε 36.

![Υπολογισμός πρόβλεψης: όψη ουρανού, χάρτης διαδρομής και hot spots](docs/screenshots/readme/en-1.png)

## Τι κάνει
- **Υπολογισμός πρόβλεψης**: όψη του ουρανού με τα radiants, χάρτης διαδρομής με Hot A / Hot B, λοβός κεραίας, ζώνες PREV και καλύτερες κατευθύνσεις· μια λωρίδα σύνοψης με την αποδοτικότητα τη στιγμή που επιλέξατε (ημερομηνία και ώρες από −12 έως +36 h).
- **Υπολογισμός αποδοτικότητας** ώρα προς ώρα για κάθε βροχή, σε σύγκριση με τον τύπο του DH9GCD, με τις έτοιμες ρυθμίσεις *Συντηρητικές* (προεπιλογή) και *Όπως ο DJ5HG*.
- **Γεωμετρία και απώλειες διαδρομής**: απώλειες διαδρομής (McKinley, ITU-R P.843) και ισολογισμός ζεύξης (link budget) με συντηρητικές τιμές.
- **Ζωντανά δεδομένα**: ροή των ραντάρ μετεώρων SKiYMET (Collm, Sodankylä) με εκτίμηση στα 50/144/432 MHz, το ραντάρ GRAVES, συλλογή spots MS από DX cluster, Reverse Beacon Network και PSKReporter (και MQTT), ζωντανή κίνηση σε χάρτη.
- **Τεχνικά έγγραφα**: πηγές με συγκρίσεις, εγχειρίδιο υπολογισμών και εξήγηση της αποδοτικότητας με όλες τις εξισώσεις.

![Ωριαίος υπολογισμός αποδοτικότητας](docs/screenshots/readme/en-2.png)

![Ροή ραντάρ μετεώρων](docs/screenshots/readme/en-3.png)

## Εγκατάσταση
Από τη σελίδα **[Releases](https://github.com/ic8tem/YA-MS/releases/latest)**:
- **Windows**: `...-windows-x64-setup.exe` (32-bit: `...-windows-x86-setup.exe`, ARM/Snapdragon: `...-windows-arm64-setup.exe`) ή το φορητό zip·
- **Linux**: `ya-ms_..._amd64.deb` ή `...-linux-x64.tar.gz`·
- **Fedora, openSUSE**: `ya-ms-....x86_64.rpm` ή `.aarch64.rpm` / `.armv7hl.rpm` (`sudo dnf install` / `sudo zypper install`)·
- **Arch, Manjaro, Arch Linux ARM**: `ya-ms-...-x86_64.pkg.tar.zst` / `-aarch64.pkg.tar.zst` (`sudo pacman -U`)·
- **Slackware64, Slackware ARM64**: `ya-ms-...-x86_64-1_ic8tem.txz` / `-aarch64-1_ic8tem.txz` (`installpkg`)·
- **AppImage**: `YA-MS-...-x86_64.AppImage` / `-aarch64.AppImage`·
- **Flatpak** (Linux x86_64): `YA-MS-...-linux-x86_64.flatpak` (`flatpak install --user ./YA-MS-...-linux-x86_64.flatpak`· ενημέρωση εγκαθιστώντας το νέο πακέτο)·
- **FreeBSD amd64** (πειραματικό, μη δοκιμασμένο): `YA-MS-...-freebsd-amd64-sperimentale.tar.gz` (βλ. `LEGGIMI-FREEBSD.txt`)·
- **Alpine Linux** (musl): `YA-MS-...-alpine-x64.tar.gz` / `-alpine-arm64.tar.gz`·
- **Raspberry Pi**: `ya-ms_..._arm64.deb` / `_armhf.deb` ή τα tar.gz 64 και 32 bit·
- **Linux ARM** (π.χ. Slackware ARM64, πλακέτες armv7l): `...-linux-arm64.tar.gz` ή `...-linux-armv7l.tar.gz`·
- **Mac**: `...-mac-apple-silicon.dmg` ή `...-mac-intel.dmg` (ή το app.zip). Αν το macOS μπλοκάρει την πρώτη εκκίνηση: Ρυθμίσεις συστήματος > Απόρρητο και ασφάλεια > **Άνοιγμα ούτως ή άλλως**. Σε macOS 11-13: τα πακέτα `...-mac-legacy-...` (.NET 8).
- **Mac με Homebrew**: `brew tap ic8tem/tap`, `brew trust --cask ic8tem/tap/ya-ms`, `brew install --cask ic8tem/tap/ya-ms` (εγκαθίσταται στις Εφαρμογές/YA-MS)·

Τα δεδομένα μένουν στον φάκελο `data` δίπλα στο πρόγραμμα. Πλήρεις οδηγίες στο **[wiki](https://github.com/ic8tem/YA-MS/wiki)** και στο `LEGGIMI.txt`.

Από την 1.8.0 το YA-MS ελέγχει μόνο του στο GitHub για νέα έκδοση και ενημερώνεται με ένα κλικ (κουμπί **Ενημερώσεις** στο κάτω μέρος), διατηρώντας τον φάκελο `data`· αν λείπουν αρχεία του προγράμματος, προτείνει να τα κατεβάσει ξανά.

## Κύρια πηγή
C. Cerrotta IC8TEM, G. Sartori IV3GTH, «METEOR-SCATTER. Ovvero come collegare l'Europa in VHF tutto l'anno senza tante pretese» – Radio Rivista 12/2026 (Meteor scatter: πώς να φτάσετε σε όλη την Ευρώπη στα VHF όλο τον χρόνο χωρίς μεγάλα μέσα). Οι υπόλοιπες πηγές αναφέρονται στο πρόγραμμα και στο wiki.

## Μεταγλώττιση
Τα προγράμματα εγκατάστασης παράγονται από το GitHub Actions (`.github/workflows/build.yml`) κάθε φορά που ενημερώνεται ο κλάδος `release` (έκδοση από το αρχείο `VERSION`). Τοπικά: `dotnet publish YA-MS.csproj -c Release -r <rid> --self-contained true`. Τα έγγραφα σε όλες τις γλώσσες αναδημιουργούνται με το `tools/build_documenti.sh`.

Τα δεδομένα των ραντάρ ανήκουν στους κατόχους τους (University of Leipzig / IAP Kühlungsborn, Sodankylä Geophysical Observatory).

## Άδεια χρήσης
Το YA-MS διατίθεται δωρεάν για κάθε μη εμπορική χρήση (προσωπική, ραδιοερασιτεχνική, μελέτη και έρευνα, και από σχολεία, συλλόγους και δημόσιους φορείς) υπό την PolyForm Noncommercial License 1.0.0 (αρχείο [LICENSE.md](LICENSE.md)· το αγγλικό κείμενο είναι το δεσμευτικό). Η εμπορική χρήση δεν επιτρέπεται χωρίς την άδεια του δημιουργού. Διανέμεται χωρίς καμία εγγύηση. Οι εκδόσεις έως την 1.8.27 παραμένουν υπό GNU GPL-3.0. Σημείωμα και τμήματα τρίτων: [NOTICE.md](NOTICE.md).

## Υποστηρίξτε το έργο
Το YA-MS είναι δωρεάν. Αν σας φαίνεται χρήσιμο, μπορείτε να μου κεράσετε έναν καφέ στο **[Ko-fi](https://ko-fi.com/ic8tem)**.
