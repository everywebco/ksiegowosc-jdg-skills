# Zasady kontynuacji projektu

Dokument dla każdego — człowieka i agenta — kto dopisuje albo poprawia treści w tym
repozytorium. Przeczytaj przed pierwszą zmianą.

---

## 1. Po co ten projekt istnieje

Umożliwić osobie prowadzącej JDG **samodzielne, świadome ogarnięcie własnej księgowości** —
albo przynajmniej rozmowę z księgowym na równym poziomie. Nie zastąpić księgowego i nie udawać
doradcy podatkowego.

Z tego wynika trzy rzeczy:

- **Uczymy procedury, nie podajemy wyniku.** Użytkownik ma zrozumieć mechanizm, żeby wychwycił
  błąd modelu.
- **Sygnalizujemy niepewność.** Kwestia sporna opisana jako pewna jest gorsza niż brak treści.
- **Odsyłamy do źródła.** Każda istotna teza powinna dać się sprawdzić w ustawie albo
  u instytucji.

## 2. Granice zakresu

**W zakresie:** JDG jednoosobowa, ryczałt ewidencjonowany i obowiązki, które się z nim splatają
(ZUS, VAT, KSeF, ewidencje, rozliczenie roczne).

**Poza zakresem obecnej wersji:** skala podatkowa, podatek liniowy, karta podatkowa, spółki,
księgi rachunkowe, zatrudnianie, IP Box, ceny transferowe, akcyza, cła.

Skill, który trafia poza zakres, ma **powiedzieć to wprost**. Nie dopisujemy „przy okazji" treści
o skali podatkowej do skilla o ryczałcie — od tego są osobne skille w roadmapie.

## 3. Struktura repozytorium

```
.claude-plugin/marketplace.json     katalog marketplace (jeden wpis na plugin)
plugins/
  jdg-ryczalt/
    .claude-plugin/plugin.json      manifest pluginu
    skills/
      <nazwa-skilla>/
        SKILL.md                    treść główna (frontmatter + instrukcje)
        references/*.md             materiał doczytywany na żądanie
        scripts/*.py                skrypty liczące
README.md                           opis, instalacja, zastrzeżenie
KONTYNUACJA.md                      ten plik
CLAUDE.md                           skrót zasad dla agentów pracujących w repo
LICENSE
```

Nowy plugin (np. `jdg-skala`) dodajesz jako **katalog w `plugins/` + wpis w
`marketplace.json`**. Nie mieszaj form opodatkowania w jednym pluginie.

## 4. Konwencje pisania skilli

### Frontmatter

```yaml
---
name: jdg-cos-tam                 # kebab-case, prefiks jdg-, zgodny z nazwą katalogu
description: >                    # po polsku, 1-3 zdania
  Co skill obejmuje (konkretne pojęcia, nazwy formularzy, kwoty progowe jako słowa)
  + kiedy go użyć, z frazami, jakimi realnie pyta użytkownik.
---
```

Opis jest **jedynym sygnałem**, po którym model decyduje, czy sięgnąć po skill. Wypakuj w niego
słowa kluczowe: nazwy formularzy (PIT-28, VAT-R, DRA, ZUS ZUA, VAT-9M), pojęcia (ewidencja
przychodów, składka zdrowotna, mikrorachunek) i naturalne pytania („ile ZUS", „do kiedy PIT-28").

### Treść

- **Język polski**, terminologia ustawowa. Angielskich kalek unikamy.
- **SKILL.md do ~200 linii.** Dłuższe partie idą do `references/` i są doczytywane wtedy, gdy są
  potrzebne. SKILL.md ma powiedzieć, **kiedy** sięgnąć po plik referencyjny.
- **Blok zastrzeżenia** na początku każdego SKILL.md — dokładnie w tej formie:

  ```markdown
  > ⚠️ **Projekt eksperymentalny.** To nie jest porada podatkowa ani prawna. Autorzy nie ponoszą
  > żadnej odpowiedzialności za skutki użycia. Weryfikuj u księgowego lub doradcy podatkowego.
  ```

  Powtórzenie w każdym pliku jest celowe: model czyta skill, nie README.
- **Sekcja „Częste błędy"** na końcu — z realnych pomyłek, nie z wyobraźni.
- Odwołania do innych skilli w backtickach: „patrz `jdg-zus`".
- Tabele nad wyliczeniami tam, gdzie porównujesz warianty.

### Zasada jednego źródła kwot

**Żadnych kwot, limitów ani progów poza `jdg-parametry`.** W pozostałych skillach piszesz
„kwoty — `jdg-parametry`". Wyjątki, dopuszczalne bo są elementem konstrukcji przepisu, a nie
kwotą waloryzowaną:

- stawki procentowe ryczałtu (12%, 8,5%…),
- stopy składek ZUS (19,52%, 8%, 2,45%, 1,67%, 9%),
- progi ustawowe niepodlegające waloryzacji (60 000 / 300 000 zł dla składki zdrowotnej,
  15 000 zł dla białej listy i MPP, 100 000 zł dla najmu) — ale i one trafiają dodatkowo
  do `jdg-parametry`,
- terminy (20., 25., 30 kwietnia, 20 maja).

Wartości waloryzowane rocznie — minimalne i przeciętne wynagrodzenie, podstawy ZUS, limity
w EUR, limit VAT — **wyłącznie** w `jdg-parametry`.

### Oznaczanie niepewności

Trzy poziomy, stosuj konsekwentnie:

| Sytuacja | Jak pisać |
| --- | --- |
| Reguła jednoznaczna | zwykłe zdanie twierdzące + wskazanie przepisu |
| Rozbieżne interpretacje | „**silnie sporne**" + argumenty obu stron + rekomendacja interpretacji indywidualnej |
| Nie udało się potwierdzić | blok `> ⚠️ **Do zweryfikowania:**` z opisem, czego nie wiemy i gdzie sprawdzić |

Nigdy nie „domykaj" wątpliwości, żeby odpowiedź brzmiała lepiej.

### Skrypty

- Python 3, **bez zależności zewnętrznych**, `Decimal` do pieniędzy (nigdy `float`).
- Obowiązkowe `--self-test` z testami odtwarzającymi ręczne wyliczenia; każdy test opisany
  komentarzem z arytmetyką.
- Docstring modułu zaczyna się od zastrzeżenia „PROJEKT EKSPERYMENTALNY".
- Skrypt drukuje ostrzeżenie o orientacyjnym charakterze wyniku.
- Parametry roczne w skrypcie (jeśli muszą tam być) opatrz komentarzem
  `ŹRÓDŁO PRAWDY: skills/jdg-parametry/...` i trzymaj zsynchronizowane.

## 5. Coroczna aktualizacja — checklista na styczeń

Pełna procedura z kolejnością zależności:
`plugins/jdg-ryczalt/skills/jdg-parametry/references/zrodla.md`.

Skrót:

1. Skopiuj `parametry-<poprzedni-rok>.md` → `parametry-<nowy-rok>.md`.
2. Zaktualizuj po kolei: kurs EUR z 1 października → limity ryczałtu; minimalne wynagrodzenie →
   ZUS preferencyjny; prognozowane przeciętne → duży ZUS; przeciętne w sektorze przedsiębiorstw
   z IV kwartału (komunikat GUS, ok. 20 stycznia) → składka zdrowotna.
3. Przejrzyj art. 12 ustawy o ryczałcie pod kątem zmian w stawkach.
4. Sprawdź limity VAT, limit kasy fiskalnej, harmonogram KSeF.
5. Zsynchronizuj `PRZECIETNE_WYNAGRODZENIE` w `skladka_zdrowotna.py`.
6. Uruchom oba `--self-test`.
7. W nagłówku pliku parametrów wpisz datę weryfikacji i **wymień pozycje, których nie udało się
   potwierdzić w źródle pierwotnym**.
8. Przejrzyj skille pod kątem tez, które zmiana przepisów unieważniła.
9. Podbij `version` w `plugin.json` i w `marketplace.json` (MINOR przy nowym roku, PATCH przy
   poprawkach).

Stare pliki parametrów **zostawiamy** — są potrzebne do rozliczeń i korekt za lata poprzednie.

## 6. Proces zmian

1. Gałąź od domyślnej, nazwa opisowa.
2. Jedna zmiana tematyczna na commit; komunikaty po polsku, w trybie rozkazującym
   („dodaj skill…", „zaktualizuj parametry na 2027").
3. Przed pushem: `--self-test` obu skryptów + sprawdzenie, czy `marketplace.json`
   i `plugin.json` parsują się jako JSON.
4. W opisie PR podaj **źródła** dla każdej tezy merytorycznej (link do ISAP, interpretacji,
   komunikatu).

### Czego nie wolno commitować

- Danych osobowych, NIP-ów, numerów kont, faktur, danych klientów — także w przykładach.
  Przykłady mają być syntetyczne.
- Treści przepisów kopiowanych hurtem — odsyłamy do ISAP zamiast przechowywać kopie.
- Kwot bez podanego roku.
- Zapewnień typu „gwarantuje zgodność z przepisami".

## 7. Roadmapa

Kolejność odzwierciedla użyteczność, nie trudność.

**Blisko:**
- uzupełnienie `jdg-parametry` o kolejne lata i weryfikacja obecnych danych w źródłach
  pierwotnych,
- skill o kontroli i czynnościach sprawdzających (co robić, gdy przychodzi wezwanie z US),
- rozbudowa `references/` przy `jdg-ryczalt-stawka` o zestawienie interpretacji indywidualnych
  dla usług IT.

**Dalej:**
- osobny plugin `jdg-skala-liniowy` (skala podatkowa i podatek liniowy, KPiR, koszty,
  amortyzacja, IP Box),
- skill porównujący formy opodatkowania z rzetelnym rachunkiem łącznego obciążenia,
- zatrudnianie (umowa o pracę, zlecenie, B2B, PIT-4R, PIT-11, PPK),
- samochód w firmie, leasing, delegacje,
- rozliczenia z zagranicą szerzej: OSS, eksport usług, certyfikaty rezydencji, podatek
  u źródła.

**Świadomie odrzucone:**
- generowanie gotowych deklaracji i plików JPK — zbyt duże ryzyko przy zerowej kontroli
  jakości,
- integracje z e-Urzędem Skarbowym, ZUS PUE i KSeF wykonujące operacje w imieniu użytkownika,
- automatyczne „doradztwo" typu „przejdź na X, zaoszczędzisz Y" bez pełnej znajomości sytuacji
  podatnika.

## 8. Kryterium jakości

Zanim uznasz zmianę za gotową, sprawdź, czy skill przechodzi taki test:

> Osoba prowadząca JDG czyta odpowiedź modelu opartą na tym skillu i po niej **wie, co ma
> zrobić, do kiedy, i czego nie jest pewna**. Nie musi wierzyć modelowi na słowo, bo wie, gdzie
> to sprawdzić.

Jeżeli odpowiedź brzmi pewnie tam, gdzie prawo pewne nie jest — skill jest zły, choćby był
ładnie napisany.
