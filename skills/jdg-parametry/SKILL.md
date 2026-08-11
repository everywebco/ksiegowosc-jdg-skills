---
name: jdg-parametry
description: Aktualne kwoty, limity i progi dla JDG w Polsce — limit ryczałtu, progi i kwoty składki zdrowotnej, składki ZUS (duży, preferencyjny, Mały ZUS Plus), minimalne i przeciętne wynagrodzenie, limit zwolnienia z VAT, limit kasy fiskalnej, terminy KSeF. Użyj zawsze, gdy w odpowiedzi ma paść konkretna kwota, próg lub limit — także wtedy, gdy kwoty potrzebuje inny skill z tego zestawu. Wywołuj przy pytaniach typu "ile wynosi", "jaki jest limit", "jaki próg", "ile zapłacę ZUS".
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

# Parametry podatkowo-składkowe JDG

> ⚠️ **Projekt eksperymentalny.** To nie jest porada podatkowa ani prawna. Autorzy nie ponoszą
> żadnej odpowiedzialności za skutki użycia tych treści. Każdą kwotę weryfikuj u źródła
> i konsultuj z księgowym lub doradcą podatkowym.

Ten skill jest **jedynym miejscem w zestawie, gdzie trzymamy liczby**. Pozostałe skille opisują
zasady i procedury, a po konkretne kwoty odsyłają tutaj. Dzięki temu coroczna aktualizacja to
edycja jednego pliku.

## Jak używać

1. Ustal, którego **roku podatkowego** dotyczy pytanie. Nie zakładaj, że to rok bieżący —
   rozliczenie roczne i wielu decyzji dotyczy roku poprzedniego.
2. Wczytaj `references/parametry-<rok>.md`.
3. Jeśli pliku dla danego roku **nie ma** — powiedz to wprost i nie zgaduj kwot. Zaproponuj
   weryfikację u źródła (lista w `references/zrodla.md`) i ewentualne dopisanie pliku.
4. Podając kwotę, **zawsze** podaj rok, którego dotyczy, i dopisz, że wymaga weryfikacji.

## Reguły, których nie wolno łamać

- **Nigdy nie podawaj kwoty z pamięci modelu.** Jeśli nie ma jej w pliku parametrów — powiedz,
  że jej nie masz.
- **Nie ekstrapoluj między latami.** Waloryzacja kwot nie jest liniowa i zależy od odrębnych
  wskaźników (przeciętne wynagrodzenie, minimalne wynagrodzenie, kurs euro z 1 października).
- **Odróżniaj kwoty prognozowane od ogłoszonych.** Część parametrów (np. podstawa składki
  zdrowotnej) jest znana dopiero w styczniu danego roku.
- Wartości w plikach parametrów pochodzą ze źródeł wtórnych i **części z nich nie da się
  zweryfikować bez zajrzenia do Dziennika Ustaw / komunikatów GUS, ZUS i MF**. Traktuj je jako
  punkt wyjścia do sprawdzenia, nie jako pewnik.

## Pliki

| Plik | Zawartość |
| --- | --- |
| `references/parametry-2026.md` | Komplet parametrów na 2026 r. |
| `references/zrodla.md` | Oficjalne źródła + procedura corocznej aktualizacji |

## Aktualizacja na nowy rok

Krótko: skopiuj `parametry-<poprzedni>.md`, przejdź listę pozycji, każdą potwierdź w źródle
z `references/zrodla.md`, oznacz datę weryfikacji. Pełna procedura i checklista — patrz
`KONTYNUACJA.md` w katalogu głównym repozytorium.
