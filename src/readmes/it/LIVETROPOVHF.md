<!-- src: af031b03fca8 -->
# LIVETROPOVHF

**Propagazione troposferica VHF/UHF in tempo reale per radioamatori — di IC8TEM**

LIVETROPOVHF mette su una sola mappa la previsione della tropo e quello che succede davvero in aria dai 144 MHz in su.

![release](https://img.shields.io/github/v/release/ic8tem/LIVETROPOVHF) ![platforms](https://img.shields.io/badge/Windows%20%7C%20Linux%20%7C%20Raspberry%20Pi%20%7C%20Mac-blue) ![.NET](https://img.shields.io/badge/.NET-10-purple)

![LIVETROPOVHF](docs/img/schermata-mappa-linux.jpg)

![LIVETROPOVHF](docs/img/schermata-previsione-linux.jpg)

## Che cosa fa
- **Previsione** – mappe tropo di Hepburn e F5LEN, unite su tutto il mondo; isobare, isoterme a 850 hPa e inversione termica (Open-Meteo).
- **In diretta** – spot dai DX cluster (ON0DXK, DXMAPS con skimmer RBN, S50CLX), RBN e DM4X, PSKReporter (MQTT), le tue decodifiche WSJT-X / JTDX / MSHV (UDP), QSO dedotti da RR73/73.
- **Dati puliti** – solo dai 144 MHz in su (GRAVES 143.050 tenuto); meteor scatter, EME, QO-100 e falsi ascolti scartati; i percorsi oltre i 1000 km restano in attesa finché non sono confermati.
- **Locatori** – sempre a 6 caratteri: CALL3.TXT, voci a mano, file a strati, correzioni automatiche da DM4X/RBN, aggiornamenti MMMonVHF e G7VRD come ultima fonte.
- **Previsione propria (sperimentale, 1.2.0)** – mappa del guadagno calcolata dai profili verticali GFS (Bean e Dutton, Kerr), previsione del segnale tra due stazioni sul terreno Copernicus GLO-30 (SRTM1 prima della 1.3.2) (diffrazione, troposcatter, condotti, rumore ITU-R P.372), curve di livello del guadagno, isobare e linee d'inversione a scelta. Anche nella build per Windows 7 dalla 1.2.3.
- **Linguette (cinque gruppi)** – Mappa; Previsioni (propria β, Hepburn, F5LEN); GRAVES; Dati e fonti; Guide. Elenco precedente: Mappa, Hepburn, F5LEN, Previsione (sperimentale), GRAVES, Segnalazioni sospette (autoapprendimento), Raccolta dati, tre manuali tecnici con le fonti.
- **Portatile** – tutto accanto al programma (LIVETROPOVHF.ini, LIVETROPOVHF.db, Dati\\): niente registro di sistema, niente AppData. Interfaccia in 36 lingue.

## Scarica
Prendi l'ultima versione da **[Releases](../../releases/latest)**:
- **Windows 10/11**: `LIVETROPOVHF-…-windows-x64-setup.exe` (installa in `C:\LIVETROPOVHF`, senza diritti di amministratore) oppure lo zip portatile; ci sono anche le build x86 e ARM64.
- **Windows 7 SP1 / 8.1**: `LIVETROPOVHF-…-windows7-x64-setup.exe` (o x86, o lo zip portatile): una build nativa per .NET Framework 4.8.
- **Linux**: `.deb`, `.rpm`, Arch `.pkg.tar.zst`, Slackware `.txz`, `AppImage`, `tar.gz`; **Raspberry Pi** a 64/32 bit; **Alpine**.
- **Mac**: `.dmg` per Apple Silicon o Intel.

Per compilare dai sorgenti su Windows: doppio clic su `build-win64.bat` (installa in locale l'SDK di .NET 10 se manca).

## Windows 7 SP1 / 8.1
La build Windows normale usa .NET 10, che su Windows 7 non parte (*"Impossibile trovare il punto di ingresso GetSystemTimePreciseAsFileTime…"*); neanche i pacchetti .NET 6 della 1.0.1 partivano su tutti i Windows 7.
- Dalla **1.0.2** i pacchetti **`-windows7-x64`** e **`-windows7-x86`** (setup o zip portatile) sono un programma a parte scritto per **.NET Framework 4.8** con una finestra WinForms (cartella `Win7` nei sorgenti). Motore, mappa e vista GRAVES sono lo stesso codice della build normale; la finestra e il disegno (GDI+) sono riscritti. Stesse linguette, stesse 36 lingue.
- Serve **Microsoft .NET Framework 4.8** (compreso in Windows 10/11, da scaricare gratis per Windows 7 SP1 e 8.1): il setup controlla e, se manca, apre la pagina di download di Microsoft.
- Manca su Windows 7: la lettura OCR degli assi delle mappe e il banco di taratura manuale (le zone di Hepburn e F5LEN hanno estensioni di fabbrica, quindi in pratica non cambia niente).
- Se hai installato la 1.0.0 o la 1.0.1 su Windows 7, scarica a mano il setup `windows7` e installalo sopra quello vecchio. Impostazioni e dati restano; da lì in poi gli aggiornamenti sono automatici. Dettagli: [Wiki – Windows 7 e 8.1](../../wiki/Windows-7-e-8.1).

## Aggiornamenti automatici
Ogni 30 minuti il programma controlla l'ultima Release e, se è più nuova, scarica il pacchetto portatile per la sua piattaforma e sostituisce in silenzio i propri file; la nuova versione parte al lancio successivo. Impostazioni, archivio, `Dati\` e `CALL3.TXT` non vengono mai toccati.

## Documentazione
- [Wiki](../../wiki) – primi passi, criteri di scarto, colori della mappa.
- [CHANGELOG.md](CHANGELOG.md) – storia delle versioni.
- Nel programma: linguette *Funzionamento*, *Costruzione della mappa*, *Come si forma la tropo* (in italiano, esportabili in Word).

## Riconoscimenti
Mappe tropo: W. R. Hepburn (DX Info Centre), F5LEN. Meteo: NOAA GFS (NOMADS) e Open-Meteo; clima radio da ECMWF ERA5 tramite Open-Meteo (Copernicus Climate Change Service, CC BY 4.0). Terreno: Copernicus DEM GLO-30 (© DLR e.V. 2010–2014 e © Airbus Defence and Space GmbH 2014–2018, fornito nell'ambito di COPERNICUS dall'Unione europea e dall'ESA). Modelli di propagazione: NTIA/ITS Irregular Terrain Model (opera del governo degli Stati Uniti), ITU-R P.452, P.617, P.453, NBS TN101. Linee di costa: Natural Earth. Spot: DX cluster, Reverse Beacon Network, DM4X, PSKReporter. Database dei nominativi: CALL3.TXT / MMMonVHF, API dei locatori di G7VRD. Dati GRAVES: PE1ITR e il progetto YA-MS.

Grazie a **I5MZY Massimo Zannoni** per le prove su Windows 7 e Windows 8.

## Licenza
LIVETROPOVHF è software libero con licenza **GNU General Public License v3.0** ([LICENSE](LICENSE)): si può usare, studiare, condividere e modificare; le versioni modificate distribuite restano GPL-3.0, con il codice sorgente. Nessuna garanzia.

Componenti di terzi (tutti compatibili con la GPL-3.0): Avalonia (MIT), MQTTnet (MIT), Microsoft.Data.Sqlite e System.Text.Json (MIT), SQLite (pubblico dominio), port dell'ITM dal codice NTIA/ITS (opera del governo degli Stati Uniti). I dati si scaricano durante l'uso dai loro fornitori e non sono ridistribuiti qui (dati ITU-R, Copernicus DEM, GFS, ERA5, mappe e reti di spot mantengono le loro condizioni).

---
*Software per uso radioamatoriale. Le previsioni sono indicazioni, non garanzie.*
