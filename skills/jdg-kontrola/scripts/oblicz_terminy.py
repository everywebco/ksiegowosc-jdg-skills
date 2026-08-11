#!/usr/bin/env python3
"""Terminy w kontakcie z urzędem — upływ terminu i przedawnienie zobowiązania.

PROJEKT EKSPERYMENTALNY. Nie stanowi porady podatkowej ani prawnej. Autorzy nie ponoszą
odpowiedzialności za skutki użycia. Wynik zweryfikuj u księgowego lub doradcy podatkowego,
a przy terminach procesowych — u pełnomocnika.

Model:
  * termin w dniach (art. 12 § 1 Ordynacji podatkowej): nie wlicza się dnia doręczenia,
    termin upływa z końcem ostatniego dnia,
  * art. 12 § 5: jeżeli ostatni dzień przypada na sobotę lub dzień ustawowo wolny od pracy,
    termin upływa następnego dnia roboczego,
  * wariant "dni robocze" (limity czasu kontroli z Prawa przedsiębiorców) liczy wyłącznie dni
    robocze, pomijając soboty, niedziele i dni ustawowo wolne,
  * przedawnienie (art. 70 § 1 Ordynacji): 5 lat licząc od końca roku kalendarzowego,
    w którym upłynął termin płatności podatku — bez uwzględnienia zawieszenia i przerwania
    biegu terminu, których skrypt NIE modeluje.

Dni ustawowo wolne od pracy wyznaczane są z ustawy o dniach wolnych od pracy; ruchome
wyliczane są z daty Wielkanocy. Lista nie obejmuje dni wolnych ustanawianych doraźnie.

Użycie:
    python3 oblicz_terminy.py --doreczenie 2026-04-24 --dni 14
    python3 oblicz_terminy.py --doreczenie 2026-01-02 --dni 12 --dni-robocze
    python3 oblicz_terminy.py --termin-platnosci 2026-04-30
    python3 oblicz_terminy.py --dni-wolne 2026
    python3 oblicz_terminy.py --self-test
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import sys

LATA_PRZEDAWNIENIA = 5

# Dni ustawowo wolne od pracy o stałej dacie (ustawa z 18.01.1951 o dniach wolnych od pracy).
STALE = {
    (1, 1): "Nowy Rok",
    (1, 6): "Święto Trzech Króli",
    (5, 1): "Święto Państwowe",
    (5, 3): "Święto Narodowe Trzeciego Maja",
    (8, 15): "Wniebowzięcie Najświętszej Maryi Panny",
    (11, 1): "Wszystkich Świętych",
    (11, 11): "Narodowe Święto Niepodległości",
    (12, 25): "pierwszy dzień Bożego Narodzenia",
    (12, 26): "drugi dzień Bożego Narodzenia",
}

# Wigilia jako dzień ustawowo wolny od pracy — nowelizacja obowiązująca od 2025 r.
# ŹRÓDŁO PRAWDY: ustawa o dniach wolnych od pracy (ISAP). Potwierdź brzmienie na dany rok.
PIERWSZY_ROK_WIGILII = 2025

# Ruchome: przesunięcia w dniach względem niedzieli wielkanocnej.
RUCHOME = {
    0: "Wielkanoc",
    1: "poniedziałek wielkanocny",
    49: "Zielone Świątki",
    60: "Boże Ciało",
}


def wielkanoc(rok: int) -> dt.date:
    """Niedziela wielkanocna w kalendarzu gregoriańskim (algorytm anonimowy)."""
    a = rok % 19
    b, c = divmod(rok, 100)
    d, e = divmod(b, 4)
    f = (b + 8) // 25
    g = (b - f + 1) // 3
    h = (19 * a + b - d - g + 15) % 30
    i, k = divmod(c, 4)
    l = (32 + 2 * e + 2 * i - h - k) % 7
    m = (a + 11 * h + 22 * l) // 451
    miesiac, dzien = divmod(h + l - 7 * m + 114, 31)
    return dt.date(rok, miesiac, dzien + 1)


def dni_wolne(rok: int) -> dict[dt.date, str]:
    """Dni ustawowo wolne od pracy w danym roku (bez niedziel zwykłych)."""
    wolne = {dt.date(rok, m, d): nazwa for (m, d), nazwa in STALE.items()}
    if rok >= PIERWSZY_ROK_WIGILII:
        wolne[dt.date(rok, 12, 24)] = "Wigilia Bożego Narodzenia"
    w = wielkanoc(rok)
    for przesuniecie, nazwa in RUCHOME.items():
        wolne[w + dt.timedelta(days=przesuniecie)] = nazwa
    return wolne


def czy_wolny(data: dt.date) -> bool:
    """Sobota, niedziela albo dzień ustawowo wolny od pracy."""
    return data.weekday() >= 5 or data in dni_wolne(data.year)


def najblizszy_roboczy(data: dt.date) -> dt.date:
    while czy_wolny(data):
        data += dt.timedelta(days=1)
    return data


def termin_kalendarzowy(doreczenie: dt.date, dni: int) -> dt.date:
    """Upływ terminu liczonego w dniach od dnia następnego po doręczeniu."""
    if dni < 1:
        raise ValueError("Liczba dni musi być dodatnia.")
    return najblizszy_roboczy(doreczenie + dt.timedelta(days=dni))


def termin_roboczy(start: dt.date, dni: int) -> dt.date:
    """Upływ terminu liczonego w dniach roboczych, począwszy od dnia następnego."""
    if dni < 1:
        raise ValueError("Liczba dni musi być dodatnia.")
    data, zliczone = start, 0
    while zliczone < dni:
        data += dt.timedelta(days=1)
        if not czy_wolny(data):
            zliczone += 1
    return data


def przedawnienie(termin_platnosci: dt.date) -> dt.date:
    """Ostatni dzień, w którym zobowiązanie jeszcze nie jest przedawnione."""
    return dt.date(termin_platnosci.year + LATA_PRZEDAWNIENIA, 12, 31)


def _data(tekst: str) -> dt.date:
    return dt.date.fromisoformat(tekst)


def formatuj_termin(w: dict) -> str:
    L = [
        f"Doręczenie:        {w['doreczenie']}",
        f"Liczba dni:        {w['dni']} ({'roboczych' if w['dni_robocze'] else 'kalendarzowych'})",
        f"Upływ terminu:     {w['termin']} ({w['dzien_tygodnia']})",
    ]
    if w.get("przesuniety_z"):
        L.append(f"  termin wypadał {w['przesuniety_z']} — przesunięty na najbliższy dzień roboczy")
    L.append("")
    L.append("⚠️  Wynik orientacyjny. Nie uwzględnia przedłużenia terminu przez organ ani")
    L.append("    dni wolnych ustanawianych doraźnie. Nie zostawiaj sobie zapasu jednego dnia.")
    return "\n".join(L)


def formatuj_przedawnienie(w: dict) -> str:
    return "\n".join(
        [
            f"Termin płatności podatku:   {w['termin_platnosci']}",
            f"Przedawnienie z upływem:    {w['przedawnienie']}",
            "",
            "⚠️  Wynik orientacyjny — reguła podstawowa z art. 70 § 1 Ordynacji podatkowej.",
            "    Bieg terminu bywa zawieszany i przerywany (m.in. wszczęcie postępowania",
            "    karnego skarbowego, środek egzekucyjny, skarga do sądu), czego skrypt nie",
            "    modeluje. Nie twierdź, że sprawa się przedawniła, bez sprawdzenia tych zdarzeń.",
        ]
    )


def _self_test() -> int:
    b = []

    # Wielkanoc — daty kontrolne z kalendarza liturgicznego.
    for rok, oczek in [(2024, "2024-03-31"), (2025, "2025-04-20"), (2026, "2026-04-05"), (2027, "2027-03-28")]:
        if wielkanoc(rok).isoformat() != oczek:
            b.append(f"Wielkanoc {rok}: {wielkanoc(rok)} != {oczek}")

    # Boże Ciało 2026 = Wielkanoc (5 kwietnia) + 60 dni = 4 czerwca (czwartek).
    if dni_wolne(2026).get(dt.date(2026, 6, 4)) != "Boże Ciało":
        b.append("Boże Ciało 2026 nie wypada 4 czerwca")
    # Poniedziałek wielkanocny 2026 = 6 kwietnia.
    if dni_wolne(2026).get(dt.date(2026, 4, 6)) != "poniedziałek wielkanocny":
        b.append("poniedziałek wielkanocny 2026 nie wypada 6 kwietnia")
    # Wigilia wolna dopiero od 2025 r.
    if dt.date(2024, 12, 24) in dni_wolne(2024) or dt.date(2026, 12, 24) not in dni_wolne(2026):
        b.append("błędny zakres lat dla Wigilii")

    # 7 dni od doręczenia w poniedziałek 5 stycznia 2026 -> poniedziałek 12 stycznia.
    if termin_kalendarzowy(dt.date(2026, 1, 5), 7) != dt.date(2026, 1, 12):
        b.append(f"7 dni od 2026-01-05: {termin_kalendarzowy(dt.date(2026, 1, 5), 7)} != 2026-01-12")

    # 7 dni od 24 kwietnia 2026 -> 1 maja (Święto Państwowe), dalej sobota i niedziela
    # (3 maja to również święto) -> poniedziałek 4 maja.
    if termin_kalendarzowy(dt.date(2026, 4, 24), 7) != dt.date(2026, 5, 4):
        b.append(f"7 dni od 2026-04-24: {termin_kalendarzowy(dt.date(2026, 4, 24), 7)} != 2026-05-04")

    # 14 dni na zastrzeżenia do protokołu doręczonego 1 czerwca 2026 -> 15 czerwca (poniedziałek).
    if termin_kalendarzowy(dt.date(2026, 6, 1), 14) != dt.date(2026, 6, 15):
        b.append(f"14 dni od 2026-06-01: {termin_kalendarzowy(dt.date(2026, 6, 1), 14)} != 2026-06-15")

    # Termin kończący się w sobotę 2026-01-10 (3 dni od środy 7 stycznia) -> poniedziałek 12.
    if termin_kalendarzowy(dt.date(2026, 1, 7), 3) != dt.date(2026, 1, 12):
        b.append(f"3 dni od 2026-01-07: {termin_kalendarzowy(dt.date(2026, 1, 7), 3)} != 2026-01-12")

    # 12 dni roboczych od piątku 2 stycznia 2026: 5 I (1), 6 I wolne (Trzech Króli),
    # 7-9 I (2-4), 12-16 I (5-9), 19-21 I (10-12) -> 21 stycznia.
    if termin_roboczy(dt.date(2026, 1, 2), 12) != dt.date(2026, 1, 21):
        b.append(f"12 dni roboczych od 2026-01-02: {termin_roboczy(dt.date(2026, 1, 2), 12)} != 2026-01-21")

    # PIT-28 za 2025 r. — termin płatności 30 kwietnia 2026 -> przedawnienie z końcem 2031 r.
    if przedawnienie(dt.date(2026, 4, 30)) != dt.date(2031, 12, 31):
        b.append(f"przedawnienie od 2026-04-30: {przedawnienie(dt.date(2026, 4, 30))} != 2031-12-31")
    # Ryczałt za grudzień 2025 — termin płatności 20 stycznia 2026 -> również koniec 2031 r.
    if przedawnienie(dt.date(2026, 1, 20)) != dt.date(2031, 12, 31):
        b.append(f"przedawnienie od 2026-01-20: {przedawnienie(dt.date(2026, 1, 20))} != 2031-12-31")

    for x in b:
        print("FAIL:", x)
    if not b:
        print("OK — wszystkie testy przeszły.")
    return 1 if b else 0


def main() -> int:
    ap = argparse.ArgumentParser(description="Terminy urzędowe i przedawnienie zobowiązania.")
    ap.add_argument("--doreczenie", help="data doręczenia pisma (RRRR-MM-DD)")
    ap.add_argument("--dni", type=int, help="liczba dni terminu")
    ap.add_argument("--dni-robocze", action="store_true", help="licz w dniach roboczych")
    ap.add_argument("--termin-platnosci", help="termin płatności podatku (RRRR-MM-DD)")
    ap.add_argument("--dni-wolne", type=int, metavar="ROK", help="wypisz dni ustawowo wolne w roku")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--self-test", action="store_true")
    a = ap.parse_args()

    if a.self_test:
        return _self_test()

    if a.dni_wolne:
        wolne = dni_wolne(a.dni_wolne)
        if a.json:
            print(json.dumps({d.isoformat(): n for d, n in sorted(wolne.items())}, indent=2, ensure_ascii=False))
        else:
            print(f"Dni ustawowo wolne od pracy — {a.dni_wolne}:")
            for d, n in sorted(wolne.items()):
                print(f"  {d}  {n}")
            print("\n⚠️  Lista nie obejmuje dni wolnych ustanawianych doraźnie.")
        return 0

    if a.termin_platnosci:
        platnosc = _data(a.termin_platnosci)
        wynik = {
            "termin_platnosci": platnosc.isoformat(),
            "przedawnienie": przedawnienie(platnosc).isoformat(),
        }
        print(json.dumps(wynik, indent=2, ensure_ascii=False) if a.json else formatuj_przedawnienie(wynik))
        return 0

    if a.doreczenie and a.dni:
        start = _data(a.doreczenie)
        if a.dni_robocze:
            termin, surowy = termin_roboczy(start, a.dni), None
        else:
            surowy = start + dt.timedelta(days=a.dni)
            termin = najblizszy_roboczy(surowy)
        nazwy = ["poniedziałek", "wtorek", "środa", "czwartek", "piątek", "sobota", "niedziela"]
        wynik = {
            "doreczenie": start.isoformat(),
            "dni": a.dni,
            "dni_robocze": bool(a.dni_robocze),
            "termin": termin.isoformat(),
            "dzien_tygodnia": nazwy[termin.weekday()],
            "przesuniety_z": surowy.isoformat() if surowy and surowy != termin else None,
        }
        print(json.dumps(wynik, indent=2, ensure_ascii=False) if a.json else formatuj_termin(wynik))
        return 0

    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
