[English](Settings-and-Data-Folder) · [Italiano](Settings-and-Data-Folder-it) · [Deutsch](Settings-and-Data-Folder-de) · **Nederlands** · [Français](Settings-and-Data-Folder-fr) · [Español](Settings-and-Data-Folder-es) · [Português](Settings-and-Data-Folder-pt) · [Português (Brasil)](Settings-and-Data-Folder-pt-br) · [Dansk](Settings-and-Data-Folder-da) · [Norsk](Settings-and-Data-Folder-nb) · [Svenska](Settings-and-Data-Folder-sv) · [Íslenska](Settings-and-Data-Folder-is) · [Eesti](Settings-and-Data-Folder-et) · [Lietuvių](Settings-and-Data-Folder-lt) · [Latviešu](Settings-and-Data-Folder-lv) · [Polski](Settings-and-Data-Folder-pl) · [Čeština](Settings-and-Data-Folder-cs) · [Magyar](Settings-and-Data-Folder-hu) · [Română](Settings-and-Data-Folder-ro) · [Ελληνικά](Settings-and-Data-Folder-el) · [Русский](Settings-and-Data-Folder-ru) · [Українська](Settings-and-Data-Folder-uk) · [Türkçe](Settings-and-Data-Folder-tr) · [Afrikaans](Settings-and-Data-Folder-af) · [العربية](Settings-and-Data-Folder-ar) · [עברית](Settings-and-Data-Folder-he) · [اردو](Settings-and-Data-Folder-ur) · [हिन्दी](Settings-and-Data-Folder-hi) · [বাংলা](Settings-and-Data-Folder-bn) · [ไทย](Settings-and-Data-Folder-th) · [Bahasa Indonesia](Settings-and-Data-Folder-id) · [Tagalog](Settings-and-Data-Folder-tl) · [日本語](Settings-and-Data-Folder-ja) · [한국어](Settings-and-Data-Folder-ko) · [中文](Settings-and-Data-Folder-zh) · [中文 (繁體)](Settings-and-Data-Folder-zh-tw)

# Instellingen en gegevensmap

## Het tabblad Instellingen

Het tabblad Instellingen bundelt de algemene werking van het programma: Weergave (lettergrootte, thema en taal), Programma-updates (controle op GitHub bij het starten en elke 30 minuten, automatische stille updates, Nu controleren), Live bronnen (automatische update elke 5 minuten), RMOB (waarnemer, nu downloaden en automatisch ophalen) en Programma (opdrachtregels en gegevensmap). De rekenparameters blijven in de opdrachtregels boven de tabbladen.

**Compacte modus**: De compacte modus klapt bij het starten de opdrachtregels in, verkort de horizonbalk en verbergt de lange beschrijvingen (die blijven in de tooltips): handig op laptops van 13-15 inch.

## De tabbladbalk

Aan het rechteruiteinde van de tabbladbalk, van rechts naar links:

| Element | Wat het doet |
|---|---|
| **Taal** (lijst) | Taal van de interface; zie [Taal](#taal) |
| **Bediening ▴ / ▾** | Klapt de twee rijen bedieningselementen boven de tabbladen in of uit; zie [Lettertype en Bediening](#lettertype-en-bediening) |

Als je van taal of kleurenschema wisselt, worden de instellingen opgeslagen en wordt **het venster opnieuw opgebouwd** op dezelfde positie en in dezelfde grootte, op hetzelfde tabblad: opnieuw starten is niet nodig.

## Taal

36 talen voor de interface, dezelfde als bij YAEC en E-LAYER ANALYZER (termen die met YAEC gemeen zijn, worden op dezelfde manier vertaald):

| Taal | Code | Bestand |
|---|---|---|
| Italiano | `it` | geen: Italiaans is de basistaal (de sleutels) |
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

Bij de eerste start gebruikt YA-MS de **taal van het systeem** als dat een van deze is, anders Italiaans. Getallen en datums volgen de gekozen taal (bijv. decimale punt in het Engels, komma in het Italiaans, Duits en Nederlands). Tekst die in een vertaalbestand ontbreekt, wordt in het Italiaans getoond. Onder Linux hebben Chinees, Japans, Koreaans, Arabisch, Hebreeuws, Urdu, Hindi en Bengaals geschikte lettertypen nodig (bijv. de Noto-families): zie [Problemen en FAQ](Troubleshooting-FAQ-nl#linux-japanse-tekst-verschijnt-als-vierkantjes).

Het document [Uitleg van de rendementsberekening](Efficiency-Explanation-nl) volgt de taal van de interface; de rekenhandleiding staat in `doc/` (Italiaans) en `doc/manuali/` (de andere 35 talen).

## Kleurenschema's

De lijst **Kleurenschema** biedt 12 schema's, dezelfde als in YAEC, het EME-programma van de auteur, plus het oorspronkelijke palet van YA-MS:

| Schema | Beschrijving |
|---|---|
| **Licht** | standaard |
| **Nacht** | donkerblauwe tinten, voor gebruik 's nachts |
| **Zwart** | zwarte achtergrond, voor in het donker en voor OLED-schermen |
| Pastel lichtblauw · Pastel oranje · Pastel aquamarijn · Pastel groen · Pastel roze · Pastel lila · Pastel indigo · Pastel bruin | acht lichte pastelschema's |
| **Meteorenspoor** | de oorspronkelijke stijl van YA-MS (tot versie 1.2.0): nachtviolet met lichtblauw, violet, lichtgroen, geel en oranje |

Het schema geldt voor alle tabbladen en wordt opgeslagen in `config.ini` (sleutel `tema`).

## Lettertype en Bediening

- **Lettertype** (Instellingen): vergroot **alle tekst** van **85 tot 140 %** in stappen van 5 %; lijnen, cirkels en kaarten behouden hun grootte. Met grote lettertypen lopen de tabbladen door op een tweede regel en worden de kaarten groter.
- **Bediening**: met grote lettertypen of een klein scherm klap je de twee rijen bedieningselementen in om ruimte te maken voor kaarten en grafieken. De toestand wordt onthouden.

## Gegevensmap

Alle gegevens en instellingen staan in één map **`data`** **naast het programma** – geen AppData, geen systeemmappen:

| Systeem | Programma | Gegevens |
|---|---|---|
| Windows (installatieprogramma) | `C:\YA-MS\YA-MS.exe` | `C:\YA-MS\data` |
| Windows (portable) | waar je het hebt uitgepakt | `data` naast `YA-MS.exe` |
| Linux | `~/YA-MS/YA-MS` | `~/YA-MS/data` |
| macOS | `~/YA-MS/YA-MS.app` | `~/Library/Application Support/YA-MS` |

Bij het opstarten maakt het programma de map aan als dat nodig is en kopieert het alleen de **ontbrekende** startbestanden: bestanden die je hebt gewijzigd, worden nooit overschreven. De vertaalbestanden in `data/lingue` zijn programmabestanden en worden vervangen als die van de nieuwe versie recenter zijn.

### Bestanden die je kunt bewerken

| Bestand | Inhoud |
|---|---|
| `sciami.csv` | Zwermcatalogus (IMO-waarden en werkwaarden); zie [Zwermen](Showers-nl#de-catalogus-bewerken) |
| `massimi_imo.csv` | Data en tijden van de maxima gepubliceerd door de IMO (2026, 2027): **voeg hier nieuwe jaren toe** |
| `ant_radiante.csv` | Positie van de Antihelion-bron (IMO-tabel 6) |
| `fonti_radar.csv` | Adressen van de radars; `attivo=1` downloadt, `0` negeert |
| `regole_sperimentali.csv` | Gebruikte constanten en regels, elk met zijn bron (referentie) |
| `lingue/<code>.txt` | Vertalingen van de interface; zie [Bijdragen](Contributing-and-Contacts-nl#vertalingen) |
| `config.ini` | Instellingen (zie hieronder) |

### Bestanden die het programma aanmaakt

| Bestand / map | Inhoud |
|---|---|
| `config.ini` | Instellingen |
| `flusso_collm.csv` | Uurarchief van de flux van Collm |
| `quote_collm.csv` | Archief van de spoorhoogtes |
| `radar/` | Laatste radarbeelden en RMOB-bestanden |
| `mappa/` | Kustlijnen en grenzen van Natural Earth (gedownload bij de eerste start) |
| `adif_quadrati.csv` | Vakken uit het laatst geladen ADIF |
| `efficienza_spiegazione.txt`, `.docx` | Het [uitlegdocument](Efficiency-Explanation-nl) |
| `backup/` | Kopieën van programmabestanden die door een update zijn vervangen (één map per versie) |
| `aggiornamento/` | Pakket gedownload tijdens een update (gewist bij de volgende start) |

## config.ini

Platte tekst, één `sleutel=waarde` per regel (regels die met `#` of `;` beginnen, zijn commentaar). Het programma schrijft het bestand bij het afsluiten, dus **bewerk het terwijl YA-MS gesloten is**. De sleutels die je misschien wilt kennen:

| Sleutel | Standaard | Betekenis |
|---|---|---|
| `mio_locator`, `mia_quota_m` | JN70CN, 62 | Jouw locator en hoogte (m) |
| `dx_locator`, `dx_quota_m` | JO62QM, 50 | Locator en hoogte van het tegenstation (m) |
| `banda_MHz` | 144 | Band (28, 50, 70, 144, 222, 432) |
| `quota_scie_km`, `quota_da_radar` | 90, 1 | Spoorhoogte (km); 1 = modus van Collm gebruiken |
| `elevazione_lobo_gradi` | 0 | Bundelelevatie (°) |
| `boom_m` | 4.6 | Boomlengte van de Yagi (m) |
| `hot_spot_km` | 150 | Afstand van Hot A / Hot B tot het middelpunt (30–400 km) |
| `lingua` | systeem / `it` | Taalcode (een van de 36 codes hierboven, bijv. `it`, `en`, `de`) |
| `tema` | `chiaro` | Kleurenschema: `chiaro` (Licht), `scuro` (Nacht), `nero` (Zwart), `pastello-azzurro`, `pastello-arancione`, `pastello-acquamarina`, `pastello-verde`, `pastello-rosa`, `pastello-lilla`, `pastello-indaco`, `pastello-marrone`, `scia` (Meteorenspoor) |
| `carattere_pct` | 100 | Lettergrootte (85–140 %) |
| `comandi_visibili` | 1 | 1 = rijen bedieningselementen zichtbaar, 0 = ingeklapt |
| `mostra_mappa`, `vista_alto` | 1, 1 | Kaart van Europa, bovenaanzicht in de Hemelkoepel |
| `aggiornamento_automatico` | 1 | Automatische controle van de bronnen elke 5 minuten |
| `esponente_lambda` | 3 | Exponent λ in het tabblad Radarflux |
| `potenza_W`, `guadagno_dBi`, `sensibilita_dBm`, `densita_esponente_q` | 400, 14, −130, 14 | Invoer voor het linkbudget |
| `prev_frequenza_MHz`, `prev_esponente`, `prev_fattore_stazione` | 144, 3, 1 | Experimentele voorspelling: frequentie, k, K |
| `rmob_osservatore` | leeg | Naam van de RMOB-waarnemer |
| `rmob_automatico` | 0 | Automatisch downloaden van RMOB (alleen inschakelen met toestemming van RMOB) |
| `rmob_url` | `https://rmob.org/index.php/livedata/live_datas/{NOME}_{MMAAAA}rmob.TXT` | Sjabloon voor het RMOB-adres |
| `graves_sequenza` | 0 | Bundelvolgorde van GRAVES: 0 = 0,8 s (2021), 1 = 3,2 s (2007) |
| `controlla_aggiornamenti` | 1 | Bij het starten op GitHub naar nieuwe versies zoeken (eenmaal per dag); 0 = nee |
| `aggiornamenti_salta` | leeg | Versie waarvoor je *Deze versie overslaan* hebt gekozen |

## Privacy

YA-MS verzamelt geen gegevens en toont geen reclame. Het maakt alleen verbinding met internet om openbare gegevens te downloaden: de radarbeelden van Collm en Sodankylä, de kaart van Natural Earth (eerste start) en, als je daarom vraagt, een RMOB-bestand.
