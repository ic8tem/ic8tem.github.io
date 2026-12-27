[English](Settings-and-Data-Folder) · [Italiano](Settings-and-Data-Folder-it) · [Deutsch](Settings-and-Data-Folder-de) · [Nederlands](Settings-and-Data-Folder-nl) · [Français](Settings-and-Data-Folder-fr) · [Español](Settings-and-Data-Folder-es) · [Português](Settings-and-Data-Folder-pt) · [Português (Brasil)](Settings-and-Data-Folder-pt-br) · [Dansk](Settings-and-Data-Folder-da) · [Norsk](Settings-and-Data-Folder-nb) · **Svenska** · [Íslenska](Settings-and-Data-Folder-is) · [Eesti](Settings-and-Data-Folder-et) · [Lietuvių](Settings-and-Data-Folder-lt) · [Latviešu](Settings-and-Data-Folder-lv) · [Polski](Settings-and-Data-Folder-pl) · [Čeština](Settings-and-Data-Folder-cs) · [Magyar](Settings-and-Data-Folder-hu) · [Română](Settings-and-Data-Folder-ro) · [Ελληνικά](Settings-and-Data-Folder-el) · [Русский](Settings-and-Data-Folder-ru) · [Українська](Settings-and-Data-Folder-uk) · [Türkçe](Settings-and-Data-Folder-tr) · [Afrikaans](Settings-and-Data-Folder-af) · [العربية](Settings-and-Data-Folder-ar) · [עברית](Settings-and-Data-Folder-he) · [اردو](Settings-and-Data-Folder-ur) · [हिन्दी](Settings-and-Data-Folder-hi) · [বাংলা](Settings-and-Data-Folder-bn) · [ไทย](Settings-and-Data-Folder-th) · [Bahasa Indonesia](Settings-and-Data-Folder-id) · [Tagalog](Settings-and-Data-Folder-tl) · [日本語](Settings-and-Data-Folder-ja) · [한국어](Settings-and-Data-Folder-ko) · [中文](Settings-and-Data-Folder-zh) · [中文 (繁體)](Settings-and-Data-Folder-zh-tw)

# Inställningar och datamapp

## Fliken Inställningar

Fliken Inställningar samlar programmets allmänna funktion: Utseende (teckenstorlek, tema och språk), Programuppdateringar (kontroll på GitHub vid start och var 30:e minut, automatiska tysta uppdateringar, Kontrollera nu), Källor i realtid (automatisk uppdatering var 5:e minut), RMOB (observatör, hämta nu och automatisk hämtning) och Program (kommandorader och datamapp). Beräkningsparametrarna stannar i kommandoraderna ovanför flikarna.

**Kompakt läge**: Kompakt läge fäller ihop kommandoraderna vid start, kortar horisontbandet och döljer de långa beskrivningarna (de finns kvar i verktygstipsen): praktiskt på bärbara datorer med 13-15 tum.

## Flikraden

I högra änden av flikraden, från höger till vänster:

| Reglage | Vad det gör |
|---|---|
| **Språk** (lista) | Gränssnittets språk; se [Språk](#språk) |
| **Reglage ▴ / ▾** | Fäller ihop eller ut de två raderna med reglage ovanför flikarna; se [Typsnitt och Reglage](#typsnitt-och-reglage) |

När du byter språk eller tema sparas inställningarna och **fönstret byggs om** i samma position och storlek, på samma flik: ingen omstart behövs.

## Språk

36 gränssnittsspråk, samma som i YAEC och E-LAYER ANALYZER (termer som är gemensamma med YAEC översätts på samma sätt):

| Språk | Kod | Fil |
|---|---|---|
| Italiano | `it` | ingen: italienska är grundspråket (nycklarna) |
| English | `en` | `data/lingue/en.txt` |
| Deutsch | `de` | `data/lingue/de.txt` |
| Français | `fr` | `data/lingue/fr.txt` |
| Español | `es` | `data/lingue/es.txt` |
| Português (Portugal) | `pt` | `data/lingue/pt.txt` |
| Português (Brasil) | `pt-br` | `data/lingue/pt-br.txt` |
| Nederlands | `nl` | `data/lingue/nl.txt` |
| Svenska | `sv` | `data/lingue/sv.txt` |
| Norsk (bokmål) | `nb` | `data/lingue/nb.txt` |
| Dansk | `da` | `data/lingue/da.txt` |
| Íslenska | `is` | `data/lingue/is.txt` |
| Eesti | `et` | `data/lingue/et.txt` |
| Latviešu | `lv` | `data/lingue/lv.txt` |
| Lietuvių | `lt` | `data/lingue/lt.txt` |
| Polski | `pl` | `data/lingue/pl.txt` |
| Čeština | `cs` | `data/lingue/cs.txt` |
| Magyar | `hu` | `data/lingue/hu.txt` |
| Română | `ro` | `data/lingue/ro.txt` |
| Ελληνικά | `el` | `data/lingue/el.txt` |
| Русский | `ru` | `data/lingue/ru.txt` |
| Українська | `uk` | `data/lingue/uk.txt` |
| Türkçe | `tr` | `data/lingue/tr.txt` |
| Afrikaans | `af` | `data/lingue/af.txt` |
| العربية | `ar` | `data/lingue/ar.txt` |
| עברית | `he` | `data/lingue/he.txt` |
| اردو | `ur` | `data/lingue/ur.txt` |
| हिन्दी | `hi` | `data/lingue/hi.txt` |
| বাংলা | `bn` | `data/lingue/bn.txt` |
| ไทย | `th` | `data/lingue/th.txt` |
| Bahasa Indonesia | `id` | `data/lingue/id.txt` |
| Tagalog | `tl` | `data/lingue/tl.txt` |
| 中文 (简体) | `zh` | `data/lingue/zh.txt` |
| 中文 (繁體) | `zh-tw` | `data/lingue/zh-tw.txt` |
| 日本語 | `ja` | `data/lingue/ja.txt` |
| 한국어 | `ko` | `data/lingue/ko.txt` |

Vid första starten använder YA-MS **systemets språk** om det är ett av dessa, annars italienska. Tal och datum följer det valda språket (t.ex. decimalpunkt på engelska, decimalkomma på italienska och tyska). Text som saknas i en översättningsfil visas på italienska. På Linux behöver kinesiska, japanska, koreanska, arabiska, hebreiska, urdu, hindi och bengali lämpliga typsnitt (t.ex. Noto-familjerna): se [Felsökning](Troubleshooting-FAQ-sv#linux-japansk-text-visas-som-rutor).

Dokumentet [Förklaring av effektivitetsberäkningen](Efficiency-Explanation-sv) följer gränssnittets språk; beräkningshandboken finns i `doc/` (italienska) och `doc/manuali/` (de övriga 35 språken).

## Färgscheman

Listan **Tema** erbjuder 12 scheman, desamma som i upphovsmannens EME-program YAEC plus den ursprungliga YA-MS-paletten:

| Schema | Beskrivning |
|---|---|
| **Ljust** | standard |
| **Natt** | mörkblå toner, för användning på natten |
| **Svart** | svart bakgrund, för mörker och för OLED-skärmar |
| Pastell ljusblå · Pastell orange · Pastell akvamarin · Pastell grön · Pastell rosa · Pastell lila · Pastell indigo · Pastell brun | åtta ljusa pastellscheman |
| **Meteorspår** | den ursprungliga YA-MS-stilen (till och med version 1.2.0): nattviolett med ljusblått, violett, ljusgrönt, gult och orange |

Schemat gäller alla flikar och sparas i `config.ini` (nyckeln `tema`).

## Typsnitt och Reglage

- **Typsnitt** (Inställningar): förstorar **all text** från **85 till 140 %** i steg om 5 %; linjer, cirklar och kartor behåller sin storlek. Med stora typsnitt bryts flikarna över till en andra rad och korten växer.
- **Reglage**: med stora typsnitt eller en liten skärm, fäll ihop de två raderna med reglage för att ge plats åt kartor och diagram. Tillståndet sparas.

## Datamapp

Alla data och inställningar finns i en enda mapp **`data`** **bredvid programmet** – ingen AppData, inga systemmappar:

| System | Program | Data |
|---|---|---|
| Windows (installationsprogram) | `C:\YA-MS\YA-MS.exe` | `C:\YA-MS\data` |
| Windows (portabel) | där du packade upp det | `data` bredvid `YA-MS.exe` |
| Linux | `~/YA-MS/YA-MS` | `~/YA-MS/data` |
| macOS | `~/YA-MS/YA-MS.app` | `~/Library/Application Support/YA-MS` |

Vid start skapar programmet mappen om det behövs och kopierar bara de **saknade** startfilerna: filer som du har ändrat skrivs aldrig över. Översättningsfilerna i `data/lingue` är programfiler och ersätts när den nya versionens filer är nyare.

### Filer som du kan redigera

| Fil | Innehåll |
|---|---|
| `sciami.csv` | Svärmkatalog (IMO-värden och arbetsvärden); se [Svärmar](Showers-sv#redigera-katalogen) |
| `massimi_imo.csv` | Datum och tider för maximum publicerade av IMO (2026, 2027): **lägg till nya år** här |
| `ant_radiante.csv` | Positionen för Antihelion Source (IMO tabell 6) |
| `fonti_radar.csv` | Radaradresser; `attivo=1` hämtar, `0` ignorerar |
| `regole_sperimentali.csv` | Konstanter och regler som används, var och en med sin källa (referens) |
| `lingue/<code>.txt` | Gränssnittets översättningar; se [Bidra](Contributing-and-Contacts-sv#översättningar) |
| `config.ini` | Inställningar (se nedan) |

### Filer som skapas av programmet

| Fil / mapp | Innehåll |
|---|---|
| `config.ini` | Inställningar |
| `flusso_collm.csv` | Timarkiv över flödet från Collm |
| `quote_collm.csv` | Arkiv över spårhöjderna |
| `radar/` | Senaste radarbilder och RMOB-filer |
| `mappa/` | Kustlinjer och gränser från Natural Earth (hämtas vid första starten) |
| `adif_quadrati.csv` | Rutor från den senast inlästa ADIF-filen |
| `efficienza_spiegazione.txt`, `.docx` | [Förklaringsdokumentet](Efficiency-Explanation-sv) |
| `backup/` | Kopior av programfiler som ersatts av en uppdatering (en mapp per version) |
| `aggiornamento/` | Paket som laddats ner under en uppdatering (raderas vid nästa start) |

## config.ini

Vanlig text, en `nyckel=värde` per rad (rader som börjar med `#` eller `;` är kommentarer). Programmet skriver filen när det stängs, så **redigera den med YA-MS stängt**. De nycklar du kan vilja känna till:

| Nyckel | Standard | Betydelse |
|---|---|---|
| `mio_locator`, `mia_quota_m` | JN70CN, 62 | Din lokator och höjd (m) |
| `dx_locator`, `dx_quota_m` | JO62QM, 50 | Motstationens lokator och höjd (m) |
| `banda_MHz` | 144 | Band (28, 50, 70, 144, 222, 432) |
| `quota_scie_km`, `quota_da_radar` | 90, 1 | Spårhöjd (km); 1 = använd typvärdet från Collm |
| `elevazione_lobo_gradi` | 0 | Lobelevation (°) |
| `boom_m` | 4.6 | Yagins bomlängd (m) |
| `hot_spot_km` | 150 | Avstånd från mittpunkten till Hot A / Hot B (30–400 km) |
| `lingua` | system / `it` | Språkkod (en av de 36 koderna ovan, t.ex. `it`, `en`, `de`) |
| `tema` | `chiaro` | Färgschema: `chiaro` (Ljust), `scuro` (Natt), `nero` (Svart), `pastello-azzurro`, `pastello-arancione`, `pastello-acquamarina`, `pastello-verde`, `pastello-rosa`, `pastello-lilla`, `pastello-indaco`, `pastello-marrone`, `scia` (Meteorspår) |
| `carattere_pct` | 100 | Typsnittets storlek (85–140 %) |
| `comandi_visibili` | 1 | 1 = raderna med reglage visas, 0 = hopfällda |
| `mostra_mappa`, `vista_alto` | 1, 1 | Europakarta, vy ovanifrån i himlavalvet |
| `aggiornamento_automatico` | 1 | Automatisk kontroll av källorna var 5:e minut |
| `esponente_lambda` | 3 | λ-exponenten i fliken Radarflöde |
| `potenza_W`, `guadagno_dBi`, `sensibilita_dBm`, `densita_esponente_q` | 400, 14, −130, 14 | Indata till länkbudgeten |
| `prev_frequenza_MHz`, `prev_esponente`, `prev_fattore_stazione` | 144, 3, 1 | Experimentell prognos: frekvens, k, K |
| `rmob_osservatore` | tom | RMOB-observatörens namn |
| `rmob_automatico` | 0 | Automatisk hämtning från RMOB (aktivera endast med tillstånd från RMOB) |
| `rmob_url` | `https://rmob.org/index.php/livedata/live_datas/{NOME}_{MMAAAA}rmob.TXT` | Adressmall för RMOB |
| `graves_sequenza` | 0 | GRAVES lobsekvens: 0 = 0,8 s (2021), 1 = 3,2 s (2007) |
| `controlla_aggiornamenti` | 1 | Sök efter nya versioner på GitHub vid start (en gång om dagen); 0 = nej |
| `aggiornamenti_salta` | tom | Version för vilken du valde *Hoppa över den här versionen* |

## Integritet

YA-MS samlar inte in några data och visar ingen reklam. Det ansluter till internet bara för att hämta offentliga data: radarbilderna från Collm och Sodankylä, kartan från Natural Earth (första starten) och, om du ber om det, en RMOB-fil.
