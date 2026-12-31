# Neu in 0.6 (0.6.0 – 0.6.5)

Die Versionen 0.6.x sind **Vorabversionen**: Download über die [Versionsseite](https://github.com/ic8tem/IP-TRX-CTRL/releases); das automatische Update installiert sie erst, wenn sie reguläre Versionen werden. Das Protokoll bleibt 3: sie arbeiten mit 0.3.x, 0.4.x und 0.5.x zusammen.

## Sprachen (0.6.0, 0.6.1)

Die Oberfläche gibt es in **38 Sprachen**, auch Slowenisch; Auswahl in den Einstellungen. Dank an KR4RLU Robert für die Durchsicht des Englischen.

## Contest vom Client mit N1MM+ (0.6.0)

- **Kenwood-CAT für Logprogramme.** Der Client zeigt ein Kenwood-Funkgerät (TS-2000, TS-480 oder TS-590SG) an einem virtuellen Port (com0com unter Windows, „virtuell“ unter Linux und Mac).
  - Frequenz, Betriebsart, Split, PTT und CW gehen an das entfernte Funkgerät.
  - Ein VFO-Wechsel wird während des Sendens abgelehnt.
- **Emulierter WinKeyer.** CW aus N1MM+, DXLog oder Win-Test kommt aus dem entfernten Funkgerät.
- S55OO Goran hat es getestet: es funktioniert.

## Optionales Breitband, QSOs in QLog (0.6.0)

- Bei stabiler Verbindung kommt auch der Panadapter; bei instabiler Leitung bleiben nur Befehle und Kopfhörer-Audio.
- Jedes QSO kann direkt in `qlog.db` gehen.

## Antennentuner und Filter (0.6.3, 0.6.4)

- **ATU**, **TUNE** (mit denselben Regeln wie die PTT) und **FIL** (Filter von 50 Hz bis 9 kHz).
- Seit 0.6.4 sperrt das Abstimmen nicht mehr das Senden aus der Ferne und löst den SWR-Schutz nicht mehr aus.
- Getestet mit einem IC-7600.

## Antennenrotoren der entfernten Station (0.6.5)

IP-TRX-CTRL spricht mit dem Rotorprogramm am PC des Funkgeräts (**YA-ROT**, PstRotator, Node-RED…), das gesperrte Sektoren und den Sicherheitsstopp behält.

**Am Server** bis zu 4 Rotoren, einer pro Zeile, im Format `Name; Typ; Host:Port; Versatz; Farbe`:
- `rotctld`: YA-ROT-Server (4533, 4534, 4535, 4536) oder rotctld von Hamlib;
- `pst`: PstRotator-kompatibles UDP.

**Am Client:**
- **Reiter „Rotoren“**, mit „Drehen“ und „STOP“ je Rotor und „Alle drehen“.
- **PstRotator-Emulation** (UDP 12000/12001) und **N1MM** (UDP 12040), damit N1MM+, YA-CONTEST oder Win-Test die entfernte Antenne drehen.

Dank: IV3FSG Elvira, KR4RLU Robert, S55OO Goran.
