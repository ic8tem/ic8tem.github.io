<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT, kontinentálna mapa](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

Ovládanie anténneho rotátora s azimutálnou mapou, pre Windows (aj 7), Linux, Raspberry Pi a Mac.
Autor: Costantino Cerrotta IC8TEM, licencia GPL-3.0-or-later. Prvá verejná verzia 0.1.0, **experimentálna**.

## Čo robí

- **Azimutálna ekvidištantná mapa** so stredom vo vašom lokátore, v dvoch základných zobrazeniach: **kontinentálnom** (polomer podľa vlastného výberu, zoom kolieskom myši, štvorce lokátora) a **celosvetovom**. Zobrazuje pevninu, pobrežia a hranice (Natural Earth), kružnice vzdialenosti, greyline, Slnko a Mesiac, lalok antény so zvolenou šírkou zväzku a zadaný smer. Kliknutie na bod zobrazí jeho lokátor, vzdialenosť a azimut; dvojklik natočí anténu.
- **Rotátory**: Prosistel (D a Combi-Track), Yaesu GS-232A/B (aj k3ng, ERC a podobné), SPID Rot1Prog/Rot2Prog, EasyComm I/II, Hy-Gain DCU-1 / Rotor-EZ a akýkoľvek rotátor Hamlib cez **rotctld**. Protokoly sú prepísané z ovládačov Hamlib.
- **Rozsah otáčania a prekrytie (overlap)**: predvolený rozsah je podľa ovládača (0–360°, 0–450°, −180…540°); pri rotctld sa načíta z nakonfigurovaného rotátora. Dá sa zadať aj ručne (450, 500, 540°…). Pri prekrytí program zvolí najkratšie otočenie a keď je rotátor za 360°, zobrazí varovanie **OVERLAP**.
- **Zakázané sektory**: anténa do nich nikdy nesmeruje ani cez ne neprechádza. Príkaz, ktorý by ich vyžadoval, sa odmietne s varovaním.
- **Horizont terénu** (voliteľný, iba informatívny). Používa výšky Copernicus DEM GLO-90 cez Open-Meteo. Upozorní vás, keď smerujete tam, kde je horizont zakrytý, ale nezabráni vám v tom.
- **Sledovanie** Mesiaca (efemeridy YAEC), Slnka, satelitov a rádiových zdrojov (tabuľka YAEC).
  - Satelity používajú SGP4 (SGP.NET), s Keplerovými prvkami CelesTrak aktualizovanými automaticky a frekvenciami SatNOGS korigovanými o Dopplerov posun.
  - Bez elevačného rotátora sa sleduje iba v azimute.
- **Príkazy z iných programov**:
  - PstRotator UDP (port 12000)
  - N1MM Logger+ (12040)
  - Win-Test (9871)
  - AirScout (9872): sledovanie lietadiel funguje aj bez elevácie
  - WSJT-X/JTDX/MSHV cez UDP (2237)
  - stavové súbory `wsjtx_status.txt` (WSJT-X, JTDX, NBMODES-IC8TEM) a `mshv_status.txt` (MSHV): keď vo svojom FT8 programe vyberiete stanicu, anténa sa k nej natočí, ak to limity dovolia.
- **CALL3.TXT**: vyhľadávanie značka → lokátor, aktualizované z rovnakých zdrojov ako LIVETROPOVHF. Ručne zadané záznamy zostávajú navrchu.

![YA-ROT, celosvetová mapa so sledovaním Mesiaca](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## Príručka

Príručka (po taliansky) je vo [wiki](https://github.com/ic8tem/YA-ROT/wiki): inštalácia, prvé spustenie, rotátory, limity a prekrytie, mapa, sledovanie, iné programy, CALL3.TXT, údaje a súbory.

📄 [Sprievodca Raspberry (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Sprievodca Arduino/ESP32 (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## Zostavenie

Potrebujete [.NET 8 SDK](https://dotnet.microsoft.com/download).

- Windows 10/11: `compila.bat` (alebo `avvia.bat`, ktorý program zostaví pri prvom spustení)
- Windows 7/8: `compila_win7.bat`
- Linux, Raspberry Pi, Mac: `./compila.sh`

Všetky údaje (nastavenia, mapy, CALL3.TXT, TLE, horizont, záznam) sú v priečinku `Dati` vedľa programu, nikdy v AppData.

## Poďakovanie

- Protokoly rotátorov: [Hamlib](https://github.com/Hamlib/Hamlib) (ovládač Prosistel od IZ7CRX, gs232a, spid, easycomm, rotorez).
- Satelity: [SGP.NET](https://github.com/parzivail/SGP.NET) (MIT), [CelesTrak](https://celestrak.org), [SatNOGS DB](https://db.satnogs.org).
- Mapy: [Natural Earth](https://www.naturalearthdata.com) (public domain).
- Výšky: Copernicus DEM GLO-90 (© DLR a Airbus, poskytnuté v rámci Copernicus) cez [Open-Meteo](https://open-meteo.com).
- Správy Win-Test/AirScout: [AirScout](https://github.com/dl2alf/AirScout) od DL2ALF.
- Mesiac, Slnko a rádiové zdroje: YAEC od IC8TEM.

## Poďakovanie

- IU6PPX Cristian a IC8FAX Giacobbe za nápad a žiadosť o program.
- IK7FPV Giuseppe (Pino) a IK7IMK Nicola za úplne prvé testy a pomoc.
- IU5HIU Simona za testy na Linuxe a pomoc: vďaka nej má YA-ROT samoobnovujúci sa zoznam sériových portov, hostiteľa a port rotctld v prvom nastavení, voľby príkazového riadka (--help, --version, --view-cfg, --force-setup), upozornenie, keď nastavenia nemožno uložiť, a automatický test so skutočnými kliknutiami myši.
