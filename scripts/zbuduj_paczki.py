#!/usr/bin/env python3
"""Pakowanie skilli do dystrybucji poza repozytorium.

Wytwarza:
  * dist/<nazwa-skilla>.zip  — pojedynczy skill, format przyjmowany przy wgrywaniu
                                skilla na claude.ai i przez Skills API
                                (archiwum zawiera jeden katalog najwyższego poziomu
                                o nazwie skilla, a w nim SKILL.md),
  * dist/ksiegowosc-jdg-skills-<wersja>.zip — komplet skilli w jednym archiwum,
  * skills.json — maszynowo czytelny indeks zestawu, niezależny od narzędzia.

Przed spakowaniem uruchamiana jest walidacja (scripts/waliduj_skille.py). Skille
niezgodne ze standardem Agent Skills nie zostaną spakowane.

Użycie:
    python3 scripts/zbuduj_paczki.py
    python3 scripts/zbuduj_paczki.py --tylko-indeks
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import re
import shutil
import sys
import zipfile

KORZEN = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KATALOG_SKILLI = os.path.join(KORZEN, "skills")
KATALOG_DIST = os.path.join(KORZEN, "dist")
MANIFEST = os.path.join(KORZEN, ".claude-plugin", "plugin.json")
INDEKS = os.path.join(KORZEN, "skills.json")

POMIJANE = {"__pycache__", ".DS_Store", ".pytest_cache"}

ZASTRZEZENIE = (
    "Projekt eksperymentalny. Treści nie stanowią porady podatkowej, prawnej ani księgowej. "
    "Autorzy nie ponoszą odpowiedzialności za skutki użycia. Weryfikuj u księgowego "
    "lub doradcy podatkowego."
)


def wczytaj_walidator():
    spec = importlib.util.spec_from_file_location(
        "waliduj_skille", os.path.join(KORZEN, "scripts", "waliduj_skille.py")
    )
    modul = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modul)
    return modul


def wersja() -> str:
    with open(MANIFEST, encoding="utf-8") as fh:
        return json.load(fh).get("version", "0.0.0")


def frontmatter(sciezka: str) -> dict:
    modul = wczytaj_walidator()
    tekst = open(sciezka, encoding="utf-8").read()
    dane, _, _ = modul.wczytaj_frontmatter(tekst)
    return dane or {}


def pliki_skilla(katalog: str) -> list[str]:
    zebrane = []
    for korzen, katalogi, pliki in os.walk(katalog):
        katalogi[:] = [k for k in katalogi if k not in POMIJANE]
        for p in sorted(pliki):
            if p in POMIJANE or p.endswith((".pyc", ".pyo")):
                continue
            zebrane.append(os.path.join(korzen, p))
    return sorted(zebrane)


def spakuj(nazwy: list[str]) -> None:
    os.makedirs(KATALOG_DIST, exist_ok=True)
    for nazwa in nazwy:
        katalog = os.path.join(KATALOG_SKILLI, nazwa)
        cel = os.path.join(KATALOG_DIST, f"{nazwa}.zip")
        with zipfile.ZipFile(cel, "w", zipfile.ZIP_DEFLATED) as z:
            for plik in pliki_skilla(katalog):
                wewnatrz = os.path.join(nazwa, os.path.relpath(plik, katalog))
                z.write(plik, wewnatrz)
        print(f"  {os.path.relpath(cel, KORZEN)}")

    cel = os.path.join(KATALOG_DIST, f"ksiegowosc-jdg-skills-{wersja()}.zip")
    with zipfile.ZipFile(cel, "w", zipfile.ZIP_DEFLATED) as z:
        for nazwa in nazwy:
            katalog = os.path.join(KATALOG_SKILLI, nazwa)
            for plik in pliki_skilla(katalog):
                z.write(plik, os.path.join("skills", nazwa, os.path.relpath(plik, katalog)))
        for dodatkowy in ("README.md", "LICENSE", "KONTYNUACJA.md", "skills.json"):
            sciezka = os.path.join(KORZEN, dodatkowy)
            if os.path.isfile(sciezka):
                z.write(sciezka, dodatkowy)
    print(f"  {os.path.relpath(cel, KORZEN)}")


def zbuduj_indeks(nazwy: list[str]) -> None:
    pozycje = []
    for nazwa in nazwy:
        fm = frontmatter(os.path.join(KATALOG_SKILLI, nazwa, "SKILL.md"))
        katalog = os.path.join(KATALOG_SKILLI, nazwa)
        pozycje.append(
            {
                "nazwa": nazwa,
                "sciezka": f"skills/{nazwa}",
                "opis": fm.get("description", ""),
                "licencja": fm.get("license", ""),
                "ma_skrypty": os.path.isdir(os.path.join(katalog, "scripts")),
                "ma_materialy": os.path.isdir(os.path.join(katalog, "references")),
            }
        )

    indeks = {
        "nazwa": "ksiegowosc-jdg-skills",
        "wersja": wersja(),
        "standard": "agent-skills",
        "jezyk": "pl",
        "jurysdykcja": "PL",
        "rok_podatkowy": 2026,
        "status": "eksperymentalny",
        "licencja": "MIT",
        "repozytorium": "https://github.com/everywebco/ksiegowosc-jdg-skills",
        "zastrzezenie": ZASTRZEZENIE,
        "punkt_wejscia": "jdg-kalendarz",
        "skille": pozycje,
    }
    with open(INDEKS, "w", encoding="utf-8") as fh:
        json.dump(indeks, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    print(f"  {os.path.relpath(INDEKS, KORZEN)} ({len(pozycje)} skilli)")


def main() -> int:
    ap = argparse.ArgumentParser(description="Pakowanie i indeksowanie skilli.")
    ap.add_argument("--tylko-indeks", action="store_true", help="odśwież skills.json bez pakowania")
    ap.add_argument("--wyczysc", action="store_true", help="usuń katalog dist/ przed budowaniem")
    a = ap.parse_args()

    modul = wczytaj_walidator()
    bledy = modul.waliduj(KATALOG_SKILLI)
    if bledy:
        for b in bledy:
            print("BŁĄD:", b)
        print("\nPakowanie przerwane — najpierw popraw skille.")
        return 1

    nazwy = sorted(
        d for d in os.listdir(KATALOG_SKILLI) if os.path.isdir(os.path.join(KATALOG_SKILLI, d))
    )

    print(f"Indeks (wersja {wersja()}):")
    zbuduj_indeks(nazwy)

    if a.tylko_indeks:
        return 0

    if a.wyczysc and os.path.isdir(KATALOG_DIST):
        shutil.rmtree(KATALOG_DIST)
    print("Archiwa:")
    spakuj(nazwy)
    print(f"\nGotowe — {len(nazwy)} skilli.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
