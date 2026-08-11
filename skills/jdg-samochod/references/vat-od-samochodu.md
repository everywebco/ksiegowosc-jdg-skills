# VAT od samochodu — mechanika, ewidencje, korekta

> ⚠️ **Projekt eksperymentalny.** To nie jest porada podatkowa ani prawna. Autorzy nie ponoszą
> żadnej odpowiedzialności za skutki użycia. Weryfikuj u księgowego lub doradcy podatkowego.

Materiał doczytywany wtedy, gdy rozmowa schodzi na konkret: ile VAT odliczyć, co zgłosić, co
ewidencjonować i co się dzieje przy sprzedaży. Podstawa: art. 86a i art. 90b ustawy o VAT.

Dotyczy wyłącznie **czynnego podatnika VAT**. Podatnik zwolniony podmiotowo nie odlicza VAT
w ogóle — dla niego cały ten plik jest bezprzedmiotowy (patrz `jdg-vat`).

---

## 1. Którego pojazdu dotyczy limit 50%

Limit obejmuje **pojazdy samochodowe** o dopuszczalnej masie całkowitej do 3,5 t, które **mogą**
być wykorzystywane także do celów prywatnych. Nie dotyczy m.in. pojazdów o DMC powyżej 3,5 t,
motocykli traktowanych odrębnie od aut osobowych oraz pojazdów, których konstrukcja wyklucza
użytek prywatny albo powoduje, że jest on nieistotny.

Pojazdy „konstrukcyjnie firmowe" (art. 86a ust. 9) — m.in. wielozadaniowe, van, z jednym rzędem
siedzeń oddzielonym trwałą przegrodą, z otwartą częścią przeznaczoną do przewozu ładunków,
pojazdy specjalne. Potwierdzenie: **dodatkowe badanie techniczne w okręgowej stacji kontroli
pojazdów**, zaświadczenie i **adnotacja w dowodzie rejestracyjnym**. Przy takim pojeździe pełne
odliczenie przysługuje bez VAT-26 i bez ewidencji przebiegu.

## 2. Co obejmuje limit

Limit 50% / 100% stosuje się jednakowo do:

- nabycia pojazdu (faktura zakupu, także zaliczkowa),
- rat leasingowych, czynszu najmu, dzierżawy,
- **paliwa**,
- napraw, serwisu, części, opon, przeglądów,
- myjni, parkingów, opłat autostradowych,
- montażu i wyposażenia dodatkowego.

Ubezpieczenie OC/AC jest zwolnione z VAT, więc pytanie o odliczenie w ogóle się nie pojawia.

## 3. Odliczenie 100% — trzy warunki naraz

| Warunek | Na czym polega |
| --- | --- |
| **VAT-26** | informacja o pojazdach wykorzystywanych wyłącznie do działalności, składana do naczelnika US **w terminie ustawowym liczonym od pierwszego wydatku** związanego z pojazdem; spóźnienie oznacza pełne odliczenie dopiero od dnia złożenia |
| **Ewidencja przebiegu pojazdu** | prowadzona od dnia rozpoczęcia wykorzystywania wyłącznie do działalności do dnia zakończenia |
| **Zasady używania wykluczające użytek prywatny** | regulamin, sposób parkowania, nadzór — realny, nie deklaratywny |

Zmiana wykorzystywania pojazdu wymaga **aktualizacji VAT-26** — również w terminie ustawowym.
Konkretne liczby dni sprawdź w aktualnym brzmieniu art. 86a ust. 12–14 ustawy o VAT; były
zmieniane i nie należy ich podawać z pamięci.

### Zawartość ewidencji przebiegu (art. 86a ust. 7)

Numer rejestracyjny, dzień rozpoczęcia i zakończenia prowadzenia ewidencji, stan licznika na
początek i koniec okresu rozliczeniowego oraz — dla **każdego wykorzystania** pojazdu — kolejny
numer wpisu, datę i cel wyjazdu, opis trasy, liczbę przejechanych kilometrów i dane kierowcy.
Wpisu dokonuje osoba kierująca, potwierdza podatnik.

To ewidencja **na potrzeby VAT**, prowadzona zupełnie niezależnie od nieistniejącej na ryczałcie
kilometrówki dla PIT. Jeżeli użytkownik odlicza 50% — **nie musi prowadzić żadnej ewidencji
przebiegu**.

### Dlaczego rekomendacją dla JDG jest 50%

Przy jednoosobowej działalności z jednym samochodem organy podatkowe konsekwentnie kwestionują
wyłączny użytek firmowy: dojazd z domu do klienta, brak drugiego auta w rodzinie, parkowanie pod
domem. Spór kosztuje więcej niż różnica w odliczeniu, a przegrany oznacza zaległość z odsetkami
za kilka lat wstecz. Odliczanie 50% jest bezpieczne i nie wymaga niczego zgłaszać.

## 4. Korekta przy zmianie przeznaczenia i przy sprzedaży (art. 90b)

Mechanizm dotyczy **nabytych** pojazdów (nie rat leasingowych) i działa w obie strony w okresie
korekty liczonym od miesiąca nabycia, importu lub oddania do używania:

| Sytuacja | Kierunek korekty |
| --- | --- |
| Odliczono 50%, pojazd zaczyna służyć **wyłącznie działalności** (zgłoszenie VAT-26) | **in plus** — odzyskujesz część nieodliczonej połowy |
| Odliczono 50% i pojazd zostaje **sprzedany** (sprzedaż opodatkowana) — art. 90b ust. 2 traktuje to jak zmianę na użytek wyłącznie firmowy | **in plus** |
| Odliczono 100%, pojazd przechodzi na **użytek mieszany** | **in minus** — zwracasz część odliczenia |

Okres korekty: **60 miesięcy**, a dla pojazdów o wartości początkowej nieprzekraczającej progu
ustawowego (kwota — `jdg-parametry`) — **12 miesięcy** (art. 90b ust. 6). Kwotę korekty ustala
się **proporcjonalnie do pozostałego okresu korekty** i wykazuje w JPK_V7 za okres, w którym
nastąpiła zmiana.

Rachunek wykonuje `scripts/korekta_vat.py`. Przykład: VAT z faktury 23 000 zł, odliczone 50%
(11 500 zł), nabycie w marcu 2024 r., sprzedaż w sierpniu 2026 r. — upłynęło 29 miesięcy,
pozostaje 31 z 60, korekta in plus wynosi 11 500 × 31/60 ≈ 5 941,67 zł.

> ⚠️ **Do zweryfikowania:** przepis mówi o „pozostałym okresie korekty", ale nie rozstrzyga
> jednoznacznie, czy **miesiąc, w którym nastąpiła zmiana**, zalicza się do okresu pozostałego,
> czy do wykorzystanego. W praktyce spotyka się oba liczenia — różnica to jeden miesiąc kwoty.
> Skrypt liczy wariant korzystniejszy (miesiąc zmiany jako pozostały) i pokazuje obok wariant
> ostrożny. Przy istotnych kwotach potwierdź podejście u doradcy albo interpretacją indywidualną.

## 5. Sprzedaż samochodu firmowego — kolejność czynności

1. **Ustal cenę** i sprawdź, czy nie odbiega rażąco od wartości rynkowej.
2. **Wystaw fakturę** (KSeF — `jdg-faktury-ksef`) ze stawką podstawową VAT. Sprzedaż środka
   trwałego przez czynnego podatnika jest opodatkowana, także wtedy, gdy przy zakupie odliczono
   tylko połowę VAT.
3. **Policz korektę** z art. 90b — jeżeli sprzedajesz w okresie korekty, odzyskujesz część
   nieodliczonej połowy.
4. **Wykaż przychód w ewidencji przychodów** — stawka ryczałtu **3%** dla ruchomości
   (`jdg-ryczalt-ewidencja`, `jdg-ryczalt-stawka`).
5. **Zaktualizuj wykaz środków trwałych** — data i przyczyna zbycia.
6. **Sprawdź wpływ na próg składki zdrowotnej** (`jdg-zus` — oraz uwaga „Do zweryfikowania"
   w SKILL.md tego skilla).

Sprzedaż na rzecz osoby fizycznej nieprowadzącej działalności może rodzić obowiązek ewidencji na
kasie fiskalnej — sprawdź wyłączenia (`jdg-ryczalt-ewidencja`).

## 6. Wycofanie na cele osobiste

Nie jest sprzedażą, więc **nie generuje przychodu w ryczałcie w momencie wycofania**. Ale:

- w **VAT** nieodpłatne przekazanie towaru na cele osobiste jest opodatkowane, jeżeli przy
  nabyciu przysługiwało prawo do odliczenia w całości lub w części (art. 7 ust. 2) — podstawą
  jest cena nabycia skorygowana na dzień przekazania, czyli realna wartość auta,
- sprzedaż wycofanego pojazdu **przed upływem 6 lat** (licząc od pierwszego dnia miesiąca
  następującego po miesiącu wycofania) nadal jest **przychodem z działalności** i podlega
  ryczałtowi 3%,
- wycofanie odnotuj w wykazie środków trwałych.

Wycofanie „żeby uniknąć podatku przy sprzedaży" działa więc dopiero po sześciu latach, a w VAT
potrafi kosztować od razu.

## 7. Wykup z leasingu

| Wariant wykupu | Skutek |
| --- | --- |
| **Wykup na firmę** | faktura wykupu z VAT (50% / 100%); pojazd wchodzi do majątku firmy i do wykazu ŚT; późniejsza sprzedaż = przychód z działalności, ryczałt 3% |
| **Wykup „prywatny"** (poza działalność) | brak odliczenia VAT z faktury wykupu; sprzedaż przed upływem **6 lat** i tak jest przychodem z działalności — reguła obowiązująca dla składników wykupionych po zmianie przepisów z 2022 r. |

Na ryczałcie żaden z wariantów nie daje korzyści w podatku dochodowym — różnica dotyczy tylko
VAT i momentu, od którego biegnie sześcioletni okres.

## 8. Czego w tym pliku celowo nie ma

- Limitu 150 000 zł i zasad amortyzacji — to konstrukcja kosztowa, nieistotna przy ryczałcie.
- Kwot progów i terminów zgłoszeń — kwoty w `jdg-parametry`, terminy z art. 86a sprawdzaj
  w aktualnym brzmieniu ustawy.
- Zasad rozliczania samochodu udostępnionego pracownikowi — zatrudnianie jest poza zakresem tej
  wersji projektu.
