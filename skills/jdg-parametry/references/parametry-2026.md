# Parametry na 2026 r.

**Data zebrania danych:** sierpień 2026
**Status:** ⚠️ do samodzielnej weryfikacji — dane zebrane ze źródeł wtórnych (portale
księgowe), nie z Dziennika Ustaw. Przed użyciem w rozliczeniu potwierdź w źródłach
z `zrodla.md`.

Kwoty składek wyliczono z podstawy wymiaru i ustawowych stóp procentowych; zaokrąglenia mogą
różnić się o grosze od tabel ZUS.

---

## 1. Wskaźniki bazowe

| Wskaźnik | Wartość 2026 | Do czego służy |
| --- | --- | --- |
| Minimalne wynagrodzenie | **4 806,00 zł** | podstawa ZUS preferencyjnego, dolna podstawa Małego ZUS Plus |
| Prognozowane przeciętne wynagrodzenie miesięczne | **9 420,00 zł** | podstawa „dużego ZUS", górna podstawa Małego ZUS Plus |
| Przeciętne wynagrodzenie w sektorze przedsiębiorstw w IV kw. 2025 (z wypłatami z zysku) | **9 228,64 zł** | podstawa składki zdrowotnej ryczałtowca |
| Kurs EUR z 1 października 2025 (NBP) | **4,2586 zł** | przeliczenie limitów ryczałtu na 2026 r. |

---

## 2. Limity ryczałtu od przychodów ewidencjonowanych

| Limit | Kwota | Uwagi |
| --- | --- | --- |
| Prawo do ryczałtu w 2026 r. | **8 517 200 zł** | 2 000 000 EUR × 4,2586; liczy się przychód **za 2025 r.** |
| Prawo do rozliczenia **kwartalnego** | **851 720 zł** | 200 000 EUR × 4,2586; przychód za 2025 r. |

Uwagi:
- W spółce cywilnej / jawnej osób fizycznych limit 2 mln EUR liczy się od **sumy przychodów
  wszystkich wspólników**.
- Podatnik **rozpoczynający** działalność w trakcie roku nie stosuje limitu za rok poprzedni —
  limit obowiązuje go dopiero przy ocenie prawa do ryczałtu na rok następny.
- Przekroczenie limitu w trakcie roku **nie** wyrzuca z ryczałtu w tym roku; skutkuje utratą
  prawa dopiero od roku następnego.

---

## 3. Stawki ryczałtu

Stawki obowiązujące (art. 12 ust. 1 ustawy o zryczałtowanym podatku dochodowym):
**17%, 15%, 14%, 12,5%, 12%, 10%, 8,5%, 5,5%, 3%, 2%**.

Przypisanie stawki do rodzaju działalności — patrz skill `jdg-ryczalt-stawka`.

> ⚠️ **Do zweryfikowania na 2026 r.:** w wykazie prac legislacyjnych (projekt UD116) pojawiła się
> jednolita stawka **17% dla usług świadczonych na rzecz podmiotów powiązanych**. Na dzień
> zebrania tych danych **nie udało się potwierdzić, czy przepis wszedł w życie**. Jeśli świadczysz
> usługi na rzecz podmiotu powiązanego (np. spółki małżonka, spółki z tej samej grupy, byłego
> pracodawcy będącego podmiotem powiązanym) — **sprawdź aktualne brzmienie art. 12 ustawy
> w ISAP przed ustaleniem stawki**.

---

## 4. Składka zdrowotna — ryczałt

Stopa: **9%**. Podstawa zależy od rocznego przychodu (przychód pomniejszony o zapłacone składki
na ubezpieczenia społeczne, jeżeli nie zostały zaliczone do kosztów).

| Roczny przychód | Podstawa miesięczna | Składka miesięczna | Składka roczna (12 mies.) |
| --- | --- | --- | --- |
| do 60 000 zł | 60% × 9 228,64 = 5 537,18 zł | **498,35 zł** | 5 980,20 zł |
| 60 000 – 300 000 zł | 100% × 9 228,64 = 9 228,64 zł | **830,58 zł** | 9 966,96 zł |
| powyżej 300 000 zł | 180% × 9 228,64 = 16 611,55 zł | **1 495,04 zł** | 17 940,48 zł |

Zasady:
- Progi są **roczne i narastające** — po przekroczeniu progu w trakcie roku składka rośnie
  od miesiąca przekroczenia, a nadwyżkę za miesiące wcześniejsze rozlicza się w rozliczeniu
  rocznym składki zdrowotnej.
- Alternatywnie można przez cały rok opłacać składkę wg **przychodu z roku poprzedniego**
  („forma uproszczona") i wyrównać w rozliczeniu rocznym.
- Składka zdrowotna **nie jest kosztem**, ale **50% zapłaconej składki zdrowotnej odliczasz
  od przychodu** przy wyliczaniu ryczałtu (bez limitu kwotowego).

---

## 5. Składki społeczne przedsiębiorcy

Stopy: emerytalna 19,52%, rentowa 8,00%, chorobowa 2,45% (dobrowolna), wypadkowa 1,67%
(stawka dla płatników zgłaszających do 9 ubezpieczonych), Fundusz Pracy i FS 2,45%.

### 5.1. „Duży ZUS" — podstawa 60% prognozowanego przeciętnego wynagrodzenia

Podstawa: **5 652,00 zł**

| Składka | Kwota miesięczna |
| --- | --- |
| emerytalna | 1 103,27 zł |
| rentowa | 452,16 zł |
| chorobowa (dobrowolna) | 138,47 zł |
| wypadkowa | 94,39 zł |
| Fundusz Pracy + FS | 138,47 zł |
| **Razem bez chorobowej** | **1 788,29 zł** |
| **Razem z chorobową** | **1 926,76 zł** |

Do tego dochodzi składka zdrowotna z pkt 4.

### 5.2. ZUS preferencyjny — podstawa 30% minimalnego wynagrodzenia

Podstawa: **1 441,80 zł**. Fundusz Pracy **nie występuje** (podstawa poniżej minimalnego
wynagrodzenia).

| Składka | Kwota miesięczna |
| --- | --- |
| emerytalna | 281,44 zł |
| rentowa | 115,34 zł |
| chorobowa (dobrowolna) | 35,32 zł |
| wypadkowa | 24,08 zł |
| **Razem bez chorobowej** | **420,86 zł** |
| **Razem z chorobową** | **456,18 zł** |

### 5.3. Ulga na start

Przez **6 pełnych miesięcy kalendarzowych** od rozpoczęcia działalności — **brak składek
społecznych**, płatna wyłącznie **składka zdrowotna** (wg progów z pkt 4).

### 5.4. Mały ZUS Plus

| Parametr | Wartość 2026 |
| --- | --- |
| Limit przychodu za rok poprzedni | 120 000 zł |
| Minimalna podstawa | 1 441,80 zł (30% minimalnego wynagrodzenia) |
| Maksymalna podstawa | 5 652,00 zł (60% prognozowanego przeciętnego wynagrodzenia) |
| Maksymalny okres | 36 miesięcy w ciągu ostatnich 60 miesięcy prowadzenia działalności |

Dla ryczałtowca roczny dochód na potrzeby Małego ZUS Plus ustala się jako
**roczny przychód × 0,5**. Szczegóły wyliczenia podstawy — skill `jdg-zus`.

---

## 6. VAT

| Parametr | Wartość 2026 |
| --- | --- |
| Limit zwolnienia podmiotowego (art. 113 ust. 1 ustawy o VAT) | **240 000 zł** (podniesiony z 200 000 zł od 1.01.2026) |
| Limit przy rozpoczęciu działalności w trakcie roku | 240 000 zł × liczba dni prowadzenia działalności / liczba dni w roku |
| Limit zwolnienia z kasy fiskalnej (sprzedaż dla osób fizycznych i rolników ryczałtowych) | **20 000 zł** rocznie (proporcjonalnie przy starcie w trakcie roku) |
| Termin JPK_V7M / JPK_V7K | do 25. dnia miesiąca następnego |
| Termin informacji podsumowującej VAT-UE | do 25. dnia miesiąca następnego |

Przepis przejściowy: podatnik, którego sprzedaż w 2025 r. przekroczyła 200 000 zł, ale nie
przekroczyła 240 000 zł, mógł skorzystać ze zwolnienia od 2026 r.

---

## 7. KSeF — harmonogram obowiązku

| Data | Kogo dotyczy |
| --- | --- |
| 1.02.2026 | wystawianie: podatnicy, u których wartość sprzedaży w 2024 r. przekroczyła 200 mln zł brutto |
| 1.02.2026 | **odbieranie** faktur w KSeF — **wszyscy podatnicy**, także mikro i zwolnieni z VAT |
| 1.04.2026 | wystawianie: pozostali podatnicy |
| do 31.12.2026 | okres przejściowy: faktury o łącznej wartości do **10 000 zł brutto miesięcznie** można wystawiać poza KSeF |
| 1.01.2027 | koniec wyłączeń — KSeF obowiązkowy dla wszystkich, w tym mikroprzedsiębiorców |

Obowiązek dotyczy również podatników **zwolnionych z VAT**.

---

## 8. Terminy miesięczne i roczne

| Obowiązek | Termin |
| --- | --- |
| Zapłata ryczałtu za miesiąc | do 20. dnia miesiąca następnego |
| Zapłata ryczałtu za kwartał | do 20. dnia miesiąca po kwartale |
| Ryczałt za grudzień / IV kwartał | do 20 stycznia roku następnego |
| Zapis w ewidencji przychodów | do 20. dnia miesiąca za miesiąc poprzedni |
| Zapłata składek ZUS i złożenie DRA (JDG bez pracowników) | do 20. dnia miesiąca następnego |
| Roczne rozliczenie składki zdrowotnej | w dokumencie za kwiecień — do 20 maja |
| JPK_V7M / V7K, VAT-UE | do 25. dnia miesiąca następnego |
| PIT-28 za rok poprzedni | od 15 lutego do **30 kwietnia** |

Podatek wpłacasz na **mikrorachunek podatkowy** (generowany z NIP lub PESEL na
podatki.gov.pl), symbol formularza **PPE**.

---

## 9. Kwoty sankcyjne i porządkowe

Potrzebne przy kontroli i czynnościach sprawdzających (skill `jdg-kontrola`). **Żadnej z tych
pozycji nie udało się potwierdzić w źródle pierwotnym na 2026 r.** — nie podawaj ich
użytkownikowi z pamięci modelu.

| Pozycja | Podstawa | Jak ustalić |
| --- | --- | --- |
| Górna granica **kary porządkowej** | art. 262 Ordynacji podatkowej | kwota waloryzowana — obwieszczenie Ministra Finansów w Monitorze Polskim na dany rok |
| Próg oddzielający **wykroczenie skarbowe** od przestępstwa skarbowego | art. 53 KKS | wielokrotność minimalnego wynagrodzenia z pkt 1 — mnożnik sprawdź w ISAP |
| Granice **grzywny za wykroczenie skarbowe** i maksimum **mandatu karnego skarbowego** | art. 48 KKS | jw. — mnożniki były zmieniane, czytaj brzmienie na dzień czynu |
| Próg samodzielnej korekty deklaracji przez organ w czynnościach sprawdzających | art. 274 § 1 pkt 1 Ordynacji | kwota ustawowa — sprawdź w ISAP |

> ⚠️ **Do zweryfikowania:** przy karach karnych skarbowych znaczenie ma minimalne wynagrodzenie
> **z dnia popełnienia czynu**, a nie z dnia orzekania — przy sprawach z lat poprzednich sięgnij
> po plik parametrów dla właściwego roku.

---

## 10. Samochód w firmie

Progi ustawowe, niepodlegające corocznej waloryzacji — potrzebne w skillu `jdg-samochod`.

| Pozycja | Wartość | Podstawa |
| --- | --- | --- |
| Próg wartości początkowej pojazdu decydujący o długości okresu korekty VAT | **15 000 zł** | art. 90b ust. 6 ustawy o VAT — do progu włącznie okres korekty wynosi 12 miesięcy, powyżej 60 miesięcy |
| Stawka PCC od umowy kupna pojazdu od osoby prywatnej | **2%** wartości rynkowej | ustawa o PCC; deklaracja PCC-3 w terminie 14 dni od zawarcia umowy |
| Zwolnienie z PCC dla sprzedaży rzeczy ruchomych o niskiej wartości | podstawa opodatkowania do **1 000 zł** | art. 9 pkt 6 ustawy o PCC |
| Okres, po którym sprzedaż składnika wycofanego z działalności przestaje być przychodem z działalności | **6 lat** | art. 10 ust. 2 pkt 3 ustawy o PIT — liczone od pierwszego dnia miesiąca następującego po miesiącu wycofania |

> ⚠️ **Do zweryfikowania:** żadnej z pozycji tej sekcji nie potwierdzono w źródle pierwotnym —
> sprawdź brzmienie przepisów w ISAP przed podaniem kwoty użytkownikowi.

Limit **150 000 zł** znany z rozliczeń samochodowych dotyczy **kosztów uzyskania przychodu**
(amortyzacja, raty leasingowe, ubezpieczenie) i **nie ma zastosowania przy ryczałcie** ani przy
odliczaniu VAT. Nie przenoś go do wyliczeń dla ryczałtowca.

---

## 11. Czego tu celowo nie ma

- Odsetek za zwłokę i opłaty prolongacyjnej — zmieniają się w ciągu roku wraz ze stopą
  lombardową; sprawdzaj na bieżąco w kalkulatorze na podatki.gov.pl.
- Stawki wypadkowej innej niż 1,67% — zależy od liczby ubezpieczonych i PKD.
- Kwot dla spółek, karty podatkowej i zasad ogólnych — poza zakresem tej wersji projektu.
