<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT, ηπειρωτικός χάρτης](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

Έλεγχος περιστροφέα (rotator) κεραίας με αζιμουθιακό χάρτη, για Windows (και 7), Linux, Raspberry Pi και Mac.
Από τον Costantino Cerrotta IC8TEM, άδεια GPL-3.0-or-later. Πρώτη δημόσια έκδοση 0.1.0, **πειραματική**.

## Τι κάνει

- **Αζιμουθιακός ισαπέχων χάρτης** με κέντρο το locator σας, σε δύο γενικές διατάξεις: **ηπειρωτικός** (ακτίνα της επιλογής σας, ζουμ με τον τροχό του ποντικιού, τετράγωνα) και **παγκόσμιος**. Δείχνει ξηρά, ακτές και σύνορα (Natural Earth), κύκλους απόστασης, τη greyline, Ήλιο και Σελήνη, τον λοβό της κεραίας με το εύρος δέσμης που επιλέγετε και την κατεύθυνση που δόθηκε ως εντολή. Ένα κλικ σε ένα σημείο δίνει το locator, την απόσταση και το αζιμούθιό του· ένα διπλό κλικ στρέφει την κεραία.
- **Περιστροφείς**: Prosistel (D και Combi-Track), Yaesu GS-232A/B (και k3ng, ERC και παρόμοιοι), SPID Rot1Prog/Rot2Prog, EasyComm I/II, Hy-Gain DCU-1 / Rotor-EZ, και οποιοσδήποτε περιστροφέας Hamlib μέσω **rotctld**. Τα πρωτόκολλα έχουν ξαναγραφτεί από τους drivers του Hamlib.
- **Διαδρομή και overlap**: η προεπιλεγμένη διαδρομή είναι αυτή του driver (0–360°, 0–450°, −180…540°)· με το rotctld διαβάζεται από τον ρυθμισμένο περιστροφέα. Μπορεί επίσης να πληκτρολογηθεί χειροκίνητα (450, 500, 540°…). Με overlap το πρόγραμμα επιλέγει τη συντομότερη στροφή και, όταν ο περιστροφέας έχει περάσει τις 360°, εμφανίζει την προειδοποίηση **OVERLAP**.
- **Απαγορευμένοι τομείς**: η κεραία δεν στρέφεται ποτέ προς αυτούς ούτε περνά μέσα από αυτούς. Μια εντολή που τους χρειάζεται απορρίπτεται με προειδοποίηση.
- **Ορίζοντας εδάφους** (προαιρετικός, μόνο για πληροφόρηση). Χρησιμοποιεί υψόμετρα Copernicus DEM GLO-90 μέσω Open-Meteo. Σας προειδοποιεί όταν στρέφετε προς σημείο όπου ο ορίζοντας είναι κλειστός, αλλά δεν σας σταματά.
- **Παρακολούθηση (tracking)** της Σελήνης (εφημερίδες YAEC), του Ήλιου, δορυφόρων και ραδιοπηγών (πίνακας YAEC).
  - Οι δορυφόροι χρησιμοποιούν SGP4 (SGP.NET), με κεπλεριανά στοιχεία CelesTrak που ενημερώνονται αυτόματα και συχνότητες SatNOGS διορθωμένες για Doppler.
  - Χωρίς περιστροφέα ανύψωσης, η παρακολούθηση γίνεται μόνο σε αζιμούθιο.
- **Εντολές από άλλα προγράμματα**:
  - PstRotator UDP (θύρα 12000)
  - N1MM Logger+ (12040)
  - Win-Test (9871)
  - AirScout (9872): η παρακολούθηση αεροσκαφών λειτουργεί και χωρίς ανύψωση
  - WSJT-X/JTDX/MSHV μέσω UDP (2237)
  - τα αρχεία κατάστασης `wsjtx_status.txt` (WSJT-X, JTDX, NBMODES-IC8TEM) και `mshv_status.txt` (MSHV): όταν επιλέγετε έναν σταθμό στο πρόγραμμα FT8, η κεραία στρέφεται προς αυτόν, αν το επιτρέπουν τα όρια.
- **CALL3.TXT**: αναζήτηση διακριτικό κλήσης → locator, ενημερωμένη από τις ίδιες πηγές με το LIVETROPOVHF. Οι χειροκίνητες καταχωρίσεις μένουν στην κορυφή.

![YA-ROT, παγκόσμιος χάρτης με παρακολούθηση της Σελήνης](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## Εγχειρίδιο

Το εγχειρίδιο (στα ιταλικά) βρίσκεται στο [wiki](https://github.com/ic8tem/YA-ROT/wiki): εγκατάσταση, πρώτη εκκίνηση, περιστροφείς, όρια και overlap, χάρτης, παρακολούθηση, άλλα προγράμματα, CALL3.TXT, δεδομένα και αρχεία.

📄 [Οδηγός Raspberry (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Οδηγός Arduino/ESP32 (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## Μεταγλώττιση

Χρειάζεστε το [.NET 8 SDK](https://dotnet.microsoft.com/download).

- Windows 10/11: `compila.bat` (ή `avvia.bat`, που κάνει τη μεταγλώττιση στην πρώτη εκκίνηση)
- Windows 7/8: `compila_win7.bat`
- Linux, Raspberry Pi, Mac: `./compila.sh`

Όλα τα δεδομένα (ρυθμίσεις, χάρτες, CALL3.TXT, TLE, ορίζοντας, log) βρίσκονται στον φάκελο `Dati` δίπλα στο πρόγραμμα, ποτέ στο AppData.

## Ευχαριστίες

- Πρωτόκολλα περιστροφέων: [Hamlib](https://github.com/Hamlib/Hamlib) (driver Prosistel του IZ7CRX, gs232a, spid, easycomm, rotorez).
- Δορυφόροι: [SGP.NET](https://github.com/parzivail/SGP.NET) (MIT), [CelesTrak](https://celestrak.org), [SatNOGS DB](https://db.satnogs.org).
- Χάρτες: [Natural Earth](https://www.naturalearthdata.com) (κοινό κτήμα).
- Υψόμετρα: Copernicus DEM GLO-90 (© DLR και Airbus, παρέχεται στο πλαίσιο του Copernicus) μέσω [Open-Meteo](https://open-meteo.com).
- Μηνύματα Win-Test/AirScout: [AirScout](https://github.com/dl2alf/AirScout) του DL2ALF.
- Σελήνη, Ήλιος και ραδιοπηγές: YAEC του IC8TEM.

## Ευχαριστίες

- IU6PPX Cristian και IC8FAX Giacobbe για την ιδέα και το αίτημα για το πρόγραμμα.
- IK7FPV Giuseppe (Pino) και IK7IMK Nicola για τις πρώτες δοκιμές και τη βοήθειά τους.
- IU5HIU Simona για τις δοκιμές σε Linux και τη βοήθειά της: χάρη σε αυτήν το YA-ROT έχει λίστα σειριακών θυρών που ανανεώνεται μόνη της, διακομιστή και θύρα rotctld στην πρώτη ρύθμιση, επιλογές γραμμής εντολών (--help, --version, --view-cfg, --force-setup), προειδοποίηση όταν οι ρυθμίσεις δεν αποθηκεύονται και αυτόματη δοκιμή με πραγματικά κλικ ποντικιού.
