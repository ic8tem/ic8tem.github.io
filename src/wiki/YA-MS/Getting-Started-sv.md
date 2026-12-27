[English](Getting-Started) · [Italiano](Getting-Started-it) · [Deutsch](Getting-Started-de) · [Nederlands](Getting-Started-nl) · [Français](Getting-Started-fr) · [Español](Getting-Started-es) · [Português](Getting-Started-pt) · [Português (Brasil)](Getting-Started-pt-br) · [Dansk](Getting-Started-da) · [Norsk](Getting-Started-nb) · **Svenska** · [Íslenska](Getting-Started-is) · [Eesti](Getting-Started-et) · [Lietuvių](Getting-Started-lt) · [Latviešu](Getting-Started-lv) · [Polski](Getting-Started-pl) · [Čeština](Getting-Started-cs) · [Magyar](Getting-Started-hu) · [Română](Getting-Started-ro) · [Ελληνικά](Getting-Started-el) · [Русский](Getting-Started-ru) · [Українська](Getting-Started-uk) · [Türkçe](Getting-Started-tr) · [Afrikaans](Getting-Started-af) · [العربية](Getting-Started-ar) · [עברית](Getting-Started-he) · [اردو](Getting-Started-ur) · [हिन्दी](Getting-Started-hi) · [বাংলা](Getting-Started-bn) · [ไทย](Getting-Started-th) · [Bahasa Indonesia](Getting-Started-id) · [Tagalog](Getting-Started-tl) · [日本語](Getting-Started-ja) · [한국어](Getting-Started-ko) · [中文](Getting-Started-zh) · [中文 (繁體)](Getting-Started-zh-tw)

# Kom igång

Vid första starten visar YA-MS en exempelsträcka (JN70CN → JO62QM på 144 MHz). Fem minuter räcker för att ställa in det för din station.

## 1. Reglage

Överst visas klockslag och datum för beräkningen, gällande för alla flikar. Knappen **Reglage** uppe till höger fäller ihop och fäller ut dem (praktiskt med stora typsnitt); valet sparas. Din station (lokator, höjd, band och Beräkna) finns uppe till höger i Trafik i realtid.

**Min station – Trafik live**

| Reglage | Vad det gör |
|---|---|
| **Min lokator** / **höjd m** | Din Maidenhead-lokator (4, 6 eller 8 tecken; rutans mittpunkt används) och stationens höjd över havet. |
| **Motstation** / **höjd m** | Bredvid kartan, till höger, finns motstationens ruta: skriv anropssignalen och tryck Enter, lokatorn hämtas från CALL3-databasen (som i YAEC och LIVETROPOVHF); under står lokator och höjd. Anropssignalen kan också skrivas i lokatorrutan. |
| **Band MHz** | 28, 50, 70, 144, 222 eller 432 MHz: används för antennens förstärkning och lob, flödesuppskattningen och länkbudgeten. |
| **Beräkna** | Beräknar sträckan på nytt (sampling av E-skiktet: några sekunder). |
| **Antenn az** | Överst i motstationens ruta, bredvid kartan: din antenns azimut, alltid **mot DX** (sträckans azimut). Under, i samma kolumn, finns kartans förklaring. |

**Inställningar › Allmänna beräkningsalternativ**

De allmänna inställningarna du såg i raderna överst (spårhöjd, lob, antenn, troposfärisk brytning, hot spot) och alternativen från fönstret Effektivitetsberäkning (prognosstil, vinkel β, längre spår, klassisk bedömning, strykande pingar, radiant under horisonten, massindex) finns nu på fliken Inställningar, under flikarna «Allmänna beräkningsalternativ» och «Alternativ för effektivitet».

| Reglage | Vad det gör |
|---|---|
| **Spårhöjd km** + **från radar** | Meteorspårens höjd (standard 90 km). Med *från radar* ikryssat används den vanligaste höjden (typvärdet) som Collm-radarn har mätt; se [Radarflöde](Radar-Flux-sv). |
| **Lobelevation °** | Elevation för maximum hos antennens vertikala lob: en riktantenn fast på 0° har ändå sin lob några grader över horisonten på grund av markreflexen (oftast 3-8°). Med rutan **antenndiagram** på (standard) vägs punkterna i E-skiktet med båda antennernas vertikala diagram; av används bara punkter som båda stationerna ser över denna elevation. |
| **Yagiantenn: bom m** | Bomlängden på din yagi. Programmet visar längden i λ, förstärkningen (VE7BQH-kurvan) och −3 dB-loben, horisontellt och vertikalt; se [Geometri och dämpning](Geometry-and-Path-Loss-sv#antennförstärkning-och-lob). Under 2 λ är uppskattningen grov. |
| **Hot spot från mittpunkt km** + **auto (AMS)** | Avståndet från mittpunkten till Hot A och Hot B. Med *auto (AMS)* ikryssat (standard) följer det tabellen över antennförskjutning av J. Richardson (AMS) som DJ5HG citerar: 13° vid 1000 km, 11° vid 1250 km, 10° vid 1500 och 2000 km (omkring 115, 121, 132 och 176 km från mittpunkten). Kryssa ur för att ange 30–400 km för hand (MSHV använder 150 km). |

**Beräkningsdatum (UTC)**

| Reglage | Vad det gör |
|---|---|
| **Tid** | UTC-klocka. |
| **Beräkningsdatum (UTC)** | Dagen för beräkningen i [Prognosberäkning](Sky-View-sv) och [GRAVES-radar](GRAVES-Radar-sv) (i dag som standard), vid aktuell tid på dygnet. Även: den dag som visas i [Effektivitetsberäkning](Efficiency-Calculation-sv) och i GRAVES-tidslinjen. |
| **Timmar (−12 till +36 h)** | Flyttar beräkningens tidpunkt från 12 timmar före till 36 timmar efter den tiden, i steg om 15 minuter. Bredvid: *Beräkning för: nu* eller *Beräkning för: dd/mm hh:mm UTC*. |
| **Realtid** | Tillbaka till nu. |

Tidslinjen («Timmar (−12 till +36 h)» och «Realtid») ligger överst i fliken Prognosberäkning, eftersom den bara gäller den beräkningen.

## 2. Din station och motstationen

1. Skriv in **Min lokator** och **höjd m**.
2. Skriv in **Motstation**ens lokator och höjd – eller klicka på kartan i [Himlavalvet](Sky-View-sv): **vänsterklick = motstationens lokator**, **högerklick = min stations lokator**.
3. Välj **Band MHz** och tryck på **Beräkna**.

Statusraden längst ned bekräftar: *Sträcka beräknad: … km, … reflexionspunkter samplade på … s*.

## 3. Din antenn

Ange **bomlängden** på din yagi. Programmet härleder förstärkning och lob och varnar dig om Hot A eller Hot B redan ligger **inom loben** när antennen är riktad mot DX (de ritas då i grått: du behöver inte vrida antennen).

## 4. Läs resultaten

| Fråga | Var du tittar |
|---|---|
| Vilken svärm hjälper min sträcka nu, och från vilken sida? | [Himlavalv](Sky-View-sv): svärmlista, rekommenderad Hot i rött, PREV-zoner |
| Vilken är dagens bästa timme? | [Effektivitetsberäkning](Efficiency-Calculation-sv): översiktskort och timtabell |
| Hur många meteorer räknar radarn? | [Radarflöde](Radar-Flux-sv) |
| Hur många pingar kan jag vänta mig på 144 MHz? | [Experimentella prognoser](Experimental-Forecasts-sv) (experimentellt) |
| Klarar min station sträckan? | [Geometri och dämpning](Geometry-and-Path-Loss-sv): sträckdämpning och marginal |
| När är nästa maximum? | [Svärmar](Showers-sv) |
| Kan jag testa med GRAVES? | [GRAVES-radar](GRAVES-Radar-sv) |

## Praktiska regler (från källorna)

- **Rikta vinkelrätt mot svärmen**: den bästa sträckan är ortogonal mot radiantens azimut; bästa riktning = radiantens azimut ±90°, tolerans ±40–50° (SM6FHZ).
- **Side-scatter**: vrid antennen 10–30° åt den sida (A eller B) varifrån flest reflexer kommer (artikeln av Cerrotta–Sartori).
- **En radiant som står för högt** (över 70°) eller för lågt (under 20°) ger få användbara spår (DF5HC, DH9GCD).
- Sporadiska meteorer har maximum kring **06 UTC** (artikeln; bekräftat av flödet från Collm).
- Användbara avstånd på 432 MHz: 800–2000 km, bäst omkring 1400 km (SM6FHZ); bästa avstånd i allmänhet 1300–1500 km (DF5HC).

Nästa: [Himlavalv](Sky-View-sv).
