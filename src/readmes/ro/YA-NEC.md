<!-- src: 403c441b1598 -->
[Italiano](README.md) · **English** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Português](README.pt.md) · [日本語](README.ja.md) · [한국어](README.ko.md)

# YA-NEC

**Simulator NEC-2 pentru antene filare** pentru Windows, Linux și macOS (C#, .NET 8, Avalonia).
De Costantino Cerrotta **IC8TEM**.

> *Povestea acestui program o veți scrie voi: cu proiectele voastre, ideile voastre, ingeniozitatea voastră, descoperirile și certitudinile voastre.*

Motorul este o traducere în C# a **nec2c** (NEC-2 de la Lawrence Livermore National Laboratory), verificat la fiecare versiune față de nec2c și EZNEC. Deschide modele **NEC (.nec)**, **MMANA (.maa)**, **AutoEZ (.weq)**, **EZNEC (.ez)**, **K6STI YO/AO (.yag, .ant)** și propriul format **.yanec**.

Funcții: impedanță, SWR, câștig, diagrame de radiație 2D și 3D, baleiaj în frecvență și diagramă Smith; corecția Leeson pentru tuburi telescopice (cu diametre în trepte), ca în EZNEC; soluri (perfect, coeficient de reflexie, Sommerfeld, plasă de radiale); variabile, formule și optimizator; peste 40 de calculatoare (Yagi lungă DL6WU, Quagi, LPDA, Moxon, hexbeam, dipoli și Yagi multibandă, four-square, verticale, parabole și iluminatoare, suporturi de elemente și altele); antene de recepție și RDF; zgomot, G/T și stacking; diagrama cablului coaxial, linii de adaptare și baluni; verificarea datelor de intrare. Fiecare opțiune de calcul și fiecare casetă de bifat sunt explicate în [manual](doc/Manuale_d_uso.pdf), disponibil și în interiorul programului (fila Manual). Mai multe în [Wiki](https://github.com/ic8tem/YA-NEC/wiki).

**Limbă:** interfața este disponibilă în 37 de limbi (meniul Limbă, sus în dreapta); la fel și Wiki-ul. Manualul este în italiană.

## Capturi de ecran

<table><tr><td width="50%" align="center"><a href="docs/screenshots/struttura-3d.png"><img src="docs/screenshots/struttura-3d.png" alt="Structură 3D cu curenți și lob"></a><br><sub>Structură 3D cu curenți și lob</sub></td><td width="50%" align="center"><a href="docs/screenshots/terreno-reale.png"><img src="docs/screenshots/terreno-reale.png" alt="Teren real în stil HFTA pe profilul DEM"></a><br><sub>Teren real în stil HFTA pe profilul DEM</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/ricezione-rdf.png"><img src="docs/screenshots/ricezione-rdf.png" alt="Recepție: RDF, DMF și zgomot"></a><br><sub>Recepție: RDF, DMF și zgomot</sub></td><td width="50%" align="center"><a href="docs/screenshots/tolleranze.png"><img src="docs/screenshots/tolleranze.png" alt="Toleranțe de construcție (Monte Carlo)"></a><br><sub>Toleranțe de construcție (Monte Carlo)</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/cavo-balun.png"><img src="docs/screenshots/cavo-balun.png" alt="Cablu și balun: curent de mod comun"></a><br><sub>Cablu și balun: curent de mod comun</sub></td><td width="50%" align="center"><a href="docs/screenshots/yagi-incrociate.png"><img src="docs/screenshots/yagi-incrociate.png" alt="Yagi încrucișate: RHCP, LHCP, raport axial"></a><br><sub>Yagi încrucișate: RHCP, LHCP, raport axial</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/vento.png"><img src="docs/screenshots/vento.png" alt="Calcule mecanice: vânt (NTC 2018)"></a><br><sub>Calcule mecanice: vânt (NTC 2018)</sub></td><td width="50%" align="center"><a href="docs/screenshots/divisori.png"><img src="docs/screenshots/divisori.png" alt="Divizoare de putere și linii de fazare"></a><br><sub>Divizoare de putere și linii de fazare</sub></td></tr><tr><td width="50%" align="center"><a href="docs/screenshots/carichi-hf.png"><img src="docs/screenshots/carichi-hf.png" alt="Sarcini HF: trapuri și bobine"></a><br><sub>Sarcini HF: trapuri și bobine</sub></td><td width="50%" align="center"><a href="docs/screenshots/smith.png"><img src="docs/screenshots/smith.png" alt="Diagramă Smith"></a><br><sub>Diagramă Smith</sub></td></tr></table>

## Noutăți în 1.7

- **Calculatoare noi**: Yagi HF cu 2-3 elemente cu ghid de reglaj, Yagi dublă bandă cu elemente intercalate, verticală multibandă cu trapuri, L / T inversat pentru 160 m, half-sloper pe pilon, dipol de bandă largă, dipol multibandă cu relee, încărcare liniară, fir rezonant pe armonici, gamma match și adaptare cu stub cu diagrama Smith.
- **Quad multibandă** cu liniile benzilor nealimentate și linii de decuplare; **buclă magnetică** dreptunghiulară, cu spire în paralel, cu transformator și rețea L; **Antene filare** cu materialul firului și FT-82-43.
- **Stack** cu aria efectivă; **SWR** care arată de ce parte se află R; **Teren real** cu unghiurile de plecare spre un locator; randamentul în calculatoarele cu bobine și trapuri; filă nouă **Sfaturi**.
- **1.7.1**: înălțimi clicabile în structura 3D; în Diagrame, distanța dintr-un stack se modifică în timp real.
- **1.7.2 (securitate)**: actualizarea automată instalează doar pachete semnate de YA-NEC; fișierele pregătite intenționat nu mai închid programul.

Noutățile versiunilor anterioare (1.1 până la 1.6) se găsesc în [notele de versiune](https://github.com/ic8tem/YA-NEC/releases), în [Wiki](https://github.com/ic8tem/YA-NEC/wiki) și în manual.

## Descărcare

Din pagina **[Releases](https://github.com/ic8tem/YA-NEC/releases)** descărcați arhiva zip pentru platforma voastră, extrageți-o într-un **folder cu drept de scriere** (de exemplu `C:\YA-NEC` sau `~/YA-NEC`) și rulați `YA-NEC.exe` (Linux și macOS: `YA-NEC`). Nu este necesară instalarea .NET. Setările și datele rămân în folderul `data` de lângă program: fără AppData, fără registry.

| Sistem | Pachet |
|---|---|
| Windows 10/11 64-bit | `YA-NEC-<version>-windows-x64-portatile.zip` |
| Windows 10/11 32-bit | `YA-NEC-<version>-windows-x86-portatile.zip` |
| Windows on ARM (Snapdragon) | `YA-NEC-<version>-windows-arm64-portatile.zip` |
| Windows 7 SP1, 8, 8.1 (.NET 6) | `YA-NEC-<version>-windows7-x64-portatile.zip`, `-windows7-x86-portatile.zip` (sunt necesare actualizările KB2533623 și KB2999226) |
| Linux x86_64 | `YA-NEC-<version>-linux-x64.tar.gz` |
| Linux ARM64 (Raspberry Pi OS 64-bit, alte aarch64) | `YA-NEC-<version>-linux-arm64.tar.gz` |
| Linux ARM 32-bit (Raspberry Pi OS 32-bit, armv7l) | `YA-NEC-<version>-linux-armv7l.tar.gz` |
| Alpine și alte Linux musl | `YA-NEC-<version>-alpine-x64.tar.gz`, `-alpine-arm64.tar.gz` |
| macOS Apple Silicon (M1-M4) | `YA-NEC-<version>-mac-apple-silicon-app.zip` |
| macOS Intel | `YA-NEC-<version>-mac-intel-app.zip` |

Fiecare zip vine cu suma de control `.sha256`.

- **Linux**: după extragere, `chmod +x YA-NEC` dacă este necesar; sunt necesare `libfontconfig1` și `libicu` (deja prezente în distribuțiile desktop).
- **macOS**: programul nu este semnat de Apple. După extragere, în Terminal: `xattr -dr com.apple.quarantine ~/YA-NEC` (folderul extras), apoi `~/YA-NEC/YA-NEC`.

## Actualizare automată

Programul verifică la 10 secunde după pornire și apoi la fiecare 3 minute dacă există aici o versiune nouă. Dacă există, o descarcă și îi verifică suma de control SHA-256 și, de la 1.7.2, **semnătura YA-NEC** (ECDSA P-256): fără semnătură, sau cu una greșită, nu se instalează nimic. Noua versiune pornește la repornire, pe care programul o face singur, redeschizând modelul; versiunea anterioară este păstrată în `data/aggiornamenti/precedente-<version>`, setările și modelele nu sunt atinse. Se poate dezactiva din **Setări > Actualizare**.

**Excepție: pachetele Debian/Ubuntu (.deb) și Fedora/openSUSE (.rpm).** Când vor fi disponibile, se vor instala în foldere de sistem cu drepturi de administrator, deci programul nu se poate (și nu trebuie să se) modifice singur: vor fi actualizate cu managerul de pachete. În aceste pachete actualizarea automată este dezactivată, iar Setările o indică.

## Compilare din sursă

Este necesar .NET 8 SDK. Windows: `compila.bat` (programul în `build\win-x64`), `compila.bat /distribuzione` pentru versiunea autonomă (self-contained), `compila_win7.bat` pentru Windows 7. Linux și macOS: `./compila.sh`. Detalii în [LEGGIMI.txt](LEGGIMI.txt) (în italiană).

## Mulțumiri și licență

**GPL-3.0-or-later** ([LICENSE](LICENSE), [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt)), ca nec2c și xnec2c din care derivă motorul. YA-NEC există datorită muncii colegilor radioamatori și cercetătorilor: lista completă este în [CREDITI.txt](CREDITI.txt) și în fila **Mulțumiri**. Mulțumiri lui Luis IV3PRK pentru publicațiile gratuite de pe site-ul său. Numele „YA-NEC”, logo-ul și semnătura IC8TEM nu sunt licențiate pentru uz comercial, iar versiunile modificate trebuie distribuite sub alt nume: termeni suplimentari (GPL secțiunea 7) în [TERMINI-AGGIUNTIVI.txt](TERMINI-AGGIUNTIVI.txt).

## Contact

ic8tem@gmail.com · [QRZ](https://www.qrz.com/db/ic8tem) · [Grup Facebook](https://www.facebook.com/groups/1675310160982493) · donații: [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)
