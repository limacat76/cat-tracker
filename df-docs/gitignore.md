# `.gitignore` negli stream nuovi

**Requisito.** Quando `start-tracker` crea la directory di uno stream, scrive in quella directory un file `.gitignore` con contenuto `*`. È la tecnica che ruff usa per `.ruff_cache/`.

**Requisito.** Lo script scrive il file ovunque si trovi lo stream, senza controllare se c'è un repository git.

**Perché.** Lo script resta semplice, senza tooling in più.

**Requisito.** Solo la directory dello stream riceve il `.gitignore`. `future-activities/` e le directory `.claude/`, `.grok/` e `.cursor/` create da `setup-cat-tracker --project` non ne ricevono uno.

**Perché.** Il `.gitignore` dello stream copre già `future-activities/`. Se l'utente lo cancella per versionare lo stream, anche le attività future devono essere versionate. In `.claude/`, `.grok/` e `.cursor/` un `*` nasconderebbe a git anche le impostazioni e le skill di progetto aggiunte dopo.

## Comportamento

**Requisito.** Il file contiene la sola riga `*`, con l'a capo finale. La regola copre anche il `.gitignore` stesso, quindi `git status` resta pulito.

**Requisito.** Lo script scrive il file solo nel momento in cui crea la directory. Se la directory esiste già, non aggiunge e non modifica nessun `.gitignore`.

**Perché.** Chi vuole versionare uno stream cancella il `.gitignore`, e nessuno script lo ricrea.

**Requisito.** Con `--context streams/nuovo`, se manca anche `streams/`, il `.gitignore` va solo in `streams/nuovo/`.

**Perché.** Git non mostra le directory che contengono solo file ignorati.

## Cosa vede l'utente

**Requisito.** Quando scrive il `.gitignore`, `start-tracker.py` stampa una seconda riga dopo il percorso della giornata: `ignored by git: <percorso del .gitignore>`. La skill `start-tracker` riferisce all'utente che lo stream è fuori da git, e che per versionarlo basta cancellare quel file.

**Requisito.** `docs/usage.md` spiega la stessa cosa e avverte che gli stream ignorati si perdono, senza conferma, con `git worktree remove` e con `git clean -X`. `docs/format.md` aggiunge `.gitignore` allo schema della directory dello stream.

La regola per l'agente che cerca file ignorati è in [skill.md](skill.md#regole-comuni).

## Test

**Requisito.** I test coprono questi casi:

| Caso | Risultato atteso |
|---|---|
| Stream nuovo in un repository git | `.gitignore` con `*`, `git status --porcelain` vuoto, riga `ignored by git:` nell'output |
| Stream nuovo fuori da git | `.gitignore` con `*` |
| Stream nuovo in `streams/nuovo`, senza `streams/` | `.gitignore` solo in `streams/nuovo/` |
| `start-tracker` in una directory che esiste già | nessun `.gitignore` creato o modificato, nessuna riga `ignored by git:` |
| `close-day` e `postpone-task` dopo che l'utente ha cancellato il `.gitignore` | nessun `.gitignore` ricreato |
| `setup-cat-tracker --project` | nessun `.gitignore` |
