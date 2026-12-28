# Design: `ct` 0.4.0, eseguire un task dalla workday

> Rimuovi `df-docs/` prima della pull request. Questi documenti sono il design di lavoro, non la documentazione del prodotto.

> Puoi implementare in un nuovo worktree locale che parte da `design/analisi-ct`. Riporta il codice in `design/analisi-ct` con un merge, e apri la pull request da lì.

Gli script del plugin `ct` conservano per intero il testo dei task, aggiungono file a `in:`, mostrano le caselle numerate e segnano uno step come saltato. Una skill nuova, `run-task`, esegue un task partendo dalla workday e dal suo numero.

## Documenti

1. [testo-dei-task.md](testo-dei-task.md): quando `in:` e `out:` sono marcatori e quando sono parole.
2. [script.md](script.md): `add-in.py`, `show-tasks.py`, le caselle numerate dopo ogni modifica.
3. [istruzioni-agente.md](istruzioni-agente.md): le istruzioni in fondo alla workday, la descrizione e le regole di `ct-mode`.
4. [saltato.md](saltato.md): lo stato `- [~]` per uno step che non serve.
5. [run-task.md](run-task.md): la skill `ct:run-task`.
6. [documentazione-e-test.md](documentazione-e-test.md): i documenti da aggiornare e i test.
7. [open-questions.md](open-questions.md): le domande aperte.

## Per chi implementa

Quando questi documenti non specificano qualcosa, non fermarti a chiedere all'utente. Dimostra che la tua scelta funziona, oppure implementa la soluzione più semplice. Alla fine riporta ogni scelta.
