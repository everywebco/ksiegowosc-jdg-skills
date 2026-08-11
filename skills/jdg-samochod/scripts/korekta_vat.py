#!/usr/bin/env python3
"""Korekta VAT naliczonego od samochodu przy sprzedaży albo zmianie przeznaczenia (art. 90b).

PROJEKT EKSPERYMENTALNY. Nie stanowi porady podatkowej ani prawnej. Autorzy nie ponoszą
odpowiedzialności za skutki użycia. Wynik zweryfikuj u księgowego lub doradcy podatkowego
przed wykazaniem korekty w JPK_V7.

Model (art. 90b ustawy o VAT):
  * okres korekty biegnie od miesiąca, w którym pojazd nabyto, zaimportowano albo oddano
    do używania, i wynosi 60 miesięcy; dla pojazdu o wartości początkowej nieprzekraczającej
    progu ustawowego — 12 miesięcy (art. 90b ust. 6),
  * odliczono 50% i pojazd zaczyna służyć wyłącznie działalności ALBO zostaje sprzedany
    (sprzedaż opodatkowaną art. 90b ust. 2 zrównuje ze zmianą przeznaczenia) -> korekta
    IN PLUS, czyli odzyskujesz część nieodliczonej połowy,
  * odliczono 100% i pojazd przechodzi na użytek mieszany -> korekta IN MINUS,
  * kwota korekty = 50% VAT z faktury nabycia * pozostały okres korekty / okres korekty,
    wykazywana w rozliczeniu za okres, w którym nastąpiła zmiana.

Czego skrypt NIE robi:
  * nie ocenia, czy pojazd w ogóle podlega limitowi 50% (art. 86a),
  * nie modeluje rat leasingowych — korekta dotyczy pojazdów nabytych, nie usług leasingu,
  * nie rozstrzyga, czy sprzedaż jest opodatkowana,
  * nie liczy podatku dochodowego od sprzedaży (ryczałt 3% — patrz SKILL.md).

Sposób liczenia miesiąca zmiany bywa przyjmowany różnie, dlatego wynik podawany jest
w dwóch wariantach: podstawowym (miesiąc zmiany zalicza się do okresu pozostałego)
i ostrożnym (miesiąc zmiany zalicza się do okresu wykorzystanego).

Użycie:
    python3 korekta_vat.py --nabycie 2024-03 --zmiana 2026-08 --vat-z-faktury 23000 --odliczono 50
    python3 korekta_vat.py --nabycie 2026-01 --zmiana 2026-05 --vat-z-faktury 2760 \
        --odliczono 50 --wartosc-poczatkowa 12000
    python3 korekta_vat.py --self-test
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from decimal import Decimal, ROUND_HALF_UP

# Próg wartości początkowej decydujący o długości okresu korekty (art. 90b ust. 6).
# Próg ustawowy, niewaloryzowany.
# ŹRÓDŁO PRAWDY: skills/jdg-parametry/references/parametry-<rok>.md, sekcja o samochodzie.
PROG_WARTOSCI = Decimal("15000")

OKRES_DLUGI = 60
OKRES_KROTKI = 12

# Część VAT z faktury nabycia, o którą toczy się korekta: druga połowa kwoty podatku.
UDZIAL_KOREKTY = Decimal("0.5")

WZORZEC_MIESIACA = re.compile(r"^(\d{4})-(\d{2})$")


def _miesiac(tekst: str) -> tuple[int, int]:
    """Zamienia 'RRRR-MM' na (rok, miesiąc)."""
    m = WZORZEC_MIESIACA.match(tekst.strip())
    if not m:
        raise ValueError(f"Miesiąc podaj w formacie RRRR-MM, otrzymano: {tekst!r}")
    rok, miesiac = int(m.group(1)), int(m.group(2))
    if not 1 <= miesiac <= 12:
        raise ValueError(f"Nieprawidłowy miesiąc: {tekst!r}")
    return rok, miesiac


def okres_korekty(wartosc_poczatkowa: Decimal | None) -> int:
    """60 miesięcy, a dla pojazdu o wartości początkowej do progu ustawowego — 12."""
    if wartosc_poczatkowa is None:
        return OKRES_DLUGI
    if wartosc_poczatkowa < 0:
        raise ValueError("Wartość początkowa nie może być ujemna.")
    return OKRES_KROTKI if wartosc_poczatkowa <= PROG_WARTOSCI else OKRES_DLUGI


def miesiace_uplynele(nabycie: tuple[int, int], zmiana: tuple[int, int]) -> int:
    """Pełne miesiące od miesiąca nabycia do miesiąca poprzedzającego miesiąc zmiany."""
    roznica = (zmiana[0] - nabycie[0]) * 12 + (zmiana[1] - nabycie[1])
    if roznica < 0:
        raise ValueError("Miesiąc zmiany nie może być wcześniejszy niż miesiąc nabycia.")
    return roznica


def _zaokraglij(kwota: Decimal) -> Decimal:
    return kwota.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def korekta(
    nabycie: tuple[int, int],
    zmiana: tuple[int, int],
    vat_z_faktury: Decimal,
    odliczono_procent: int,
    wartosc_poczatkowa: Decimal | None = None,
) -> dict:
    """Kwota korekty VAT wraz z wariantem ostrożnym i danymi pośrednimi."""
    if vat_z_faktury < 0:
        raise ValueError("Kwota VAT z faktury nie może być ujemna.")
    if odliczono_procent not in (50, 100):
        raise ValueError("Odliczenie przy nabyciu wynosi 50% albo 100%.")

    okres = okres_korekty(wartosc_poczatkowa)
    uplynelo = miesiace_uplynele(nabycie, zmiana)
    pozostalo = max(okres - uplynelo, 0)
    pozostalo_ostroznie = max(pozostalo - 1, 0)

    baza = vat_z_faktury * UDZIAL_KOREKTY
    kwota = _zaokraglij(baza * pozostalo / okres)
    kwota_ostroznie = _zaokraglij(baza * pozostalo_ostroznie / okres)

    # 50% przy nabyciu -> odzyskujesz drugą połowę; 100% -> zwracasz połowę odliczenia.
    kierunek = "in plus" if odliczono_procent == 50 else "in minus"
    znak = 1 if odliczono_procent == 50 else -1

    return {
        "nabycie": f"{nabycie[0]:04d}-{nabycie[1]:02d}",
        "zmiana": f"{zmiana[0]:04d}-{zmiana[1]:02d}",
        "vat_z_faktury": str(_zaokraglij(vat_z_faktury)),
        "odliczono_procent": odliczono_procent,
        "okres_korekty_miesiecy": okres,
        "miesiecy_uplynelo": uplynelo,
        "miesiecy_pozostalo": pozostalo,
        "miesiecy_pozostalo_ostroznie": pozostalo_ostroznie,
        "podstawa_korekty": str(_zaokraglij(baza)),
        "kierunek": kierunek,
        "kwota_korekty": str(kwota),
        "kwota_korekty_ostroznie": str(kwota_ostroznie),
        "kwota_w_pelnych_zlotych": str(kwota.quantize(Decimal("1"), rounding=ROUND_HALF_UP)),
        "znak": znak,
        "po_okresie_korekty": pozostalo == 0,
    }


def formatuj(w: dict) -> str:
    L = [
        f"Miesiąc nabycia:            {w['nabycie']}",
        f"Miesiąc zmiany / sprzedaży: {w['zmiana']}",
        f"VAT z faktury nabycia:      {w['vat_z_faktury']} zł (odliczono {w['odliczono_procent']}%)",
        f"Okres korekty:              {w['okres_korekty_miesiecy']} miesięcy",
        f"Upłynęło / pozostało:       {w['miesiecy_uplynelo']} / {w['miesiecy_pozostalo']} miesięcy",
        f"Podstawa korekty:           {w['podstawa_korekty']} zł (50% VAT z faktury)",
        "",
    ]
    if w["po_okresie_korekty"]:
        L.append("Okres korekty już upłynął — korekta nie przysługuje i nie jest wymagana (0,00 zł).")
    else:
        L.append(f"Korekta {w['kierunek']}:          {w['kwota_korekty']} zł")
        L.append(f"  w pełnych złotych:        {w['kwota_w_pelnych_zlotych']} zł")
        L.append(
            f"  wariant ostrożny:         {w['kwota_korekty_ostroznie']} zł "
            f"({w['miesiecy_pozostalo_ostroznie']} mies.)"
        )
    L += [
        "",
        "⚠️  Wynik orientacyjny. Skrypt nie ocenia, czy pojazd podlega limitowi 50% (art. 86a),",
        "    czy sprzedaż jest opodatkowana ani czy korekta w ogóle przysługuje. Wariant ostrożny",
        "    zakłada, że miesiąc zmiany zalicza się do okresu wykorzystanego — przepis nie",
        "    rozstrzyga tego jednoznacznie. Korektę wykazujesz w JPK_V7 za okres zmiany.",
    ]
    return "\n".join(L)


def _self_test() -> int:
    b = []

    def sprawdz(opis, otrzymano, oczekiwano):
        if str(otrzymano) != str(oczekiwano):
            b.append(f"{opis}: {otrzymano} != {oczekiwano}")

    # Okres korekty: 12 miesięcy do progu włącznie, 60 powyżej progu.
    sprawdz("okres dla 12 000 zł", okres_korekty(Decimal("12000")), OKRES_KROTKI)
    sprawdz("okres dla progu", okres_korekty(PROG_WARTOSCI), OKRES_KROTKI)
    sprawdz("okres dla 15 000,01 zł", okres_korekty(Decimal("15000.01")), OKRES_DLUGI)
    sprawdz("okres bez podanej wartości", okres_korekty(None), OKRES_DLUGI)

    # Miesiące: od 2024-03 do 2026-08 to 2*12 + (8-3) = 29 pełnych miesięcy.
    sprawdz("upłynęło 2024-03 -> 2026-08", miesiace_uplynele((2024, 3), (2026, 8)), 29)
    # Zmiana w miesiącu nabycia — nie upłynął żaden pełny miesiąc.
    sprawdz("upłynęło w miesiącu nabycia", miesiace_uplynele((2026, 2), (2026, 2)), 0)

    # Sprzedaż auta odliczonego w 50%: VAT 23 000 zł, podstawa 11 500 zł,
    # pozostało 60 - 29 = 31 miesięcy -> 11 500 * 31/60 = 5 941,666... -> 5 941,67 zł in plus.
    w = korekta((2024, 3), (2026, 8), Decimal("23000"), 50)
    sprawdz("korekta sprzedaż 50%", w["kwota_korekty"], "5941.67")
    sprawdz("kierunek sprzedaż 50%", w["kierunek"], "in plus")
    sprawdz("pełne złote", w["kwota_w_pelnych_zlotych"], "5942")
    # Wariant ostrożny: 30 miesięcy -> 11 500 * 30/60 = 5 750,00 zł.
    sprawdz("wariant ostrożny", w["kwota_korekty_ostroznie"], "5750.00")

    # Pojazd tani (12 000 zł) — okres 12 miesięcy. VAT 2 760 zł, podstawa 1 380 zł,
    # nabycie 2026-01, sprzedaż 2026-05: upłynęły 4 miesiące, pozostało 8 -> 1 380 * 8/12 = 920,00.
    w = korekta((2026, 1), (2026, 5), Decimal("2760"), 50, Decimal("12000"))
    sprawdz("okres krótki — kwota", w["kwota_korekty"], "920.00")
    sprawdz("okres krótki — długość", w["okres_korekty_miesiecy"], 12)

    # Odliczono 100% (VAT-26), po roku przejście na użytek mieszany: VAT 46 000 zł,
    # podstawa 23 000 zł, upłynęło 12 miesięcy, pozostało 48 -> 23 000 * 48/60 = 18 400,00 in minus.
    w = korekta((2025, 6), (2026, 6), Decimal("46000"), 100)
    sprawdz("korekta 100% -> mieszany", w["kwota_korekty"], "18400.00")
    sprawdz("kierunek 100%", w["kierunek"], "in minus")
    sprawdz("znak 100%", w["znak"], -1)

    # Zmiana w miesiącu nabycia — pozostaje pełny okres, korekta równa całej podstawie:
    # 10 000 * 50% = 5 000, 60/60 -> 5 000,00 zł.
    w = korekta((2026, 2), (2026, 2), Decimal("10000"), 50)
    sprawdz("zmiana w miesiącu nabycia", w["kwota_korekty"], "5000.00")

    # Po upływie okresu korekty (72 miesiące > 60) korekta nie przysługuje.
    w = korekta((2020, 1), (2026, 1), Decimal("23000"), 50)
    sprawdz("po okresie korekty", w["kwota_korekty"], "0.00")
    sprawdz("flaga po okresie", w["po_okresie_korekty"], True)

    # Sprzedaż dokładnie w ostatnim miesiącu okresu (60. miesiąc): pozostał 1 miesiąc,
    # 11 500 * 1/60 = 191,666... -> 191,67 zł.
    w = korekta((2021, 1), (2025, 12), Decimal("23000"), 50)
    sprawdz("ostatni miesiąc okresu", w["kwota_korekty"], "191.67")

    # Zmiana przed nabyciem — błąd danych wejściowych.
    try:
        korekta((2026, 5), (2026, 4), Decimal("10000"), 50)
        b.append("zmiana przed nabyciem nie zgłosiła błędu")
    except ValueError:
        pass

    # Odliczenie inne niż 50% / 100% — błąd danych wejściowych.
    try:
        korekta((2026, 1), (2026, 2), Decimal("10000"), 75)
        b.append("odliczenie 75% nie zgłosiło błędu")
    except ValueError:
        pass

    for x in b:
        print("FAIL:", x)
    if not b:
        print("OK — wszystkie testy przeszły.")
    return 1 if b else 0


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Korekta VAT od samochodu przy sprzedaży lub zmianie przeznaczenia (art. 90b)."
    )
    ap.add_argument("--nabycie", help="miesiąc nabycia lub oddania do używania (RRRR-MM)")
    ap.add_argument("--zmiana", help="miesiąc sprzedaży albo zmiany przeznaczenia (RRRR-MM)")
    ap.add_argument("--vat-z-faktury", help="pełna kwota VAT z faktury nabycia, w złotych")
    ap.add_argument(
        "--odliczono", type=int, choices=(50, 100), help="ile procent VAT odliczono przy nabyciu"
    )
    ap.add_argument(
        "--wartosc-poczatkowa",
        help="wartość początkowa pojazdu (decyduje o okresie 12 albo 60 miesięcy)",
    )
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()

    if a.self_test:
        return _self_test()

    if not (a.nabycie and a.zmiana and a.vat_z_faktury and a.odliczono):
        ap.print_help()
        return 2

    try:
        wynik = korekta(
            _miesiac(a.nabycie),
            _miesiac(a.zmiana),
            Decimal(a.vat_z_faktury.replace(",", ".").replace(" ", "")),
            a.odliczono,
            Decimal(a.wartosc_poczatkowa.replace(",", ".").replace(" ", ""))
            if a.wartosc_poczatkowa
            else None,
        )
    except ValueError as e:
        print(f"Błąd danych wejściowych: {e}")
        return 2

    print(json.dumps(wynik, indent=2, ensure_ascii=False) if a.json else formatuj(wynik))
    if not a.json and not a.wartosc_poczatkowa:
        print(
            "\n    Nie podano wartości początkowej — przyjęto okres 60 miesięcy. Dla pojazdu\n"
            "    o wartości do progu ustawowego okres korekty wynosi 12 miesięcy."
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
