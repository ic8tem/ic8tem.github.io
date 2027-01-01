<!-- orig -->
# NBMODES-IC8TEM

**Italiano** · [English](#english)

NBMODES-IC8TEM è un programma per i modi digitali a banda stretta del radioamatore (FT8, FT4, Q65, MSK144, FSK441, JT65, WSPR e altri), a cura di **Costantino Cerrotta • IC8TEM**.

**Novità · What's new:** [Italiano](docs/changelog/it.md) · [English](docs/changelog/en.md) · [العربية](docs/changelog/ar.md) · [Català](docs/changelog/ca.md) · [Čeština](docs/changelog/cs.md) · [Dansk](docs/changelog/da.md) · [Deutsch](docs/changelog/de.md) · [Ελληνικά](docs/changelog/el.md) · [Español](docs/changelog/es.md) · [Eesti](docs/changelog/et.md) · [Français](docs/changelog/fr.md) · [עברית](docs/changelog/he.md) · [हिन्दी](docs/changelog/hi.md) · [Hrvatski](docs/changelog/hr.md) · [Magyar](docs/changelog/hu.md) · [Bahasa Indonesia](docs/changelog/id.md) · [Íslenska](docs/changelog/is.md) · [日本語](docs/changelog/ja.md) · [한국어](docs/changelog/ko.md) · [Lietuvių](docs/changelog/lt.md) · [Latviešu](docs/changelog/lv.md) · [Norsk bokmål](docs/changelog/nb.md) · [Nederlands](docs/changelog/nl.md) · [Polski](docs/changelog/pl.md) · [Português](docs/changelog/pt.md) · [Português (Brasil)](docs/changelog/pt_BR.md) · [Română](docs/changelog/ro.md) · [Русский](docs/changelog/ru.md) · [Slovenčina](docs/changelog/sk.md) · [Slovenščina](docs/changelog/sl.md) · [Svenska](docs/changelog/sv.md) · [ไทย](docs/changelog/th.md) · [Türkçe](docs/changelog/tr.md) · [Українська](docs/changelog/uk.md) · [اردو](docs/changelog/ur.md) · [简体中文](docs/changelog/zh.md) · [繁體中文](docs/changelog/zh_TW.md)

> **Versione 1.19.0.** Si scarica dalla pagina [Releases](https://github.com/ic8tem/NBMODES-IC8TEM/releases): Windows 64 bit (anche Windows 7 SP1), Windows 32 bit, macOS (Apple Silicon e Intel) e Linux (deb, AppImage, Arch). I pacchetti diversi da Windows 64 bit arrivano appena compilati e vanno ancora provati.
>
> **Q65 e JT65** sono sempre abilitati dalla 1.15.0, come gli altri modi. I riscontri dall'aria sono benvenuti: scrivi a ic8tem@gmail.com o sostieni il progetto su [Ko-fi](https://ko-fi.com/ic8tem).
>
> **Novità (25/12/2026): che cos'è la metrica di Bessel nel Q65.** Un documento con figure spiega come NBMODES legge i segnali deboli e stretti, quanto si guadagna e quanto costa: PDF in [italiano](docs/Q65-BESSEL-it.pdf), [inglese](docs/Q65-BESSEL-en.pdf) e [tedesco](docs/Q65-BESSEL-de.pdf). I numeri vengono da segnali simulati: mancano ancora le prove in aria.

## Scarica la versione per il tuo sistema

Dalla 1.18.0 ogni versione esce per questi sistemi. I file sono nella pagina [Releases](https://github.com/ic8tem/NBMODES-IC8TEM/releases) (al posto di `x.y.z` c'è il numero della versione); se un pacchetto manca, le note della versione lo dicono.

| Sistema | Installatore | Archivio (senza installare) |
|---|---|---|
| Windows 10 e 11, 64 bit | `NBMODES-IC8TEM-x.y.z-windows-x64-setup.exe` | `NBMODES-IC8TEM-x.y.z-windows-x64-portatile.zip` |
| Windows 10, 32 bit | `NBMODES-IC8TEM-x.y.z-windows-x86-setup.exe` | `NBMODES-IC8TEM-x.y.z-windows-x86-portatile.zip` |
| Windows 11 su ARM (Snapdragon): il 64 bit, emulato | `NBMODES-IC8TEM-x.y.z-windows-x64-setup.exe` | `NBMODES-IC8TEM-x.y.z-windows-x64-portatile.zip` |
| Windows 7 SP1, 8, 8.1, 64 bit: lo stesso file | `NBMODES-IC8TEM-x.y.z-windows-x64-setup.exe` | `NBMODES-IC8TEM-x.y.z-windows-x64-portatile.zip` |
| Windows 7 SP1, 8, 8.1, 32 bit: lo stesso file | `NBMODES-IC8TEM-x.y.z-windows-x86-setup.exe` | `NBMODES-IC8TEM-x.y.z-windows-x86-portatile.zip` |
| macOS Apple Silicon (M1 e successivi) | `NBMODES-IC8TEM-x.y.z-macos-arm64.dmg` | `NBMODES-IC8TEM-x.y.z-macos-arm64-app.zip` |
| macOS Intel | `NBMODES-IC8TEM-x.y.z-macos-x86_64.dmg` | `NBMODES-IC8TEM-x.y.z-macos-x86_64-app.zip` |
| Debian, Ubuntu, Mint (x86_64) | `nbmodes-ic8tem_x.y.z_amd64.deb` | `NBMODES-IC8TEM-x.y.z-linux-x64.tar.gz` |
| Fedora, openSUSE (x86_64) | `nbmodes-ic8tem-x.y.z-1.x86_64.rpm` | `NBMODES-IC8TEM-x.y.z-linux-x64.tar.gz` |
| Arch, Manjaro, EndeavourOS (x86_64) | `nbmodes-ic8tem-x.y.z-1-x86_64.pkg.tar.zst` | `nbmodes-ic8tem-x.y.z-x86_64-portatile.tar.gz` |
| Slackware-current (x86_64) | `nbmodes-ic8tem-x.y.z-x86_64-1_ic8tem.txz` | `NBMODES-IC8TEM-x.y.z-linux-x64.tar.gz` |
| Qualsiasi Linux x86_64 (AppImage) | `NBMODES-IC8TEM-x.y.z-x86_64.AppImage` | `NBMODES-IC8TEM-x.y.z-linux-x64.tar.gz` |
| Raspberry Pi OS 64 bit e altri Debian ARM64 | `nbmodes-ic8tem_x.y.z_arm64.deb` | `NBMODES-IC8TEM-x.y.z-linux-arm64.tar.gz` |
| Fedora e openSUSE ARM64 | `nbmodes-ic8tem-x.y.z-1.aarch64.rpm` | `NBMODES-IC8TEM-x.y.z-linux-arm64.tar.gz` |
| Arch Linux ARM (aarch64) | `nbmodes-ic8tem-x.y.z-1-aarch64.pkg.tar.zst` | `nbmodes-ic8tem-x.y.z-aarch64-portatile.tar.gz` |
| Slackware ARM64 (current) | `nbmodes-ic8tem-x.y.z-aarch64-1_ic8tem.txz` | `NBMODES-IC8TEM-x.y.z-linux-arm64.tar.gz` |
| Qualsiasi Linux ARM64 (AppImage) | `NBMODES-IC8TEM-x.y.z-aarch64.AppImage` | `NBMODES-IC8TEM-x.y.z-linux-arm64.tar.gz` |

- **Archivio senza installare:** si estrae in una cartella e si apre `NBMODES.cmd` (Windows), l'app (Mac) o `nbmodes.sh` (Linux). Impostazioni e log restano nella cartella dell'utente, gli stessi della versione installata.
- **Windows 7 SP1 a 64 bit** vuole l'aggiornamento Microsoft KB2999226.
- **Linux:** serve glibc 2.35 o successiva (Ubuntu 22.04, Debian 12, Fedora 36). Slackware 15.0 è troppo vecchia: va la -current.
- **Aggiornamenti automatici:** solo su Windows. Su Mac e Linux si scarica il pacchetto nuovo; il repository APT c'è solo per x86_64.

## Versione modificata di WSJT-X

NBMODES-IC8TEM è **basato su WSJT-X 3.3.0-beta8** (Joe Taylor K1JT e WSJT Development Group) ed è una sua **versione modificata**, sviluppata da IC8TEM **dal 26 novembre 2026**.

- **Non è il WSJT-X ufficiale** e non è approvato né supportato dal WSJT Development Team. I problemi di questa versione vanno segnalati a IC8TEM, **non** agli autori di WSJT-X.
- WSJT-X™, MAP65™ e QMAP™ sono marchi del WSJT Development Team (vedi [TRADEMARK.md](TRADEMARK.md)). Per questo il programma, gli eseguibili (`nbmodes`, `nbmodes-decoder`, `nbmodes-wsprd`) e l'installatore hanno il nome NBMODES-IC8TEM.
- Le modifiche principali sono descritte in [docs/REQUISITI-IC8TEM.md](docs/REQUISITI-IC8TEM.md) e nelle note di ogni versione. Nel sorgente le parti nuove o modificate sono segnate con `NBMODES-IC8TEM` (o `NBMODES`).
- Il README originale di WSJT-X è conservato in [README.WSJT-X.md](README.WSJT-X.md).
- Le installazioni di NBMODES-IC8TEM **non** sono firmate con il certificato del progetto WSJT-X (SignPath): quella firma riguarda solo le release ufficiali di WSJT-X.

## Licenza

NBMODES-IC8TEM è software libero distribuito con la **GNU General Public License versione 3** (vedi [COPYING](COPYING)), come WSJT-X da cui deriva. Ogni versione pubblicata viene compilata da GitHub Actions a partire dal sorgente di questo repository, che resta disponibile per ogni versione. Nessuna garanzia.

- WSJT-X — Copyright © 2001-2026 Joe Taylor K1JT, Bill Somerville G4WJS e WSJT Development Group — GPLv3.
- Modifiche e parti nuove — Copyright © 2026 Costantino Cerrotta IC8TEM — GPLv3.

## Codici di altri programmi

| Che cosa | Da | Licenza | Uso |
|---|---|---|---|
| Base del programma, decoder ed encoder | WSJT-X 3.3.0-beta8 — K1JT e WSJT Development Group — <https://github.com/WSJTX/wsjtx> | GPLv3 | base |
| Decoder FT8 multithread (`lib/ft8var`) | JTDX — UA3DJY, ES1JA e team JTDX — <https://sourceforge.net/projects/jtdx/> | GPLv3 | già nella beta8 |
| Codice LDPC(174,91) e CRC-14 del protocollo FT8 | Steve Franke K9AN e Joe Taylor K1JT («The FT4 and FT8 Communication Protocols», QEX) | — | codice del protocollo, invariato |
| Decoder LDPC BP e OSD (`lib/ft8/`, `lib/ft8var/`) | WSJT-X (K9AN, K1JT) e varianti JTDX (UA3DJY) | GPLv3 | già nella beta8 |
| Recupero del drift FT8/FT4 (`lib/nbm_ftdrift.hpp`, `lib/nbm_ft8drift.cpp`) | MadModem — Lucian-Ioan Papadopol IZ6NNH — <https://github.com/l-papadopol/MM> | GPLv3 | algoritmo, parametri e routine DSP portati; grazie a IZ6NNH anche per la condivisione di idee |
| Display meteor scatter, noise blanker, importazione delle impostazioni; decoder e generatori dei modi JTMS, FSK441, FSK315, ISCAT, JT6M e decoder FT8/FT4 per i canali SDR (`mshv/`) | MSHV — Hrisimir Hristov LZ2HV — <https://sourceforge.net/projects/mshv/>; MSHV-IC8TEM — <https://github.com/ic8tem/MSHV-IC8TEM> | GPLv3 | codice copiato (vedi `mshv/LEGGIMI.md`, `mshv/COPYING-MSHV.txt`) e comportamento ripresi |
| Lettura dell'I/Q dell'IC-7610 dalla porta [USB 2] (`Audio/NbmSdrIcomD3xx.cpp`) | ic7610ftdi — Christoph Berg DF7CB — <https://github.com/df7cb/ic7610ftdi> | MIT | protocollo ripreso |
| Controllo delle radio | Hamlib — The Hamlib Group — <https://hamlib.github.io> | LGPL 2.1 o successiva | libreria |
| Grafici | QCustomPlot — Emanuel Eichhammer | GPLv3 | già in WSJT-X |
| Funzioni della Caccia W&P+ (Pounce, coda di priorità, Auto CQ/Auto Answer, Auto Call Next, RR73 rapido) | WSJT-Z — SQ9FVE e collaboratori (SpudGunMan, sblanchard, alanmimms) — <https://github.com/sq9fve/wsjt-z>; idee anche di F5UKW | GPLv3 | funzioni studiate e riscritte per NBMODES (`widgets/NbmHunt.*`) |
| Comportamenti di JTDX (colori e filtri delle decodifiche, regole dell'auto-sequenza, notifiche, TCI robusto, importazione delle impostazioni) | JTDX — UA3DJY, ES1JA e team JTDX; JTDX-VU di VU2CPL | GPLv3 | comportamento ripreso e riscritto per NBMODES (nessun file copiato) |
| Funzioni di base e idee | mshv-macos-port e jtdx-vu — Manoj Kumar R VU2CPL | GPLv3 | idee riprese |
| Strumenti contro il rumore dell'MSK144 (`mshv/HvDecoderMs/hvmsknoise.h`) | blanker a predizione lineare: `alt_noise_blanking()` del firmware UHSDR (mcHF) — Michael Wild DL2FW; blanker d'impulsi: idea del NB2 di WDSP — Warren Pratt NR0V | GPLv3; GPLv2 o successiva | port del codice di DL2FW (doppia precisione, C++ semplice, soglia robusta) e idea di NR0V, in MSHV-IC8TEM |
| Filtri della riga «Segnale»: NB2 (impulsi, «con e senza», FT8, FT4, Q65 e MSK144) e ZAP (portanti fisse, MSK144) (`lib/nbm_blank.f90`, `lib/ft8_decode.f90`, `lib/nbm_mscleaner.*`) | NB2: noise blanker NB2 di WDSP — Warren Pratt NR0V; secondo passaggio «con e senza»: MSHV-IC8TEM di IC8TEM (su MSHV di LZ2HV); riparazione a predizione lineare facoltativa: blanker di UHSDR — Michael Wild DL2FW. ZAP: lo ZAP del vecchio WSJT — Joe Taylor K1JT e WSJT Development Group | GPLv2 o successiva (WDSP); GPLv3 | solo idee, codice scritto per NBMODES (voce 467) |
| Collegamento di rete alle radio Icom (`Audio/NbmIcomLan.*`) | protocollo come documentato da wfview (W6EL, M0VSE e collaboratori, GPLv3) e kappanhang (HA2NON, MIT) | — | nucleo da MSHV-IC8TEM di IC8TEM, nessun codice copiato |
| Noise blanker «smart» sull'I/Q dell'SDR (`Audio/NbmSmartBlanker.hpp`) | idea del blanker di Linrad — Leif Åsbrink SM5BSZ | — | solo l'idea, codice scritto per NBMODES |
| Funzioni della banda larga e dell'SDR (voci 392-394: pausa delle decodifiche SDR in TX, correzione ppm, soglia del blanker, colori e avvisi, server cluster DX, UDP e ALL_WIDE, uscita I/Q per QMAP/MAP65, con la finestra della voce 565; `Audio/NbmSdrCal.hpp`, `Audio/NbmIqOut.hpp`, `widgets/NbmMap65Window.*`, `widgets/NbmWideWatch.*`, `widgets/NbmWideFeeds.hpp`, `widgets/NbmSpotFormat.hpp`, `widgets/NbmWideModes.hpp`) | JTSkimmer — Alex Shovkoplyas VE3NEA — <https://github.com/VE3NEA/JTSkimmer> | GPLv3 | idee riscritte in C++, nessuna riga copiata |
| FSK441: somma dei ping deboli e vincolo del QSO (voce 150, ramo non ancora unito) | FSK441-PLUS — Nythbran23 / GW4WND — <https://github.com/Nythbran23/FSK441-PLUS> | MIT | idee riscritte in C++, nessuna riga copiata |
| Invio a Club Log più accorto (voce 152, ramo non ancora unito) | Club Log Universal Listener — IK2JUB — <https://github.com/ik2jub/Club-Log-Universal-Listener> | MIT | idee riscritte, nessuna riga copiata |
| Tema scuro di base (`contrib/QDarkStyleSheet`) | QDarkStyleSheet — Colin Duquesnoy e collaboratori | MIT (immagini CC-BY 4.0) | già in WSJT-X |
| Caratteri Inter (`fonts/`) | Inter — The Inter Project Authors (Rasmus Andersson) | SIL Open Font License 1.1 (vedi `fonts/LICENSE-Inter.txt`) | caratteri inclusi |
| Calcolo FFT | FFTW — Matteo Frigo e Steven G. Johnson | GPLv2 o successiva | libreria |
| Interfaccia grafica | Qt 5.15 — The Qt Company | LGPLv3 | libreria |
| Traduzioni di Qt (`translations/qtbase/`) | qttranslations 5.15 — The Qt Company e traduttori | LGPLv3 / GPLv2+ (vedi `translations/qtbase/LEGGIMI.md`) | file copiati |
| Librerie di supporto | Boost | Boost Software License 1.0 (vedi `doc/BOOST-LICENSE.txt`) | libreria |

## Ricevitori SDR

NBMODES-IC8TEM può ricevere da un SDR al posto della scheda audio (la trasmissione resta sulla radio). Due strade:

- **SDR comandati direttamente da NBMODES-IC8TEM**: SDRplay RSP (tutta la famiglia), Icom IC-7610 dalla porta I/Q [USB 2], SDR con flusso I/Q via TCI (ExpertSDR, SunSDR), DLL ExtIO **a 32 e a 64 bit** (ognuna in un suo piccolo programma ponte, `nbm-extio32.exe` o `nbm-extio64.exe`, così una DLL che va in errore non chiude NBMODES; la versione a 32 bit apre solo quelle a 32 bit), file WAV I/Q.
- **MAP65 e QMAP da questi ricevitori**: *Strumenti › MAP65 / QMAP dall'SDR…*, senza Linrad (tabella in [docs/MAP65-QMAP-DA-SDR.md](docs/MAP65-QMAP-DA-SDR.md)).
- **Tutti gli altri SDR tramite SDRangel** (F4EXB, <https://github.com/f4exb/sdrangel>, GPLv3): programma separato, **non incluso**, che NBMODES-IC8TEM comanda con la sua API e da cui riceve il segnale (in preparazione). SDRangel non carica le DLL ExtIO.

Librerie e driver dei costruttori **non inclusi** in NBMODES-IC8TEM, da installare dai siti dei costruttori e caricati solo se presenti: API SDRplay (licenza SDRplay, <https://www.sdrplay.com/api/>), FTD3XX.dll classica a 64 bit di FTDI, DLL ExtIO dei rispettivi autori. Per l'IC-7610 dalla 1.12.0 sono inclusi, con le loro licenze, il pacchetto USB I/Q di Icom e la FTD3XXWU.dll di FTDI su Windows e la libftd3xx.so di FTDI su Linux x86 ([contrib/drivers/LEGGIMI.md](contrib/drivers/LEGGIMI.md)). Elenco degli apparecchi e della strada per ciascuno: [docs/CENSIMENTO-RICEVITORI.md](docs/CENSIMENTO-RICEVITORI.md).

**Dati scaricati o inclusi:** CALL3.TXT (WSJT-X Improved DG2YCB, W7GJ, JTDX), ALLCALL7.TXT (JTDX, già in WSJT-X), cty.dat (AD1C, vedi `cty.dat_copyright.txt`), state_data.bin con gli stati USA per locatore (team JTDX, <https://sourceforge.net/projects/jtdx/files/>), elenco utenti LoTW (ARRL), locatori G7VRD, report PSKReporter (N1DQ). Letti dai file di LIVETROPOVHF, se c'è: quote del terreno Copernicus GLO-30 (« produced using Copernicus WorldDEM-30 © DLR e.V. 2010-2014 and © Airbus Defence and Space GmbH 2014-2018 provided under COPERNICUS by the European Union and ESA; all rights reserved ») e profili GFS (NOAA, pubblico dominio) nel formato di Open-Meteo (« Weather data by Open-Meteo.com », CC BY 4.0). Restano dei rispettivi autori.

**Servizi in rete usati (non inclusi):** PSKReporter (N1DQ), Club Log, QRZ.com, HamQTH, DX Summit, cluster DM4X e altri DX cluster, chat ON4KST, LoTW ed eQSL, dati degli aerei di adsb.fi e OpenSky, calendario delle DXpedition DXCAL di KK7DS (dagli annunci NG3K ADXO). Ognuno ha le sue condizioni d'uso.

**Tutto il resto è lavoro di IC8TEM** (scritto con l'aiuto di Claude, Anthropic): Multi Answer a slot simultanei, fase tardiva, Caccia W&P+, viste e disposizioni, filtri, TCI, temi, ricezione da SDR, FT8 Activity, Hound automatico, aggancio e molto altro. Nel sorgente le parti di IC8TEM sono segnate `NBMODES-IC8TEM` o `IC8TEM`. L'elenco completo, file per file, con le licenze e il confronto con le condizioni sull'uso dei nomi FT8 e FT4: [docs/PROVENIENZA.md](docs/PROVENIENZA.md).

Se trovi un tuo lavoro qui senza il giusto riconoscimento, scrivi a IC8TEM: verrà corretto.

## Ottimizzazioni di CPU, GPU e RAM

NBMODES-IC8TEM è pensato anche per PC vecchi: Windows 7, 4 GB di RAM, 2 core. Queste sono le ottimizzazioni misurate dalla 1.9.0 alla 1.14.0.

### CPU

| Versione | Cosa | Prima → dopo |
|---|---|---|
| 1.9.0 | MSK144 a riposo col display MS | 20,8 → 7,9% di un core |
| 1.9.0 | JT6M con audio vero | 111 → 9,7% di un core |
| 1.10.0 | Finestra a riposo | 1,9 → 1,65% di un core |
| 1.10.0 | Finestra in FT8 con audio | 8,3 → 8,0% di un core |
| 1.11.0 | Avvio con un CALL3.TXT da 1,3 milioni di righe | 18,4 → 5,2 s di CPU |
| 1.12.0 | File per il decoder, riscritti solo se cambiano | −88% del tempo |
| 1.12.0 | Timer del decoder | −93% a chiamata |
| 1.13.0 | Motore MSHV in FT8, stesse righe trovate | 55,0 → 38,2 s (−31%) |
| 1.13.0 | Riga nuova con Attività di banda piena | 8,8 → 0,9 ms |
| 1.13.0 | Avvio del programma | 20,4 → 15,6 s di CPU |
| 1.14.0 | Decoder FT8 con 2 thread, stesse righe trovate | 4,78 → 1,88 s (−61%) |

### GPU e cascata

| Versione | Cosa | Prima → dopo |
|---|---|---|
| 1.9.0 | Sotto i 6 GB di RAM la cascata passa al processore | la scheda video non serve più |
| 1.11.0 | Scheda video riconosciuta all'avvio | 0,7-0,9 s → 12-14 ms |
| 1.11.0 | Driver della scheda video che perde memoria (caso studio) | la cascata passa da sola al processore |
| 1.12.0 | Mouse sulla cascata disegnata dal processore | circa 1,5 → 0,04 ms (−97%) |
| 1.13.0 | Ridisegno intero della cascata | 440-960 → 63 ms |

### RAM

| Versione | Cosa | Prima → dopo |
|---|---|---|
| 1.9.0 | MSK144 e JT6M | circa −63 MB |
| 1.10.0 | Nominativi della fase tardiva | circa −120 MB |
| 1.10.0 | Informazioni sul nominativo con 50.000 QSO | 26 → meno di 1 MB |
| 1.11.0 | Finestra in FT8 (impegnata) | 336 → 257 MB |
| 1.11.0 | Righe nei pannelli sui PC da 4 GB | 5000 → 2000 righe |
| 1.13.0 | Decoder in attesa (impegnata) | 139 → 47 MB |
| 1.13.0 | Decoder mentre lavora in FT8 (impegnata) | 257 → 163 MB |
| 1.13.0 | Finestra dopo la prima TX (impegnata) | 221,7 → 170,4 MB |
| 1.13.0 | Aggiornamento di CALL3.TXT, picco | 611 → 187 MB |

**Caso studio.** PC Windows con processore a 4 core, 8 GB di RAM e grafica integrata Intel UHD Graphics, in FT8. Con la cascata disegnata dalla scheda video il driver perdeva circa 35 MB di memoria a periodo, fino a 5,8 GB impegnati. Lo stesso disegno, su un PC con Intel HD 630, resta stabile. Dalla 1.11.0 NBMODES misura quanto in fretta cresce la memoria: se cresce troppo passa la cascata al processore e, in Automatico, se lo ricorda per 7 giorni.

**Come leggere la tabella**

- **Le righe non si sommano.** Ognuna è una prova a sé, in condizioni diverse.
- **Memoria impegnata** è quella che il sistema riserva al programma. Dove è scritto «impegnata», la RAM davvero in uso è rimasta quasi uguale.
- **PC di prova.** Le misure sono fatte su un Intel i7-7700, spesso limitato a 2 core e carico di altri lavori: conta il rapporto fra prima e dopo, non il numero in sé. Su un vero PC con Windows 7 e 4 GB non sono ancora state fatte.
- **Un costo in più.** Dalla 1.11.0 si decodifica fino a 4000 Hz, con circa l'11% di CPU in più in FT8. Se il PC non ce la fa, NBMODES torna da solo a 3000 Hz.

Lo stesso testo da solo: [docs/OTTIMIZZAZIONI.md](docs/OTTIMIZZAZIONI.md).

## Ringraziamenti

Un grazie speciale ai tester IK0NHT (Pierluigi, ex IU0DHV) · IK7FPV (Giuseppe) · IW2DNI (Johan) · IZ7NLJ (Fabio).

Grazie anche a IU2SLB (Davide) · DK5EW (Erwin) · IW1DQS (Davide) · IU1TKT (Tamara) · IZ0JNY (Ivan) · IU6PPX (Cristian) · IT9FTP (Giuseppe) · IZ8DSX (Luigi) · IU5HIU (Simona, prove e programmi su Linux) · IC8FAX (Giacobbe) · IU8RYQ (Claudio) · IU1DOF (Mario) · IK0CHU (Mauro) · IK3BNO (Emiliano) · IK5AEQ (Luca) · IZ0BTV (Simone) · IK3JLT (Angelo) · IZ7AUH (Francesco) · IT9RWB (Carmelo) · IU1MJS (Maurizio) · IV3DXW (Claudio) · IW1ACL (Paolo) · IZ1DNQ (Fabrizio) · IK0LYL (Gaetano) · IU8MHG (Gianni) · IK2JUG (Stefano) · IT9SVJ (Salvo) · IZ8EDJ (Oreste) · IZ5MMT (Luca) · I2SVA · DV6YDG (Rick) · IZ1KGY (Carlo) · I5MZY (Massimo) · CE3SX (Felipe) · IK6BFH (Paolino) · IK4ICZ · DD0VF (Steffen) · IZ8ESX (Davide) · IK0XBX (Francesco) · IW0QOX (Andrea) · IC8AIK (Mario), e a tutti i radioamatori che provano le versioni di prova e mandano i loro registri.

Filtri della riga «Segnale» (voce 467; solo idee, codice scritto per NBMODES): **NB2**, il blanker che azzera gli impulsi, segue il noise blanker NB2 di WDSP di Warren Pratt, NR0V (GPLv2 o successiva), con il secondo passaggio «con e senza» di MSHV-IC8TEM (IC8TEM, su MSHV di LZ2HV) e la riparazione a predizione lineare, facoltativa, come nel blanker di UHSDR di Michael Wild, DL2FW (GPLv3); **ZAP**, che toglie le portanti fisse, segue lo ZAP del vecchio WSJT di Joe Taylor, K1JT, e del WSJT Development Group.

Idee per singole voci (solo idee, codice scritto da capo): Signal DX di K9CJS (token di Club Log, invio automatico a LoTW, copia completa, nominativo dietro `<...>`, asterischi negli ignorati), Hristo, LZ2HV (Multi Answer a slot simultanei: idea uguale a quella di MSHV), F5UKW (Caccia W&P+, con le idee di WSJT-Z), VU3EXH (TX nel buco libero, maschera delle portanti fisse), F4NJU (tratta aperta, DXCC non confermati), SQ5WBW (ascolto a rotazione delle bande), KF0OZX (controllo della stazione), WA1HCO (blocco della TX fra istanze), KK7GWY (pacchetto per l'assistenza, spot POTA), JK1VUZ (FTX-1 con due NBMODES, solo manuale), PA1HD (QO-100: frequenza RX esatta nel log, frequenza TX nella finestra Log QSO; contatore dei QSO e dei quadrati per modo), OZ9AAR (Carsten, dal suo programma Q65Live: Q65-120F con le larghezze dei segnali larghi). Dettagli in [docs/PROVENIENZA.md](docs/PROVENIENZA.md). Chi prova, segnala o propone, con ruolo e voci: [docs/COLLABORATORI.md](docs/COLLABORATORI.md).

## Contatti

ccerrotta@gmail.com · ic8tem@gmail.com · [qrz.com/db/ic8tem](https://www.qrz.com/db/ic8tem) · [ko-fi.com/ic8tem](https://ko-fi.com/ic8tem)

---
