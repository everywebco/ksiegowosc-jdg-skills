# Wezwanie z urzędu — krok po kroku

> ⚠️ **Projekt eksperymentalny.** To nie jest porada podatkowa ani prawna. Autorzy nie ponoszą
> żadnej odpowiedzialności za skutki użycia. Weryfikuj u księgowego lub doradcy podatkowego.

Materiał uzupełniający do skilla `jdg-kontrola`. Sięgnij po niego, gdy użytkownik ma w ręku
konkretne pismo i pyta, co z nim zrobić.

## 1. Anatomia pisma — co odczytać, zanim cokolwiek doradzisz

| Element | Po co go szukasz |
| --- | --- |
| **Organ** (naczelnik US, naczelnik UCS, dyrektor IAS, ZUS) | wyznacza tryb i adresata odpowiedzi |
| **Nazwa pisma** (wezwanie, zawiadomienie o zamiarze wszczęcia kontroli, upoważnienie, postanowienie, protokół, wynik kontroli, decyzja) | wyznacza tryb i środki, jakie przysługują |
| **Podstawa prawna** | odróżnia czynności sprawdzające od kontroli i od postępowania |
| **Sygnatura sprawy** | powołaj ją w odpowiedzi; bez niej pismo trudno przypisać |
| **Charakter, w jakim wzywają** | strona, świadek, czy kontrahent podatnika kontrolowanego |
| **Zakres i okres** | granica tego, o co wolno pytać |
| **Termin** | liczony od **doręczenia**, nie od daty pisma |
| **Pouczenie** | wskazuje środek zaskarżenia i jego termin |

Wezwanie powinno wskazywać, w jakiej sprawie, w jakim charakterze i w jakim celu wzywa organ,
czy należy stawić się osobiście czy przez pełnomocnika, w jakim terminie oraz jakie są skutki
niezastosowania się (art. 159 Ordynacji podatkowej). Brak tych elementów to argument, którym
można się posłużyć — ale nie powód, żeby pismo zignorować.

Osobiste stawiennictwo: obowiązek stawienia się osobiście dotyczy co do zasady **obszaru
województwa**, w którym wezwany zamieszkuje lub przebywa (art. 156 Ordynacji). W praktyce
większość spraw da się załatwić korespondencyjnie.

## 2. Typ pisma → co robić

| Pismo | Co oznacza | Reakcja |
| --- | --- | --- |
| Wezwanie do złożenia wyjaśnień / dokumentów | czynności sprawdzające | odpowiedź w terminie, kopie dokumentów z zakresu wezwania |
| Wezwanie do skorygowania deklaracji | organ widzi rozbieżność | zweryfikuj rozliczenie, skoryguj albo wyjaśnij, dlaczego jest poprawne |
| Zawiadomienie o zamiarze wszczęcia kontroli | kontrola za 7–30 dni | uporządkuj dokumentację, rozważ korektę **przed** wszczęciem, wyznacz osobę upoważnioną |
| Upoważnienie do kontroli | kontrola wszczęta | sprawdź zakres i okres, potwierdź datę doręczenia |
| Protokół kontroli | koniec kontroli podatkowej | **14 dni** na zastrzeżenia; rozważ korektę |
| Wynik kontroli celno-skarbowej | koniec kontroli KAS | **14 dni** na korektę zgodną z ustaleniami |
| Postanowienie o wszczęciu postępowania | etap wymiarowy | pełnomocnik |
| Decyzja | rozstrzygnięcie | **14 dni** na odwołanie |
| Wezwanie dotyczące kontrahenta (art. 274c) | sprawa nie jest Twoja | przekaż wyłącznie dokumenty dotyczące wskazanych transakcji |

## 3. Liczenie terminów

Zasady z art. 12 Ordynacji podatkowej:

- terminy w dniach — **nie wlicza się dnia doręczenia**; termin upływa z końcem ostatniego dnia,
- terminy w miesiącach — upływają w dniu o tej samej liczbie porządkowej w ostatnim miesiącu;
  gdy takiego dnia nie ma, w ostatnim dniu miesiąca,
- jeżeli ostatni dzień przypada na **sobotę lub dzień ustawowo wolny od pracy**, termin upływa
  następnego dnia roboczego,
- termin uważa się za zachowany m.in. przy nadaniu pisma w polskiej placówce pocztowej operatora
  wyznaczonego albo wysłaniu na adres elektroniczny organu z otrzymaniem urzędowego
  poświadczenia odbioru.

Do wyliczenia użyj `scripts/oblicz_terminy.py` — uwzględnia weekendy i dni ustawowo wolne.
Wynik zawsze traktuj jako orientacyjny i zostaw sobie zapas.

**Gdy termin jest za krótki**: złóż wniosek o jego przedłużenie albo o wyznaczenie nowego,
**przed** upływem terminu, z uzasadnieniem. Jeżeli termin już minął nie z Twojej winy — wniosek
o przywrócenie terminu składa się w ciągu 7 dni od ustania przeszkody, razem z czynnością,
której się nie dokonało (art. 162 Ordynacji). Terminów materialnych (np. na odwołanie od
decyzji) nie da się przedłużyć — można jedynie wnioskować o przywrócenie.

## 4. Jak napisać odpowiedź

Szkielet — dane syntetyczne, uzupełnij własnymi:

```
Miejscowość, data

Naczelnik Urzędu Skarbowego w [miejscowość]

Dane wzywanego (imię i nazwisko, NIP, adres)
Sygnatura sprawy: [z pisma]

               Odpowiedź na wezwanie z dnia [data], doręczone dnia [data]

W odpowiedzi na wezwanie wyjaśniam, co następuje:

1. [Fakt — krótko, chronologicznie, bez ocen.]
2. [Fakt.]

W załączeniu przekazuję:
  1) [dokument] — kopia,
  2) [dokument] — kopia.

                                              [podpis]
```

Zasady:

- **Odpowiadaj na to, o co pytają.** Szerszy wywód otwiera nowe wątki i nowe pytania.
- **Fakty oddzielaj od ocen prawnych.** Jeżeli powołujesz przepis lub interpretację — wskaż go
  precyzyjnie.
- **Nie zgaduj.** „Nie pamiętam" albo „ustalę i uzupełnię do dnia X" jest bezpieczniejsze niż
  wersja, którą trzeba będzie prostować.
- **Przekazuj kopie**, oryginały tylko na wyraźne żądanie i **za pokwitowaniem**.
- **Zachowaj komplet** tego, co wysłałeś, wraz z potwierdzeniem nadania lub UPO.
- Jeżeli wezwanie dotyczy okresu, w którym rozliczenie prowadziło biuro rachunkowe — uzgodnij
  treść odpowiedzi z biurem, ale pamiętaj, że **odpowiedzialność podatkowa pozostaje po stronie
  podatnika**.

## 5. Pełnomocnictwa

| Rodzaj | Formularz | Do czego |
| --- | --- | --- |
| Ogólne | PPO-1 | wszystkie sprawy podatkowe; składane elektronicznie do Szefa KAS, zwolnione z opłaty skarbowej |
| Szczególne | PPS-1 | konkretna sprawa; podlega opłacie skarbowej według ustawy o opłacie skarbowej |
| Do doręczeń | PPD-1 | odbieranie korespondencji |
| Do podpisywania deklaracji elektronicznych | UPL-1 | np. dla biura rachunkowego |

Ustanowienie pełnomocnika nie zwalnia z pilnowania terminów — pisma doręcza się wtedy
pełnomocnikowi i to jego data doręczenia się liczy.

## 6. Doręczenia

- Papier — po dwukrotnym awizowaniu pismo uznaje się za doręczone z upływem ustawowego terminu
  przechowywania w placówce. **Nieodebranie nie wstrzymuje biegu terminów.**
- **e-Urząd Skarbowy** — pisma trafiają na konto podatnika; sprawdzaj je regularnie, także gdy
  nie spodziewasz się korespondencji.
- Adres do doręczeń elektronicznych — obowiązek dla przedsiębiorców wchodzi etapami.

> ⚠️ **Do zweryfikowania:** harmonogram obowiązku posiadania adresu do doręczeń elektronicznych
> dla firm wpisanych do CEIDG zmieniał się kilkukrotnie. Nie podawaj daty z pamięci — sprawdź
> na edoreczenia.gov.pl i biznes.gov.pl.

Aktualizuj adres w CEIDG. Korespondencja wysłana na nieaktualny adres wpisany do rejestru
wywołuje skutek doręczenia.

## 7. Czego nie robić

- Nie odbierać pism i liczyć, że sprawa ucichnie.
- Wystawiać dokumentów „uzupełniających" z datą wsteczną — to samodzielny czyn zabroniony
  i najszybsza droga od sporu o kwalifikację do sprawy karnej skarbowej.
- Uzupełniać ewidencji za lata wstecz w dniu doręczenia zawiadomienia o kontroli.
- Rozmawiać z kontrolującym „nieformalnie" o kwestiach spornych bez zapisu; istotne ustalenia
  proś o wciągnięcie do protokołu.
- Podpisywać protokołu z ustaleniami, z którymi się nie zgadzasz, bez złożenia zastrzeżeń
  w terminie 14 dni.
