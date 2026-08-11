# Wskazówki dla agentów pracujących w tym repozytorium

Repozytorium zawiera **skille w standardzie Agent Skills do prowadzenia JDG w Polsce na
ryczałcie ewidencjonowanym**. Nie są związane z jednym narzędziem — Claude Code to tylko jedno
ze środowisk, w których działają. Pełne zasady rozwoju: **[KONTYNUACJA.md](KONTYNUACJA.md)** — przeczytaj je
przed zmianą treści merytorycznej.

## Zasady, które łamie się najczęściej

1. **Przenośność.** Skille są w standardzie Agent Skills i mają działać poza Claude Code.
   Frontmatter wyłącznie z pól `name`, `description`, `license`, `compatibility`, `metadata`,
   `allowed-tools`; w treści żadnego `${CLAUDE_PLUGIN_ROOT}`, `$ARGUMENTS` ani innej składni
   jednego narzędzia. Pilnuje tego `scripts/waliduj_skille.py`.
2. **Kwoty tylko w `jdg-parametry`.** Nie wpisuj limitów, progów ani stawek ZUS do innych
   skilli. Tam ma być odesłanie: „kwoty — `jdg-parametry`".
3. **Nie podawaj liczb z pamięci modelu.** Jeżeli nie masz źródła, napisz, że nie masz —
   i oznacz blokiem `> ⚠️ **Do zweryfikowania:**`.
4. **Blok zastrzeżenia na początku każdego SKILL.md** — treść w KONTYNUACJA.md, sekcja 4.
5. **Kwestie sporne oznaczaj jako sporne.** Zwłaszcza stawki ryczałtu dla usług IT.
6. **Zakres:** wyłącznie JDG + ryczałt. Skala, liniowy, spółki, zatrudnianie — poza zakresem;
   skill ma to powiedzieć wprost, nie improwizować.

## Przed commitem

```bash
python3 scripts/waliduj_skille.py
python3 skills/jdg-ryczalt-podatek/scripts/oblicz_ryczalt.py --self-test
python3 skills/jdg-zus/scripts/skladka_zdrowotna.py --self-test
python3 skills/jdg-kontrola/scripts/oblicz_terminy.py --self-test
python3 skills/jdg-samochod/scripts/korekta_vat.py --self-test
python3 scripts/zbuduj_paczki.py --tylko-indeks
python3 -c "import json;[json.load(open(p)) for p in ['.claude-plugin/marketplace.json','.claude-plugin/plugin.json','skills.json']];print('JSON OK')"
```

Commity i dokumentacja **po polsku**. Żadnych danych osobowych ani realnych danych podatkowych
w przykładach.
