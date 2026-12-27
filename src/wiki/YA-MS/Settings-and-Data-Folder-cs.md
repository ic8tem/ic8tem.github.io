[English](Settings-and-Data-Folder) · [Italiano](Settings-and-Data-Folder-it) · [Deutsch](Settings-and-Data-Folder-de) · [Nederlands](Settings-and-Data-Folder-nl) · [Français](Settings-and-Data-Folder-fr) · [Español](Settings-and-Data-Folder-es) · [Português](Settings-and-Data-Folder-pt) · [Português (Brasil)](Settings-and-Data-Folder-pt-br) · [Dansk](Settings-and-Data-Folder-da) · [Norsk](Settings-and-Data-Folder-nb) · [Svenska](Settings-and-Data-Folder-sv) · [Íslenska](Settings-and-Data-Folder-is) · [Eesti](Settings-and-Data-Folder-et) · [Lietuvių](Settings-and-Data-Folder-lt) · [Latviešu](Settings-and-Data-Folder-lv) · [Polski](Settings-and-Data-Folder-pl) · **Čeština** · [Magyar](Settings-and-Data-Folder-hu) · [Română](Settings-and-Data-Folder-ro) · [Ελληνικά](Settings-and-Data-Folder-el) · [Русский](Settings-and-Data-Folder-ru) · [Українська](Settings-and-Data-Folder-uk) · [Türkçe](Settings-and-Data-Folder-tr) · [Afrikaans](Settings-and-Data-Folder-af) · [العربية](Settings-and-Data-Folder-ar) · [עברית](Settings-and-Data-Folder-he) · [اردو](Settings-and-Data-Folder-ur) · [हिन्दी](Settings-and-Data-Folder-hi) · [বাংলা](Settings-and-Data-Folder-bn) · [ไทย](Settings-and-Data-Folder-th) · [Bahasa Indonesia](Settings-and-Data-Folder-id) · [Tagalog](Settings-and-Data-Folder-tl) · [日本語](Settings-and-Data-Folder-ja) · [한국어](Settings-and-Data-Folder-ko) · [中文](Settings-and-Data-Folder-zh) · [中文 (繁體)](Settings-and-Data-Folder-zh-tw)

# Nastavení a datová složka

## Záložka Nastavení

Záložka Nastavení soustřeďuje obecný chod programu: Vzhled (písmo, motiv a jazyk), Aktualizace programu (kontrola na GitHubu při spuštění a každých 30 minut, automatické tiché aktualizace, Zkontrolovat teď), Živé zdroje (automatická aktualizace každých 5 minut), RMOB (pozorovatel, stáhnout teď a automatické stahování) a Program (řádky příkazů a složka dat). Parametry výpočtu zůstávají v řádcích příkazů nad záložkami.

**Kompaktní režim**: Kompaktní režim při spuštění sbalí řádky příkazů, zkrátí pás horizontů a skryje dlouhé popisy (zůstanou v bublinách): užitečné na noteboocích 13-15 palců.

## Lišta karet

Na pravém konci lišty karet, zprava doleva:

| Ovládací prvek | Co dělá |
|---|---|
| **Jazyk** (seznam) | Jazyk rozhraní; viz [Jazyk](#jazyk) |
| **Ovládání ▴ / ▾** | Skryje nebo zobrazí dva řady ovládacích prvků nad kartami; viz [Písmo a Ovládání](#písmo-a-ovládání) |

Změna jazyka nebo motivu uloží nastavení a **znovu sestaví okno** ve stejné poloze a velikosti, na stejné kartě: restart není potřeba.

## Jazyk

36 jazyků rozhraní, stejných jako u YAEC a E-LAYER ANALYZER (pojmy společné s YAEC jsou přeloženy stejně):

| Jazyk | Kód | Soubor |
|---|---|---|
| Italiano | `it` | žádný: italština je základní jazyk (klíče) |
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

Při prvním spuštění použije YA-MS **jazyk systému**, pokud je mezi nimi, jinak italštinu. Čísla a data se řídí zvoleným jazykem (např. desetinná tečka v angličtině, čárka v italštině a němčině). Text, který v souboru překladu chybí, se zobrazí italsky. Na Linuxu potřebují čínština, japonština, korejština, arabština, hebrejština, urdština, hindština a bengálština vhodná písma (např. rodiny Noto): viz [Řešení problémů](Troubleshooting-FAQ-cs#linux-japonský-text-se-zobrazuje-jako-čtverečky).

Dokument [Vysvětlení výpočtu účinnosti](Efficiency-Explanation-cs) se řídí jazykem rozhraní; manuál výpočtů je v `doc/` (italsky) a v `doc/manuali/` (ostatních 35 jazyků).

## Barevná schémata

Seznam **Motiv** nabízí 12 schémat, stejných jako v autorově EME programu YAEC, plus původní paletu YA-MS:

| Schéma | Popis |
|---|---|
| **Světlý** | výchozí |
| **Noc** | tmavě modré tóny pro použití v noci |
| **Černý** | černé pozadí pro tmu a pro displeje OLED |
| Pastelová světle modrá · Pastelová oranžová · Pastelová akvamarínová · Pastelová zelená · Pastelová růžová · Pastelová lila · Pastelová indigová · Pastelová hnědá | osm světlých pastelových schémat |
| **Meteorická stopa** | původní styl YA-MS (do verze 1.2.0): noční fialová se světle modrou, fialovou, světle zelenou, žlutou a oranžovou |

Schéma platí pro všechny karty a ukládá se do `config.ini` (klíč `tema`).

## Písmo a Ovládání

- **Písmo** (Nastavení): zvětší **veškerý text** ze **85 na 140 %** v krocích po 5 %; čáry, kružnice a mapy si zachovají velikost. Při velkém písmu se karty zalomí na druhý řádek a přehledové karty se zvětší.
- **Ovládání**: při velkém písmu nebo malé obrazovce skryjte dva řady ovládacích prvků, aby zůstalo místo pro mapy a grafy. Stav se pamatuje.

## Datová složka

Všechna data a nastavení jsou v jediné složce **`data`** **vedle programu** – žádné AppData, žádné systémové složky:

| Systém | Program | Data |
|---|---|---|
| Windows (instalátor) | `C:\YA-MS\YA-MS.exe` | `C:\YA-MS\data` |
| Windows (přenosná verze) | tam, kam jste ho rozbalili | `data` vedle `YA-MS.exe` |
| Linux | `~/YA-MS/YA-MS` | `~/YA-MS/data` |
| macOS | `~/YA-MS/YA-MS.app` | `~/Library/Application Support/YA-MS` |

Při spuštění program v případě potřeby složku vytvoří a zkopíruje jen **chybějící** výchozí soubory: soubory, které jste změnili, se nikdy nepřepíší. Soubory překladů v `data/lingue` jsou soubory programu a nahradí se, pokud jsou soubory nové verze novější.

### Soubory, které můžete upravovat

| Soubor | Obsah |
|---|---|
| `sciami.csv` | Katalog rojů (hodnoty IMO a pracovní hodnoty); viz [Roje](Showers-cs#úprava-katalogu) |
| `massimi_imo.csv` | Data a časy maxim publikované IMO (2026, 2027): sem **přidávejte nové roky** |
| `ant_radiante.csv` | Poloha Antihelion Source (tabulka 6 IMO) |
| `fonti_radar.csv` | Adresy radarů; `attivo=1` stahuje, `0` ignoruje |
| `regole_sperimentali.csv` | Použité konstanty a pravidla, každé se svým zdrojem (odkazem) |
| `lingue/<code>.txt` | Překlady rozhraní; viz [Spolupráce](Contributing-and-Contacts-cs#překlady) |
| `config.ini` | Nastavení (viz níže) |

### Soubory vytvářené programem

| Soubor / složka | Obsah |
|---|---|
| `config.ini` | Nastavení |
| `flusso_collm.csv` | Hodinový archiv toku z Collmu |
| `quote_collm.csv` | Archiv výšek stop |
| `radar/` | Nejnovější radarové obrázky a soubory RMOB |
| `mappa/` | Pobřeží a hranice z Natural Earth (stažené při prvním spuštění) |
| `adif_quadrati.csv` | Čtverce z naposledy načteného ADIF |
| `efficienza_spiegazione.txt`, `.docx` | [Dokument s vysvětlením](Efficiency-Explanation-cs) |
| `backup/` | Kopie souborů programu nahrazených aktualizací (jedna složka pro každou verzi) |
| `aggiornamento/` | Balíček stažený během aktualizace (smaže se při dalším spuštění) |

## config.ini

Prostý text, jeden `key=value` na řádek (řádky začínající `#` nebo `;` jsou komentáře). Program ho zapisuje při ukončení, proto ho **upravujte, když je YA-MS zavřený**. Klíče, které se vám mohou hodit:

| Klíč | Výchozí | Význam |
|---|---|---|
| `mio_locator`, `mia_quota_m` | JN70CN, 62 | Váš lokátor a výška (m) |
| `dx_locator`, `dx_quota_m` | JO62QM, 50 | Lokátor a výška DX stanice (m) |
| `banda_MHz` | 144 | Pásmo (28, 50, 70, 144, 222, 432) |
| `quota_scie_km`, `quota_da_radar` | 90, 1 | Výška stop (km); 1 = použít modus z Collmu |
| `elevazione_lobo_gradi` | 0 | Elevace laloku (°) |
| `boom_m` | 4,6 | Délka ráhna Yagi (m) |
| `hot_spot_km` | 150 | Vzdálenost Hot A / Hot B od středu trasy (30–400 km) |
| `lingua` | systém / `it` | Kód jazyka (jeden z 36 kódů výše, např. `it`, `en`, `de`) |
| `tema` | `chiaro` | Barevné schéma: `chiaro` (Světlý), `scuro` (Noc), `nero` (Černý), `pastello-azzurro`, `pastello-arancione`, `pastello-acquamarina`, `pastello-verde`, `pastello-rosa`, `pastello-lilla`, `pastello-indaco`, `pastello-marrone`, `scia` (Meteorická stopa) |
| `carattere_pct` | 100 | Velikost písma (85–140 %) |
| `comandi_visibili` | 1 | 1 = řady ovládacích prvků zobrazeny, 0 = skryty |
| `mostra_mappa`, `vista_alto` | 1, 1 | Mapa Evropy, pohled shora na Nebeské klenbě |
| `aggiornamento_automatico` | 1 | Automatická kontrola zdrojů každých 5 minut |
| `esponente_lambda` | 3 | Exponent λ na kartě Tok z radaru |
| `potenza_W`, `guadagno_dBi`, `sensibilita_dBm`, `densita_esponente_q` | 400, 14, −130, 14 | Vstupy energetické bilance spoje |
| `prev_frequenza_MHz`, `prev_esponente`, `prev_fattore_stazione` | 144, 3, 1 | Experimentální předpověď: frekvence, k, K |
| `rmob_osservatore` | prázdné | Jméno pozorovatele RMOB |
| `rmob_automatico` | 0 | Automatické stahování z RMOB (zapínejte jen se svolením RMOB) |
| `rmob_url` | `https://rmob.org/index.php/livedata/live_datas/{NOME}_{MMAAAA}rmob.TXT` | Šablona adresy RMOB |
| `graves_sequenza` | 0 | Sekvence svazku GRAVES: 0 = 0,8 s (2021), 1 = 3,2 s (2007) |
| `controlla_aggiornamenti` | 1 | Hledání nových verzí na GitHubu při spuštění (jednou denně); 0 = ne |
| `aggiornamenti_salta` | prázdné | Verze, pro kterou jste zvolili *Přeskočit tuto verzi* |

## Soukromí

YA-MS nesbírá žádná data a nezobrazuje reklamu. K internetu se připojuje jen kvůli stažení veřejných dat: radarových obrázků z Collmu a Sodankylä, mapy Natural Earth (při prvním spuštění) a, pokud o to požádáte, souboru RMOB.
