#!/usr/bin/env python3
"""Wyliczenie ryczałtu od przychodów ewidencjonowanych — metodą narastającą.

PROJEKT EKSPERYMENTALNY. Skrypt nie jest narzędziem księgowym i nie stanowi porady
podatkowej. Autorzy nie ponoszą odpowiedzialności za skutki użycia. Wynik zweryfikuj
u księgowego lub doradcy podatkowego.

Model obliczeń:
  * przychód ujmowany memoriałowo (data powstania przychodu), w podziale na stawki,
  * składki ZUS i inne odliczenia ujmowane kasowo — w miesiącu faktycznej zapłaty,
  * odliczana jest połowa zapłaconej składki zdrowotnej,
  * odliczenia dzielone są między stawki proporcjonalnie do udziału przychodów
    narastająco od początku roku (art. 11 ust. 3 ustawy o ryczałcie),
  * nadwyżka odliczeń nierozliczona w danym miesiącu przechodzi na kolejne miesiące
    roku — wynika to wprost z liczenia narastającego,
  * kwota podatku zaokrąglana jest do pełnych złotych (art. 63 Ordynacji podatkowej),
  * do zapłaty za miesiąc = podatek narastająco − ryczałt należny za miesiące wcześniejsze.

Użycie:
    python3 oblicz_ryczalt.py --dane dane.json
    python3 oblicz_ryczalt.py --przyklad          # pokaż wzorcowy plik wejściowy
    python3 oblicz_ryczalt.py --self-test         # testy wewnętrzne
"""

from __future__ import annotations

import argparse
import json
import sys
from decimal import Decimal, ROUND_HALF_UP

GROSZ = Decimal("0.01")


def _d(value) -> Decimal:
    return Decimal(str(value))


def _zl(value: Decimal) -> Decimal:
    """Zaokrąglenie do pełnych złotych."""
    return value.quantize(Decimal("1"), rounding=ROUND_HALF_UP)


def _gr(value: Decimal) -> Decimal:
    return value.quantize(GROSZ, rounding=ROUND_HALF_UP)


def oblicz(dane: dict) -> dict:
    """Zwraca rozliczenie miesiąc po miesiącu oraz podsumowanie roczne."""
    miesiace = sorted(dane["miesiace"], key=lambda m: int(m["miesiac"]))

    przychod_narast: dict[str, Decimal] = {}
    odliczenia_narast = Decimal("0")
    podatek_poprzednio = Decimal("0")
    wiersze = []

    for wpis in miesiace:
        for stawka, kwota in wpis.get("przychody", {}).items():
            if _d(kwota) < 0:
                raise ValueError(f"Ujemny przychód dla stawki {stawka} w miesiącu {wpis['miesiac']}")
            przychod_narast[stawka] = przychod_narast.get(stawka, Decimal("0")) + _d(kwota)

        spoleczne = _d(wpis.get("skladki_spoleczne", 0))
        zdrowotna = _d(wpis.get("skladka_zdrowotna", 0))
        inne = _d(wpis.get("inne_odliczenia", 0))
        odliczenia_narast += spoleczne + zdrowotna / 2 + inne

        przychod_ogolem = sum(przychod_narast.values(), Decimal("0"))
        # Odliczenia nie mogą przekroczyć przychodu — nadwyżka przepada w danym roku.
        odliczenie_uzyte = min(odliczenia_narast, przychod_ogolem)

        podatek = Decimal("0")
        rozbicie = []
        for stawka in sorted(przychod_narast, key=lambda s: -float(s)):
            przychod_stawki = przychod_narast[stawka]
            if przychod_ogolem > 0:
                udzial = przychod_stawki / przychod_ogolem
            else:
                udzial = Decimal("0")
            odliczenie_stawki = odliczenie_uzyte * udzial
            podstawa = przychod_stawki - odliczenie_stawki
            if podstawa < 0:
                podstawa = Decimal("0")
            danina = podstawa * _d(stawka) / Decimal("100")
            podatek += danina
            rozbicie.append(
                {
                    "stawka_proc": str(stawka),
                    "przychod_narastajaco": _gr(przychod_stawki),
                    "odliczenie_narastajaco": _gr(odliczenie_stawki),
                    "podstawa_narastajaco": _gr(podstawa),
                    "podatek_narastajaco": _gr(danina),
                }
            )

        podatek_narast = _zl(podatek)
        do_zaplaty = podatek_narast - podatek_poprzednio
        if do_zaplaty < 0:
            do_zaplaty = Decimal("0")

        wiersze.append(
            {
                "miesiac": int(wpis["miesiac"]),
                "przychod_miesiaca": _gr(sum(_d(v) for v in wpis.get("przychody", {}).values())),
                "przychod_narastajaco": _gr(przychod_ogolem),
                "odliczenia_narastajaco": _gr(odliczenia_narast),
                "odliczenia_wykorzystane": _gr(odliczenie_uzyte),
                "odliczenia_nierozliczone": _gr(odliczenia_narast - odliczenie_uzyte),
                "podatek_narastajaco": podatek_narast,
                "do_zaplaty": do_zaplaty,
                "rozbicie": rozbicie,
            }
        )
        podatek_poprzednio = podatek_narast

    return {
        "rok": dane.get("rok"),
        "miesiace": wiersze,
        "podsumowanie": {
            "przychod_roczny": wiersze[-1]["przychod_narastajaco"] if wiersze else Decimal("0"),
            "podatek_roczny": wiersze[-1]["podatek_narastajaco"] if wiersze else Decimal("0"),
            "odliczenia_nierozliczone": wiersze[-1]["odliczenia_nierozliczone"] if wiersze else Decimal("0"),
        },
    }


def formatuj(wynik: dict) -> str:
    linie = []
    rok = wynik.get("rok") or "?"
    linie.append(f"Rozliczenie ryczałtu — rok {rok}")
    linie.append("")
    linie.append(f"{'M-c':>3}  {'Przychód m-ca':>14}  {'Przychód narast.':>17}  {'Odlicz. narast.':>16}  {'Podatek narast.':>16}  {'Do zapłaty':>11}")
    linie.append("-" * 90)
    for w in wynik["miesiace"]:
        linie.append(
            f"{w['miesiac']:>3}  {w['przychod_miesiaca']:>14}  {w['przychod_narastajaco']:>17}  "
            f"{w['odliczenia_wykorzystane']:>16}  {w['podatek_narastajaco']:>16}  {w['do_zaplaty']:>11}"
        )
    linie.append("")
    ostatni = wynik["miesiace"][-1] if wynik["miesiace"] else None
    if ostatni:
        linie.append(f"Rozbicie na stawki (narastająco, po miesiącu {ostatni['miesiac']}):")
        for r in ostatni["rozbicie"]:
            linie.append(
                f"  {r['stawka_proc']:>5}%  przychód {r['przychod_narastajaco']:>12}  "
                f"odliczenie {r['odliczenie_narastajaco']:>10}  podstawa {r['podstawa_narastajaco']:>12}  "
                f"podatek {r['podatek_narastajaco']:>11}"
            )
        if ostatni["odliczenia_nierozliczone"] > 0:
            linie.append("")
            linie.append(
                f"UWAGA: odliczenia niewykorzystane: {ostatni['odliczenia_nierozliczone']} zł "
                "— przechodzą na kolejne miesiące tego roku, ale nie na rok następny."
            )
    linie.append("")
    linie.append("⚠️  Wynik orientacyjny. Zweryfikuj u księgowego. Terminy i mikrorachunek — patrz SKILL.md.")
    return "\n".join(linie)


PRZYKLAD = {
    "rok": 2026,
    "miesiace": [
        {
            "miesiac": 1,
            "przychody": {"12": 18000, "8.5": 4000},
            "skladki_spoleczne": 1926.76,
            "skladka_zdrowotna": 498.35,
            "inne_odliczenia": 0,
        },
        {
            "miesiac": 2,
            "przychody": {"12": 18000},
            "skladki_spoleczne": 1926.76,
            "skladka_zdrowotna": 498.35,
        },
    ],
}


def _self_test() -> int:
    bledy = []

    # 1. Jedna stawka, bez odliczeń: 10 000 × 12% = 1 200
    w = oblicz({"miesiace": [{"miesiac": 1, "przychody": {"12": 10000}}]})
    if w["miesiace"][0]["do_zaplaty"] != Decimal("1200"):
        bledy.append(f"test 1: {w['miesiace'][0]['do_zaplaty']} != 1200")

    # 2. Odliczenie: (10 000 − 1 000 − 100) × 12% = 1 068
    w = oblicz(
        {
            "miesiace": [
                {
                    "miesiac": 1,
                    "przychody": {"12": 10000},
                    "skladki_spoleczne": 1000,
                    "skladka_zdrowotna": 200,
                }
            ]
        }
    )
    if w["miesiace"][0]["do_zaplaty"] != Decimal("1068"):
        bledy.append(f"test 2: {w['miesiace'][0]['do_zaplaty']} != 1068")

    # 3. Dwie stawki, odliczenie dzielone proporcjonalnie.
    #    Przychód 8 000 @12% + 2 000 @8,5%; odliczenie 1 000.
    #    12%: (8000 − 800) × 12% = 864; 8,5%: (2000 − 200) × 8,5% = 153; razem 1 017.
    w = oblicz(
        {
            "miesiace": [
                {
                    "miesiac": 1,
                    "przychody": {"12": 8000, "8.5": 2000},
                    "skladki_spoleczne": 1000,
                }
            ]
        }
    )
    if w["miesiace"][0]["do_zaplaty"] != Decimal("1017"):
        bledy.append(f"test 3: {w['miesiace'][0]['do_zaplaty']} != 1017")

    # 4. Narastająco: miesiąc bez przychodu nie generuje ujemnej wpłaty,
    #    a nadwyżka odliczeń obniża podatek w kolejnym miesiącu.
    w = oblicz(
        {
            "miesiace": [
                {"miesiac": 1, "przychody": {"12": 0}, "skladki_spoleczne": 1000},
                {"miesiac": 2, "przychody": {"12": 10000}},
            ]
        }
    )
    if w["miesiace"][0]["do_zaplaty"] != Decimal("0"):
        bledy.append(f"test 4a: {w['miesiace'][0]['do_zaplaty']} != 0")
    if w["miesiace"][1]["do_zaplaty"] != Decimal("1080"):
        bledy.append(f"test 4b: {w['miesiace'][1]['do_zaplaty']} != 1080")

    # 5. Odliczenie większe niż przychód nie daje ujemnego podatku.
    w = oblicz({"miesiace": [{"miesiac": 1, "przychody": {"12": 500}, "skladki_spoleczne": 2000}]})
    if w["miesiace"][0]["do_zaplaty"] != Decimal("0"):
        bledy.append(f"test 5: {w['miesiace'][0]['do_zaplaty']} != 0")
    if w["miesiace"][0]["odliczenia_nierozliczone"] != Decimal("1500.00"):
        bledy.append(f"test 5b: {w['miesiace'][0]['odliczenia_nierozliczone']} != 1500")

    for b in bledy:
        print("FAIL:", b)
    if not bledy:
        print("OK — wszystkie testy przeszły.")
    return 1 if bledy else 0


def main() -> int:
    p = argparse.ArgumentParser(description="Wyliczenie ryczałtu od przychodów ewidencjonowanych.")
    p.add_argument("--dane", help="ścieżka do pliku JSON z danymi")
    p.add_argument("--json", action="store_true", help="wypisz wynik jako JSON")
    p.add_argument("--przyklad", action="store_true", help="wypisz wzorcowy plik wejściowy")
    p.add_argument("--self-test", action="store_true", help="uruchom testy wewnętrzne")
    args = p.parse_args()

    if args.self_test:
        return _self_test()
    if args.przyklad:
        print(json.dumps(PRZYKLAD, indent=2, ensure_ascii=False))
        return 0
    if not args.dane:
        p.print_help()
        return 2

    with open(args.dane, encoding="utf-8") as fh:
        dane = json.load(fh)

    wynik = oblicz(dane)
    if args.json:
        print(json.dumps(wynik, indent=2, ensure_ascii=False, default=str))
    else:
        print(formatuj(wynik))
    return 0


if __name__ == "__main__":
    sys.exit(main())
