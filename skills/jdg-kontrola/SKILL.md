---
name: jdg-kontrola
description: Kontrola i czynności sprawdzające w JDG na ryczałcie — co zrobić po wezwaniu z urzędu skarbowego, czym różnią się czynności sprawdzające, kontrola podatkowa, kontrola celno-skarbowa i postępowanie podatkowe, zawiadomienie i upoważnienie do kontroli, prawa kontrolowanego, protokół i zastrzeżenia w 14 dni, korekta deklaracji, czynny żal z KKS, kara porządkowa, przedawnienie zobowiązania, ewidencja i JPK na żądanie organu, kontrola ZUS. Użyj przy pytaniach "dostałem wezwanie z urzędu skarbowego", "urząd pyta o fakturę kontrahenta", "mam kontrolę podatkową", "czy składać czynny żal", "ile lat wstecz mogą mnie sprawdzić", "kontrola ZUS w firmie".
license: MIT
compatibility: Dotyczy polskich przepisów podatkowo-składkowych w brzmieniu na rok 2026. Zgodny ze standardem Agent Skills — działa w dowolnym środowisku czytającym SKILL.md. Skille tego zestawu odwołują się do siebie nawzajem; zalecana instalacja całego kompletu.
metadata:
  jezyk: pl
  jurysdykcja: PL
  rok-podatkowy: "2026"
  zakres: jdg-ryczalt
  status: eksperymentalny
  wersja: "0.2.0"
  repozytorium: https://github.com/everywebco/ksiegowosc-jdg-skills
---

# Kontrola i czynności sprawdzające

> ⚠️ **Projekt eksperymentalny.** To nie jest porada podatkowa ani prawna. Autorzy nie ponoszą
> żadnej odpowiedzialności za skutki użycia. Weryfikuj u księgowego lub doradcy podatkowego.

Ten skill prowadzi przez sytuację, w której **odzywa się urząd**. Zadania: rozpoznać tryb,
policzyć termin, odpowiedzieć sensownie i nie pogorszyć sprawy. Nie zastępuje pełnomocnika —
przy postępowaniu podatkowym i przy sprawie karnej skarbowej kieruj użytkownika do doradcy
podatkowego, radcy prawnego lub adwokata.

Zanim cokolwiek doradzisz, **ustal, co użytkownik dokładnie dostał** — nazwę pisma, organ,
podstawę prawną i datę doręczenia. Bez tego nie da się wskazać ani trybu, ani terminu.

## Tryby — czym się różnią

| Tryb | Podstawa | Jak się zaczyna | Jak się kończy |
| --- | --- | --- | --- |
| **Czynności sprawdzające** | art. 272–280 Ordynacji podatkowej | wezwaniem do wyjaśnień, uzupełnienia lub skorygowania deklaracji, przedłożenia dokumentów | bez formalnego aktu — pismem, korektą albo wszczęciem kontroli |
| **Kontrola podatkowa** | art. 281–292 Ordynacji + Prawo przedsiębiorców | doręczeniem upoważnienia i okazaniem legitymacji, zwykle po zawiadomieniu o zamiarze wszczęcia | doręczeniem **protokołu kontroli** |
| **Kontrola celno-skarbowa** | ustawa o Krajowej Administracji Skarbowej | doręczeniem upoważnienia (**bez uprzedniego zawiadomienia**) | doręczeniem **wyniku kontroli** |
| **Postępowanie podatkowe** | dział IV Ordynacji | postanowieniem o wszczęciu | **decyzją** wymiarową |
| **Kontrola ZUS** | art. 86–95 ustawy o systemie ubezpieczeń społecznych | upoważnieniem inspektora kontroli ZUS | protokołem kontroli |

Trybów nie myl — od nich zależy, czy wolno jeszcze skorygować deklarację, ile masz czasu
i jakie środki przysługują.

## Pierwsze kroki po otrzymaniu pisma

1. **Zapisz datę doręczenia.** Od niej, a nie od daty pisma, liczą się wszystkie terminy.
   Zachowaj potwierdzenie odbioru albo zrzut z e-Urzędu Skarbowego.
2. **Ustal, w jakim charakterze Cię wzywają.** Bywa, że sprawa nie dotyczy Ciebie, tylko
   kontrahenta — organ może żądać dokumentów od kontrahentów kontrolowanego (art. 274c
   Ordynacji). Zakres takiego wezwania jest wtedy węższy.
3. **Przeczytaj podstawę prawną i zakres.** Wezwanie ma zawierać m.in. w jakiej sprawie,
   w jakim charakterze i w jakim celu wzywa organ, w jakim terminie oraz skutki
   niezastosowania się (art. 159 Ordynacji).
4. **Policz termin** — zasady z art. 12 Ordynacji, pomocniczo `scripts/oblicz_terminy.py`.
5. **Odpowiedz w terminie i na piśmie**, na to, o co pytają. Procedura, szkielet odpowiedzi,
   pełnomocnictwa i doręczenia — `references/wezwanie-krok-po-kroku.md`.

**Nie ignoruj pisma.** Za bezzasadną odmowę złożenia wyjaśnień, niestawienie się bez
usprawiedliwienia albo odmowę okazania dokumentów grozi kara porządkowa (art. 262 Ordynacji);
jej górna granica jest waloryzowana i ogłaszana przez Ministra Finansów — nie podawaj kwoty
z pamięci, patrz `jdg-parametry`.

## Czynności sprawdzające

Najłagodniejszy tryb i w praktyce najczęstszy. Organ sprawdza terminowość składania deklaracji
i wpłat, formalną poprawność dokumentów oraz zgodność z posiadanymi danymi. Typowe powody
u ryczałtowca: rozjazd między JPK_V7 a PIT-28, brak deklaracji, przelew niepasujący do
deklarowanego przychodu, dane z KSeF, informacja od kontrahenta.

- Organ może wezwać do **złożenia wyjaśnień** albo do **skorygowania deklaracji** (art. 274).
- Drobne błędy rachunkowe organ może poprawić sam, jeżeli zmiana zobowiązania nie przekracza
  progu z art. 274 § 1 pkt 1 Ordynacji — dostajesz wtedy uwierzytelnioną kopię skorygowanej
  deklaracji i możesz wnieść sprzeciw w terminie ustawowym.
- **Korekta deklaracji jest tu nadal dopuszczalna** — to najtańszy sposób zamknięcia sprawy.
  Czy do korekty dołożyć czynny żal — `references/czynny-zal.md`.

## Kontrola podatkowa

**Zawiadomienie o zamiarze wszczęcia** (art. 282b): kontrolę wszczyna się nie wcześniej niż po
upływie 7 dni i nie później niż przed upływem 30 dni od doręczenia zawiadomienia. Wcześniejsze
wszczęcie wymaga zgody kontrolowanego. Ustawa przewiduje przypadki, w których zawiadomienia się
nie doręcza (art. 282c) — m.in. kontrola dotycząca zasadności zwrotu VAT.

**Wszczęcie**: doręczenie upoważnienia i okazanie legitymacji służbowej. Sprawdź, czy
upoważnienie zawiera elementy z art. 283 § 2 — w szczególności **zakres kontroli**, okres
i osoby kontrolujących. Dokument bez tych elementów nie stanowi podstawy do kontroli, a zakres
wyznacza granicę tego, o co kontrolujący mogą pytać.

**Przebieg**: czynności prowadzi się w obecności kontrolowanego lub osoby przez niego
wskazanej. Warto wyznaczyć taką osobę na piśmie z góry. Masz prawo brać udział w czynnościach
i składać wyjaśnienia; dokumenty przekazuj **za pokwitowaniem**.

**Limity czasu** (Prawo przedsiębiorców): łączny czas wszystkich kontroli u przedsiębiorcy
w jednym roku kalendarzowym jest limitowany liczbą dni roboczych zależną od wielkości firmy —
dla mikroprzedsiębiorcy limit jest najniższy. Kontrolowany prowadzi też **książkę kontroli**,
a przy naruszeniu przepisów o kontroli przysługuje **sprzeciw** (art. 59 Prawa przedsiębiorców,
z ustawowymi wyłączeniami) — wnoszony w krótkim terminie liczonym w dniach roboczych od
wszczęcia. Konkretne liczby dni sprawdź w aktualnym brzmieniu ustawy.

**Zakończenie**: doręczenie **protokołu kontroli**. Masz **14 dni** od doręczenia na
przedstawienie **zastrzeżeń lub wyjaśnień** wraz z wnioskami dowodowymi (art. 291). To realna
szansa, nie formalność — organ ma obowiązek je rozpatrzyć i zawiadomić o sposobie załatwienia.

**Po kontroli** możesz jeszcze skorygować deklarację w zakresie objętym kontrolą (prawo do
korekty jest zawieszone na czas jej trwania — art. 81b). Jeżeli tego nie zrobisz, a kontrola
wykazała nieprawidłowości, organ wszczyna **postępowanie podatkowe** (art. 165b).

## Kontrola celno-skarbowa

Prowadzona przez naczelnika urzędu celno-skarbowego, ostrzejsza: **bez zawiadomienia**,
bez limitów z Prawa przedsiębiorców, z szerszymi uprawnieniami. Dwa terminy, których nie wolno
przegapić:

- **14 dni od doręczenia upoważnienia** — możesz skorygować deklarację w zakresie objętym
  kontrolą,
- **14 dni od doręczenia wyniku kontroli** — możesz skorygować deklarację zgodnie z ustaleniami.

Brak korekty po wyniku oznacza **przekształcenie kontroli w postępowanie podatkowe**. Przy tym
trybie rekomenduj pełnomocnika od razu.

## Postępowanie podatkowe i decyzja

Kończy się decyzją określającą wysokość zobowiązania. Od decyzji przysługuje **odwołanie
w terminie 14 dni** od doręczenia, do organu wyższego stopnia; od decyzji organu odwoławczego —
**skarga do wojewódzkiego sądu administracyjnego w terminie 30 dni**. Terminy są zawite,
a pisma mają wymogi formalne. To etap dla pełnomocnika.

## Co realnie sprawdzają u ryczałtowca

| Obszar ryzyka | Na czym polega | Gdzie doczytać |
| --- | --- | --- |
| **Stawka ryczałtu** | zastosowanie niższej stawki, niż wynika z faktycznie wykonywanych czynności — najczęstszy spór, zwłaszcza w usługach IT | `jdg-ryczalt-stawka` |
| **Moment powstania przychodu** | księgowanie w dacie zapłaty zamiast wykonania usługi, przesuwanie przychodu na kolejny rok | `jdg-ryczalt-ewidencja` |
| **Kompletność ewidencji** | brak zapisów, brak podziału na stawki, ewidencja prowadzona wstecznie | `jdg-ryczalt-ewidencja` |
| **Zgodność JPK_V7 z ewidencją i PIT-28** | te same faktury, różne kwoty | `jdg-vat` |
| **Podstawa składki zdrowotnej** | przychód zadeklarowany w ZUS inny niż w ewidencji | `jdg-zus` |
| **Wpływy prywatne** | wpłaty na rachunek prywatny bez wyjaśnionego źródła | — |
| **Kontrahenci** | biała lista, mechanizm podzielonej płatności, faktury od podmiotu nieistniejącego | `jdg-vat` |

Od czasu obowiązkowego KSeF organ ma bieżący wgląd w wystawione faktury, a JPK_V7 i dane
z systemu STIR pozwalają porównać deklaracje z przepływami. Rozjazd między tymi źródłami jest
dziś główną przyczyną wezwań — patrz `jdg-faktury-ksef`.

## Dokumenty na żądanie

Organ może żądać przekazania ksiąg i ewidencji **w formie elektronicznej o ustalonej strukturze
logicznej** (JPK) w toku czynności sprawdzających, kontroli i postępowania — dla ryczałtowca
jest to struktura ewidencji przychodów. Termin wyznaczany przez organ **nie może być krótszy
niż 3 dni** (art. 193a Ordynacji).

> ⚠️ **Do zweryfikowania:** trwa wdrażanie obowiązku **cyklicznego** przesyłania ewidencji
> w formacie JPK przez podatników PIT (harmonogram rozłożony na lata). Nie udało się potwierdzić,
> od kiedy dokładnie obejmuje on ryczałtowca prowadzącego ewidencję przychodów — sprawdź
> na podatki.gov.pl przed zapewnieniem użytkownika, że go to nie dotyczy.

Dokumenty przechowuj **5 lat** licząc od końca roku, w którym upłynął termin płatności podatku —
szczegóły w `jdg-ryczalt-ewidencja`.

## Korekta czy czynny żal

Uproszczony rozdział ról:

- **Korekta deklaracji** naprawia rozliczenie — sama nie chroni przed odpowiedzialnością
  karną skarbową, ale skuteczna korekta z zapłatą należności wyłącza karalność czynów
  polegających na złożeniu wadliwej deklaracji (art. 16a Kodeksu karnego skarbowego).
- **Czynny żal** (art. 16 KKS) chroni przed karą za czyny, których korekta nie naprawia —
  przede wszystkim za **niezłożenie deklaracji w terminie** oraz nierzetelne prowadzenie
  ewidencji. Jest bezskuteczny po rozpoczęciu przez organ czynności zmierzającej do ujawnienia
  czynu i wymaga **zapłaty należności**.

Pełne kryteria wyboru, warunki skuteczności i szkielet pisma — `references/czynny-zal.md`.
Zaległość zawsze zapłać wraz z odsetkami (kalkulator na podatki.gov.pl).

## Przedawnienie

Zobowiązanie podatkowe przedawnia się co do zasady z upływem **5 lat, licząc od końca roku
kalendarzowego, w którym upłynął termin płatności podatku** (art. 70 § 1 Ordynacji). Dla ryczałtu
rozliczanego w PIT-28 termin płatności podatku za dany rok przypada w roku następnym — okres
sprawdzania jest więc realnie dłuższy niż „5 lat wstecz". Wylicz to skryptem
`scripts/oblicz_terminy.py`, zamiast liczyć w pamięci.

Bieg terminu bywa **zawieszany lub przerywany** — m.in. przez wszczęcie postępowania w sprawie
o przestępstwo lub wykroczenie skarbowe, zastosowanie środka egzekucyjnego, wniesienie skargi
do sądu. Nie zapewniaj użytkownika, że „sprawa się przedawniła", bez sprawdzenia tych zdarzeń.

Należności składkowe ZUS przedawniają się według odrębnych zasad (ustawa o systemie ubezpieczeń
społecznych) — nie przenoś na nie reguł podatkowych.

## Kontrola ZUS

Prowadzi ją inspektor kontroli ZUS na podstawie upoważnienia i legitymacji. U JDG bez
pracowników dotyczy zwykle zgłoszeń, prawidłowości ustalania podstawy wymiaru i rozliczania
składek — w tym **podstawy składki zdrowotnej ryczałtowca** i prawa do ulg (ulga na start,
preferencyjny ZUS, Mały ZUS Plus). Kończy się protokołem, do którego przysługuje **14 dni na
zastrzeżenia**. Sporne ustalenia trafiają do decyzji ZUS, od której przysługuje odwołanie do
sądu — inaczej niż w sprawach podatkowych. Zakres merytoryczny — `jdg-zus`.

## Kiedy przekazać sprawę profesjonaliście

Bezwzględnie, gdy: wszczęto postępowanie podatkowe albo postępowanie karne skarbowe, doręczono
decyzję wymiarową, sprawa dotyczy kontroli celno-skarbowej, kwestionowana jest stawka ryczałtu
za kilka lat, albo pojawia się zarzut faktur nieodzwierciedlających rzeczywistości. Model
i ten skill mają wtedy pomóc **zrozumieć pismo i pilnować terminów**, a nie prowadzić sprawę.

## Poza zakresem tej wersji

Kontrole związane z zatrudnianiem (PIP, ZUS w zakresie pracowników), kontrole u spółek,
zagadnienia akcyzowe i celne, postępowanie egzekucyjne w administracji, reprezentacja przed
sądami administracyjnymi. Powiedz to wprost, zamiast improwizować.

## Częste błędy

- Liczenie terminu od **daty pisma** zamiast od daty doręczenia.
- Nieodbieranie korespondencji — po dwukrotnym awizowaniu pismo uznaje się za doręczone.
- Odpowiadanie „na wszelki wypadek" szerzej, niż pytają, i ujawnianie spraw spoza zakresu.
- Przegapienie **14 dni na zastrzeżenia do protokołu** i skarżenie się dopiero na decyzję.
- Złożenie czynnego żalu **po** rozpoczęciu kontroli albo bez zapłaty należności.
- Przekazywanie oryginałów dokumentów bez pokwitowania i bez kopii.
- Podpisywanie protokołu bez przeczytania, w przekonaniu że podpis to tylko potwierdzenie
  obecności.
- Zakładanie, że brak kontroli przez lata oznacza akceptację przyjętej stawki ryczałtu.
