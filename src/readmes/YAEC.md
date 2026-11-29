# YAEC – Yet Another EME Calc

*a cura di Costantino IC8TEM*

Moon position, pointing windows, EME link budget, sky and solar noise calculator for radio amateurs, in 37 languages. Windows, Linux and macOS (Linux and macOS with Mono).

Posizione della Luna, finestre di puntamento, budget del collegamento EME, rumore del cielo e del Sole per radioamatori, in 37 lingue. Windows, Linux e macOS (Linux e macOS con Mono).

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

## Videos

| | English | Italiano |
|---|---|---|
| [▶ What YAEC calculates](docs/video/YAEC_presentation_en.mp4) (2 min) · [subtitles](docs/video/YAEC_presentation_en.srt) | A tour of the calculation tabs | Le linguette di calcolo |
| [▶ Getting started](docs/video/YAEC_getting_started_en.mp4) (5 min) · [subtitles](docs/video/YAEC_getting_started_en.srt) | A first EME evening step by step | Una prima serata EME passo passo |

## README in 37 languages

[English](lingue/README_en.txt) · [Italiano](lingue/README_it.txt) · [Deutsch](lingue/README_de.txt) · [Français](lingue/README_fr.txt) · [Español](lingue/README_es.txt) · [Português](lingue/README_pt.txt) · [Português (Brasil)](lingue/README_pt-BR.txt) · [Nederlands](lingue/README_nl.txt) · [Svenska](lingue/README_sv.txt) · [Norsk](lingue/README_nb.txt) · [Dansk](lingue/README_da.txt) · [Íslenska](lingue/README_is.txt) · [Eesti](lingue/README_et.txt) · [Latviešu](lingue/README_lv.txt) · [Lietuvių](lingue/README_lt.txt) · [Polski](lingue/README_pl.txt) · [Čeština](lingue/README_cs.txt) · [Slovenčina](lingue/README_sk.txt) · [Magyar](lingue/README_hu.txt) · [Română](lingue/README_ro.txt) · [Ελληνικά](lingue/README_el.txt) · [Русский](lingue/README_ru.txt) · [Українська](lingue/README_uk.txt) · [Türkçe](lingue/README_tr.txt) · [Afrikaans](lingue/README_af.txt) · [العربية](lingue/README_ar.txt) · [עברית](lingue/README_he.txt) · [اردو](lingue/README_ur.txt) · [हिन्दी](lingue/README_hi.txt) · [বাংলা](lingue/README_bn.txt) · [Bahasa Indonesia](lingue/README_id.txt) · [Tagalog](lingue/README_tl.txt) · [ไทย](lingue/README_th.txt) · [中文 (简体)](lingue/README_zh.txt) · [中文 (繁體)](lingue/README_zh-TW.txt) · [日本語](lingue/README_ja.txt) · [한국어](lingue/README_ko.txt)

The program, its two manuals and the licence are in the same 37 languages; the language is chosen at the top of the main screen.

## Download

Download from the **[Releases](../../releases/latest)** page (x.y = version). Every release has `SHA256SUMS.txt` to check the files.

| System | Package |
|---|---|
| **Windows** 64 / 32 bit, ARM64 (Windows 7 SP1 to 11) | `YAEC-x.y-windows-x64-setup.exe` · `-x86-setup.exe` · `-arm64-setup.exe` (or the `-portatile.zip` of each) |
| **Debian, Ubuntu, Mint, Raspberry Pi OS** | `yaec_x.y_amd64.deb` · `_arm64.deb` · `_armhf.deb` |
| **Fedora, openSUSE** · **Arch, Manjaro** · **Slackware** | `yaec-x.y.x86_64.rpm` · `yaec-x.y-1-x86_64.pkg.tar.zst` · `yaec-x.y-x86_64-1_ic8tem.txz` |
| **Any Linux** | `YAEC-x.y-x86_64.AppImage` · `-aarch64.AppImage`, or `YAEC-x.y-linux-x64/-arm64/-armv7l/-x86.tar.gz` |
| **Alpine, FreeBSD, OpenBSD** | `YAEC-x.y-alpine-x64/-arm64.tar.gz` · `-freebsd-x64.tar.gz` · `-openbsd-x64.tar.gz` |
| **macOS** Apple Silicon (M1–M4) · Intel | `YAEC-x.y-mac-apple-silicon.dmg` · `YAEC-x.y-mac-intel.dmg` |

Windows 7, ARM64, i686, Slackware, AppImage, Alpine, FreeBSD and OpenBSD are not yet tested: reports are welcome.

## Installation

**English**
- **Windows** – run `YAEC-x.y-windows-x64-setup.exe`: it installs into *Documents\YAEC* without administrator rights. SmartScreen: *More info* → *Run anyway*. Without installing: extract the `-portatile.zip` and run `YAEC.exe`.
- **Debian, Ubuntu, Mint, Raspberry Pi** – `sudo apt install ./yaec_x.y_amd64.deb` (Mono is installed too), then start `yaec`.
- **Other Linux and BSD** – install Mono (`mono-complete`), extract the `.tar.gz` and run `./install.sh`; or use the AppImage.
- **macOS (experimental)**
  1. Install [Mono for macOS](https://www.mono-project.com/download/stable/) and [XQuartz](https://www.xquartz.org).
  2. Open the `.dmg` and drag YAEC into *Applications*; the first time, right-click YAEC → *Open* (the app is not signed by Apple).
  3. **Mac with an Apple processor (M1–M4):** Mono runs through **Rosetta 2**. If YAEC does not start (*"Bad CPU type in executable"* in `~/Library/Application Support/YAEC/data/mono-log.txt`), open *Terminal* and run

     ```
     sudo softwareupdate --install-rosetta --agree-to-license
     ```

     It asks for your Mac password, which is not shown while you type. Then start YAEC again.
  4. **Warnings for Mac users**
     - Log out and back in (or restart the Mac) after installing XQuartz: before that, X11 windows cannot open.
     - Up to 1.9.13 YAEC could stop at once with *"DllNotFoundException: libX11.dylib"* in `mono-log.txt` (Mono 6.12 with XQuartz). From **1.9.14** the launcher finds the XQuartz libraries in `/opt/X11/lib` by itself. If you have an older version that does not start, download the `.dmg` of the latest release by hand once: automatic updates cannot reach a program that does not start.
     - If XQuartz is incomplete, YAEC says so with a message: reinstall it from [xquartz.org](https://www.xquartz.org).
     - The window is drawn by Mono's own Windows Forms through XQuartz, so it looks a little different from Windows.
     - If YAEC still does not start, send the author the file `~/Library/Application Support/YAEC/data/mono-log.txt`.
- **Updates** – from 1.9.11 YAEC updates itself silently (Windows, AppImage, `.tar.gz`, macOS app): it checks GitHub at start-up and every 30 minutes, downloads in the background and checks SHA-256; on Windows the new version installs when you close YAEC, elsewhere it starts at the next launch; `.deb`, `.rpm`, Arch and Slackware packages are updated with the package manager.

**Italiano**
- **Windows** – avvia `YAEC-x.y-windows-x64-setup.exe`: installa in *Documenti\YAEC* senza diritti di amministratore. SmartScreen: *Ulteriori informazioni* → *Esegui comunque*. Senza installare: estrai il `-portatile.zip` e avvia `YAEC.exe`.
- **Debian, Ubuntu, Mint, Raspberry Pi** – `sudo apt install ./yaec_x.y_amd64.deb` (installa anche Mono), poi avvia `yaec`.
- **Altri Linux e BSD** – installa Mono (`mono-complete`), estrai il `.tar.gz` e lancia `./install.sh`; oppure usa l'AppImage.
- **macOS (sperimentale)**
  1. Installa [Mono per macOS](https://www.mono-project.com/download/stable/) e [XQuartz](https://www.xquartz.org).
  2. Apri il `.dmg` e trascina YAEC in *Applicazioni*; la prima volta clic destro su YAEC → *Apri* (l'app non è firmata da Apple).
  3. **Mac con processore Apple (M1–M4):** Mono funziona tramite **Rosetta 2**. Se YAEC non parte (*«Bad CPU type in executable»* in `~/Library/Application Support/YAEC/data/mono-log.txt`), apri *Terminale* e scrivi

     ```
     sudo softwareupdate --install-rosetta --agree-to-license
     ```

     Chiede la password del Mac, che non si vede mentre la scrivi. Poi riavvia YAEC.
  4. **Avvertenze per chi usa il Mac**
     - Dopo aver installato XQuartz esci e rientra nella sessione (o riavvia il Mac): prima le finestre X11 non si possono aprire.
     - Fino alla 1.9.13 YAEC poteva fermarsi subito con *«DllNotFoundException: libX11.dylib»* in `mono-log.txt` (Mono 6.12 con XQuartz). Dalla **1.9.14** il lanciatore trova da solo le librerie di XQuartz in `/opt/X11/lib`. Se hai una versione precedente che non parte, scarica a mano una volta il `.dmg` dell'ultima release: l'aggiornamento automatico non può arrivare a un programma che non si avvia.
     - Se XQuartz è incompleto, YAEC lo dice con un avviso: reinstallalo da [xquartz.org](https://www.xquartz.org).
     - La finestra è disegnata dal Windows Forms di Mono attraverso XQuartz, quindi è un po' diversa da quella di Windows.
     - Se YAEC continua a non partire, manda all'autore il file `~/Library/Application Support/YAEC/data/mono-log.txt`.
- **Aggiornamenti** – dalla 1.9.11 YAEC si aggiorna da solo in silenzio (Windows, AppImage, `.tar.gz`, app per macOS): controlla GitHub all'avvio e ogni 30 minuti, scarica in background e controlla lo SHA-256; su Windows la nuova versione si installa quando chiudi YAEC, altrove parte al prossimo avvio; i pacchetti `.deb`, `.rpm`, Arch e Slackware si aggiornano con il gestore dei pacchetti.

Other languages: the README of each language in the [`lingue`](lingue) folder (links above).

## Features

<table><tr><td width="33%" align="center"><a href="docs/screenshots/en-1.jpg"><img src="docs/screenshots/en-1.jpg" alt="Live position and +- 24h"></a><br><sub>Live position and +- 24h</sub></td><td width="33%" align="center"><a href="docs/screenshots/en-2.jpg"><img src="docs/screenshots/en-2.jpg" alt="EME budget Yagi"></a><br><sub>EME budget Yagi</sub></td><td width="33%" align="center"><a href="docs/screenshots/en-3.jpg"><img src="docs/screenshots/en-3.jpg" alt="Distance and Dgrd"></a><br><sub>Distance and Dgrd</sub></td></tr></table>

- **Live** – Moon position every second with your antenna limits and the DX's, common window and countdown; map of your obstacles; your horizon from SRTM1 terrain data; sky view with sky-noise colours.
- **Planning** – Dgrd and distance for 7 to 61 days with the best days; Dgrd at your frequency; antenna temperature with the Skynoise method; stations to try from the N0UK chat and the PA0PLY directory; Moon tables, Moon over the world and Polarization over the world (Dpol map).
- **Link** – EME budget for Yagis and dishes (50 MHz to 23 cm) with an interactive station diagram, polarization risk, GRAVES radar, solar noise, Excel export and step-by-step calculation check.
- **Log, help and tools** – WWL map from ADIF or LoTW; user manual and *Theory and tips on EME*; database of coaxial cables.
- CALL3.TXT from W7GJ and WSJT-X Improved, merged and kept up to date; Moon positions to about 0.01° (Meeus, ELP-2000/82); all data in one `data` folder.

<table><tr><td width="33%" align="center"><a href="docs/screenshots/it-1.jpg"><img src="docs/screenshots/it-1.jpg" alt="Posizione live e +- 24h"></a><br><sub>Posizione live e +- 24h</sub></td><td width="33%" align="center"><a href="docs/screenshots/it-2.jpg"><img src="docs/screenshots/it-2.jpg" alt="Budget EME yagi"></a><br><sub>Budget EME yagi</sub></td><td width="33%" align="center"><a href="docs/screenshots/it-3.jpg"><img src="docs/screenshots/it-3.jpg" alt="Distanza e Dgrd"></a><br><sub>Distanza e Dgrd</sub></td></tr></table>

- **Live** – posizione della Luna ogni secondo con i limiti della tua antenna e di quella del DX, finestra comune e conto alla rovescia; mappa dei tuoi ostacoli; il tuo orizzonte dai dati SRTM1; volta celeste con i colori del rumore del cielo.
- **Pianificazione** – Dgrd e distanza da 7 a 61 giorni con i giorni migliori; Dgrd alla tua frequenza; temperatura d'antenna con il metodo Skynoise; stazioni da provare dalla chat N0UK e dall'elenco PA0PLY; tabelle della Luna, Luna sul mondo e Polarizzazione sul mondo (mappa del Dpol).
- **Collegamento** – budget EME per yagi e dischi (da 50 MHz ai 23 cm) con lo schema interattivo della stazione, rischio di polarizzazione, radar GRAVES, rumore solare, esportazione in Excel e controllo dei calcoli passo passo.
- **Log, aiuto e strumenti** – mappa WWL da ADIF o LoTW; manuale d'uso e *Teoria e consigli sull'EME*; banca dati dei cavi coassiali.
- CALL3.TXT di W7GJ e WSJT-X Improved, uniti e aggiornati; posizioni della Luna a circa 0,01° (Meeus, ELP-2000/82); tutti i dati in una sola cartella `data`.

## Latest versions

**English**
- **1.9.15** – Tsky along the ecliptic now comes from the 408 MHz Haslam (1982) map, averaged over a 15° beam, with the extragalactic background of Lawson (1987), instead of the WSJT-X table; Dgrd is referred to the minimum perigee (356 400 km) and to the coldest sky on the ecliptic: average difference from WSJT-X about 0.2 dB, at most about 1 dB near the galactic centre; polarization angle from Meeus's parallactic angle (identical values). YAEC no longer contains WSJT-X code.
- **1.9.14** – macOS: YAEC did not start because «libX11.dylib» was not found (Mono 6.12 with XQuartz, also on Apple Silicon): the launcher now tells Mono where the XQuartz libraries are (/opt/X11/lib) and starts the Mono binary directly; if XQuartz is incomplete a message says so.
- **1.9.13** – Stations to try: up to 432 MHz Dpol no longer subtracts from the S/N a loss computed as if Faraday rotation were zero (in reality it is unknown) and counts only as polarization risk, so it does not weigh twice on the index; at 1296 MHz it stays as before, because there Faraday is negligible. PA0PLY list: if the site answers with an incomplete page it retries and reads from its API. Polarization over the world: you choose the band (144, 432 or 1296 MHz, the same as Stations to try); up to 432 MHz the colours show the risk that one of the two directions fails (MNR, worst with Dpol at 45°), at 1296 MHz the direct loss (worst at 90°); the dots are the stations with the score of the day: hovering shows a tooltip with callsign, score, best window and S/N, and a click makes the station the DX.

**Italiano**
- **1.9.15** – Tsky lungo l'eclittica ricavata dalla mappa a 408 MHz di Haslam (1982), mediata su un fascio di 15°, con il fondo extragalattico di Lawson (1987), al posto della tabella di WSJT-X; Dgrd riferita al perigeo minimo (356 400 km) e al cielo più freddo dell'eclittica: scarto medio dai valori di WSJT-X circa 0,2 dB, al massimo circa 1 dB vicino al centro galattico; angolo di polarizzazione dall'angolo parallattico di Meeus (valori identici). YAEC non contiene più codice di WSJT-X.
- **1.9.14** – macOS: YAEC non partiva per «libX11.dylib» non trovata (Mono 6.12 con XQuartz, anche su Apple Silicon): il lanciatore ora indica a Mono dove sono le librerie di XQuartz (/opt/X11/lib) e avvia direttamente il binario di Mono; se XQuartz è incompleto lo dice con un avviso.
- **1.9.13** – Stazioni da provare: fino a 432 MHz il Dpol non toglie più dall'S/N una perdita calcolata come se la rotazione di Faraday fosse zero (in realtà non si conosce) e conta solo come rischio di polarizzazione, così non pesa due volte sull'indice; a 1296 MHz resta come prima, perché lì Faraday è trascurabile. Elenco di PA0PLY: se il sito risponde con una pagina incompleta si riprova e si legge dalle sue API. Polarizzazione sul mondo: si sceglie la banda (144, 432 o 1296 MHz, la stessa di Stazioni da provare); fino a 432 MHz i colori mostrano il rischio che manchi uno dei due sensi (MNR, peggiore con Dpol a 45°), a 1296 MHz la perdita diretta (peggiore a 90°); i pallini sono le stazioni con il punteggio del giorno: passandoci sopra un fumetto mostra nominativo, punteggio, finestra migliore e S/N, con un clic la stazione diventa il DX.

Full history in every README language: [CHANGELOG.md](CHANGELOG.md); in the program: *Help and tools*.

## For developers

You do not need to compile anything to use YAEC: the installer and the packages above are built automatically. If you want to build it yourself on Windows, `compila.bat` compiles `YAEC.cs` with the C# compiler included in Windows (.NET Framework 4, C# 5). Every push is compiled by GitHub Actions on Windows and started on Linux with Mono; when the `VERSION` file on `main` holds a new version, the workflow publishes the release with the Windows installer (Inno Setup) and the Linux and macOS packages (`.github/workflows/build.yml`).

## License

See `LICENZA.txt`.
