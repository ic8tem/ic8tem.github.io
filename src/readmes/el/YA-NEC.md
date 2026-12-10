<!-- src: 403c441b1598 -->
[Italiano](README.md) · **English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# YA-NEC

**Προσομοιωτής συρμάτινων κεραιών NEC-2** για Windows, Linux και macOS (C#, .NET 8, Avalonia).
Από τον Costantino Cerrotta **IC8TEM**.

> *Την ιστορία αυτού του προγράμματος θα τη γράψετε εσείς: με τα σχέδιά σας, τις ιδέες σας, την επινοητικότητά σας, τις ανακαλύψεις σας και τις βεβαιότητές σας.*

Ο υπολογιστικός πυρήνας είναι μετάφραση σε C# του **nec2c** (του NEC-2 του Lawrence Livermore National Laboratory), ελεγμένη σε κάθε έκδοση έναντι του nec2c και του EZNEC. Ανοίγει μοντέλα **NEC (.nec)**, **MMANA (.maa)**, **AutoEZ (.weq)**, **EZNEC (.ez)**, **K6STI YO/AO (.yag, .ant)** και τη δική του μορφή **.yanec**.

Δυνατότητες: σύνθετη αντίσταση, SWR, κέρδος, διαγράμματα ακτινοβολίας 2D και 3D, σάρωση συχνότητας και χάρτης Smith· διόρθωση Leeson για τηλεσκοπικούς σωλήνες (κλιμακωτής διαμέτρου), όπως στο EZNEC· έδαφος (τέλειο, συντελεστής ανάκλασης, Sommerfeld, πλέγμα radials)· μεταβλητές, τύποι και βελτιστοποιητής· περισσότεροι από 40 υπολογιστές (μακριά Yagi DL6WU, Quagi, LPDA, Moxon, hexbeam, πολυζωνικά δίπολα και Yagi, four-square, κατακόρυφες, κάτοπτρα και τροφοδότες, στηρίγματα στοιχείων και άλλα)· κεραίες λήψης και RDF· θόρυβος, G/T και stacking· διάγραμμα ομοαξονικών καλωδίων, γραμμές προσαρμογής και balun· έλεγχοι δεδομένων εισόδου. Κάθε επιλογή υπολογισμού και κάθε πλαίσιο επιλογής εξηγείται στο [εγχειρίδιο](doc/Manuale_d_uso.pdf), διαθέσιμο και μέσα στο πρόγραμμα (καρτέλα Manual). Περισσότερα στο [Wiki](https://github.com/ic8tem/YA-NEC/wiki).

**Γλώσσα:** η διεπαφή είναι διαθέσιμη σε 37 γλώσσες (μενού Language, πάνω δεξιά)· το ίδιο και το Wiki. Το εγχειρίδιο είναι στα ιταλικά.

## Στιγμιότυπα οθόνης

<table><tr><td width="50%" align="center"><a href="docs/screenshots/struttura-3d.png"><img src="docs/screenshots/struttura-3d.png" alt="Τρισδιάστατη δομή με ρεύματα και λοβό"></a><br><sub>Τρισδιάστατη δομή με ρεύματα και λοβό</sub></td><td width="50%" align="center"><a href="docs/screenshots/terreno-reale.png"><img src="docs/screenshots/terreno-reale.png" alt="Πραγματικό έδαφος τύπου HFTA στο προφίλ DEM"></a><br><sub>Πραγματικό έδαφος τύπου HFTA στο προφίλ DEM</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/ricezione-rdf.png"><img src="docs/screenshots/ricezione-rdf.png" alt="Λήψη: RDF, DMF και θόρυβος"></a><br><sub>Λήψη: RDF, DMF και θόρυβος</sub></td><td width="50%" align="center"><a href="docs/screenshots/tolleranze.png"><img src="docs/screenshots/tolleranze.png" alt="Ανοχές κατασκευής (Monte Carlo)"></a><br><sub>Ανοχές κατασκευής (Monte Carlo)</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/cavo-balun.png"><img src="docs/screenshots/cavo-balun.png" alt="Καλώδιο και balun: ρεύμα κοινού ρυθμού"></a><br><sub>Καλώδιο και balun: ρεύμα κοινού ρυθμού</sub></td><td width="50%" align="center"><a href="docs/screenshots/yagi-incrociate.png"><img src="docs/screenshots/yagi-incrociate.png" alt="Διασταυρωμένες Yagi: RHCP, LHCP, αξονικός λόγος"></a><br><sub>Διασταυρωμένες Yagi: RHCP, LHCP, αξονικός λόγος</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/vento.png"><img src="docs/screenshots/vento.png" alt="Μηχανικοί υπολογισμοί: άνεμος (NTC 2018)"></a><br><sub>Μηχανικοί υπολογισμοί: άνεμος (NTC 2018)</sub></td><td width="50%" align="center"><a href="docs/screenshots/divisori.png"><img src="docs/screenshots/divisori.png" alt="Διαιρέτες ισχύος και γραμμές φάσης"></a><br><sub>Διαιρέτες ισχύος και γραμμές φάσης</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/carichi-hf.png"><img src="docs/screenshots/carichi-hf.png" alt="Φορτία HF: παγίδες (traps) και πηνία"></a><br><sub>Φορτία HF: παγίδες (traps) και πηνία</sub></td><td width="50%" align="center"><a href="docs/screenshots/smith.png"><img src="docs/screenshots/smith.png" alt="Χάρτης Smith"></a><br><sub>Χάρτης Smith</sub></td></tr></table>

## Τι νέο υπάρχει στην 1.7

- **Νέοι υπολογιστές**: Yagi HF 2-3 στοιχείων με οδηγό συντονισμού, διπλοζωνική interlaced Yagi, πολυζωνική κατακόρυφη με traps, inverted L / T για τα 160 m, half-sloper στον πύργο, ευρυζωνικό δίπολο, πολυζωνικό δίπολο με ρελέ, γραμμική φόρτιση, σύρμα συντονισμένο σε αρμονικές, gamma match και προσαρμογή με stub με τον χάρτη Smith.
- **Πολυζωνική quad** με τις γραμμές των μη τροφοδοτούμενων ζωνών και γραμμές αποσύζευξης· **μαγνητικός βρόχος** ορθογώνιος, με σπείρες παράλληλα, με μετασχηματιστή και κύκλωμα L· **Συρμάτινες κεραίες** με υλικό σύρματος και FT-82-43.
- **Stack** με την ενεργό επιφάνεια· **SWR** που δείχνει από ποια πλευρά βρίσκεται το R· **Πραγματικό έδαφος** με γωνίες εκπομπής προς ένα locator· απόδοση στους υπολογιστές με πηνία και traps· νέα καρτέλα **Συμβουλές**.
- **1.7.1**: ύψη με δυνατότητα κλικ στην τρισδιάστατη δομή· στα Διαγράμματα η απόσταση ενός stack αλλάζει σε πραγματικό χρόνο.
- **1.7.2 (ασφάλεια)**: η αυτόματη ενημέρωση εγκαθιστά μόνο πακέτα υπογεγραμμένα από το YA-NEC· σκόπιμα προετοιμασμένα αρχεία δεν κλείνουν πλέον το πρόγραμμα.

Τα νέα των προηγούμενων εκδόσεων (1.1 έως 1.6) βρίσκονται στις [σημειώσεις έκδοσης](https://github.com/ic8tem/YA-NEC/releases), στο [Wiki](https://github.com/ic8tem/YA-NEC/wiki) και στο εγχειρίδιο.

## Λήψη

Από τη σελίδα **[Releases](https://github.com/ic8tem/YA-NEC/releases)** κατεβάστε το zip για την πλατφόρμα σας, αποσυμπιέστε το σε **φάκελο με δικαίωμα εγγραφής** (για παράδειγμα `C:\YA-NEC` ή `~/YA-NEC`) και εκτελέστε το `YA-NEC.exe` (Linux και macOS: `YA-NEC`). Δεν χρειάζεται εγκατάσταση .NET. Οι ρυθμίσεις και τα δεδομένα μένουν στον φάκελο `data` δίπλα στο πρόγραμμα: χωρίς AppData, χωρίς μητρώο (registry).

| Σύστημα | Πακέτο |
|---|---|
| Windows 10/11 64-bit | `YA-NEC-<version>-windows-x64-portatile.zip` |
| Windows 10/11 32-bit | `YA-NEC-<version>-windows-x86-portatile.zip` |
| Windows on ARM (Snapdragon) | `YA-NEC-<version>-windows-arm64-portatile.zip` |
| Windows 7 SP1, 8, 8.1 (.NET 6) | `YA-NEC-<version>-windows7-x64-portatile.zip`, `-windows7-x86-portatile.zip` (απαιτούνται οι ενημερώσεις KB2533623 και KB2999226) |
| Linux x86_64 | `YA-NEC-<version>-linux-x64.tar.gz` |
| Linux ARM64 (Raspberry Pi OS 64-bit, άλλα aarch64) | `YA-NEC-<version>-linux-arm64.tar.gz` |
| Linux ARM 32-bit (Raspberry Pi OS 32-bit, armv7l) | `YA-NEC-<version>-linux-armv7l.tar.gz` |
| Alpine και άλλα Linux με musl | `YA-NEC-<version>-alpine-x64.tar.gz`, `-alpine-arm64.tar.gz` |
| macOS Apple Silicon (M1-M4) | `YA-NEC-<version>-mac-apple-silicon-app.zip` |
| macOS Intel | `YA-NEC-<version>-mac-intel-app.zip` |

Κάθε zip συνοδεύεται από το άθροισμα ελέγχου `.sha256`.

- **Linux**: μετά την αποσυμπίεση, `chmod +x YA-NEC` αν χρειάζεται· απαιτούνται τα `libfontconfig1` και `libicu` (υπάρχουν ήδη στις διανομές desktop).
- **macOS**: το πρόγραμμα δεν είναι υπογεγραμμένο από την Apple. Μετά την αποσυμπίεση, στο Terminal: `xattr -dr com.apple.quarantine ~/YA-NEC` (ο φάκελος που αποσυμπιέσατε), έπειτα `~/YA-NEC/YA-NEC`.

## Αυτόματη ενημέρωση

Το πρόγραμμα ελέγχει εδώ για νέα έκδοση 10 δευτερόλεπτα μετά την εκκίνηση και στη συνέχεια κάθε 3 λεπτά. Αν υπάρχει, την κατεβάζει και επαληθεύει το άθροισμα ελέγχου SHA-256 και, από την 1.7.2, την **υπογραφή YA-NEC** (ECDSA P-256): χωρίς υπογραφή, ή με λανθασμένη, δεν εγκαθίσταται τίποτα. Η νέα έκδοση ξεκινά με την επανεκκίνηση, την οποία κάνει μόνο του το πρόγραμμα, ανοίγοντας ξανά το μοντέλο· η προηγούμενη διατηρείται στο `data/aggiornamenti/precedente-<version>`, οι ρυθμίσεις και τα μοντέλα δεν αγγίζονται. Μπορεί να απενεργοποιηθεί στις **Ρυθμίσεις > Ενημέρωση**.

**Εξαίρεση: πακέτα Debian/Ubuntu (.deb) και Fedora/openSUSE (.rpm).** Όταν είναι διαθέσιμα, θα εγκαθίστανται σε φακέλους συστήματος με δικαιώματα διαχειριστή, οπότε το πρόγραμμα δεν μπορεί (και δεν πρέπει) να αλλάξει τον εαυτό του: θα ενημερώνονται με τον διαχειριστή πακέτων. Σε αυτά τα πακέτα η αυτόματη ενημέρωση είναι απενεργοποιημένη, και οι Ρυθμίσεις το αναφέρουν.

## Μεταγλώττιση από τον πηγαίο κώδικα

Απαιτείται .NET 8 SDK. Windows: `compila.bat` (πρόγραμμα στο `build\win-x64`), `compila.bat /distribuzione` για την αυτόνομη έκδοση, `compila_win7.bat` για Windows 7. Linux και macOS: `./compila.sh`. Λεπτομέρειες στο [LEGGIMI.txt](LEGGIMI.txt) (στα ιταλικά).

## Ευχαριστίες και άδεια χρήσης

**GPL-3.0-or-later** ([LICENSE](LICENSE), [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)), όπως τα nec2c και xnec2c από τα οποία προέρχεται ο πυρήνας. Το YA-NEC υπάρχει χάρη στη δουλειά συναδέλφων ραδιοερασιτεχνών και ερευνητών: ο πλήρης κατάλογος βρίσκεται στο [CREDITI.txt](CREDITI.txt) και στην καρτέλα **Credits**. Ευχαριστίες στον Luis IV3PRK για τις δωρεάν δημοσιεύσεις στον ιστότοπό του. Το όνομα "YA-NEC", το λογότυπο και η υπογραφή IC8TEM δεν παραχωρούνται για εμπορική χρήση, και οι τροποποιημένες εκδόσεις πρέπει να διανέμονται με άλλο όνομα: πρόσθετοι όροι (ενότητα 7 της GPL) στο [TERMINI-AGGIUNTIVI.txt](TERMINI-AGGIUNTIVI.txt).

## Επικοινωνία

ic8tem@gmail.com · [QRZ](https://www.qrz.com/db/ic8tem) · [Ομάδα Facebook](https://www.facebook.com/groups/1675310160982493) · δωρεές: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)
