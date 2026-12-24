# `.gitignore` nelle directory create

**Requisito.** Quando Cat-Tracker crea una directory, scrive in quella directory un file `.gitignore` con contenuto `*`. È la tecnica che ruff usa per `.ruff_cache/`.

Quali directory sono comprese è la [domanda 1](open-questions.md#1-quali-directory-ricevono-il-gitignore).

## Comportamento

**Requisito.** Il file contiene la sola riga `*`, con l'a capo finale. La regola copre anche il `.gitignore` stesso, quindi `git status` resta pulito.

**Requisito.** Lo script scrive il file solo nel momento in cui crea la directory. Se la directory esiste già, non aggiunge e non modifica nessun `.gitignore`.

**Perché.** Chi vuole versionare uno stream cancella il `.gitignore`, e nessuno script lo ricrea.

**Proposta.** Il progetto ha un suo git se la directory da creare, o una delle directory che la contengono, ha una voce `.git`. La voce può essere una directory o un file. La ricerca parte dalla directory da creare, non dalla directory di lavoro.

Nah, non mi piace la ricerca di file .git, facciamo direttamente che mettere un .gitignore con *, così evitiamo troppo tooling. Keep It Simple Silly.

**Perché.** Nei worktree e nei submodule `.git` è un file. Leggere il filesystem non richiede il comando `git`, e `--context` può indicare un percorso fuori dalla directory di lavoro.

**Requisito.** Con `--context streams/nuovo`, se manca anche `streams/`, il `.gitignore` va solo in `streams/nuovo/`.

**Perché.** Git non mostra le directory che contengono solo file ignorati.

## Cosa vede l'utente

**Requisito.** Quando scrive il `.gitignore`, `start-tracker.py` stampa una seconda riga dopo il percorso della giornata: `ignored by git: <percorso del .gitignore>`. La skill `start-tracker` riferisce all'utente che lo stream è fuori da git, e che per versionarlo basta cancellare quel file.

**Requisito.** `docs/usage.md` spiega la stessa cosa e avverte che gli stream ignorati si perdono, senza conferma, con `git worktree remove` e con `git clean -X`. `docs/format.md` aggiunge `.gitignore` allo schema della directory dello stream.

La regola per l'agente che cerca file ignorati è in [skill.md](skill.md#regole-comuni).

## Test

**Proposta.** I test coprono questi casi:

| Caso | Risultato atteso |
|---|---|
| Stream nuovo in un repository git | `.gitignore` con `*`, `git status --porcelain` vuoto |
| Stream nuovo dove `.git` è un file | `.gitignore` con `*` |
| Stream nuovo fuori da git | nessun `.gitignore` |
| Giornata nuova in una directory che esiste già | nessun `.gitignore` creato o modificato |

Rivediamo questa sezione