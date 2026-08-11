# Wskazówki dla agentów pracujących w tym repozytorium

Repozytorium zawiera **skille Claude Code do prowadzenia JDG w Polsce na ryczałcie
ewidencjonowanym**. Pełne zasady rozwoju: **[KONTYNUACJA.md](KONTYNUACJA.md)** — przeczytaj je
przed zmianą treści merytorycznej.

## Zasady, które łamie się najczęściej

1. **Kwoty tylko w `jdg-parametry`.** Nie wpisuj limitów, progów ani stawek ZUS do innych
   skilli. Tam ma być odesłanie: „kwoty — `jdg-parametry`".
2. **Nie podawaj liczb z pamięci modelu.** Jeżeli nie masz źródła, napisz, że nie masz —
   i oznacz blokiem `> ⚠️ **Do zweryfikowania:**`.
3. **Blok zastrzeżenia na początku każdego SKILL.md** — treść w KONTYNUACJA.md, sekcja 4.
4. **Kwestie sporne oznaczaj jako sporne.** Zwłaszcza stawki ryczałtu dla usług IT.
5. **Zakres:** wyłącznie JDG + ryczałt. Skala, liniowy, spółki, zatrudnianie — poza zakresem;
   skill ma to powiedzieć wprost, nie improwizować.

## Przed commitem

```bash
python3 plugins/jdg-ryczalt/skills/jdg-ryczalt-podatek/scripts/oblicz_ryczalt.py --self-test
python3 plugins/jdg-ryczalt/skills/jdg-zus/scripts/skladka_zdrowotna.py --self-test
python3 -c "import json;[json.load(open(p)) for p in ['.claude-plugin/marketplace.json','plugins/jdg-ryczalt/.claude-plugin/plugin.json']];print('JSON OK')"
```

Commity i dokumentacja **po polsku**. Żadnych danych osobowych ani realnych danych podatkowych
w przykładach.
