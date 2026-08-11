# ksiegowosc-jdg-skills

Zestaw **skilli w otwartym standardzie [Agent Skills](https://agentskills.io)** wspierających
**samodzielne prowadzenie jednoosobowej działalności gospodarczej (JDG) w Polsce**. Pierwsza
wersja obejmuje wyłącznie **ryczałt od przychodów ewidencjonowanych**.

Skille to zwykłe pliki `SKILL.md` — działają w każdym środowisku, które ten format czyta,
a nie tylko w jednym narzędziu. Zobacz [Instalacja](#instalacja).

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
| `jdg-samochod` | samochód w firmie bez kosztów, odliczenie VAT 50/100%, leasing i wykup, sprzedaż auta, delegacje (+ skrypt) |
| `jdg-ryczalt-pit28` | rozliczenie roczne, ulgi dostępne i niedostępne, zamknięcie roku |
| `jdg-kontrola` | wezwanie z US, czynności sprawdzające, kontrola podatkowa i celno-skarbowa, czynny żal, przedawnienie (+ skrypt) |

Maszynowo czytelny indeks zestawu: [`skills.json`](skills.json).

### Układ repozytorium

```
skills/<nazwa>/SKILL.md       treść skilla (frontmatter + instrukcje)
skills/<nazwa>/references/    materiały doczytywane na żądanie
skills/<nazwa>/scripts/       skrypty liczące (Python 3, bez zależności)
skills.json                   indeks zestawu
scripts/waliduj_skille.py     walidacja zgodności ze standardem
scripts/zbuduj_paczki.py      budowanie archiwów .zip do dystrybucji
.claude-plugin/               opcjonalne manifesty dla Claude Code
```

Katalog `skills/` jest **niezależny od narzędzia**. Wszystko, co dotyczy jednego konkretnego
środowiska, siedzi w `.claude-plugin/` i można to zignorować.

## Instalacja

Skille używają wyłącznie sześciu pól frontmattera dopuszczonych przez standard Agent Skills
(`name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`) i nie zawierają
składni specyficznej dla żadnego narzędzia. Dzięki temu ten sam plik działa wszędzie.

### Dowolny agent czytający SKILL.md

Skopiuj katalogi skilli tam, gdzie Twoje narzędzie ich szuka:

```bash
git clone https://github.com/everywebco/ksiegowosc-jdg-skills.git
cp -r ksiegowosc-jdg-skills/skills/* <katalog-skilli-twojego-narzędzia>/
```

Typowe lokalizacje: `~/.claude/skills/` (globalnie), `.claude/skills/` (w projekcie),
katalog wskazany w konfiguracji agenta.

### Claude.ai, aplikacja Claude, Skills API

Wgrywa się pojedyncze archiwa `.zip`. Zbuduj je:

```bash
python3 scripts/zbuduj_paczki.py
```

W katalogu `dist/` pojawi się `<nazwa-skilla>.zip` dla każdego skilla (format wymagany przy
wgrywaniu: jeden katalog najwyższego poziomu z `SKILL.md` w środku) oraz
`ksiegowosc-jdg-skills-<wersja>.zip` z kompletem.

### Claude Code — jako plugin

```
/plugin marketplace add everywebco/ksiegowosc-jdg-skills
/plugin install jdg-ryczalt@ksiegowosc-jdg
```

Aktualizacja: `/plugin marketplace update ksiegowosc-jdg`. Wersja jednorazowa, bez instalacji:
`claude --plugin-dir /ścieżka/do/ksiegowosc-jdg-skills`.

### Claude Agent SDK

Wskaż katalog `skills/` w konfiguracji agenta albo skopiuj go do katalogu roboczego jako
`.claude/skills/`.

### Bez żadnego narzędzia

`SKILL.md` to czytelny markdown. Można go po prostu przeczytać albo wkleić do rozmowy
z dowolnym modelem jako kontekst. Skrypty w `scripts/` uruchamia się samodzielnie:

```bash
python3 skills/jdg-ryczalt-podatek/scripts/oblicz_ryczalt.py --dane dane.json
python3 skills/jdg-zus/scripts/skladka_zdrowotna.py --rok 2026 --przychody 25000 25000
python3 skills/jdg-kontrola/scripts/oblicz_terminy.py --doreczenie 2026-04-24 --dni 14
python3 skills/jdg-samochod/scripts/korekta_vat.py --nabycie 2024-03 --zmiana 2026-08 \
    --vat-z-faktury 23000 --odliczono 50
```

## Jak z tego korzystać

Skille uruchamiają się same, gdy zadasz pytanie z ich zakresu. Przykłady:

- „Zamykam wrzesień, przeprowadź mnie przez to."
- „Ile zapłacę ryczałtu, jeśli w tym miesiącu miałem 24 000 zł przychodu na 12%?"
- „Jaka stawka ryczałtu dla wdrożenia i utrzymania aplikacji webowej?"
- „Kupiłem subskrypcję Figmy — mam jakieś obowiązki w VAT?"
- „Przekroczyłem 60 000 zł przychodu, co ze składką zdrowotną?"
- „Czy opłaca mi się wziąć samochód na firmę, skoro jestem na ryczałcie?"
- „Dostałem wezwanie z urzędu skarbowego — co teraz?"

**Instaluj cały komplet.** Skille odwołują się do siebie nawzajem — w szczególności wszystkie
kwoty pochodzą z `jdg-parametry`, więc pojedynczy skill wyrwany z zestawu będzie odsyłał
w próżnię.

**Dobra praktyka:** proś o wskazanie podstawy prawnej i o to, czego model nie jest pewien.
Skille są napisane tak, by sygnalizować kwestie sporne zamiast je wygładzać — jeśli dostajesz
odpowiedź bez zastrzeżeń w temacie, który zastrzeżeń wymaga, potraktuj to jako sygnał
ostrzegawczy.

## Weryfikacja

```bash
python3 scripts/waliduj_skille.py                                          # zgodność ze standardem
python3 skills/jdg-ryczalt-podatek/scripts/oblicz_ryczalt.py --self-test   # testy wyliczeń
python3 skills/jdg-zus/scripts/skladka_zdrowotna.py --self-test
python3 skills/jdg-kontrola/scripts/oblicz_terminy.py --self-test
python3 skills/jdg-samochod/scripts/korekta_vat.py --self-test
```

Walidator sprawdza m.in., czy frontmatter nie wyszedł poza standard i czy w treści nie pojawiła
się składnia działająca tylko w jednym narzędziu — czyli czy skille pozostają przenośne.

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
