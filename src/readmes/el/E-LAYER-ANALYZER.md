<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – ανάλυση των τρόπων διάδοσης VHF που αφορούν το στρώμα E: sporadic-E (και multi-hop και διηπειρωτικό), FAI, meteor scatter (με ενσωματωμένο το πρόγραμμα YA-MS) και ραδιο-σέλας (aurora).
Από τον Costantino Cerrotta IC8TEM. .NET 8 + Avalonia, ίδια εμφάνιση με το YA-MS.
Κανένα δεδομένο στο AppData: όλα μένουν στον φάκελο `data` δίπλα στο πρόγραμμα.

## Διανομές και ενημερώσεις

| Σύστημα | Πακέτο (σελίδα Releases) | Αυτόματη ενημέρωση |
|---|---|---|
| Windows 10 και 11: 64 bit, 32 bit, ARM64 (Snapdragon) | `-win-x64-setup.exe`, `-win-x86-`, `-win-arm64-` ή τα φορητά zip | ναι |
| Windows 7 SP1, 8 και 8.1 (64 και 32 bit, .NET 6) | `-win7-x64-setup.exe`, `-win7-x86-` ή τα φορητά zip `-win7-...` | ναι |
| Mac Apple Silicon και Intel | `-osx-arm64.dmg`, `-osx-x64.dmg` ή `-app.zip` | ναι |
| Οποιοδήποτε Linux x86_64 και aarch64 | `.AppImage` ή `-linux-x64-portatile.tar.gz`, `-linux-arm64-portatile.tar.gz` | ναι |
| Raspberry Pi OS 64 και 32 bit, Linux armv7l | `-linux-arm64-`, `-linux-arm-`, `-linux-armv7l-portatile.tar.gz` | ναι |
| Alpine Linux (musl) x86_64 και aarch64 | `-alpine-x64-portatile.tar.gz`, `-alpine-arm64-portatile.tar.gz` | ναι |
| Debian, Ubuntu, Mint, Raspberry Pi OS | `_amd64.deb`, `_arm64.deb`, `_armhf.deb` | **όχι**: εγκαταστήστε το νέο `.deb` |
| Fedora, openSUSE | `.x86_64.rpm`, `.aarch64.rpm`, `.armv7hl.rpm` | **όχι**: εγκαταστήστε το νέο `.rpm` |
| Arch, Manjaro, EndeavourOS, Arch Linux ARM | `-x86_64.pkg.tar.zst`, `-aarch64.pkg.tar.zst` | **όχι**: εγκαταστήστε το νέο πακέτο |
| Slackware x86_64 και ARM64 | `-x86_64-1_ic8tem.txz`, `-aarch64-1_ic8tem.txz` | **όχι**: `upgradepkg` με το νέο πακέτο |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**πειραματικό, μη δοκιμασμένο**) | ναι, αν το πρόγραμμα ξεκινά |

Οι αυτόματες, αθόρυβες ενημερώσεις λειτουργούν με όλα τα πακέτα **εκτός από αυτά των διαχειριστών πακέτων του συστήματος** (`.deb`, `.rpm`, Arch, Slackware): εκεί το πρόγραμμα ανακοινώνει τη νέα έκδοση, την οποία εγκαθιστάτε με το νέο πακέτο, όπως την πρώτη φορά.
Δεν υπάρχουν εκδόσεις για Linux i686 (PC 32 bit) και OpenBSD, επειδή το .NET δεν υπάρχει για αυτά τα συστήματα.

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| Καρτέλα | Περιεχόμενο |
|---|---|
| SPORADIC-E | αζιμουθιακός χάρτης (μονό hop ή μέγιστη απόσταση) ή ορθογώνιος χάρτης, spots με τα πρώτα hops και των δύο σταθμών, νέφη Es στα τετράγωνα Maidenhead, πίνακας hops του IK3XTV, κανόνας 144 MHz |
| BENCHMARK Es | ένα ολόκληρο log ADIF (και άλλων σταθμών): QSO ανά ημέρα και ώρα, skip ανά τομέα, foEs, έλεγχος multi-hop, κίνηση των νεφών |
| IONOSONDES | foEs, foF2 και MUF(D) ζωντανά από τις ιονοσόνδες GIRO (κάθε 15 λεπτά), γράφημα 24 ωρών, MUF του sporadic-E στα 1000-2400 km με τις ζώνες που ανοίγουν, σύγκριση με το foEs που προκύπτει από τα spots |
| Es CLOUDS OVER TIME | νέφη Es βήμα προς βήμα (5-15 λεπτά) σε κελιά 1-4°, ελάχιστο foEs και NmE με τη μέθοδο Chartier 2022, από spots της συνεδρίας, log ADIF ή spots CSV |
| Αλυσίδες multi-hop 50 MHz | μέσα στο SPORADIC-E, Πρόδρομοι multi-hop: πρώτο και τελευταίο σύντομο hop με MUF γύρω στα 50 MHz και κεντρικά hops (συνθήκες του IC8TEM), αλυσίδες από το QTH σας, διάδρομοι σε όλο τον κόσμο και «βρες το νέφος» (μόνο όπου υπάρχουν σταθμοί), προβολή του δικού σας σήματος (ροζ κουκκίδες), προειδοποίηση στο πάνω μέρος, έλεγχος στο BENCHMARK 50 MHz με spots CSV· ίσο διπλό hop έως περίπου 4700 km (hops «2 =», ITU-R P.534-6) |
| FAI | ίχνος σκέδασης των σημείων σκέδασης για ένα ζεύγος σταθμών και καμπύλες ισο-ανάκλασης (IGRF-14) |
| METEOR SCATTER | το πλήρες YA-MS (τελευταία έκδοση) |
| AURORA | οβάλ OVATION, Kp, ηλιακός άνεμος (NOAA SWPC), ίχνος σκέδασης aurora και ισο-ανάκλαση, spots <AU>/<AUR> με τον υπολογισμό |
| DATA COLLECTION | 3 συνεδρίες telnet (cluster της επιλογής σας, RBN, cluster DM4X με PSKReporter), PSKReporter MQTT, WSJT-X UDP, συλλεγμένα spots, αρχείο CALL3 |
| SETTINGS | γενικές επιλογές (σταθμός, γλώσσα, χρώματα, γραμματοσειρά, ήπειρος, ώρα, ενημερώσεις) και κατανομή των spots μεταξύ των καρτελών, με τα φίλτρα και δοκιμή μίας γραμμής |
| ADIF LOG | τετράγωνα που έχουν δουλευτεί και επιβεβαιωθεί, ζώνη προς ζώνη από τα 28 MHz και πάνω |
| SOURCES | πηγές που αναφέρει το πρόγραμμα |
| SUMMARY OF CALCULATION CHOICES / USER MANUAL / TECHNICAL REPORT | τύποι και επιλογές υπολογισμού, λεπτομερές εγχειρίδιο χρήσης, τεχνική έκθεση για τις επιλογές (εξαγώγιμη σε Word) |
| HOP TABLE | πόσα hops χρειάζονται στα 50 MHz από 500 έως 12000 km (βήματα 100 km), με το foEs κάθε hop και τις πηγές (εξαγώγιμο σε Word) |

Κύριες πηγές: G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011)·
https://qsl.net/ic8fax/page4.html· πίνακας hops Es του F. Egano IK3XTV.

## Μεταγλώττιση
Τα προγράμματα εγκατάστασης παράγονται από το GitHub Actions (`.github/workflows/build.yml`) σε κάθε ενημέρωση του κλάδου `release`
(έκδοση από το αρχείο `VERSION`). Σε κάθε push στον `main`: έλεγχος μεταγλώττισης σε Linux, log στον κλάδο `ci-log`
και στιγμιότυπα των καρτελών στον κλάδο `ci-screenshots`.
Τοπικά: `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`· πακέτα Linux με `installer/make-deb.sh`, `make-rpm.sh`, `make-arch.sh`, `make-txz.sh`, `make-appimage.sh`.
Έγγραφα Word: `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`.

## Ευχαριστίες
Για την ανάπτυξη του sporadic-E στα 50 MHz: Johan IW2DNI και Fabio IZ7NLJ.

## Άδεια χρήσης
Το E-LAYER ANALYZER είναι ελεύθερο λογισμικό: μπορείτε να το αναδιανείμετε και να το τροποποιήσετε υπό τους όρους της GNU General Public License έκδοση 3 ([COPYING](COPYING)), όπως και το YA-MS, το οποίο περιέχει το πρόγραμμα. Διανέμεται χωρίς καμία εγγύηση. Τα δεδομένα εξωτερικών πηγών παραμένουν ιδιοκτησία των αντίστοιχων φορέων, υπό τους δικούς τους όρους (για παράδειγμα τα δεδομένα ιονοσονδών GIRO, CC BY-NC-SA 4.0, μόνο για μη εμπορική χρήση)· ο κατάλογος βρίσκεται στην καρτέλα SOURCES.

### Έλεγχος άδειας (23/11/2026)
- **Κώδικας**: GNU GPL-3.0· το `COPYING` είναι το επίσημο, αναλλοίωτο κείμενο του Free Software Foundation, και το GitHub αναγνωρίζει την άδεια.
- **Ενσωματωμένες βιβλιοθήκες**: Avalonia 11.2.3 (MIT), γραμματοσειρά Inter (SIL Open Font License 1.1), .NET runtime (MIT): όλες συμβατές με την GPL-3.0.
- **Δεδομένα που περιέχονται στο πακέτο**: συντελεστές IGRF-14 (IAGA, διανέμονται από τη NOAA NCEI ως κυβερνητικό υλικό που δεν υπόκειται σε πνευματικά δικαιώματα)· `call3.txt` του JTDX (αρχείο διακριτικό κλήσης → locator, πηγή [21]).
- **Δεδομένα που κατεβαίνουν κατά τη λειτουργία του προγράμματος** (δεν περιέχονται στο πακέτο): Natural Earth (κοινό κτήμα)· NOAA SWPC (δεδομένα κυβέρνησης ΗΠΑ, κοινό κτήμα)· ιονοσόνδες GIRO (CC BY-NC-SA 4.0, μόνο για μη εμπορική χρήση)· APRS-IS μόνο για ανάγνωση, χωρίς κωδικό και χωρίς αποστολή πακέτων· δημόσια spots DX cluster, RBN και PSKReporter. Το αρχείο spots μένει στον υπολογιστή του χρήστη.

## Υποστηρίξτε το έργο
Το E-LAYER ANALYZER είναι δωρεάν. Αν σας φαίνεται χρήσιμο, μπορείτε να μου κεράσετε έναν καφέ στο **[Ko-fi](https://ko-fi.com/ic8tem)**.
