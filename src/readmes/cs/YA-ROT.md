<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT, kontinentální mapa](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

Ovládání anténního rotátoru s azimutální mapou, pro Windows (i 7), Linux, Raspberry Pi a Mac.
Autor: Costantino Cerrotta IC8TEM, licence GPL-3.0-or-later. První veřejná verze 0.1.0, **experimentální**.

## Co umí

- **Azimutální ekvidistantní mapa** se středem ve vašem lokátoru, ve dvou základních rozvrženích: **kontinentální** (poloměr dle vaší volby, zoom kolečkem myši, čtverce lokátorů) a **celosvětová**. Zobrazuje pevninu, pobřeží a hranice (Natural Earth), kružnice vzdáleností, greyline, Slunce a Měsíc, lalok antény se zvolenou šířkou svazku a zadaný směr. Kliknutí na bod zobrazí jeho lokátor, vzdálenost a azimut; dvojklik natočí anténu.
- **Rotátory**: Prosistel (D a Combi-Track), Yaesu GS-232A/B (také k3ng, ERC a podobné), SPID Rot1Prog/Rot2Prog, EasyComm I/II, Hy-Gain DCU-1 / Rotor-EZ a jakýkoli rotátor Hamlib přes **rotctld**. Protokoly jsou přepsány z ovladačů Hamlib.
- **Rozsah otáčení a overlap**: výchozí rozsah je dán ovladačem (0–360°, 0–450°, −180…540°); s rotctld se čte z nakonfigurovaného rotátoru. Lze jej také zadat ručně (450, 500, 540°…). S overlapem program volí nejkratší otočení, a když je rotátor za 360°, zobrazí upozornění **OVERLAP**.
- **Zakázané sektory**: anténa do nich nikdy nemíří ani jimi neprochází. Příkaz, který by je vyžadoval, je odmítnut s upozorněním.
- **Horizont terénu** (volitelné, pouze pro informaci). Používá výšky Copernicus DEM GLO-90 přes Open-Meteo. Upozorní vás, když míříte tam, kde je horizont zakrytý, ale nezastaví vás.
- **Sledování** Měsíce (efemeridy YAEC), Slunce, družic a radiových zdrojů (tabulka YAEC).
  - Družice používají SGP4 (SGP.NET), s Keplerovými prvky z CelesTrak automaticky aktualizovanými a frekvencemi SatNOGS korigovanými o Dopplerův posuv.
  - Bez elevačního rotátoru se sleduje jen v azimutu.
- **Příkazy z jiných programů**:
  - PstRotator UDP (port 12000)
  - N1MM Logger+ (12040)
  - Win-Test (9871)
  - AirScout (9872): sledování letadel funguje i bez elevace
  - WSJT-X/JTDX/MSHV přes UDP (2237)
  - stavové soubory `wsjtx_status.txt` (WSJT-X, JTDX, NBMODES-IC8TEM) a `mshv_status.txt` (MSHV): když ve svém FT8 programu vyberete stanici, anténa se na ni natočí, pokud to limity dovolí.
- **CALL3.TXT**: vyhledání značka → lokátor, aktualizované ze stejných zdrojů jako LIVETROPOVHF. Ručně vytvořené záznamy zůstávají nahoře.

![YA-ROT, celosvětová mapa se sledováním Měsíce](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## Příručka

Příručka (v italštině) je ve [wiki](https://github.com/ic8tem/YA-ROT/wiki): instalace, první spuštění, rotátory, limity a overlap, mapa, sledování, jiné programy, CALL3.TXT, data a soubory.

📄 [Průvodce Raspberry (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Průvodce Arduino/ESP32 (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## Sestavení

Potřebujete [.NET 8 SDK](https://dotnet.microsoft.com/download).

- Windows 10/11: `compila.bat` (nebo `avvia.bat`, který sestaví program při prvním spuštění)
- Windows 7/8: `compila_win7.bat`
- Linux, Raspberry Pi, Mac: `./compila.sh`

Všechna data (nastavení, mapy, CALL3.TXT, TLE, horizont, log) jsou ve složce `Dati` vedle programu, nikdy v AppData.

## Poděkování

- Protokoly rotátorů: [Hamlib](https://github.com/Hamlib/Hamlib) (ovladač Prosistel od IZ7CRX, gs232a, spid, easycomm, rotorez).
- Družice: [SGP.NET](https://github.com/parzivail/SGP.NET) (MIT), [CelesTrak](https://celestrak.org), [SatNOGS DB](https://db.satnogs.org).
- Mapy: [Natural Earth](https://www.naturalearthdata.com) (volné dílo).
- Výšky: Copernicus DEM GLO-90 (© DLR a Airbus, poskytnuto v rámci programu Copernicus) přes [Open-Meteo](https://open-meteo.com).
- Zprávy Win-Test/AirScout: [AirScout](https://github.com/dl2alf/AirScout) od DL2ALF.
- Měsíc, Slunce a radiové zdroje: YAEC od IC8TEM.

## Poděkování

- IU6PPX Cristian a IC8FAX Giacobbe za nápad a žádost o program.
- IK7FPV Giuseppe (Pino) a IK7IMK Nicola za úplně první testy a pomoc.
- IU5HIU Simona za testy na Linuxu a pomoc: díky ní má YA-ROT samoobnovující se seznam sériových portů, hostitele a port rotctld v prvním nastavení, volby příkazové řádky (--help, --version, --view-cfg, --force-setup), upozornění, když nelze uložit nastavení, a automatický test se skutečnými kliknutími myši.
