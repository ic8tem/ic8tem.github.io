[English](Getting-Started) · [Italiano](Getting-Started-it) · [Deutsch](Getting-Started-de) · [Nederlands](Getting-Started-nl) · [Français](Getting-Started-fr) · [Español](Getting-Started-es) · [Português](Getting-Started-pt) · [Português (Brasil)](Getting-Started-pt-br) · [Dansk](Getting-Started-da) · [Norsk](Getting-Started-nb) · [Svenska](Getting-Started-sv) · [Íslenska](Getting-Started-is) · [Eesti](Getting-Started-et) · **Lietuvių** · [Latviešu](Getting-Started-lv) · [Polski](Getting-Started-pl) · [Čeština](Getting-Started-cs) · [Magyar](Getting-Started-hu) · [Română](Getting-Started-ro) · [Ελληνικά](Getting-Started-el) · [Русский](Getting-Started-ru) · [Українська](Getting-Started-uk) · [Türkçe](Getting-Started-tr) · [Afrikaans](Getting-Started-af) · [العربية](Getting-Started-ar) · [עברית](Getting-Started-he) · [اردو](Getting-Started-ur) · [हिन्दी](Getting-Started-hi) · [বাংলা](Getting-Started-bn) · [ไทย](Getting-Started-th) · [Bahasa Indonesia](Getting-Started-id) · [Tagalog](Getting-Started-tl) · [日本語](Getting-Started-ja) · [한국어](Getting-Started-ko) · [中文](Getting-Started-zh) · [中文 (繁體)](Getting-Started-zh-tw)

# Pradžia

Pirmą kartą paleista YA-MS rodo pavyzdinę trasą (JN70CN → JO62QM, 144 MHz). Penkių minučių pakanka pritaikyti ją savo stočiai.

## 1. Valdymas

Viršuje rodomas skaičiavimo laikas ir data, galiojantys visoms kortelėms. Mygtukas **Valdymas** viršuje dešinėje jas suskleidžia ir išskleidžia (naudinga su dideliu šriftu); pasirinkimas įsimenamas. Jūsų stotis (lokatorius, aukštis, juosta ir Skaičiuoti) yra viršuje dešinėje kortelėje Tiesioginis srautas.

**Mano stotis – Eismas tiesiogiai**

| Valdiklis | Ką daro |
|---|---|
| **Mano lokatorius** / **aukštis m** | Jūsų Maidenhead lokatorius (4, 6 arba 8 simboliai; naudojamas kvadrato centras) ir stoties aukštis virš jūros lygio. |
| **Korespondentas** / **aukštis m** | Šalia žemėlapio, dešinėje, yra korespondento langelis: įrašyk šaukinį ir paspausk Enter, lokatorius imamas iš CALL3 duomenų bazės (kaip YAEC ir LIVETROPOVHF); žemiau yra lokatorius ir aukštis. Šaukinį galima rašyti ir lokatoriaus langelyje. |
| **Juosta MHz** | 28, 50, 70, 144, 222 arba 432 MHz: naudojama antenos stiprinimui ir lapeliui, srauto įverčiui ir ryšio biudžetui. |
| **Skaičiuoti** | Iš naujo apskaičiuoja trasą (E sluoksnio diskretizavimas: kelios sekundės). |
| **Antenos az** | Korespondento langelio viršuje, šalia žemėlapio: jūsų antenos azimutas, visada **į DX** (trasos azimutas). Žemiau, tame pačiame stulpelyje, yra žemėlapio legenda. |

**Nustatymai › Bendrosios skaičiavimo parinktys**

Bendrieji nustatymai, kuriuos matėte viršutinėse eilutėse (pėdsakų aukštis, lapelis, antena, troposferinė refrakcija, karštasis taškas), ir parinktys iš lango Efektyvumo skaičiavimas (prognozės stilius, kampas β, ilgesni pėdsakai, klasikinis vertinimas, slystantys pingai, radiantas žemiau horizonto, masės indeksas) dabar yra kortelėje Nustatymai, polapiuose «Bendrosios skaičiavimo parinktys» ir «Efektyvumo parinktys».

| Valdiklis | Ką daro |
|---|---|
| **Pėdsakų aukštis km** + **iš radaro** | Meteorų pėdsakų aukštis (numatytasis 90 km). Pažymėjus *iš radaro*, naudojamas dažniausias Collm radaro išmatuotas aukštis (moda); žr. [Radaro srautas](Radar-Flux-lt). |
| **Lapelio elevacija °** | Antenos vertikaliosios skilties maksimumo pakilimas: ties 0° įtvirtintos kryptinės antenos skiltis dėl atspindžio nuo žemės vis tiek yra keliais laipsniais virš horizonto (dažniausiai 3-8°). Kai langelis **antenos diagrama** įjungtas (numatytasis), E sluoksnio taškai sveriami abiejų antenų vertikaliąja diagrama; išjungus naudojami tik taškai, kuriuos abi stotys mato virš šio pakilimo. |
| **Yagi antena: strėlė m** | Jūsų Yagi strėlės ilgis. Programa rodo ilgį λ, stiprinimą (VE7BQH kreivė) ir −3 dB lapelį horizontalioje ir vertikalioje plokštumoje; žr. [Geometrija ir slopinimas](Geometry-and-Path-Loss-lt#antenos-stiprinimas-ir-lapelis). Žemiau 2 λ įvertis apytikslis. |
| **Hot spot nuo vidurio taško km** + **auto (AMS)** | Hot A ir Hot B atstumas nuo vidurio taško. Pažymėjus *auto (AMS)* (numatytasis), jis atitinka J. Richardson (AMS) antenos nuokrypių lentelę, kurią cituoja DJ5HG: 13° ties 1000 km, 11° ties 1250 km, 10° ties 1500 ir 2000 km (maždaug 115, 121, 132 ir 176 km nuo vidurio taško). Nuimkite žymę, kad įvestumėte 30–400 km ranka (MSHV naudoja 150 km). |

**Skaičiavimo data (UTC)**

| Valdiklis | Ką daro |
|---|---|
| **Laikas** | UTC laikrodis. |
| **Skaičiavimo data (UTC)** | Skaičiavimo diena kortelėms [Prognozės skaičiavimas](Sky-View-lt) ir [GRAVES radaras](GRAVES-Radar-lt) (pagal nutylėjimą šiandien), esamu paros laiku. Taip pat: diena, rodoma kortelėje [Efektyvumo skaičiavimas](Efficiency-Calculation-lt) ir GRAVES laiko juostoje. |
| **Valandos (nuo −12 iki +36 h)** | Perkelia skaičiavimo momentą nuo 12 valandų prieš iki 36 valandų po to laiko, 15 minučių žingsniais. Šalia: *Skaičiavimas: dabar* arba *Skaičiavimas: dd/mm hh:mm UTC*. |
| **Realus laikas** | Grįžti į dabartį. |

Laiko linija («Valandos (nuo −12 iki +36 h)» ir «Realus laikas») yra kortelės Prognozės skaičiavimas viršuje, nes ji galioja tik tam skaičiavimui.

## 2. Jūsų stotis ir korespondentas

1. Įveskite **Mano lokatorius** ir **aukštis m**.
2. Įveskite **korespondento** lokatorių ir aukštį – arba spustelėkite žemėlapį [Dangaus skliaute](Sky-View-lt): **kairysis spustelėjimas = korespondento lokatorius**, **dešinysis spustelėjimas = mano stoties lokatorius**.
3. Pasirinkite **Juosta MHz** ir spauskite **Skaičiuoti**.

Būsenos juosta apačioje patvirtina: *Trasa apskaičiuota: … km, … atspindžio taškų imtis per … s*.

## 3. Jūsų antena

Įveskite savo Yagi **strėlės ilgį**. Programa apskaičiuoja stiprinimą ir lapelį ir įspėja, jei Hot A arba Hot B jau patenka **į lapelį**, kai antena nukreipta į korespondentą (tada jie piešiami pilkai: anteną sukti nereikia).

## 4. Rezultatų skaitymas

| Klausimas | Kur žiūrėti |
|---|---|
| Kuris srautas dabar padeda mano trasai ir iš kurios pusės? | [Dangaus skliautas](Sky-View-lt): srautų sąrašas, rekomenduojamas Hot raudonai, PREV zonos |
| Kuri šiandien geriausia valanda? | [Efektyvumo skaičiavimas](Efficiency-Calculation-lt): apžvalgos skydeliai ir valandinė lentelė |
| Kiek meteorų skaičiuoja radaras? | [Radaro srautas](Radar-Flux-lt) |
| Kiek atspindžių galiu tikėtis 144 MHz juostoje? | [Eksperimentinės prognozės](Experimental-Forecasts-lt) (eksperimentinė) |
| Ar mano stotis gali įveikti trasą? | [Geometrija ir slopinimas](Geometry-and-Path-Loss-lt): slopinimas ir atsarga |
| Kada kitas maksimumas? | [Srautai](Showers-lt) |
| Ar galiu išbandyti su GRAVES? | [GRAVES radaras](GRAVES-Radar-lt) |

## Praktinės taisyklės (iš šaltinių)

- **Nukreipkite statmenai srautui**: geriausia trasa yra statmena radianto azimutui; geriausias nukreipimas = radianto azimutas ±90°, tolerancija ±40–50° (SM6FHZ).
- **Šoninė sklaida**: pasukite anteną 10–30° į tą pusę (A arba B), iš kurios ateina dauguma atspindžių (Cerrotta–Sartori straipsnis).
- **Per aukštas radiantas** (virš 70°) arba per žemas (žemiau 20°) duoda mažai naudingų pėdsakų (DF5HC, DH9GCD).
- Sporadinių meteorų maksimumas – apie **06 UTC** (straipsnis; patvirtina Collm srautas).
- Naudingi atstumai 432 MHz juostoje: 800–2000 km, geriausias apie 1400 km (SM6FHZ); geriausias atstumas apskritai 1300–1500 km (DF5HC).

Toliau: [Dangaus skliautas](Sky-View-lt).
