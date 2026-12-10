<!-- src: 9151d8fadf9f -->
# E-LAYER ANALYZER

**E-LAYER ANALYZER** – analiza modurilor de propagare VHF care implică stratul E: E sporadic (inclusiv multi-hop și intercontinental), FAI, meteor scatter (cu programul YA-MS integrat) și aurora radio.
De Costantino Cerrotta IC8TEM. .NET 8 + Avalonia, același aspect ca YA-MS.
Fără date în AppData: totul rămâne în folderul `data` de lângă program.

## Distribuții și actualizări

| Sistem | Pachet (pagina Releases) | Actualizare automată |
|---|---|---|
| Windows 10 și 11: 64 de biți, 32 de biți, ARM64 (Snapdragon) | `-win-x64-setup.exe`, `-win-x86-`, `-win-arm64-` sau zip-urile portabile | da |
| Windows 7 SP1, 8 și 8.1 (64 și 32 de biți, .NET 6) | `-win7-x64-setup.exe`, `-win7-x86-` sau zip-urile portabile `-win7-...` | da |
| Mac Apple Silicon și Intel | `-osx-arm64.dmg`, `-osx-x64.dmg` sau `-app.zip` | da |
| Orice Linux x86_64 și aarch64 | `.AppImage` sau `-linux-x64-portatile.tar.gz`, `-linux-arm64-portatile.tar.gz` | da |
| Raspberry Pi OS 64 și 32 de biți, Linux armv7l | `-linux-arm64-`, `-linux-arm-`, `-linux-armv7l-portatile.tar.gz` | da |
| Alpine Linux (musl) x86_64 și aarch64 | `-alpine-x64-portatile.tar.gz`, `-alpine-arm64-portatile.tar.gz` | da |
| Debian, Ubuntu, Mint, Raspberry Pi OS | `_amd64.deb`, `_arm64.deb`, `_armhf.deb` | **nu**: instalați noul `.deb` |
| Fedora, openSUSE | `.x86_64.rpm`, `.aarch64.rpm`, `.armv7hl.rpm` | **nu**: instalați noul `.rpm` |
| Arch, Manjaro, EndeavourOS, Arch Linux ARM | `-x86_64.pkg.tar.zst`, `-aarch64.pkg.tar.zst` | **nu**: instalați noul pachet |
| Slackware x86_64 și ARM64 | `-x86_64-1_ic8tem.txz`, `-aarch64-1_ic8tem.txz` | **nu**: `upgradepkg` cu noul pachet |
| FreeBSD amd64 | `-freebsd-amd64-sperimentale.tar.gz` (**experimental, netestat**) | da, dacă programul pornește |

Actualizările automate, silențioase, funcționează cu toate pachetele **cu excepția celor ale managerilor de pachete de sistem** (`.deb`, `.rpm`, Arch, Slackware): acolo programul anunță noua versiune, pe care o instalați cu noul pachet, ca prima dată.
Nu există versiuni pentru Linux i686 (PC-uri pe 32 de biți) și OpenBSD, deoarece .NET nu există pentru aceste sisteme.

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

| Filă | Conținut |
|---|---|
| SPORADIC-E | hartă azimutală (salt unic sau distanță maximă) sau hartă dreptunghiulară, spoturi cu primele salturi ale ambelor stații, nori Es pe pătratele Maidenhead, tabelul de salturi al lui IK3XTV, regula de 144 MHz |
| BENCHMARK Es | un log ADIF întreg (și al altor stații): QSO-uri pe zile și ore, skip pe sectoare, foEs, verificare multi-hop, deplasarea norilor |
| IONOSONDE | foEs, foF2 și MUF(D) în timp real de la ionosondele GIRO (la fiecare 15 minute), grafic pe 24 de ore, MUF pentru E sporadic la 1000-2400 km cu benzile care se deschid, comparație cu foEs derivat din spoturi |
| NORI Es ÎN TIMP | nori Es pas cu pas (5-15 minute) pe celule de 1-4°, foEs minim și NmE cu metoda Chartier 2022, din spoturile sesiunii, un log ADIF sau spoturi CSV |
| Lanțuri multi-hop 50 MHz | în SPORADIC-E, Precursori multi-hop: primul și ultimul salt scurt cu o MUF în jur de 50 MHz și salturi centrale (condițiile lui IC8TEM), lanțuri de la QTH-ul vostru, coridoare în toată lumea și «găsește norul» (doar unde există stații), proiecția propriului semnal (puncte roz), avertizare în partea de sus, verificare în BENCHMARK 50 MHz cu spoturi CSV; salt dublu egal până la aproximativ 4700 km (salturi «2 =», ITU-R P.534-6) |
| FAI | urma de scatter a punctelor de împrăștiere pentru o pereche de stații și curbe de izo-reflexie (IGRF-14) |
| METEOR SCATTER | YA-MS complet (ultima versiune) |
| AURORA | ovalul OVATION, Kp, vântul solar (NOAA SWPC), urma de scatter auroral și izo-reflexie, spoturi <AU>/<AUR> cu calculul |
| COLECTARE DATE | 3 sesiuni telnet (cluster la alegere, RBN, cluster DM4X cu PSKReporter), PSKReporter MQTT, WSJT-X UDP, spoturi colectate, arhiva CALL3 |
| SETĂRI | opțiuni generale (stație, limbă, culori, font, continent, oră, actualizări) și repartizarea spoturilor între file, cu filtrele și un test pe un rând |
| LOG ADIF | pătrate lucrate și confirmate, bandă cu bandă de la 28 MHz în sus |
| SURSE | sursele citate de program |
| REZUMATUL OPȚIUNILOR DE CALCUL / MANUAL DE UTILIZARE / RAPORT TEHNIC | formule și opțiuni de calcul, manual de utilizare detaliat, raport tehnic despre opțiuni (exportabil în Word) |
| TABEL DE SALTURI | câte salturi sunt necesare pe 50 MHz de la 500 la 12000 km (pași de 100 km), cu foEs-ul fiecărui salt și sursele (exportabil în Word) |

Surse principale: G. Cerrotta IC8FAX, C. Cerrotta IC8TEM, "IL F.A.I., quello strano fenomeno del dopo E-sporadico" (2011);
https://qsl.net/ic8fax/page4.html; tabelul de salturi Es al lui F. Egano IK3XTV.

## Compilare
Programele de instalare sunt produse de GitHub Actions (`.github/workflows/build.yml`) la fiecare actualizare a ramurii `release`
(versiunea din fișierul `VERSION`). La fiecare push pe `main`: compilare de verificare pe Linux, log pe ramura `ci-log`
și capturi de ecran ale filelor pe ramura `ci-screenshots`.
Local: `dotnet publish E-LAYER-ANALYZER.csproj -c Release -r win-x64|win-x86|win-arm64|linux-x64|linux-arm64|linux-arm|linux-musl-x64|linux-musl-arm64|osx-arm64|osx-x64 --self-contained true`; pachetele Linux cu `installer/make-deb.sh`, `make-rpm.sh`, `make-arch.sh`, `make-txz.sh`, `make-appimage.sh`.
Documente Word: `python3 tools/txt2docx.py data/ela_documento_tecnico.txt data/ela_documento_tecnico.docx`.

## Mulțumiri
Pentru dezvoltarea E sporadic pe 50 MHz: Johan IW2DNI și Fabio IZ7NLJ.

## Licență
E-LAYER ANALYZER este software liber: îl puteți redistribui și modifica în condițiile GNU General Public License versiunea 3 ([COPYING](COPYING)), aceeași ca YA-MS, pe care programul îl conține. Este distribuit fără nicio garanție. Datele surselor externe rămân proprietatea organismelor respective, în condițiile lor (de exemplu datele ionosondelor GIRO, CC BY-NC-SA 4.0, doar uz necomercial); lista se află în fila SURSE.

### Verificarea licenței (23/11/2026)
- **Cod**: GNU GPL-3.0; `COPYING` este textul oficial, nemodificat, al Free Software Foundation, iar GitHub recunoaște licența.
- **Biblioteci incluse**: Avalonia 11.2.3 (MIT), fontul Inter (SIL Open Font License 1.1), runtime-ul .NET (MIT): toate compatibile cu GPL-3.0.
- **Date incluse în pachet**: coeficienții IGRF-14 (IAGA, distribuiți de NOAA NCEI ca material guvernamental nesupus drepturilor de autor); `call3.txt` din JTDX (arhivă indicativ → locator, sursa [21]).
- **Date descărcate în timpul funcționării programului** (neincluse în pachet): Natural Earth (domeniu public); NOAA SWPC (date ale guvernului SUA, domeniu public); ionosondele GIRO (CC BY-NC-SA 4.0, doar uz necomercial); APRS-IS doar în citire, fără parolă și fără trimitere de pachete; spoturi publice DX cluster, RBN și PSKReporter. Arhiva de spoturi rămâne pe calculatorul utilizatorului.

## Susțineți proiectul
E-LAYER ANALYZER este gratuit. Dacă vi se pare util, îmi puteți oferi o cafea pe **[Ko-fi](https://ko-fi.com/ic8tem)**.
