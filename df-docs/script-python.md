# Script Python e ruff

## Estensione `.py`

**Requisito.** Tutti gli script Python hanno l'estensione `.py`.

**Requisito.** Gli undici file eseguibili in `scripts/` tengono il loro nome, trattini compresi, e aggiungono `.py`: `add-task` diventa `add-task.py`, `verify-examples` diventa `verify-examples.py`. I vecchi nomi non restano come alias.

**Requisito.** I messaggi di `--help` e di errore mostrano il nome del file, per esempio `usage: close-day.py`.

**Requisito.** Cambiano di conseguenza tutti i comandi citati in `README.md`, `docs/format.md`, skill e test.

## Ruff

**Requisito.** Il progetto usa ruff.

**Requisito.** La configurazione sta in `ruff.toml` alla radice e contiene solo `target-version = "py310"`. Regole, lunghezza di riga e formato sono quelli predefiniti di ruff.

**Perché.** Il plugin non è un pacchetto Python, quindi `pyproject.toml` non serve. Con le regole predefinite di ruff 0.17.8 il codice attuale ha una sola segnalazione, `PIE808` in `scripts/cat_tracker/workday.py`.

**Requisito.** Ruff serve solo a chi sviluppa il plugin e si lancia con `uvx`, a versione fissa. Il `README.md` riporta i comandi accanto a quelli dei test:

```text
uvx ruff@0.17.8 check .
uvx ruff@0.17.8 format .
```

**Perché.** Le regole predefinite cambiano da una versione all'altra.

**Requisito.** L'implementazione corregge la segnalazione e formatta tutto il codice. Alla fine `ruff check .` e `ruff format --check .` passano entrambi.

## Versione di Python

**Requisito.** Cat-Tracker richiede Python 3.10 o successivo. `README.md` e `docs/usage.md` lo dicono al posto di "Python 3".

**Perché.** Il codice usa `zip(strict=True)`, che esiste da Python 3.10. Con Python 3.9, che è `/usr/bin/python3` su macOS, `start-tracker` e `add-task` si fermano con un `TypeError`. Con Python 3.10 tutti i test passano.
