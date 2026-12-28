# Script

## `add-in.py`

**Requisito.** `add-in.py` aggiunge uno o più file a `in:` di un task esistente. Funziona come `add-out.py`:

```text
python3 <scripts>/add-in.py --workday JIRA-910623/2026-12-28.md --task 3 --in review.md test.md
```

```text
updated in: on task 3
```

**Perché.** L'`out:` di un task diventa spesso l'`in:` di quelli dopo, e la workday si modifica solo con gli script.

**Requisito.** La tabella dei comandi di `ct-mode` riceve una riga per `add-in.py`.

## `show-tasks.py`

**Requisito.** `show-tasks.py` stampa le caselle di una workday con il loro [numero](numeri.md), lo stesso che gli altri script ricevono in `--task` e `--parent`.

```text
python3 <scripts>/show-tasks.py --workday JIRA-910623/2026-12-28.md
```

**Requisito.** La prima riga è la headline. Poi c'è una riga per casella, uguale a quella della workday. Le istruzioni in fondo alla workday restano fuori. Lo script legge anche un giorno chiuso.

```text
JIRA-910623 - 2026-12-28 - 😺
- [ ] 1: publish the merge requests in: `review.md`
  - [x] 2: open the merge requests
  - [ ] 3: if a pipeline fails, find the cause
- [ ] 4: wash the hippo
```

## `check-task.py --reopen`

**Requisito.** `check-task.py --reopen` riporta una casella da `- [x]` a `- [ ]`. Su un task con step riapre solo la sua casella.

```text
python3 <scripts>/check-task.py --workday JIRA-910623/2026-12-28.md --task 2 --reopen
```

```text
reopened task 2: open the merge requests
```

**Requisito.** Negli altri casi:

| Caso | Con `--reopen` |
|---|---|
| `- [ ]` | resta `- [ ]` |
| `- [-]` | errore, il file non cambia |
| Giorno chiuso | errore con il nome del giorno aperto, come `add-task.py`, e il file non cambia |

**Requisito.** La tabella dei comandi di `ct-mode` riceve una riga per `--reopen`.

## Caselle dopo una modifica

**Requisito.** Gli script che modificano una workday stampano le caselle numerate dopo la modifica.

**Perché.** L'agente ha già i numeri nuovi e non rilegge il file per ricavarli.

**Requisito.** Vale per gli script che ricevono `--workday`: `add-task.py`, `add-in.py`, `add-out.py`, `check-task.py` e `move-task.py`. La prima riga resta il messaggio dello script. Poi c'è una riga vuota e l'output di `show-tasks.py`:

```text
checked task 2: open the merge requests

JIRA-910623 - 2026-12-28 - 😺
- [ ] 1: publish the merge requests in: `review.md`
  - [x] 2: open the merge requests
```
