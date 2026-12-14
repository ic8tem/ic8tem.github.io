<!-- src: a9cc81ba4067 -->
# YA-ROT

![YA-ROT, kontinental na mapa](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/01-mappa-continentale.png)

Kontrol ng antenna rotator na may azimuthal na mapa, para sa Windows (pati 7), Linux, Raspberry Pi at Mac.
Gawa ni Costantino Cerrotta IC8TEM, lisensyang GPL-3.0-or-later. Unang pampublikong bersyon 0.1.0, **eksperimental**.

## Ano ang ginagawa nito

- **Azimuthal equidistant na mapa** na nakasentro sa inyong locator, sa dalawang pangkalahatang layout: **kontinental** (radius na inyong pinili, zoom gamit ang mouse wheel, mga grid square) at **pandaigdig**. Ipinapakita nito ang lupa, mga baybayin at hangganan (Natural Earth), mga bilog ng distansya, ang greyline, Araw at Buwan, ang lobe ng antenna na may beamwidth na inyong pinili at ang iniutos na direksyon. Ang pag-click sa isang punto ay nagbibigay ng locator, distansya at bearing nito; ang double click ay nagpapaikot sa antenna.
- **Mga rotator**: Prosistel (D at Combi-Track), Yaesu GS-232A/B (pati k3ng, ERC at mga katulad), SPID Rot1Prog/Rot2Prog, EasyComm I/II, Hy-Gain DCU-1 / Rotor-EZ, at anumang Hamlib rotator sa pamamagitan ng **rotctld**. Ang mga protocol ay muling isinulat mula sa mga driver ng Hamlib.
- **Saklaw ng ikot at overlap**: ang default na saklaw ay ang sa driver (0–360°, 0–450°, −180…540°); gamit ang rotctld, binabasa ito mula sa naka-configure na rotator. Maaari rin itong i-type nang manu-mano (450, 500, 540°…). Kapag may overlap, pinipili ng programa ang pinakamaikling ikot at, kapag lampas na sa 360° ang rotator, ipinapakita ang babalang **OVERLAP**.
- **Mga ipinagbabawal na sektor**: hindi kailanman tumuturo o dumadaan ang antenna sa mga ito. Ang utos na nangangailangan ng mga ito ay tinatanggihan na may babala.
- **Horizon ng terrain** (opsyonal, para sa impormasyon lamang). Gumagamit ito ng mga taas ng Copernicus DEM GLO-90 sa pamamagitan ng Open-Meteo. Binabalaan kayo nito kapag tumuturo kayo kung saan sarado ang horizon, ngunit hindi kayo pinipigilan.
- **Tracking** ng Buwan (ephemeris ng YAEC), ng Araw, mga satellite at mga radio source (talahanayan ng YAEC).
  - Gumagamit ang mga satellite ng SGP4 (SGP.NET), na may mga Keplerian element ng CelesTrak na awtomatikong ina-update at mga frequency ng SatNOGS na itinama para sa Doppler.
  - Kung walang elevation rotator, ang tracking ay sa azimuth lamang.
- **Mga utos mula sa ibang programa**:
  - PstRotator UDP (port 12000)
  - N1MM Logger+ (12040)
  - Win-Test (9871)
  - AirScout (9872): gumagana rin ang aircraft tracking kahit walang elevation
  - WSJT-X/JTDX/MSHV sa UDP (2237)
  - ang mga status file na `wsjtx_status.txt` (WSJT-X, JTDX, NBMODES-IC8TEM) at `mshv_status.txt` (MSHV): kapag pumili kayo ng istasyon sa inyong FT8 program, umiikot ang antenna patungo rito, kung pinapayagan ng mga limitasyon.
- **CALL3.TXT**: paghahanap ng callsign → locator, ina-update mula sa parehong mga source ng LIVETROPOVHF. Ang mga entry na manu-manong ginawa ay nananatili sa itaas.

![YA-ROT, pandaigdig na mapa na may tracking ng Buwan](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/02-mappa-mondiale-luna.png)

| | |
|---|---|
| ![Several rotators, each with its own needle](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/30-piu-rotori.png) | ![Meteor scatter: hot spot and long path](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/31-meteor-scatter.png) |
| Several rotators, each with its own needle | Meteor scatter: hot spot and long path |
| ![Big full-screen compass](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/33-rosa-grande.png) | ![Web page from the phone](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/35-pagina-web.png) |
| Big full-screen compass | Web page from the phone |
| ![Night theme](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/32-tema-notte.png) | ![Prosistel controller parameters](https://raw.githubusercontent.com/wiki/ic8tem/YA-ROT/immagini/34-parametri-prosistel.png) |
| Night theme | Prosistel controller parameters |

## Manwal

Ang manwal (sa Italyano) ay nasa [wiki](https://github.com/ic8tem/YA-ROT/wiki): pag-install, unang pagbukas, mga rotator, mga limitasyon at overlap, mapa, tracking, ibang programa, CALL3.TXT, data at mga file.

📄 [Gabay sa Raspberry (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Raspberry-server.pdf) · [Gabay sa Arduino/ESP32 (PDF)](https://github.com/ic8tem/YA-ROT/raw/main/docs/YA-ROT-Arduino-ESP32.pdf) (🇮🇹)

## Pag-build

Kailangan ninyo ang [.NET 8 SDK](https://dotnet.microsoft.com/download).

- Windows 10/11: `compila.bat` (o `avvia.bat`, na nagbi-build sa unang pagbukas)
- Windows 7/8: `compila_win7.bat`
- Linux, Raspberry Pi, Mac: `./compila.sh`

Lahat ng data (mga setting, mapa, CALL3.TXT, mga TLE, horizon, log) ay nasa folder na `Dati` katabi ng programa, hindi kailanman sa AppData.

## Mga kredito

- Mga protocol ng rotator: [Hamlib](https://github.com/Hamlib/Hamlib) (Prosistel driver ni IZ7CRX, gs232a, spid, easycomm, rotorez).
- Mga satellite: [SGP.NET](https://github.com/parzivail/SGP.NET) (MIT), [CelesTrak](https://celestrak.org), [SatNOGS DB](https://db.satnogs.org).
- Mga mapa: [Natural Earth](https://www.naturalearthdata.com) (public domain).
- Mga taas: Copernicus DEM GLO-90 (© DLR at Airbus, ibinigay sa ilalim ng Copernicus) sa pamamagitan ng [Open-Meteo](https://open-meteo.com).
- Mga mensahe ng Win-Test/AirScout: [AirScout](https://github.com/dl2alf/AirScout) ni DL2ALF.
- Buwan, Araw at mga radio source: YAEC ni IC8TEM.

## Pasasalamat

- IU6PPX Cristian at IC8FAX Giacobbe sa ideya at sa paghiling ng programa.
- IK7FPV Giuseppe (Pino) at IK7IMK Nicola para sa pinakaunang mga pagsubok at sa kanilang tulong.
- IU5HIU Simona para sa mga pagsubok sa Linux at sa kanyang tulong: dahil sa kanya, may YA-ROT na listahan ng serial port na kusang nag-a-update, host at port ng rotctld sa unang setup, mga opsyon sa command line (--help, --version, --view-cfg, --force-setup), babala kapag hindi ma-save ang mga setting at awtomatikong pagsubok na may totoong pag-click ng mouse.
