# YAEC – Yet Another EME Calc

*a cura di Costantino IC8TEM*

🍎 **Thanks to Randolf DL6KAI** for his help in developing the macOS version. · **Grazie a Randolf DL6KAI** per l'aiuto nello sviluppo della versione per macOS.

Moon position, pointing windows, EME link budget, sky and solar noise calculator for radio amateurs, in 38 languages. Windows, Linux and macOS (Linux and macOS with Mono).

Posizione della Luna, finestre di puntamento, budget del collegamento EME, rumore del cielo e del Sole per radioamatori, in 38 lingue. Windows, Linux e macOS (Linux e macOS con Mono).

[![Ko-fi](https://img.shields.io/badge/Ko--fi-ic8tem-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/ic8tem)

## Videos

| | English | Italiano |
|---|---|---|
| [▶ What YAEC calculates](docs/video/YAEC_presentation_en.mp4) (2 min) · [subtitles](docs/video/YAEC_presentation_en.srt) | A tour of the calculation tabs | Le linguette di calcolo |
| [▶ Getting started](docs/video/YAEC_getting_started_en.mp4) (5 min) · [subtitles](docs/video/YAEC_getting_started_en.srt) | A first EME evening step by step | Una prima serata EME passo passo |

## README in 38 languages

[English](lingue/README_en.txt) · [Italiano](lingue/README_it.txt) · [Deutsch](lingue/README_de.txt) · [Français](lingue/README_fr.txt) · [Español](lingue/README_es.txt) · [Português](lingue/README_pt.txt) · [Português (Brasil)](lingue/README_pt-BR.txt) · [Nederlands](lingue/README_nl.txt) · [Svenska](lingue/README_sv.txt) · [Norsk](lingue/README_nb.txt) · [Dansk](lingue/README_da.txt) · [Íslenska](lingue/README_is.txt) · [Eesti](lingue/README_et.txt) · [Latviešu](lingue/README_lv.txt) · [Lietuvių](lingue/README_lt.txt) · [Polski](lingue/README_pl.txt) · [Čeština](lingue/README_cs.txt) · [Slovenčina](lingue/README_sk.txt) · [Slovenščina](lingue/README_sl.txt) · [Magyar](lingue/README_hu.txt) · [Română](lingue/README_ro.txt) · [Ελληνικά](lingue/README_el.txt) · [Русский](lingue/README_ru.txt) · [Українська](lingue/README_uk.txt) · [Türkçe](lingue/README_tr.txt) · [Afrikaans](lingue/README_af.txt) · [العربية](lingue/README_ar.txt) · [עברית](lingue/README_he.txt) · [اردو](lingue/README_ur.txt) · [हिन्दी](lingue/README_hi.txt) · [বাংলা](lingue/README_bn.txt) · [Bahasa Indonesia](lingue/README_id.txt) · [Tagalog](lingue/README_tl.txt) · [ไทย](lingue/README_th.txt) · [中文 (简体)](lingue/README_zh.txt) · [中文 (繁體)](lingue/README_zh-TW.txt) · [日本語](lingue/README_ja.txt) · [한국어](lingue/README_ko.txt)

The program and the licence are in the same 38 languages, its two manuals in 37 (in Slovenian they are shown in English); the language is chosen at the top of the main screen.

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
  - **Easiest way (from 1.9.18): one Terminal command.** Open *Terminal*, paste this line and press Enter:

     ```
     curl -fsSL https://raw.githubusercontent.com/ic8tem/YAEC/main/packaging/macos/install.sh | bash
     ```

     It installs Mono, XQuartz and, if needed, Rosetta (it asks for your Mac password, which is not shown while you type), downloads the latest YAEC, checks its SHA-256, puts it in *Applications* without the Gatekeeper block and starts it. From then on the launcher updates YAEC by itself, even if an installed version does not start, and if YAEC stops at startup it offers to send the author an error report (on GitHub or by e-mail), which you read before sending; your user name is removed.
  - **With Homebrew (from 1.9.19):** `brew tap ic8tem/tap`, then `brew install --cask ic8tem/tap/yaec` (Mono and XQuartz are installed too).
  - **By hand:**
  1. Install [Mono for macOS](https://www.mono-project.com/download/stable/) and [XQuartz](https://www.xquartz.org).
  2. Open the `.dmg` and drag YAEC into *Applications*; the first time, right-click YAEC → *Open* (the app is not signed by Apple).
  3. **Mac with an Apple processor (M1–M4):** Mono runs through **Rosetta 2**. If YAEC does not start (*"Bad CPU type in executable"* in `~/Library/Application Support/YAEC/data/mono-log.txt`), open *Terminal* and run

     ```
     sudo softwareupdate --install-rosetta --agree-to-license
     ```

     It asks for your Mac password, which is not shown while you type. Then start YAEC again.
  4. **Warnings for Mac users**
     - Log out and back in (or restart the Mac) after installing XQuartz: before that, X11 windows cannot open.
     - Up to 1.9.13 YAEC could stop at once with *"DllNotFoundException: libX11.dylib"* in `mono-log.txt` (Mono 6.12 with XQuartz). From **1.9.14** the launcher finds the XQuartz libraries in `/opt/X11/lib` by itself. Up to 1.9.15 it could then stop with *"EntryPointNotFoundException: GdipCreateFromXDrawable_linux"*: Mono's libgdiplus for the Mac cannot draw in XQuartz windows, so from **1.9.16** YAEC.app contains its own libgdiplus with X11 (Intel and Apple Silicon, also with Mono under Rosetta). If you have an older version that does not start, download the `.dmg` of the latest release by hand once: automatic updates cannot reach a program that does not start.
     - If XQuartz is incomplete, YAEC says so with a message: reinstall it from [xquartz.org](https://www.xquartz.org).
     - The window is drawn by Mono's own Windows Forms through XQuartz, so it looks a little different from Windows.
     - If YAEC still does not start, use the *Send on GitHub* / *Send by e-mail* buttons that appear (from 1.9.18), or send the author the file `~/Library/Application Support/YAEC/data/mono-log.txt`.
- **Updates** – from 1.9.11 YAEC updates itself silently (Windows, AppImage, `.tar.gz`, macOS app): it checks GitHub at start-up and every 30 minutes, downloads in the background and checks SHA-256; on Windows the new version installs when you close YAEC, elsewhere it starts at the next launch; `.deb`, `.rpm`, Arch and Slackware packages are updated with the package manager.

**Italiano**
- **Windows** – avvia `YAEC-x.y-windows-x64-setup.exe`: installa in *Documenti\YAEC* senza diritti di amministratore. SmartScreen: *Ulteriori informazioni* → *Esegui comunque*. Senza installare: estrai il `-portatile.zip` e avvia `YAEC.exe`.
- **Debian, Ubuntu, Mint, Raspberry Pi** – `sudo apt install ./yaec_x.y_amd64.deb` (installa anche Mono), poi avvia `yaec`.
- **Altri Linux e BSD** – installa Mono (`mono-complete`), estrai il `.tar.gz` e lancia `./install.sh`; oppure usa l'AppImage.
- **macOS (sperimentale)**
  - **Il modo più semplice (dalla 1.9.18): un solo comando nel Terminale.** Apri *Terminale*, incolla questa riga e premi Invio:

     ```
     curl -fsSL https://raw.githubusercontent.com/ic8tem/YAEC/main/packaging/macos/install.sh | bash
     ```

     Installa Mono, XQuartz e, se serve, Rosetta (chiede la password del Mac, che non si vede mentre la scrivi), scarica l'ultima YAEC, ne controlla lo SHA-256, la mette in *Applicazioni* senza il blocco di Gatekeeper e la avvia. Da lì in poi il lanciatore aggiorna YAEC da solo, anche se una versione installata non partisse, e se YAEC si ferma all'avvio propone di mandare all'autore un rapporto d'errore (su GitHub o per e-mail), che leggi prima dell'invio; il nome utente viene tolto.
  - **Con Homebrew (dalla 1.9.19):** `brew tap ic8tem/tap`, poi `brew install --cask ic8tem/tap/yaec` (installa anche Mono e XQuartz).
  - **A mano:**
  1. Installa [Mono per macOS](https://www.mono-project.com/download/stable/) e [XQuartz](https://www.xquartz.org).
  2. Apri il `.dmg` e trascina YAEC in *Applicazioni*; la prima volta clic destro su YAEC → *Apri* (l'app non è firmata da Apple).
  3. **Mac con processore Apple (M1–M4):** Mono funziona tramite **Rosetta 2**. Se YAEC non parte (*«Bad CPU type in executable»* in `~/Library/Application Support/YAEC/data/mono-log.txt`), apri *Terminale* e scrivi

     ```
     sudo softwareupdate --install-rosetta --agree-to-license
     ```

     Chiede la password del Mac, che non si vede mentre la scrivi. Poi riavvia YAEC.
  4. **Avvertenze per chi usa il Mac**
     - Dopo aver installato XQuartz esci e rientra nella sessione (o riavvia il Mac): prima le finestre X11 non si possono aprire.
     - Fino alla 1.9.13 YAEC poteva fermarsi subito con *«DllNotFoundException: libX11.dylib»* in `mono-log.txt` (Mono 6.12 con XQuartz). Dalla **1.9.14** il lanciatore trova da solo le librerie di XQuartz in `/opt/X11/lib`. Fino alla 1.9.15 poteva poi fermarsi con *«EntryPointNotFoundException: GdipCreateFromXDrawable_linux»*: la libgdiplus di Mono per il Mac non sa disegnare nelle finestre di XQuartz, quindi dalla **1.9.16** YAEC.app contiene una sua libgdiplus con X11 (Intel e Apple Silicon, anche con Mono sotto Rosetta). Se hai una versione precedente che non parte, scarica a mano una volta il `.dmg` dell'ultima release: l'aggiornamento automatico non può arrivare a un programma che non si avvia.
     - Se XQuartz è incompleto, YAEC lo dice con un avviso: reinstallalo da [xquartz.org](https://www.xquartz.org).
     - La finestra è disegnata dal Windows Forms di Mono attraverso XQuartz, quindi è un po' diversa da quella di Windows.
     - Se YAEC continua a non partire, usa i pulsanti *Send on GitHub* / *Send by e-mail* che compaiono (dalla 1.9.18), oppure manda all'autore il file `~/Library/Application Support/YAEC/data/mono-log.txt`.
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
- **1.9.22** – GitHub and Ko-fi buttons in the top bar.
- **1.9.21** – New language: Slovenian (38 in total).
- **1.9.20** – Main screen: the Dgrd box is now titled DEGRADATION, larger and in bold, instead of SKY AND GEOMETRY.
- **1.9.19** – macOS: YAEC can also be installed with Homebrew (brew install --cask ic8tem/tap/yaec, with Mono and XQuartz); with the native Apple Silicon Mono, such as Homebrew's, YAEC closed as soon as its window appeared (Mono error in XGetIMValues): the launcher now turns off the XIM input method, which Latin-script languages do not need.
- **1.9.18** – macOS: installation with a single Terminal command (it also installs Mono, XQuartz and, if needed, Rosetta); the YAEC.app launcher looks for updates and installs them before starting Mono, even when the installed version does not start; if YAEC stops at startup, one click sends the author an error report (on GitHub or by e-mail), which you read before sending and which does not contain your user name.

**Italiano**
- **1.9.22** – Pulsanti GitHub e Ko-fi nella barra in alto.
- **1.9.21** – Nuova lingua: sloveno (38 in tutto).
- **1.9.20** – Schermata principale: il riquadro della Dgrd ha ora il titolo DEGRADAZIONE, più grande e in grassetto, al posto di CIELO E GEOMETRIA.
- **1.9.19** – macOS: YAEC si installa anche con Homebrew (brew install --cask ic8tem/tap/yaec, con Mono e XQuartz); con il Mono nativo per Apple Silicon, come quello di Homebrew, YAEC si chiudeva appena compariva la finestra (errore di Mono in XGetIMValues): il lanciatore ora spegne il metodo di input XIM, che per le lingue latine non serve.
- **1.9.18** – macOS: installazione con un solo comando nel Terminale (installa anche Mono, XQuartz e, se serve, Rosetta); il lanciatore di YAEC.app cerca gli aggiornamenti e li installa prima di avviare Mono, anche quando la versione installata non parte; se YAEC si ferma all'avvio, un clic manda all'autore un rapporto d'errore (su GitHub o per e-mail), che si legge prima dell'invio e non contiene il nome utente.

Full history in every README language: [CHANGELOG.md](CHANGELOG.md); in the program: *Help and tools*.

## For developers

You do not need to compile anything to use YAEC: the installer and the packages above are built automatically. If you want to build it yourself on Windows, `compila.bat` compiles `YAEC.cs` with the C# compiler included in Windows (.NET Framework 4, C# 5). Every push is compiled by GitHub Actions on Windows and started on Linux with Mono; when the `VERSION` file on `main` holds a new version, the workflow publishes the release with the Windows installer (Inno Setup) and the Linux and macOS packages (`.github/workflows/build.yml`).

## License

See `LICENZA.txt`.
