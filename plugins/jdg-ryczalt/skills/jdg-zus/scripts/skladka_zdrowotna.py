#!/usr/bin/env python3
"""Składka zdrowotna ryczałtowca — wyliczenie miesięczne i rozliczenie roczne.

PROJEKT EKSPERYMENTALNY. Nie stanowi porady podatkowej ani składkowej. Autorzy nie ponoszą
odpowiedzialności za skutki użycia. Wynik zweryfikuj u księgowego lub w ZUS.

Model:
  * podstawę wymiaru wyznacza próg przychodu narastająco od początku roku,
    pomniejszonego o zapłacone składki na ubezpieczenia społeczne,
  * progi: do 60 000 zł -> 60% przeciętnego wynagrodzenia,
           60 000-300 000 zł -> 100%,
           powyżej 300 000 zł -> 180%,
  * stopa składki: 9%,
  * wariant "uproszczony": przez cały rok podstawa wg przychodu z roku POPRZEDNIEGO,
    a różnica wyrównywana w rozliczeniu rocznym,
  * rozliczenie roczne: składka należna = 9% x podstawa wg progu dla przychodu ROCZNEGO
    x liczba miesięcy podlegania; różnica wobec wpłaconych = dopłata lub nadpłata.

Kwoty przeciętnego wynagrodzenia trzymaj zsynchronizowane ze skillem `jdg-parametry`.

Użycie:
    python3 skladka_zdrowotna.py --rok 2026 --przychody 20000 25000 30000
    python3 skladka_zdrowotna.py --dane dane.json
    python3 skladka_zdrowotna.py --self-test
"""

from __future__ import annotations

import argparse
import json
import sys
from decimal import Decimal, ROUND_HALF_UP

STOPA = Decimal("0.09")
PROG_1 = Decimal("60000")
PROG_2 = Decimal("300000")

# Przeciętne miesięczne wynagrodzenie w sektorze przedsiębiorstw w IV kwartale roku
# poprzedniego, włącznie z wypłatami z zysku (komunikat GUS).
# ŹRÓDŁO PRAWDY: skills/jdg-parametry/references/parametry-<rok>.md
PRZECIETNE_WYNAGRODZENIE = {
    2026: Decimal("9228.64"),
}


def _d(v) -> Decimal:
    return Decimal(str(v))


def _gr(v: Decimal) -> Decimal:
    return v.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def wspolczynnik(przychod: Decimal) -> Decimal:
    if przychod <= PROG_1:
        return Decimal("0.60")
    if przychod <= PROG_2:
        return Decimal("1.00")
    return Decimal("1.80")


def podstawa_i_skladka(przychod: Decimal, przecietne: Decimal) -> tuple[Decimal, Decimal]:
    podstawa = _gr(przecietne * wspolczynnik(przychod))
    return podstawa, _gr(podstawa * STOPA)


def oblicz(dane: dict) -> dict:
    rok = int(dane["rok"])
    przecietne = _d(dane.get("przecietne_wynagrodzenie") or PRZECIETNE_WYNAGRODZENIE.get(rok, 0))
    if przecietne <= 0:
        raise ValueError(
            f"Brak przeciętnego wynagrodzenia dla roku {rok}. "
            "Podaj je w polu 'przecietne_wynagrodzenie' — patrz skill jdg-parametry."
        )

    przychody = [_d(x) for x in dane["przychody"]]
    spoleczne = [_d(x) for x in dane.get("skladki_spoleczne", [])]
    spoleczne += [Decimal("0")] * (len(przychody) - len(spoleczne))
    uproszczona = dane.get("uproszczona_wg_roku_poprzedniego")

    wiersze = []
    narast_przychod = Decimal("0")
    narast_spoleczne = Decimal("0")
    suma_wplat = Decimal("0")

    for i, przychod in enumerate(przychody, start=1):
        narast_przychod += przychod
        narast_spoleczne += spoleczne[i - 1]
        baza = narast_przychod - narast_spoleczne
        if baza < 0:
            baza = Decimal("0")

        if uproszczona is not None:
            baza_progu = _d(uproszczona)
            tryb = "uproszczona (przychód roku poprzedniego)"
        else:
            baza_progu = baza
            tryb = "bieżąca (przychód narastająco)"

        podstawa, skladka = podstawa_i_skladka(baza_progu, przecietne)
        suma_wplat += skladka
        wiersze.append(
            {
                "miesiac": i,
                "przychod_miesiaca": _gr(przychod),
                "przychod_narastajaco": _gr(narast_przychod),
                "baza_progu": _gr(baza_progu),
                "wspolczynnik": str(wspolczynnik(baza_progu)),
                "podstawa": podstawa,
                "skladka": skladka,
            }
        )

    baza_roczna = narast_przychod - narast_spoleczne
    if baza_roczna < 0:
        baza_roczna = Decimal("0")
    podstawa_roczna, skladka_mies_roczna = podstawa_i_skladka(baza_roczna, przecietne)
    naleznosc_roczna = _gr(skladka_mies_roczna * len(przychody))
    roznica = _gr(naleznosc_roczna - suma_wplat)

    return {
        "rok": rok,
        "tryb": tryb,
        "przecietne_wynagrodzenie": _gr(przecietne),
        "miesiace": wiersze,
        "rozliczenie_roczne": {
            "przychod_roczny": _gr(narast_przychod),
            "skladki_spoleczne_odjete": _gr(narast_spoleczne),
            "baza_progu_roczna": _gr(baza_roczna),
            "podstawa_miesieczna": podstawa_roczna,
            "skladka_nalezna_rocznie": naleznosc_roczna,
            "skladki_wplacone": _gr(suma_wplat),
            "doplata_lub_zwrot": roznica,
        },
    }


def formatuj(w: dict) -> str:
    L = []
    L.append(f"Składka zdrowotna ryczałtowca — rok {w['rok']}")
    L.append(f"Tryb: {w['tryb']}; przeciętne wynagrodzenie: {w['przecietne_wynagrodzenie']} zł")
    L.append("")
    L.append(f"{'M-c':>3}  {'Przychód m-ca':>14}  {'Narastająco':>13}  {'Wsp.':>5}  {'Podstawa':>11}  {'Składka':>9}")
    L.append("-" * 68)
    for r in w["miesiace"]:
        L.append(
            f"{r['miesiac']:>3}  {r['przychod_miesiaca']:>14}  {r['przychod_narastajaco']:>13}  "
            f"{r['wspolczynnik']:>5}  {r['podstawa']:>11}  {r['skladka']:>9}"
        )
    rr = w["rozliczenie_roczne"]
    L.append("")
    L.append("Rozliczenie roczne:")
    L.append(f"  przychód roczny:                {rr['przychod_roczny']:>12} zł")
    L.append(f"  minus składki społeczne:        {rr['skladki_spoleczne_odjete']:>12} zł")
    L.append(f"  baza progu:                     {rr['baza_progu_roczna']:>12} zł")
    L.append(f"  podstawa miesięczna:            {rr['podstawa_miesieczna']:>12} zł")
    L.append(f"  składka należna za rok:         {rr['skladka_nalezna_rocznie']:>12} zł")
    L.append(f"  składki wpłacone:               {rr['skladki_wplacone']:>12} zł")
    roznica = rr["doplata_lub_zwrot"]
    etykieta = "DOPŁATA" if roznica > 0 else ("NADPŁATA (wniosek o zwrot)" if roznica < 0 else "brak różnicy")
    L.append(f"  różnica:                        {abs(roznica):>12} zł  -> {etykieta}")
    L.append("")
    L.append("⚠️  Wynik orientacyjny. Rozliczenie roczne składasz w DRA za kwiecień, w terminie do 20 maja.")
    return "\n".join(L)


def _self_test() -> int:
    b = []
    p = Decimal("9228.64")

    for przychod, oczek in [
        (Decimal("50000"), Decimal("498.35")),
        (Decimal("60000"), Decimal("498.35")),
        (Decimal("60000.01"), Decimal("830.58")),
        (Decimal("300000"), Decimal("830.58")),
        (Decimal("300000.01"), Decimal("1495.04")),
    ]:
        _, s = podstawa_i_skladka(przychod, p)
        if s != oczek:
            b.append(f"próg {przychod}: {s} != {oczek}")

    # Przekroczenie progu w trakcie roku: 3 miesiące po 25 000 zł.
    w = oblicz({"rok": 2026, "przychody": [25000, 25000, 25000]})
    skl = [r["skladka"] for r in w["miesiace"]]
    if skl != [Decimal("498.35"), Decimal("498.35"), Decimal("830.58")]:
        b.append(f"przekroczenie progu: {skl}")
    # Rozliczenie roczne liczone wg przychodu 75 000 -> 3 x 830.58 = 2 491.74
    rr = w["rozliczenie_roczne"]
    if rr["skladka_nalezna_rocznie"] != Decimal("2491.74"):
        b.append(f"należność roczna: {rr['skladka_nalezna_rocznie']} != 2491.74")
    # Wpłacone 498,35 + 498,35 + 830,58 = 1 827,28 -> dopłata 664,46
    if rr["doplata_lub_zwrot"] != Decimal("664.46"):
        b.append(f"dopłata: {rr['doplata_lub_zwrot']} != 664.46")

    # Składki społeczne obniżają bazę progu poniżej 60 000.
    w = oblicz({"rok": 2026, "przychody": [60500], "skladki_spoleczne": [1000]})
    if w["miesiace"][0]["skladka"] != Decimal("498.35"):
        b.append(f"baza po składkach: {w['miesiace'][0]['skladka']} != 498.35")

    for x in b:
        print("FAIL:", x)
    if not b:
        print("OK — wszystkie testy przeszły.")
    return 1 if b else 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Składka zdrowotna ryczałtowca.")
    ap.add_argument("--dane", help="plik JSON z danymi")
    ap.add_argument("--rok", type=int, help="rok składkowy")
    ap.add_argument("--przychody", nargs="*", type=float, help="przychody kolejnych miesięcy")
    ap.add_argument("--skladki-spoleczne", nargs="*", type=float, default=None)
    ap.add_argument("--uproszczona", type=float, default=None, help="przychód roku poprzedniego (tryb uproszczony)")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()

    if a.self_test:
        return _self_test()

    if a.dane:
        with open(a.dane, encoding="utf-8") as fh:
            dane = json.load(fh)
    elif a.rok and a.przychody:
        dane = {"rok": a.rok, "przychody": a.przychody}
        if a.skladki_spoleczne:
            dane["skladki_spoleczne"] = a.skladki_spoleczne
        if a.uproszczona is not None:
            dane["uproszczona_wg_roku_poprzedniego"] = a.uproszczona
    else:
        ap.print_help()
        return 2

    wynik = oblicz(dane)
    print(json.dumps(wynik, indent=2, ensure_ascii=False, default=str) if a.json else formatuj(wynik))
    return 0


if __name__ == "__main__":
    sys.exit(main())
