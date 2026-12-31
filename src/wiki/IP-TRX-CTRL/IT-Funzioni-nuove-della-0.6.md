# Funzioni nuove della 0.6 (0.6.0 – 0.6.5)

Le 0.6.x sono **pre-release**: si scaricano dalla [pagina delle versioni](https://github.com/ic8tem/IP-TRX-CTRL/releases), ma l'aggiornamento automatico non le installa finché non diventano una release normale. Il protocollo resta il 3: funzionano con le 0.3.x, 0.4.x e 0.5.x.

## Lingue (0.6.0, 0.6.1)

L'interfaccia è in **38 lingue**, sloveno compreso; si sceglie in Impostazioni. Al primo avvio il programma usa la lingua del sistema. Ringraziamo KR4RLU Robert per la revisione dell'inglese.

## Contest dal client con N1MM+ (0.6.0)

- **CAT Kenwood per i programmi di log.** Il client fa vedere una radio Kenwood (TS-2000, TS-480 o TS-590SG) su una porta virtuale: com0com su Windows, «virtuale» su Linux e Mac.
  - Frequenza, modo, split, PTT e CW (comando KY) vanno alla radio remota.
  - Il cambio di VFO è rifiutato mentre si trasmette.
- **WinKeyer emulato.** N1MM+, DXLog, Win-Test e gli altri log mandano il CW, che esce dalla radio remota: dal keyer della radio, oppure dalla linea DTR/RTS del server.
- S55OO Goran ha provato CAT e WinKeyer con N1MM+: funzionano.

## Banda larga facoltativa (0.6.0)

- Con un collegamento stabile arriva anche il panadapter; con una linea instabile restano solo comandi e audio in cuffia.
- Modalità a scelta: automatica, sempre, mai.

## QSO nel database di QLog (0.6.0)

- Ogni QSO può andare direttamente in `qlog.db`, con DXCC, paese e zone presi da QLog stesso.
- I doppioni entro 30 minuti vengono scartati.

## Accordatore d'antenna e filtro (0.6.3, 0.6.4)

- **ATU** accende e spegne l'accordatore della radio; **TUNE** avvia l'accordatura, con le stesse regole del PTT.
- **FIL** sceglie il filtro della radio: da 50 Hz in CW fino a 9 kHz in AM.
- Dalla 0.6.4 l'accordatura non blocca più la trasmissione remota (precedenza a chi è alla radio) e non fa scattare la protezione ROS.
- S55OO lo ha provato con un IC-7600.

## Rotori d'antenna della stazione remota (0.6.5)

IP-TRX-CTRL non pilota i motori: parla con il programma del rotore sul PC della radio (**YA-ROT**, PstRotator, Node-RED…). Settori vietati, overlap e stop di sicurezza restano a quel programma.

**Sul server:** Impostazioni › «Rotori d'antenna (server)». Si scrive un rotore per riga, fino a 4, nel formato `nome; tipo; host:porta; scostamento; colore`:

```
R1; rotctld; 127.0.0.1:4533; 0; #E8A33D
R2; rotctld; 127.0.0.1:4534; 180; #1F6FD1
```

- `rotctld`: YA-ROT in modo server (4533 per il rotore principale, 4534, 4535, 4536 per gli altri) o rotctld di Hamlib.
- `pst`: UDP compatibile PstRotator, con la risposta sulla porta+1.
- Lo scostamento si aggiunge quando si girano tutti insieme (180 = antenna posteriore).

**Sul client:**
- **Scheda «Rotori»:** una riga per rotore con azimut, destinazione, «Gira» e «STOP», più «Gira tutti» e «STOP tutti». Chi è in solo ascolto può solo fermare.
- **Per i programmi di log:** Impostazioni › «Rotori remoti per i programmi di log (client)». Il client si fa vedere come **PstRotator** (UDP 12000, risposta su 12001) e come **rotore N1MM** (UDP 12040). N1MM+, YA-CONTEST, Win-Test e gli altri girano così l'antenna remota senza niente di nuovo.

Ringraziamenti: IV3FSG Elvira, KR4RLU Robert, S55OO Goran.
