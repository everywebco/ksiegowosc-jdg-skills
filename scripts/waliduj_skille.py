#!/usr/bin/env python3
"""Walidacja skilli pod kątem zgodności ze standardem Agent Skills i zasadami repozytorium.

Sprawdza, czy skille pozostają przenośne — czyli czy zadziałają nie tylko w Claude Code,
ale też przy wgraniu na claude.ai, przez Skills API i w dowolnym innym środowisku
czytającym SKILL.md.

Kontrole:
  1. każdy katalog w skills/ ma SKILL.md z poprawnym frontmatterem,
  2. frontmatter używa WYŁĄCZNIE pól dopuszczonych przez standard Agent Skills
     (name, description, license, compatibility, metadata, allowed-tools) — pole spoza
     tej listy powoduje twardy błąd przy pakowaniu i wgrywaniu poza Claude Code,
  3. name zgodne z katalogiem i ze wzorcem kebab-case, description i compatibility
     w limitach długości,
  4. brak składni specyficznej dla jednego narzędzia w treści,
  5. blok zastrzeżenia obecny w każdym SKILL.md (zasada projektu),
  6. skrypty wymienione w SKILL.md faktycznie istnieją.

Użycie:
    python3 scripts/waliduj_skille.py [--katalog skills]
"""

from __future__ import annotations

import argparse
import os
import re
import sys

# Standard Agent Skills (agentskills.io). Pola spoza tej listy są akceptowane przez
# Claude Code, ale odrzucane przy pakowaniu skilla i wgrywaniu na claude.ai / Skills API.
POLA_DOZWOLONE = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
POLA_WYMAGANE = {"name", "description"}

WZORZEC_NAZWY = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
MAX_NAZWA = 64
MAX_OPIS = 1024
MAX_COMPATIBILITY = 500

ZASTRZEZENIE = "Projekt eksperymentalny"

# Konstrukcje działające tylko w wybranych środowiskach — w przenośnym skillu nie mogą
# decydować o poprawności działania.
SKLADNIA_NIEPRZENOSNA = [
    (r"\$\{CLAUDE_PLUGIN_ROOT\}", "zmienna ${CLAUDE_PLUGIN_ROOT} działa tylko w pluginach Claude Code"),
    (r"\$ARGUMENTS", "podstawienie $ARGUMENTS jest rozszerzeniem Claude Code"),
    (r"^```!", "blok ```! (wykonanie polecenia) jest rozszerzeniem Claude Code"),
]


def wczytaj_frontmatter(tekst: str):
    """Zwraca (dane, surowy_frontmatter, tresc_po_frontmatterze)."""
    m = re.match(r"^---\n(.*?)\n---\n", tekst, re.S)
    if not m:
        return None, None, tekst
    surowy = m.group(1)
    tresc = tekst[m.end() :]
    try:
        import yaml  # opcjonalnie, jeśli dostępny

        return yaml.safe_load(surowy) or {}, surowy, tresc
    except ImportError:
        pass

    # Zapasowy parser dla prostego kształtu: klucze najwyższego poziomu + jedna
    # zagnieżdżona mapa (metadata).
    dane, biezacy = {}, None
    for linia in surowy.splitlines():
        if not linia.strip() or linia.lstrip().startswith("#"):
            continue
        if linia.startswith((" ", "\t")):
            if biezacy is None:
                continue
            k, _, v = linia.strip().partition(":")
            if isinstance(dane.get(biezacy), dict):
                dane[biezacy][k.strip()] = v.strip().strip('"')
            continue
        k, _, v = linia.partition(":")
        k, v = k.strip(), v.strip()
        if v == "":
            dane[k] = {}
            biezacy = k
        else:
            dane[k] = v.strip('"')
            biezacy = None
    return dane, surowy, tresc


def waliduj(katalog: str) -> list[str]:
    bledy: list[str] = []
    skille = sorted(
        d for d in os.listdir(katalog) if os.path.isdir(os.path.join(katalog, d)) and not d.startswith(".")
    )
    if not skille:
        return [f"{katalog}: nie znaleziono żadnego skilla"]

    for nazwa_kat in skille:
        sciezka = os.path.join(katalog, nazwa_kat, "SKILL.md")
        etykieta = f"{nazwa_kat}"
        if not os.path.isfile(sciezka):
            bledy.append(f"{etykieta}: brak pliku SKILL.md")
            continue

        tekst = open(sciezka, encoding="utf-8").read()
        fm, surowy, tresc = wczytaj_frontmatter(tekst)
        if fm is None:
            bledy.append(f"{etykieta}: brak bloku frontmatter (---) na początku pliku")
            continue
        if not isinstance(fm, dict):
            bledy.append(f"{etykieta}: frontmatter nie jest mapą klucz-wartość")
            continue

        nadmiarowe = set(fm) - POLA_DOZWOLONE
        if nadmiarowe:
            bledy.append(
                f"{etykieta}: pola spoza standardu Agent Skills: {', '.join(sorted(nadmiarowe))} "
                f"(dozwolone: {', '.join(sorted(POLA_DOZWOLONE))})"
            )
        for brak in sorted(POLA_WYMAGANE - set(fm)):
            bledy.append(f"{etykieta}: brak wymaganego pola '{brak}'")

        nazwa = str(fm.get("name", ""))
        if nazwa and nazwa != nazwa_kat:
            bledy.append(f"{etykieta}: pole name='{nazwa}' różni się od nazwy katalogu")
        if nazwa and not WZORZEC_NAZWY.match(nazwa):
            bledy.append(f"{etykieta}: name='{nazwa}' nie jest w formacie kebab-case (a-z, 0-9, myślnik)")
        if len(nazwa) > MAX_NAZWA:
            bledy.append(f"{etykieta}: name dłuższe niż {MAX_NAZWA} znaków")

        opis = str(fm.get("description", ""))
        if len(opis) > MAX_OPIS:
            bledy.append(f"{etykieta}: description ma {len(opis)} znaków, limit to {MAX_OPIS}")
        if opis and len(opis) < 40:
            bledy.append(f"{etykieta}: description jest zbyt krótkie, by model trafnie wybrał skill")

        compat = str(fm.get("compatibility", ""))
        if len(compat) > MAX_COMPATIBILITY:
            bledy.append(f"{etykieta}: compatibility ma {len(compat)} znaków, limit to {MAX_COMPATIBILITY}")

        if "metadata" in fm and not isinstance(fm["metadata"], dict):
            bledy.append(f"{etykieta}: metadata musi być mapą klucz-wartość")

        if ZASTRZEZENIE not in tresc:
            bledy.append(f"{etykieta}: brak bloku zastrzeżenia („{ZASTRZEZENIE}”) — patrz KONTYNUACJA.md")

        for wzorzec, komunikat in SKLADNIA_NIEPRZENOSNA:
            if re.search(wzorzec, tresc, re.M):
                bledy.append(f"{etykieta}: {komunikat}")

        for odwolanie in re.findall(r"scripts/([\w./-]+\.py)", tresc):
            if not os.path.isfile(os.path.join(katalog, nazwa_kat, "scripts", odwolanie)):
                bledy.append(f"{etykieta}: SKILL.md odwołuje się do scripts/{odwolanie}, którego nie ma")

    return bledy


def main() -> int:
    ap = argparse.ArgumentParser(description="Walidacja przenośności skilli.")
    ap.add_argument("--katalog", default="skills", help="katalog ze skillami (domyślnie: skills)")
    a = ap.parse_args()

    bledy = waliduj(a.katalog)
    liczba = len([d for d in os.listdir(a.katalog) if os.path.isdir(os.path.join(a.katalog, d))])
    if bledy:
        for b in bledy:
            print("BŁĄD:", b)
        print(f"\nSprawdzono {liczba} skilli — znaleziono {len(bledy)} problemów.")
        return 1
    print(f"OK — {liczba} skilli zgodnych ze standardem Agent Skills.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
