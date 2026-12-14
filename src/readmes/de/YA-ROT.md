<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT, Kontinentalkarte](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

Steuerung des Antennenrotors mit Azimutalkarte, für Windows (auch 7), Linux, Raspberry Pi und Mac.
Von Costantino Cerrotta IC8TEM, Lizenz GPL-3.0-or-later. Erste öffentliche Version 0.1.0, **experimentell**.

## Was es macht

- **Mittabstandstreue Azimutalkarte** mit deinem Locator als Mittelpunkt, in zwei Grundansichten: **kontinental** (Radius nach Wahl, Zoom mit dem Mausrad, Locatorfelder) und **weltweit**. Sie zeigt Land, Küsten und Grenzen (Natural Earth), Entfernungskreise, die Greyline, Sonne und Mond, die Antennenkeule mit dem von dir gewählten Öffnungswinkel und die befohlene Richtung. Ein Klick auf einen Punkt liefert Locator, Entfernung und Richtung; ein Doppelklick dreht die Antenne.
- **Rotoren**: Prosistel (D und Combi-Track), Yaesu GS-232A/B (auch k3ng, ERC und ähnliche), SPID Rot1Prog/Rot2Prog, EasyComm I/II, Hy-Gain DCU-1 / Rotor-EZ und jeder Hamlib-Rotor über **rotctld**. Die Protokolle sind aus den Hamlib-Treibern neu geschrieben.
- **Drehbereich und Überlappung**: Der Standard-Drehbereich ist der des Treibers (0–360°, 0–450°, −180…540°); mit rotctld wird er vom konfigurierten Rotor gelesen. Er kann auch von Hand eingegeben werden (450, 500, 540°…). Mit Überlappung wählt das Programm die kürzeste Drehung und zeigt, wenn der Rotor über 360° hinaus steht, die Warnung **OVERLAP**.
- **Gesperrte Sektoren**: Die Antenne zeigt nie in sie hinein und dreht nie durch sie hindurch. Ein Befehl, der sie bräuchte, wird mit einer Warnung abgelehnt.
- **Geländehorizont** (optional, nur zur Information). Er verwendet Höhen aus Copernicus DEM GLO-90 über Open-Meteo. Er warnt dich, wenn du dorthin zeigst, wo der Horizont verdeckt ist, hält dich aber nicht auf.
- **Nachführung** von Mond (YAEC-Ephemeriden), Sonne, Satelliten und Radioquellen (YAEC-Tabelle).
  - Satelliten nutzen SGP4 (SGP.NET), mit automatisch aktualisierten Keplerelementen von CelesTrak und dopplerkorrigierten SatNOGS-Frequenzen.
  - Ohne Elevationsrotor erfolgt die Nachführung nur im Azimut.
- **Befehle aus anderen Programmen**:
  - PstRotator UDP (Port 12000)
  - N1MM Logger+ (12040)
  - Win-Test (9871)
  - AirScout (9872): Flugzeugnachführung funktioniert auch ohne Elevation
  - WSJT-X/JTDX/MSHV über UDP (2237)
  - die Statusdateien `wsjtx_status.txt` (WSJT-X, JTDX, NBMODES-IC8TEM) und `mshv_status.txt` (MSHV): Wenn du in deinem FT8-Programm eine Station auswählst, dreht sich die Antenne zu ihr, sofern die Grenzen es erlauben.
- **CALL3.TXT**: Abfrage Rufzeichen → Locator, aktualisiert aus denselben Quellen wie LIVETROPOVHF. Von Hand angelegte Einträge bleiben oben.

![YA-ROT, Weltkarte mit Mondnachführung](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## Handbuch

Das Handbuch (auf Italienisch) steht im [Wiki](https://github.com/ic8tem/YA-ROT/wiki): Installation, erster Start, Rotoren, Grenzen und Überlappung, Karte, Nachführung, andere Programme, CALL3.TXT, Daten und Dateien.

📄 [Raspberry-Anleitung (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Arduino/ESP32-Anleitung (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## Kompilieren

Du brauchst das [.NET 8 SDK](https://dotnet.microsoft.com/download).

- Windows 10/11: `compila.bat` (oder `avvia.bat`, das beim ersten Start kompiliert)
- Windows 7/8: `compila_win7.bat`
- Linux, Raspberry Pi, Mac: `./compila.sh`

Alle Daten (Einstellungen, Karten, CALL3.TXT, TLEs, Horizont, Log) liegen im Ordner `Dati` neben dem Programm, nie in AppData.

## Danksagung

- Rotorprotokolle: [Hamlib](https://github.com/Hamlib/Hamlib) (Prosistel-Treiber von IZ7CRX, gs232a, spid, easycomm, rotorez).
- Satelliten: [SGP.NET](https://github.com/parzivail/SGP.NET) (MIT), [CelesTrak](https://celestrak.org), [SatNOGS DB](https://db.satnogs.org).
- Karten: [Natural Earth](https://www.naturalearthdata.com) (gemeinfrei).
- Höhen: Copernicus DEM GLO-90 (© DLR und Airbus, bereitgestellt im Rahmen von Copernicus) über [Open-Meteo](https://open-meteo.com).
- Win-Test/AirScout-Nachrichten: [AirScout](https://github.com/dl2alf/AirScout) von DL2ALF.
- Mond, Sonne und Radioquellen: YAEC von IC8TEM.

## Dank

- IU6PPX Cristian und IC8FAX Giacobbe für die Idee und den Wunsch nach dem Programm.
- IK7FPV Giuseppe (Pino) und IK7IMK Nicola für die allerersten Tests und ihre Hilfe.
- IU5HIU Simona für die Tests unter Linux und ihre Hilfe: dank ihr hat YA-ROT die sich selbst aktualisierende Liste der seriellen Ports, Host und Port von rotctld in der Ersteinrichtung, die Kommandozeilenoptionen (--help, --version, --view-cfg, --force-setup), die Warnung, wenn Einstellungen nicht gespeichert werden können, und den automatischen Test mit echten Mausklicks.
