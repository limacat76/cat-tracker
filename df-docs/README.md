# Design: `ct` 0.4.0, eseguire un task dalla workday

> Rimuovi `df-docs/` prima della pull request. Questi documenti sono il design di lavoro, non la documentazione del prodotto.

> Puoi implementare in un nuovo worktree locale che parte da `design/analisi-ct`. Riporta il codice in `design/analisi-ct` con un merge, e apri la pull request da lì.

Gli script del plugin `ct` scrivono un numero davanti a ogni task della workday, ne conservano per intero il testo, aggiungono file a `in:` e riaprono le caselle spuntate. L'utente incolla la riga di un task nel prompt, e una skill nuova, `run-task`, dice all'agente come eseguirlo.

## Documenti

1. [numeri.md](numeri.md): il numero scritto davanti a ogni task.
2. [testo-dei-task.md](testo-dei-task.md): quando `in:` e `out:` sono marcatori e quando sono parole.
3. [script.md](script.md): `add-in.py`, `show-tasks.py`, `check-task.py --reopen`, le caselle stampate dopo ogni modifica.
4. [istruzioni-agente.md](istruzioni-agente.md): le istruzioni in fondo alla workday, la descrizione e le regole di `ct-mode`.
5. [run-task.md](run-task.md): come l'utente indica un task e come l'agente lo esegue.
6. [documentazione-e-test.md](documentazione-e-test.md): i documenti da aggiornare e i test.
7. [open-questions.md](open-questions.md): le domande aperte.

## Per chi implementa

Quando questi documenti non specificano qualcosa, non fermarti a chiedere all'utente. Dimostra che la tua scelta funziona, oppure implementa la soluzione più semplice. Alla fine riporta ogni scelta.
