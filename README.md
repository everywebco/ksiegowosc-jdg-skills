# ksiegowosc-jdg-skills

Zestaw skilli dla [Claude Code](https://code.claude.com) wspierających **samodzielne prowadzenie
jednoosobowej działalności gospodarczej (JDG) w Polsce**. Pierwsza wersja obejmuje wyłącznie
**ryczałt od przychodów ewidencjonowanych**.

---

## ⚠️ Zastrzeżenie — przeczytaj przed użyciem

> **To jest projekt eksperymentalny.**
>
> Autorzy i kontrybutorzy **nie ponoszą żadnej odpowiedzialności** za działanie tego
> oprogramowania ani za skutki wykorzystania zawartych w nim treści — w tym za szkody
> majątkowe, zaległości podatkowe, odsetki, sankcje karnoskarbowe czy decyzje organów.
>
> Zawartość repozytorium **nie stanowi porady podatkowej, prawnej, księgowej ani
> ubezpieczeniowej** w rozumieniu jakichkolwiek przepisów. Nie jest też usługą doradztwa
> podatkowego w rozumieniu ustawy o doradztwie podatkowym.
>
> Treści opisują stan prawny **na dzień ich napisania** i mogą być nieaktualne lub błędne.
> Polskie przepisy podatkowe i składkowe zmieniają się kilka razy w roku, a część zagadnień
> (zwłaszcza stawki ryczałtu dla usług IT) jest przedmiotem rozbieżnych interpretacji.
>
> Skille są narzędziem pomocniczym dla modelu językowego, który **może się mylić**. Każdą
> kwotę, termin i kwalifikację **zweryfikuj u księgowego lub doradcy podatkowego** oraz
> w źródłach urzędowych przed podjęciem decyzji.
>
> Korzystasz na własne ryzyko i własną odpowiedzialność.

---

## Co jest w środku

Plugin `jdg-ryczalt` zawiera 10 skilli:

| Skill | Zakres |
| --- | --- |
| `jdg-kalendarz` | **punkt wejścia** — kalendarz obowiązków, zamknięcie miesiąca, terminy roczne |
| `jdg-parametry` | jedyne miejsce z kwotami: limity, progi, stawki ZUS, terminy + procedura aktualizacji |
| `jdg-ryczalt-start` | założenie JDG, warunki i wyłączenia ryczałtu, terminy wyboru formy opodatkowania |
| `jdg-ryczalt-stawka` | ustalenie stawki ryczałtu, PKWiU, wiele stawek naraz, interpretacja indywidualna |
| `jdg-ryczalt-ewidencja` | ewidencja przychodów, moment powstania przychodu, waluty, korekty, wykaz ŚT |
| `jdg-ryczalt-podatek` | wyliczenie i zapłata ryczałtu, odliczenia, rozliczenie kwartalne (+ skrypt) |
| `jdg-zus` | składki społeczne, ulgi, składka zdrowotna ryczałtowca, DRA (+ skrypt) |
| `jdg-faktury-ksef` | faktury i Krajowy System e-Faktur |
| `jdg-vat` | zwolnienie podmiotowe, rejestracja, JPK_V7, import usług, VAT-UE |
| `jdg-ryczalt-pit28` | rozliczenie roczne, ulgi dostępne i niedostępne, zamknięcie roku |

Dwa skille zawierają skrypty liczące (Python 3, bez zależności zewnętrznych), z testami
wewnętrznymi:

```bash
python3 plugins/jdg-ryczalt/skills/jdg-ryczalt-podatek/scripts/oblicz_ryczalt.py --self-test
python3 plugins/jdg-ryczalt/skills/jdg-zus/scripts/skladka_zdrowotna.py --self-test
```

## Instalacja

### Jako plugin (zalecane)

W Claude Code:

```
/plugin marketplace add everywebco/ksiegowosc-jdg-skills
/plugin install jdg-ryczalt@ksiegowosc-jdg
```

Aktualizacja: `/plugin marketplace update ksiegowosc-jdg`.

### Przez skopiowanie skilli

```bash
git clone https://github.com/everywebco/ksiegowosc-jdg-skills.git
cp -r ksiegowosc-jdg-skills/plugins/jdg-ryczalt/skills/* ~/.claude/skills/
```

(Dla pojedynczego projektu: do `.claude/skills/` w katalogu projektu.)

## Jak z tego korzystać

Skille uruchamiają się same, gdy zadasz pytanie z ich zakresu. Przykłady:

- „Zamykam wrzesień, przeprowadź mnie przez to."
- „Ile zapłacę ryczałtu, jeśli w tym miesiącu miałem 24 000 zł przychodu na 12%?"
- „Jaka stawka ryczałtu dla wdrożenia i utrzymania aplikacji webowej?"
- „Kupiłem subskrypcję Figmy — mam jakieś obowiązki w VAT?"
- „Przekroczyłem 60 000 zł przychodu, co ze składką zdrowotną?"

Możesz też wywołać skill wprost, np. `/jdg-ryczalt:jdg-kalendarz`.

**Dobra praktyka:** proś o wskazanie podstawy prawnej i o to, czego model nie jest pewien.
Skille są napisane tak, by sygnalizować kwestie sporne zamiast je wygładzać — jeśli dostajesz
odpowiedź bez zastrzeżeń w temacie, który zastrzeżeń wymaga, potraktuj to jako sygnał
ostrzegawczy.

## Zakres i granice

**Objęte:** JDG jednoosobowa, ryczałt od przychodów ewidencjonowanych, powiązane obowiązki
w ZUS, VAT i KSeF.

**Nieobjęte (świadomie):** skala podatkowa i podatek liniowy, karta podatkowa, spółki, pełna
księgowość, zatrudnianie pracowników, IP Box, ceny transferowe, akcyza, rozliczenia
międzynarodowe poza podstawami VAT. Jeśli pytanie wychodzi poza zakres, skille mają powiedzieć
o tym wprost, zamiast improwizować.

## Rozwój projektu

Zasady dopisywania i aktualizowania skilli, konwencje, procedura corocznej aktualizacji kwot
i roadmapa: **[KONTYNUACJA.md](KONTYNUACJA.md)**.

Zgłoszenia błędów merytorycznych są szczególnie mile widziane — najlepiej z linkiem do
przepisu, interpretacji lub wyroku.

## Licencja

[MIT](LICENSE) — z zastrzeżeniem braku jakichkolwiek gwarancji, w tym gwarancji poprawności
merytorycznej treści.
