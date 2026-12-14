<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT, mandrikaart](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

Antennirootori juhtimine asimutaalkaardiga, Windowsile (ka 7), Linuxile, Raspberry Pi-le ja Macile.
Autor Costantino Cerrotta IC8TEM, litsents GPL-3.0-or-later. Esimene avalik versioon 0.1.0, **eksperimentaalne**.

## Mida see teeb

- **Asimutaalne ekvidistantne kaart**, tsentreeritud sinu lokaatorile, kahes üldpaigutuses: **mandriline** (valitud raadius, hiirerattaga suum, ruudustik) ja **ülemaailmne**. See näitab maismaad, rannikuid ja piire (Natural Earth), kaugusringe, hallijoont (greyline), Päikest ja Kuud, antenni keeglit valitud kiirelaiusega ning käsitletud suunda. Klõps punktil annab selle lokaatori, kauguse ja suuna; topeltklõps pöörab antenni.
- **Rootorid**: Prosistel (D ja Combi-Track), Yaesu GS-232A/B (ka k3ng, ERC ja sarnased), SPID Rot1Prog/Rot2Prog, EasyComm I/II, Hy-Gain DCU-1 / Rotor-EZ ning mis tahes Hamlibi rootor **rotctld** kaudu. Protokollid on ümber kirjutatud Hamlibi draiveritest.
- **Pöördeulatus ja overlap**: vaikimisi pöördeulatus on draiveri oma (0–360°, 0–450°, −180…540°); rotctld puhul loetakse see seadistatud rootorist. Selle saab ka käsitsi sisestada (450, 500, 540°…). Overlap'iga valib programm lühima pöörde ja kui rootor on üle 360°, kuvab hoiatuse **OVERLAP**.
- **Keelatud sektorid**: antenn ei suuna kunagi neisse ega läbi nende. Käsk, mis neid vajaks, lükatakse hoiatusega tagasi.
- **Maastiku horisont** (valikuline, ainult informatiivne). See kasutab Copernicus DEM GLO-90 kõrgusi Open-Meteo kaudu. See hoiatab, kui suunad sinna, kus horisont on suletud, kuid ei takista sind.
- **Jälgimine**: Kuu (YAEC efemeriidid), Päike, satelliidid ja raadioallikad (YAEC tabel).
  - Satelliidid kasutavad SGP4 (SGP.NET), CelesTraki automaatselt uuendatavate Kepleri elementidega ja Doppleri jaoks korrigeeritud SatNOGS-i sagedustega.
  - Ilma kõrgusrootorita toimub jälgimine ainult asimuudis.
- **Käsud teistest programmidest**:
  - PstRotator UDP (port 12000)
  - N1MM Logger+ (12040)
  - Win-Test (9871)
  - AirScout (9872): lennukite jälgimine töötab ka ilma kõrguseta
  - WSJT-X/JTDX/MSHV üle UDP (2237)
  - olekufailid `wsjtx_status.txt` (WSJT-X, JTDX, NBMODES-IC8TEM) ja `mshv_status.txt` (MSHV): kui valid oma FT8-programmis jaama, pöördub antenn selle poole, kui piirangud lubavad.
- **CALL3.TXT**: kutsung → lokaator otsing, uuendatakse samadest allikatest mis LIVETROPOVHF-i. Käsitsi tehtud kirjed jäävad ülaossa.

![YA-ROT, maailmakaart Kuu jälgimisega](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## Käsiraamat

Käsiraamat (itaalia keeles) on [wikis](https://github.com/ic8tem/YA-ROT/wiki): paigaldamine, esimene käivitus, rootorid, piirangud ja overlap, kaart, jälgimine, teised programmid, CALL3.TXT, andmed ja failid.

📄 [Raspberry juhend (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Arduino/ESP32 juhend (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## Kompileerimine

Vajate [.NET 8 SDK-d](https://dotnet.microsoft.com/download).

- Windows 10/11: `compila.bat` (või `avvia.bat`, mis kompileerib esimesel käivitusel)
- Windows 7/8: `compila_win7.bat`
- Linux, Raspberry Pi, Mac: `./compila.sh`

Kõik andmed (seaded, kaardid, CALL3.TXT, TLE-d, horisont, logi) asuvad programmi kõrval olevas kaustas `Dati`, mitte kunagi AppData-s.

## Tänuavaldused

- Rootoriprotokollid: [Hamlib](https://github.com/Hamlib/Hamlib) (Prosisteli draiver IZ7CRX-ilt, gs232a, spid, easycomm, rotorez).
- Satelliidid: [SGP.NET](https://github.com/parzivail/SGP.NET) (MIT), [CelesTrak](https://celestrak.org), [SatNOGS DB](https://db.satnogs.org).
- Kaardid: [Natural Earth](https://www.naturalearthdata.com) (avalik omand).
- Kõrgused: Copernicus DEM GLO-90 (© DLR ja Airbus, pakutud Copernicuse raames) [Open-Meteo](https://open-meteo.com) kaudu.
- Win-Testi/AirScouti sõnumid: [AirScout](https://github.com/dl2alf/AirScout), autor DL2ALF.
- Kuu, Päike ja raadioallikad: YAEC, autor IC8TEM.

## Tänusõnad

- IU6PPX Cristian ja IC8FAX Giacobbe idee ja programmi soovi eest.
- IK7FPV Giuseppe (Pino) ja IK7IMK Nicola kõige esimeste testide ja abi eest.
- IU5HIU Simona Linuxi testide ja abi eest: tänu temale on YA-ROT-il ise uuenev jadaportide loend, rotctld host ja port esmasel seadistamisel, käsurea valikud (--help, --version, --view-cfg, --force-setup), hoiatus, kui seadeid ei saa salvestada, ja automaattest päris hiireklõpsudega.
