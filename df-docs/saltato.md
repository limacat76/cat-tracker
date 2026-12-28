# Stato "saltato"

**Proposta.** Una casella può essere saltata: il lavoro non era necessario e nessuno l'ha fatto. `close-day.py` la tratta come conclusa, e la casella resta nel giorno chiuso.

Se è saltato o bloccato rimane vuoto.

**Perché.** Uno step come "se una pipeline fallisce, cercare la causa" serve solo se qualcosa va storto. Senza questo stato passa al giorno dopo, oppure si spunta un lavoro mai fatto.

**Proposta.** Il segno è `- [~]`:

```markdown
- [x] publish the merge requests
  - [x] open the merge requests
  - [~] if a pipeline fails, find the cause
```

## Comando

**Proposta.** Si salta una casella con `--skip` in `check-task.py`:

```text
python3 <scripts>/check-task.py --workday JIRA-910623/2026-12-28.md --task 3 --skip
```

```text
skipped task 3: if a pipeline fails, find the cause
```

| Casella | Con `--skip` | Senza `--skip` |
|---|---|---|
| `- [ ]` | diventa `- [~]` | diventa `- [x]` |
| `- [~]` | resta `- [~]` | diventa `- [x]` |
| `- [x]` | errore, il file non cambia | resta `- [x]` |
| `- [-]` | errore, il file non cambia | errore, il file non cambia |

**Proposta.** `--skip` su un task con step salta anche i suoi step ancora aperti, a ogni livello. Gli step già fatti restano `- [x]`.

## Quando si salta

**Proposta.** L'agente salta uno step in due casi: lo chiede l'utente, oppure lo step dipende da una condizione che non si è verificata e gli altri step del task sono conclusi. Nel secondo caso lo dice nella risposta.

## Chiusura del giorno

**Proposta.** `close-day.py` e `merge-days.py` applicano queste regole a un task con step:

| Step | Il task nel giorno chiuso | Nel giorno di destinazione |
|---|---|---|
| Tutti conclusi, almeno uno `- [x]` | `- [x]` con tutti gli step | niente |
| Tutti `- [~]` | `- [~]` con tutti gli step | niente |
| Alcuni conclusi e alcuni aperti | `- [-]` con gli step conclusi | `- [ ]` con gli step aperti |

Uno step concluso è `- [x]` o `- [~]`.
