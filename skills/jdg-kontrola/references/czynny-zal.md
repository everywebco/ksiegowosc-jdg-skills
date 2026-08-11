# Czynny żal i korekta deklaracji

> ⚠️ **Projekt eksperymentalny.** To nie jest porada podatkowa ani prawna. Autorzy nie ponoszą
> żadnej odpowiedzialności za skutki użycia. Weryfikuj u księgowego lub doradcy podatkowego.

Materiał uzupełniający do skilla `jdg-kontrola`. Sięgnij po niego, gdy użytkownik pyta, czy ma
złożyć czynny żal, albo gdy właśnie odkrył zaległość.

## 1. Trzy różne rzeczy, które się myli

| Instrument | Co naprawia | Podstawa |
| --- | --- | --- |
| **Zapłata zaległości z odsetkami** | zobowiązanie wobec budżetu | Ordynacja podatkowa |
| **Korekta deklaracji** | treść złożonego rozliczenia | art. 81 Ordynacji |
| **Czynny żal** | odpowiedzialność **karną skarbową** za czyn zabroniony | art. 16 Kodeksu karnego skarbowego |

To nie są warianty tego samego. Zaległość trzeba zapłacić zawsze. Korekta poprawia deklarację.
Czynny żal dotyczy wyłącznie warstwy karnej skarbowej — i tylko wtedy, gdy w ogóle doszło do
czynu zabronionego.

## 2. Kiedy sama korekta wystarczy

Kto złożył **prawnie skuteczną korektę deklaracji** i w całości uiścił — niezwłocznie albo
w terminie wyznaczonym przez organ — uszczuploną należność, **nie podlega karze** za czyn
polegający na złożeniu wadliwej deklaracji (art. 16a KKS). Wyłączenie nie działa, jeżeli przed
złożeniem korekty wszczęto już postępowanie przygotowawcze w tej sprawie albo czyn ujawniono
w toku toczącego się postępowania.

Praktyczny wniosek: **przy zaniżonym przychodzie w złożonej deklaracji zwykle wystarczy korekta
plus zapłata** z odsetkami. Dołączenie czynnego żalu nie jest wtedy błędem, ale nie jest też
warunkiem ochrony.

## 3. Kiedy potrzebny jest czynny żal

Gdy czynu nie da się naprawić samą korektą — bo nie chodzi o treść deklaracji, tylko o samo
zaniechanie albo o dokumentację:

| Sytuacja | Uwagi |
| --- | --- |
| **Nie złożono deklaracji w terminie** (np. PIT-28, JPK_V7) | korekta nie sanuje braku deklaracji — czynny żal ma tu największe znaczenie |
| **Nieprowadzenie ewidencji przychodów albo prowadzenie jej nierzetelnie** | dotyczy również zapisów uzupełnianych wstecznie |
| **Niewystawienie faktury** albo wystawienie jej wadliwie | patrz `jdg-faktury-ksef` |
| **Uporczywe niewpłacanie podatku w terminie** | samo spóźnienie z zapłatą przy złożonej deklaracji to przede wszystkim odsetki, ale powtarzalność bywa kwalifikowana jako wykroczenie skarbowe |
| **Nieujawnienie przedmiotu lub podstawy opodatkowania** | np. działalność prowadzona bez rejestracji |

Kwalifikację czynu ustala organ — powyższe przyporządkowanie traktuj jako orientacyjne
i nie przedstawiaj użytkownikowi jako przesądzonego.

## 4. Warunki skuteczności

Czynny żal działa, jeżeli łącznie:

1. **zawiadamiasz organ powołany do ścigania** (naczelnika właściwego urzędu skarbowego lub
   celno-skarbowego) o popełnieniu czynu,
2. **ujawniasz istotne okoliczności** czynu, w tym osoby współdziałające,
3. **uiszczasz w całości wymagalną należność publicznoprawną** — niezwłocznie albo w terminie
   wyznaczonym przez organ.

Jest **bezskuteczny**, jeżeli został złożony:

- **po rozpoczęciu przez organ czynności służbowej** zmierzającej do ujawnienia czynu
  (przeszukanie, czynność sprawdzająca, kontrola) — chyba że czynność nie dostarczyła podstaw
  do wszczęcia postępowania,
- w sytuacji, gdy organ **miał już wyraźnie udokumentowaną wiadomość** o popełnieniu czynu.

Stąd reguła praktyczna: **czynny żal składa się przed wezwaniem, nie po nim.** Po doręczeniu
zawiadomienia o zamiarze wszczęcia kontroli okno w praktyce się zamyka.

## 5. Forma i kanał

Zawiadomienie składa się **na piśmie** (także w postaci elektronicznej) albo **ustnie do
protokołu**. Kanały:

- e-Urząd Skarbowy (podatki.gov.pl) — pismo ogólne do właściwego naczelnika,
- ePUAP,
- papier — osobiście w urzędzie albo listem poleconym (zachowaj potwierdzenie nadania).

Składa **osoba fizyczna, której czyn dotyczy** — przy JDG jest to przedsiębiorca. Biuro
rachunkowe może przygotować pismo, ale nie „przejmie" odpowiedzialności karnej skarbowej za
podatnika; jeżeli to biuro zawiniło, jego pracownik odpowiada odrębnie.

## 6. Szkielet pisma

Dane syntetyczne — uzupełnij własnymi:

```
Miejscowość, data

Naczelnik Urzędu Skarbowego w [miejscowość]

[Imię i nazwisko, NIP, adres]

                       Zawiadomienie o popełnieniu czynu zabronionego
                                (czynny żal — art. 16 KKS)

Zawiadamiam o niedopełnieniu obowiązku [np. złożenia zeznania PIT-28 za rok ...
w terminie do 30 kwietnia ... r.].

Okoliczności: [krótko, rzeczowo, przyczyna — np. błąd w organizacji dokumentacji;
bez zbędnych szczegółów spoza sprawy]. Czyn popełniłem/-am osobiście, bez udziału
innych osób.

Zaległość w kwocie ... zł wraz z odsetkami w kwocie ... zł uiściłem/-am w dniu ...
na mikrorachunek podatkowy. Zaległe zeznanie składam wraz z niniejszym pismem.

Wnoszę o odstąpienie od ukarania.

                                              [podpis]
```

Zasady redakcyjne:

- **jeden czyn — jedno zawiadomienie**, opisane konkretnie (jaki obowiązek, za jaki okres),
- nie opisuj zdarzeń, o które nikt nie pyta i które nie są elementem tego czynu,
- najpierw zapłać należność (albo zapłać równocześnie), potem składaj pismo,
- równolegle złóż zaległy dokument — samo pismo nie zastępuje deklaracji.

## 7. Co dalej

Skuteczny czynny żal kończy sprawę **bez postanowienia** — urząd zwykle nie przysyła
potwierdzenia „przyjęcia". Brak reakcji organu nie jest więc złym sygnałem. Jeżeli organ uzna
zawiadomienie za bezskuteczne, dowiesz się o tym z wezwania w sprawie karnej skarbowej.

Sankcje za wykroczenia i przestępstwa skarbowe wyraża się jako **wielokrotność minimalnego
wynagrodzenia**, a granicę między wykroczeniem a przestępstwem skarbowym wyznacza próg
powiązany z tą samą kwotą (art. 53 KKS). Kwota minimalnego wynagrodzenia — `jdg-parametry`.

> ⚠️ **Do zweryfikowania:** mnożniki (próg wykroczenia, górna granica grzywny, maksimum
> mandatu karnego skarbowego) były zmieniane — sprawdź aktualne brzmienie art. 48 i art. 53 KKS
> w ISAP, zanim podasz użytkownikowi jakąkolwiek wysokość kary.

## 8. Częste błędy

- Czynny żal **bez zapłaty** należności — bezskuteczny.
- Czynny żal złożony **po** rozpoczęciu czynności sprawdzających lub kontroli.
- Zawiadomienie „na zapas", opisujące przy okazji sprawy, o które organ nie pytał.
- Wysłanie pisma do niewłaściwego organu — właściwy jest naczelnik urzędu, w którym rozliczasz
  dany podatek.
- Złożenie samego czynnego żalu bez zaległej deklaracji albo bez korekty.
- Traktowanie czynnego żalu jako rutyny przy każdej korekcie — przy poprawianiu złożonej
  deklaracji ochronę daje już art. 16a KKS.
- Uzupełnienie ewidencji wstecz i opisanie tego w piśmie jako „uporządkowania dokumentacji".
