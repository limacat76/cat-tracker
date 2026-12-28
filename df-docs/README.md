# Design: `ct:import-task` e regole sui giorni aperti

> Rimuovi `df-docs/` prima della pull request. Questi documenti sono il design di lavoro, non la documentazione del prodotto.

> Puoi implementare in un nuovo worktree locale che parte da `design/handoff-in-ct`. Riporta il codice in `design/handoff-in-ct` con un merge, e apri la pull request da lì.

Il plugin `ct` riceve una skill che importa in uno stream i task scritti in formato libero. Gli script tengono un solo giorno aperto per stream, e la skill `add-task` dice come scrivere un task.

## Documenti

1. [import-task.md](import-task.md): la skill `ct:import-task`.
2. [add-task.md](add-task.md): le regole di scrittura, i promemoria, `--done`.
3. [giorni-e-ricerca.md](giorni-e-ricerca.md): il giorno aperto, la chiusura in ritardo, la ricerca degli stream.
4. [documentazione-e-test.md](documentazione-e-test.md): i documenti da aggiornare e i test.
5. [open-questions.md](open-questions.md): le domande aperte.

## Per chi implementa

Quando questi documenti non specificano qualcosa, non fermarti a chiedere all'utente. Dimostra che la tua scelta funziona, oppure implementa la soluzione più semplice. Alla fine riporta ogni scelta.
