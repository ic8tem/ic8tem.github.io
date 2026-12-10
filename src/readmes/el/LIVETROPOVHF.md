<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**Τροποσφαιρική διάδοση VHF/UHF σε πραγματικό χρόνο για ραδιοερασιτέχνες — από τον IC8TEM**

Το LIVETROPOVHF βάζει σε έναν χάρτη την πρόβλεψη tropo και ό,τι πραγματικά συμβαίνει στον αέρα από τα 144 MHz και πάνω.

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## Τι κάνει
- **Πρόβλεψη** – χάρτες tropo Hepburn και F5LEN, συγχωνευμένοι σε παγκόσμια κλίμακα· ισοβαρείς, ισόθερμες 850 hPa και θερμοκρασιακή αναστροφή (Open-Meteo).
- **Ζωντανά** – spots από DX clusters (ON0DXK, DXMAPS με RBN skimmer, S50CLX), RBN και DM4X, PSKReporter (MQTT), οι δικές σας αποκωδικοποιήσεις WSJT-X / JTDX / MSHV (UDP), QSO που συνάγονται από RR73/73.
- **Καθαρά δεδομένα** – μόνο 144 MHz και πάνω (το GRAVES 143.050 διατηρείται)· meteor scatter, EME, QO-100 και ψεύτικοι ακροατές φιλτράρονται· διαδρομές άνω των 1000 km κρατούνται σε αναμονή μέχρι να επιβεβαιωθούν.
- **Locators** – πάντα 6 χαρακτήρες: CALL3.TXT, χειροκίνητες καταχωρίσεις, αρχεία σε επίπεδα, αυτόματες διορθώσεις από DM4X/RBN, ενημερώσεις MMMonVHF και G7VRD ως τελευταία πηγή.
- **Δική του πρόβλεψη (πειραματική, 1.2.0)** – χάρτης κέρδους υπολογισμένος από κατακόρυφα προφίλ GFS (Bean & Dutton, Kerr), πρόβλεψη σήματος μεταξύ δύο σταθμών πάνω σε έδαφος Copernicus GLO-30 (SRTM1 πριν από την 1.3.2) (περίθλαση, troposcatter, ducts, θόρυβος ITU-R P.372), προαιρετικές ισοϋψείς κέρδους, ισοβαρείς και γραμμές αναστροφής. Και στο build για Windows 7 από την 1.2.3.
- **Καρτέλες (πέντε ομάδες)** – Χάρτης· Προβλέψεις (δική του β, Hepburn, F5LEN)· GRAVES· Δεδομένα & πηγές· Οδηγοί. Παλαιότερη λίστα: Χάρτης, Hepburn, F5LEN, Πρόβλεψη (πειραματική), GRAVES, Ύποπτες αναφορές (αυτοεκπαιδευόμενες), Συλλογή δεδομένων, τρία τεχνικά εγχειρίδια με πηγές.
- **Φορητό** – όλα δίπλα στο πρόγραμμα (LIVETROPOVHF.ini, LIVETROPOVHF.db, Dati\\): χωρίς μητρώο (registry), χωρίς AppData. Διεπαφή σε 36 γλώσσες.

## Λήψη
Κατεβάστε την τελευταία έκδοση από τα **[Releases](../../releases/latest)**:
- **Windows 10/11**: `LIVETROPOVHF-…-windows-x64-setup.exe` (εγκαθίσταται στο `C:\LIVETROPOVHF`, χωρίς δικαιώματα διαχειριστή) ή το φορητό zip· υπάρχουν και builds x86 και ARM64.
- **Windows 7 SP1 / 8.1**: `LIVETROPOVHF-…-windows7-x64-setup.exe` (ή x86, ή το φορητό zip): ένα εγγενές build .NET Framework 4.8.
- **Linux**: `.deb`, `.rpm`, Arch `.pkg.tar.zst`, Slackware `.txz`, `AppImage`, `tar.gz`· **Raspberry Pi** 64/32 bit· **Alpine**.
- **Mac**: `.dmg` για Apple Silicon ή Intel.

Για μεταγλώττιση από τον πηγαίο κώδικα σε Windows: διπλό κλικ στο `build-win64.bat` (εγκαθιστά τοπικά το .NET 10 SDK αν λείπει).

## Windows 7 SP1 / 8.1
Το κανονικό build για Windows χρησιμοποιεί .NET 10, το οποίο δεν ξεκινά σε Windows 7 (*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*)· ούτε τα πακέτα .NET 6 της 1.0.1 ξεκινούσαν σε όλα τα Windows 7.
- Από την **1.0.2** τα πακέτα **`-windows7-x64`** και **`-windows7-x86`** (setup ή φορητό zip) είναι ξεχωριστό πρόγραμμα γραμμένο για **.NET Framework 4.8** με παράθυρο WinForms (φάκελος `Win7` στον πηγαίο κώδικα). Ο πυρήνας, ο χάρτης και η προβολή GRAVES είναι ο ίδιος κώδικας με το κανονικό build· το παράθυρο και η σχεδίαση (GDI+) έχουν ξαναγραφτεί. Ίδιες καρτέλες, ίδιες 36 γλώσσες.
- Χρειάζεται το **Microsoft .NET Framework 4.8** (περιλαμβάνεται στα Windows 10/11, δωρεάν λήψη για Windows 7 SP1 και 8.1): το setup ελέγχει και ανοίγει τη σελίδα λήψης της Microsoft αν λείπει.
- Λείπουν στα Windows 7: η ανάγνωση OCR των αξόνων των χαρτών και ο πάγκος χειροκίνητης βαθμονόμησης (οι περιοχές Hepburn και F5LEN έχουν εργοστασιακά όρια, οπότε στην πράξη δεν αλλάζει τίποτα).
- Αν εγκαταστήσατε την 1.0.0 ή την 1.0.1 σε Windows 7, κατεβάστε χειροκίνητα το setup `windows7` και εγκαταστήστε το πάνω από το παλιό. Οι ρυθμίσεις και τα δεδομένα διατηρούνται· από εκεί και πέρα οι ενημερώσεις είναι αυτόματες. Λεπτομέρειες: [Wiki – Windows 7 και 8.1](../../wiki/Windows-7-e-8.1).

## Αυτόματες ενημερώσεις
Κάθε 30 λεπτά το πρόγραμμα ελέγχει το τελευταίο Release και, αν είναι νεότερο, κατεβάζει το φορητό πακέτο για την πλατφόρμα του και αντικαθιστά αθόρυβα τα δικά του αρχεία· η νέα έκδοση ξεκινά στην επόμενη εκκίνηση. Οι ρυθμίσεις, το αρχείο, το `Dati\` και το `CALL3.TXT` δεν αγγίζονται ποτέ.

## Τεκμηρίωση
- [Wiki](../../wiki) – γρήγορη εκκίνηση, κριτήρια απόρριψης, χρώματα χάρτη.
- [CHANGELOG.md](CHANGELOG.md) – ιστορικό εκδόσεων.
- Στο πρόγραμμα: καρτέλες *Funzionamento*, *Costruzione della mappa*, *Come si forma la tropo* (στα ιταλικά, εξαγώγιμες σε Word).

## Ευχαριστίες
Χάρτες tropo: W. R. Hepburn (DX Info Centre), F5LEN. Καιρός: NOAA GFS (NOMADS) και Open-Meteo· ραδιοκλίμα από ECMWF ERA5 μέσω Open-Meteo (Copernicus Climate Change Service, CC BY 4.0). Έδαφος: Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 και © Airbus Defence and Space GmbH 2014–2018, παρέχεται στο πλαίσιο του COPERNICUS από την Ευρωπαϊκή Ένωση και την ESA). Μοντέλα διάδοσης: NTIA/ITS Irregular Terrain Model (έργο της κυβέρνησης ΗΠΑ), ITU-R P.452, P.617, P.453, NBS TN101. Ακτογραμμές: Natural Earth. Spots: DX clusters, Reverse Beacon Network, DM4X, PSKReporter. Βάση δεδομένων διακριτικών κλήσης: CALL3.TXT / MMMonVHF, G7VRD locator API. Δεδομένα GRAVES: PE1ITR και το έργο YA-MS.

Ευχαριστίες στον **I5MZY Massimo Zannoni** για τις δοκιμές σε Windows 7 και Windows 8.

## Άδεια χρήσης
Το LIVETROPOVHF είναι ελεύθερο λογισμικό υπό την **GNU General Public License v3.0** ([LICENSE](LICENSE)): μπορείτε να το χρησιμοποιείτε, να το μελετάτε, να το μοιράζεστε και να το τροποποιείτε· οι τροποποιημένες εκδόσεις που διανέμετε πρέπει να παραμένουν υπό GPL-3.0 μαζί με τον πηγαίο κώδικά τους. Χωρίς εγγύηση.

Στοιχεία τρίτων (όλα συμβατά με GPL-3.0): Avalonia (MIT), MQTTnet (MIT), Microsoft.Data.Sqlite και System.Text.Json (MIT), SQLite (κοινό κτήμα), μεταφορά του ITM από κώδικα NTIA/ITS (έργο της κυβέρνησης ΗΠΑ). Τα δεδομένα κατεβαίνουν κατά την εκτέλεση από τους παρόχους τους και δεν αναδιανέμονται εδώ (δεδομένα ITU-R, Copernicus DEM, GFS, ERA5, χάρτες και δίκτυα spots διατηρούν τους δικούς τους όρους).

---
*Λογισμικό για ραδιοερασιτεχνική χρήση. Οι προβλέψεις είναι ενδείξεις, όχι εγγυήσεις.*
