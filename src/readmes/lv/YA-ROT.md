<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT, kontinentālā karte](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

Antenas rotatora vadība ar azimutālo karti, operētājsistēmām Windows (arī 7), Linux, Raspberry Pi un Mac.
Autors: Costantino Cerrotta IC8TEM, licence GPL-3.0-or-later. Pirmā publiskā versija 0.1.0, **eksperimentāla**.

## Ko tā dara

- **Azimutālā vienādattāluma karte** ar centru jūsu lokatorā, divos vispārīgos izkārtojumos: **kontinentālā** (rādiuss pēc jūsu izvēles, tālummaiņa ar peles ritentiņu, lokatoru kvadrāti) un **pasaules**. Tā rāda sauszemi, krastus un robežas (Natural Earth), attāluma apļus, greyline, Sauli un Mēnesi, antenas starojuma lapu ar jūsu izvēlēto diagrammas platumu un komandēto virzienu. Klikšķis uz punkta parāda tā lokatoru, attālumu un azimutu; dubultklikšķis pagriež antenu.
- **Rotatori**: Prosistel (D un Combi-Track), Yaesu GS-232A/B (arī k3ng, ERC un līdzīgi), SPID Rot1Prog/Rot2Prog, EasyComm I/II, Hy-Gain DCU-1 / Rotor-EZ un jebkurš Hamlib rotators caur **rotctld**. Protokoli ir pārrakstīti no Hamlib draiveriem.
- **Pagriešanas diapazons un overlap**: noklusējuma diapazons ir draivera (0–360°, 0–450°, −180…540°); ar rotctld tas tiek nolasīts no konfigurētā rotatora. To var ievadīt arī manuāli (450, 500, 540°…). Ar overlap programma izvēlas īsāko pagriezienu un, kad rotators ir aiz 360°, parāda brīdinājumu **OVERLAP**.
- **Aizliegtie sektori**: antena nekad nevēršas tajos un neiet tiem cauri. Komanda, kurai tie būtu nepieciešami, tiek noraidīta ar brīdinājumu.
- **Reljefa horizonts** (pēc izvēles, tikai informācijai). Tas izmanto Copernicus DEM GLO-90 augstumus caur Open-Meteo. Tas brīdina, kad vēršat antenu tur, kur horizonts ir aizsegts, bet neaptur jūs.
- **Sekošana** Mēnesim (YAEC efemerīdas), Saulei, satelītiem un radioavotiem (YAEC tabula).
  - Satelītiem izmanto SGP4 (SGP.NET), ar automātiski atjauninātiem CelesTrak Keplera elementiem un SatNOGS frekvencēm, koriģētām Doplera efektam.
  - Bez elevācijas rotatora sekošana notiek tikai azimutā.
- **Komandas no citām programmām**:
  - PstRotator UDP (ports 12000)
  - N1MM Logger+ (12040)
  - Win-Test (9871)
  - AirScout (9872): lidmašīnu sekošana darbojas arī bez elevācijas
  - WSJT-X/JTDX/MSHV caur UDP (2237)
  - statusa faili `wsjtx_status.txt` (WSJT-X, JTDX, NBMODES-IC8TEM) un `mshv_status.txt` (MSHV): kad savā FT8 programmā izvēlaties staciju, antena pagriežas uz to, ja ierobežojumi to atļauj.
- **CALL3.TXT**: izsaukuma signāla → lokatora meklēšana, atjaunināta no tiem pašiem avotiem kā LIVETROPOVHF. Manuāli veidoti ieraksti paliek augšpusē.

![YA-ROT, pasaules karte ar sekošanu Mēnesim](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## Rokasgrāmata

Rokasgrāmata (itāļu valodā) atrodas [wiki](https://github.com/ic8tem/YA-ROT/wiki): instalēšana, pirmā palaišana, rotatori, ierobežojumi un overlap, karte, sekošana, citas programmas, CALL3.TXT, dati un faili.

📄 [Raspberry rokasgrāmata (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Arduino/ESP32 rokasgrāmata (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## Kompilēšana

Nepieciešams [.NET 8 SDK](https://dotnet.microsoft.com/download).

- Windows 10/11: `compila.bat` (vai `avvia.bat`, kas kompilē pirmajā palaišanā)
- Windows 7/8: `compila_win7.bat`
- Linux, Raspberry Pi, Mac: `./compila.sh`

Visi dati (iestatījumi, kartes, CALL3.TXT, TLE, horizonts, žurnāls) atrodas mapē `Dati` blakus programmai, nekad AppData.

## Pateicības

- Rotatoru protokoli: [Hamlib](https://github.com/Hamlib/Hamlib) (Prosistel draiveris no IZ7CRX, gs232a, spid, easycomm, rotorez).
- Satelīti: [SGP.NET](https://github.com/parzivail/SGP.NET) (MIT), [CelesTrak](https://celestrak.org), [SatNOGS DB](https://db.satnogs.org).
- Kartes: [Natural Earth](https://www.naturalearthdata.com) (publiskais domēns).
- Augstumi: Copernicus DEM GLO-90 (© DLR un Airbus, nodrošināts Copernicus ietvaros) caur [Open-Meteo](https://open-meteo.com).
- Win-Test/AirScout ziņojumi: [AirScout](https://github.com/dl2alf/AirScout) no DL2ALF.
- Mēness, Saule un radioavoti: YAEC no IC8TEM.

## Pateicības

- IU6PPX Cristian un IC8FAX Giacobbe par ideju un programmas lūgumu.
- IK7FPV Giuseppe (Pino) un IK7IMK Nicola par pašiem pirmajiem testiem un palīdzību.
- IU5HIU Simona par testiem Linux vidē un palīdzību: pateicoties viņai, YA-ROT ir pašatjaunojošs seriālo portu saraksts, rotctld resursdators un ports pirmajā iestatīšanā, komandrindas opcijas (--help, --version, --view-cfg, --force-setup), brīdinājums, ja iestatījumus nevar saglabāt, un automātiskais tests ar īstiem peles klikšķiem.
