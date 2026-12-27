[English](Getting-Started) · [Italiano](Getting-Started-it) · [Deutsch](Getting-Started-de) · [Nederlands](Getting-Started-nl) · [Français](Getting-Started-fr) · [Español](Getting-Started-es) · [Português](Getting-Started-pt) · [Português (Brasil)](Getting-Started-pt-br) · [Dansk](Getting-Started-da) · [Norsk](Getting-Started-nb) · [Svenska](Getting-Started-sv) · [Íslenska](Getting-Started-is) · [Eesti](Getting-Started-et) · [Lietuvių](Getting-Started-lt) · [Latviešu](Getting-Started-lv) · **Polski** · [Čeština](Getting-Started-cs) · [Magyar](Getting-Started-hu) · [Română](Getting-Started-ro) · [Ελληνικά](Getting-Started-el) · [Русский](Getting-Started-ru) · [Українська](Getting-Started-uk) · [Türkçe](Getting-Started-tr) · [Afrikaans](Getting-Started-af) · [العربية](Getting-Started-ar) · [עברית](Getting-Started-he) · [اردو](Getting-Started-ur) · [हिन्दी](Getting-Started-hi) · [বাংলা](Getting-Started-bn) · [ไทย](Getting-Started-th) · [Bahasa Indonesia](Getting-Started-id) · [Tagalog](Getting-Started-tl) · [日本語](Getting-Started-ja) · [한국어](Getting-Started-ko) · [中文](Getting-Started-zh) · [中文 (繁體)](Getting-Started-zh-tw)

# Pierwsze kroki

Przy pierwszym uruchomieniu YA-MS pokazuje przykładową trasę (JN70CN → JO62QM na 144 MHz). Pięć minut wystarczy, aby skonfigurować program dla twojej stacji.

## 1. Sterowanie

U góry znajdują się godzina i data obliczeń, wspólne dla wszystkich kart. Przycisk **Sterowanie** w prawym górnym rogu zwija je i rozwija (przydatne przy dużych czcionkach); wybór jest zapamiętywany. Twoja stacja (lokator, wysokość, pasmo i Oblicz) jest w prawym górnym rogu karty Ruch na żywo.

**Moja stacja – Ruch na żywo**

| Element | Działanie |
|---|---|
| **Mój lokator** / **wysokość m** | Twój lokator Maidenhead (4, 6 lub 8 znaków; używany jest środek kwadratu) i wysokość stacji nad poziomem morza. |
| **Stacja DX** / **wysokość m** | Obok mapy, po prawej, jest ramka korespondenta: wpisz znak i naciśnij Enter, lokator jest brany z bazy CALL3 (jak w YAEC i LIVETROPOVHF); poniżej są lokator i wysokość. Znak można też wpisać w polu lokatora. |
| **Pasmo MHz** | 28, 50, 70, 144, 222 lub 432 MHz: używane do zysku i listka anteny, szacowania strumienia i bilansu łącza. |
| **Oblicz** | Przelicza trasę (próbkowanie warstwy E: kilka sekund). |
| **Az anteny** | Na górze ramki korespondenta, obok mapy: azymut twojej anteny, zawsze **na DX** (azymut trasy). Poniżej, w tej samej kolumnie, jest legenda mapy. |

**Ustawienia › Ogólne opcje obliczeń**

Ogólne ustawienia, które widziałeś w wierszach u góry (wysokość śladów, listek, antena, refrakcja troposferyczna, gorący punkt), oraz opcje z okna Obliczenie wydajności (styl prognozy, kąt β, dłuższe ślady, ocena klasyczna, pingi ślizgowe, radiant pod horyzontem, indeks masy) są teraz w zakładce Ustawienia, w podzakładkach «Ogólne opcje obliczeń» i «Opcje wydajności».

| Element | Działanie |
|---|---|
| **Wysokość śladu km** + **z radaru** | Wysokość śladów meteorów (domyślnie 90 km). Przy zaznaczonym *z radaru* używana jest najczęstsza wysokość (dominanta) zmierzona przez radar w Collm; zob. [Strumień radarowy](Radar-Flux-pl). |
| **Elewacja listka °** | Elewacja maksimum pionowego listka twojej anteny: antena kierunkowa ustawiona na 0° i tak ma listek kilka stopni nad horyzontem z powodu odbicia od ziemi (zwykle 3-8°). Przy włączonym polu **charakterystyka anteny** (domyślnie) punkty warstwy E są ważone pionową charakterystyką obu anten; po wyłączeniu używa się tylko punktów, które obie stacje widzą powyżej tej elewacji. |
| **Antena Yagi: boom m** | Długość boomu twojej anteny Yagi. Program pokazuje długość w λ, zysk (krzywa VE7BQH) i listek −3 dB, poziomy i pionowy; zob. [Geometria i tłumienie trasy](Geometry-and-Path-Loss-pl#zysk-i-listek-anteny). Poniżej 2 λ szacunek jest przybliżony. |
| **Hot spot od punktu środkowego km** + **auto (AMS)** | Odległość Hot A i Hot B od punktu środkowego. Przy zaznaczonym *auto (AMS)* (domyślnie) wynika z tabeli odchyleń anteny J. Richardsona (AMS) przytoczonej przez DJ5HG: 13° przy 1000 km, 11° przy 1250 km, 10° przy 1500 i 2000 km (około 115, 121, 132 i 176 km od punktu środkowego). Odznacz, aby wpisać ręcznie 30–400 km (MSHV używa 150 km). |

**Data obliczenia (UTC)**

| Element | Działanie |
|---|---|
| **Czas** | Zegar UTC. |
| **Data obliczeń (UTC)** | Dzień obliczeń dla zakładek [Obliczanie prognozy](Sky-View-pl) i [Radar GRAVES](GRAVES-Radar-pl) (domyślnie dziś), o bieżącej porze dnia. Także: dzień wyświetlany w zakładce [Obliczanie efektywności](Efficiency-Calculation-pl) i na osi czasu GRAVES. |
| **Godziny (−12 do +36 h)** | Przesuwa moment obliczeń od 12 godzin przed do 36 godzin po tej porze, w krokach co 15 minut. Obok: *Obliczenia dla: teraz* lub *Obliczenia dla: dd/mm hh:mm UTC*. |
| **Czas rzeczywisty** | Powrót do chwili obecnej. |

Linia czasu («Godziny (od −12 do +36 h)» i «Czas rzeczywisty») jest na górze zakładki Obliczenie prognozy, bo dotyczy tylko tego obliczenia.

## 2. Twoja stacja i DX

1. Wpisz **Mój lokator** i **wysokość m**.
2. Wpisz lokator i wysokość **stacji DX** – albo kliknij mapę na [kopule nieba](Sky-View-pl): **lewy klik = lokator stacji DX**, **prawy klik = lokator mojej stacji**.
3. Wybierz **Pasmo MHz** i naciśnij **Oblicz**.

Pasek stanu na dole potwierdza: *Trasa obliczona: … km, … próbkowanych punktów odbicia w … s*.

## 3. Twoja antena

Wpisz **długość boomu** swojej anteny Yagi. Program wyznacza zysk i listek oraz ostrzega, jeśli Hot A lub Hot B wypadają już **wewnątrz listka**, gdy antena jest skierowana na DX (są wtedy rysowane na szaro: nie trzeba obracać anteny).

## 4. Odczytaj wyniki

| Pytanie | Gdzie szukać |
|---|---|
| Który rój pomaga teraz mojej trasie i z której strony? | [Kopuła nieba](Sky-View-pl): lista rojów, zalecany Hot na czerwono, strefy PREV |
| Jaka jest dziś najlepsza godzina? | [Obliczanie efektywności](Efficiency-Calculation-pl): karty podsumowania i tabela godzinowa |
| Ile meteorów liczy radar? | [Strumień radarowy](Radar-Flux-pl) |
| Ilu pingów mogę się spodziewać na 144 MHz? | [Prognozy eksperymentalne](Experimental-Forecasts-pl) (eksperymentalnie) |
| Czy moja stacja zamknie trasę? | [Geometria i tłumienie trasy](Geometry-and-Path-Loss-pl): tłumienie trasy i zapas |
| Kiedy jest następne maksimum? | [Roje](Showers-pl) |
| Czy mogę przetestować stację z GRAVES? | [Radar GRAVES](GRAVES-Radar-pl) |

## Praktyczne zasady (ze źródeł)

- **Kieruj prostopadle do roju**: najlepsza trasa jest prostopadła do azymutu radiantu; najlepszy kierunek = azymut radiantu ±90°, tolerancja ±40–50° (SM6FHZ).
- **Side-scatter**: obróć antenę o 10–30° w stronę (A lub B), z której przychodzi większość odbić (artykuł Cerrotta–Sartori).
- **Radiant zbyt wysoko** (powyżej 70°) lub zbyt nisko (poniżej 20°) daje mało użytecznych śladów (DF5HC, DH9GCD).
- Meteory sporadyczne mają maksimum około **06 UTC** (artykuł; potwierdzone przez strumień z Collm).
- Użyteczne odległości na 432 MHz: 800–2000 km, najlepiej około 1400 km (SM6FHZ); najlepsza odległość ogólnie 1300–1500 km (DF5HC).

Dalej: [Kopuła nieba](Sky-View-pl).
