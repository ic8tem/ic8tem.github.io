<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT, kontinentale kaart](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

Beheer van 'n antennerotor met 'n asimutale kaart, vir Windows (ook 7), Linux, Raspberry Pi en Mac.
Deur Costantino Cerrotta IC8TEM, lisensie GPL-3.0-or-later. Eerste publieke weergawe 0.1.0, **eksperimenteel**.

## Wat dit doen

- **Asimutale ekwidistante kaart** gesentreer op jou lokator, in twee algemene uitlegte: **kontinentaal** (radius van jou keuse, zoem met die muiswiel, roostervierkante) en **wêreldwyd**. Dit wys land, kuste en grense (Natural Earth), afstandsirkels, die grys lyn, Son en Maan, die antennelob met die bundelwydte wat jy kies en die opgedragde rigting. 'n Klik op 'n punt gee die lokator, afstand en peiling daarvan; 'n dubbelklik draai die antenne.
- **Rotors**: Prosistel (D en Combi-Track), Yaesu GS-232A/B (ook k3ng, ERC en soortgelyke), SPID Rot1Prog/Rot2Prog, EasyComm I/II, Hy-Gain DCU-1 / Rotor-EZ, en enige Hamlib-rotor deur **rotctld**. Die protokolle is herskryf uit die Hamlib-drywers.
- **Draaibereik en oorvleueling**: die verstek-draaibereik is dié van die drywer (0–360°, 0–450°, −180…540°); met rotctld word dit van die gekonfigureerde rotor gelees. Dit kan ook met die hand ingetik word (450, 500, 540°…). Met oorvleueling kies die program die kortste draai en, wanneer die rotor verby 360° is, wys dit die **OVERLAP**-waarskuwing.
- **Verbode sektore**: die antenne wys nooit daarin nie en gaan nooit daardeur nie. 'n Opdrag wat hulle nodig het, word met 'n waarskuwing geweier.
- **Terreinhorison** (opsioneel, slegs ter inligting). Dit gebruik Copernicus DEM GLO-90-hoogtes deur Open-Meteo. Dit waarsku jou wanneer jy wys waar die horison toe is, maar keer jou nie.
- **Volg** van die Maan (YAEC-efemeris), die Son, satelliete en radiobronne (YAEC-tabel).
  - Satelliete gebruik SGP4 (SGP.NET), met CelesTrak Kepler-elemente wat outomaties opgedateer word en SatNOGS-frekwensies wat vir Doppler gekorrigeer is.
  - Sonder 'n elevasierotor word slegs in asimut gevolg.
- **Opdragte van ander programme**:
  - PstRotator UDP (poort 12000)
  - N1MM Logger+ (12040)
  - Win-Test (9871)
  - AirScout (9872): die volg van vliegtuie werk ook sonder elevasie
  - WSJT-X/JTDX/MSHV oor UDP (2237)
  - die statuslêers `wsjtx_status.txt` (WSJT-X, JTDX, NBMODES-IC8TEM) en `mshv_status.txt` (MSHV): wanneer jy 'n stasie in jou FT8-program kies, draai die antenne daarheen, as die limiete dit toelaat.
- **CALL3.TXT**: opsoek van roepnaam → lokator, opgedateer uit dieselfde bronne as LIVETROPOVHF. Handgemaakte inskrywings bly bo.

![YA-ROT, wêreldkaart met Maanvolging](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## Handleiding

Die handleiding (in Italiaans) is in die [wiki](https://github.com/ic8tem/YA-ROT/wiki): installasie, eerste begin, rotors, limiete en oorvleueling, kaart, volg, ander programme, CALL3.TXT, data en lêers.

📄 [Raspberry-gids (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Arduino/ESP32-gids (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## Bou

Jy benodig die [.NET 8 SDK](https://dotnet.microsoft.com/download).

- Windows 10/11: `compila.bat` (of `avvia.bat`, wat by die eerste begin bou)
- Windows 7/8: `compila_win7.bat`
- Linux, Raspberry Pi, Mac: `./compila.sh`

Alle data (instellings, kaarte, CALL3.TXT, TLE's, horison, log) is in die `Dati`-gids langs die program, nooit in AppData nie.

## Erkennings

- Rotorprotokolle: [Hamlib](https://github.com/Hamlib/Hamlib) (Prosistel-drywer deur IZ7CRX, gs232a, spid, easycomm, rotorez).
- Satelliete: [SGP.NET](https://github.com/parzivail/SGP.NET) (MIT), [CelesTrak](https://celestrak.org), [SatNOGS DB](https://db.satnogs.org).
- Kaarte: [Natural Earth](https://www.naturalearthdata.com) (publieke domein).
- Hoogtes: Copernicus DEM GLO-90 (© DLR en Airbus, voorsien onder Copernicus) deur [Open-Meteo](https://open-meteo.com).
- Win-Test/AirScout-boodskappe: [AirScout](https://github.com/dl2alf/AirScout) deur DL2ALF.
- Maan, Son en radiobronne: YAEC deur IC8TEM.

## Dankie

- IU6PPX Cristian en IC8FAX Giacobbe vir die idee en die versoek om die program.
- IK7FPV Giuseppe (Pino) en IK7IMK Nicola vir die heel eerste toetse en hul hulp.
- IU5HIU Simona vir die toetse op Linux en haar hulp: danksy haar het YA-ROT 'n lys seriële poorte wat self verfris, rotctld-gasheer en -poort in die eerste opstelling, die opdragreël-opsies (--help, --version, --view-cfg, --force-setup), die waarskuwing wanneer instellings nie gestoor kan word nie en die outomatiese toets met regte muisklikke.
