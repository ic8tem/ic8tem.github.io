<!-- src: 66179f479ff2 -->
# YA-GT

![YA-GT](assets/screenshot-linux.jpg)

YA-GT arată pe o hartă a lumii cine vă aude indicativul și pe cine auziți voi, cu o **bulă SNR bine vizibilă** pentru fiecare stație, împreună cu QSO-urile voastre din LoTW, QLog și alte loguri de stație, decodările voastre UDP, greyline-ul, propagarea KC2G și aurora NOAA. **Fiecare funcție este un strat al hărții** care poate fi activat sau dezactivat.

Interfață în **37 de limbi** (aceleași ca în toate programele IC8TEM): limba sistemului la prima pornire, apoi o alegeți în *Setări > Limbă*.

De **Costantino Cerrotta • IC8TEM** — ccerrotta@gmail.com · ic8tem@gmail.com · [qrz.com/db/ic8tem](https://www.qrz.com/db/ic8tem) · [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)

- **Fereastra de pornire**: indicativul și locatorul de 6 caractere (centrul hărții azimutale, distanța și azimutul fiecărui spot).
- **Hartă**: Mercator sau azimutală echidistantă centrată pe locatorul vostru; zoom cu rotița, tragere pentru deplasare, dublu clic pentru vederea completă; treceți cu mouse-ul peste o bulă pentru detalii. Lista derulantă **Reîmprospătare date**: 1, 3, 5, 10, 15 sau 30 de minute.
- **Straturi**: m-au auzit (bule SNR dreptunghiulare, chenar albastru) · i-am auzit (chenar violet) · decodările mele UDP (bulă ovală de gând, o formă diferită) · trasee pe cerc mare · grila Maidenhead · greyline · KC2G MUF/foF2 · aurora NOAA (OVATION) · pătrate LoTW · QSO-uri din QLog și alte loguri.
- **Surse**: PSKReporter MQTT (plus istoricul HTTP din ultima oră), Reverse Beacon Network (porturile 7000/7001), clusterul telnet DM4X `dm4x.ddns.net:8500`, al doilea cluster telnet DXMAPS `dxmaps.com:7300` cu rețeaua de skimmere comutabilă, protocolul UDP WSJT-X cu **releu UDP bidirecțional** către una sau mai multe destinații `host:port`: pachetele trec nemodificate (inclusiv QSO-urile înregistrate, astfel încât QLog înregistrează singur QSO-ul) și răspunsurile se întorc la programul de moduri digitale.
- **Pozițiile stațiilor**: fișierul **CALL3.TXT** inclus, de ~18 MB (LIVETROPOVHF îmbinat cu bazele de date de locatoare ale MSHV-IC8TEM), un singur fișier universal; corecțiile de pe web sunt scrise în el; căutări automate (G7VRD) la fiecare 6 ore; poziția țării din cty.dat ca ultimă soluție.
- **LoTW** (din LoTW Grid Map v2): portocaliu = lucrat, verde = confirmat LoTW, albastru = doar QSL, gri = confirmat pe **fiecare** dintre 80, 40, 30, 20, 17, 15, 12 și 10 m (60 m exclus); grupurile Toate, HF 80-10 m, VHF, UHF și benzi individuale. Parola nu este salvată niciodată.
- **QLog**: citește o copie a `qlog.db` (tabelul `contacts`), nu modifică niciodată fișierul QLog.
- **Verificare UDP**: citește și, la cerere, corectează setările UDP ale WSJT-X, JTDX, MSHV, MadModem, Aurora, N1MM Logger+, CQRLOG și QLog (doar când sunt închise, după o copie de siguranță); și la pornire.
- **Alte loguri de stație**: ADIF/ADX (WSJT-X, JTDX, MSHV, Logger32…), Cabrillo, SQLite (Log4OM 2/1, N1MM Logger+, KLog, MacLoggerDX), Access pe Windows (DXKeeper, ACLog, Swisslog, HRD), MySQL/MariaDB (CQRLOG, HRD), API-urile Wavelog/Cloudlog și QRZ Logbook. Fișierele altor programe nu sunt modificate niciodată: bazele de date sunt citite dintr-o copie.
- **Fila Propagare (experimentală)**: clic pe o bulă (sau tastați un locator) pentru o prognoză **VOACAP** către acea stație, folosind un port în C# al DVOACAP de VE3NEA (MIT), verificat pe cazurile sale de test. 24 de ore UTC × benzile 160-10 m (culoare = fiabilitate, număr = SNR median în 2500 Hz), MUF-ul circuitului, cea mai bună bandă pe oră; cale scurtă sau lungă, eu emit sau eu recepționez, mod cu SNR necesar, putere, zgomot local; eSSN zilnic de la KC2G (SSN prezis de NOAA sau manual ca rezervă) și Kp NOAA; **prognoză vs auzit**: spoturile din ultima oră corectează orele din jurul momentului actual; antena voastră din modele predefinite (dipol, V inversat, verticale λ/4 și 5/8 λ, Yagi cu 2-6 elemente cu curenți din impedanțe mutuale, Moxon, quad, delta loop) deasupra solului ales, fișiere de antenă VOACAP (tipurile 11, 13, 14), o antenă pe bandă, sau **pe terenul real** (calculul în stil HFTA al YA-NEC pe un profil Copernicus GLO-30 spre stație); **export pentru voacapl** (`voacapx.dat`) și VOACAP pentru Windows (`.voa`), cu antena voastră ca fișier de tip 14 (`ya-gt.ant`). Model median lunar: fără Es, scatter, aurora, TEP, intensificare pe greyline sau furtuni în curs.
- **Actualizări automate** de pe GitHub la fiecare 3 minute (pachete semnate; YA-GT.ini, CALL3.TXT și Dati nu sunt atinse niciodată).
- **Instalare**: setup sau zip portabil pentru Windows 10/11; tar.gz Linux x86_64/aarch64 sau pachet Flatpak (`flatpak install --user ./YA-GT-…-linux-x86_64.flatpak`); Mac (macOS 14+, Apple Silicon sau Intel) dmg/zip sau Homebrew `brew install --cask ic8tem/tap/ya-gt`; pachete Windows 7 SP1/8.1 pentru .NET Framework 4.8. Toate datele rămân lângă program, nimic în AppData.

Mulțumiri conform celor enumerate mai sus.
