# Skill e `ct:mode`

**Requisito.** Esiste una skill `ct:mode` che fa da cappello alle altre e toglie le duplicazioni. Il modello è `df-mode` di Duck Flamingo.

`ct:ct-mode`

**Requisito.** Le skill restano in inglese, come il resto del plugin.

## Struttura

**Requisito.** `skills/mode/SKILL.md` contiene le [regole comuni](#regole-comuni), la tabella [dalla richiesta al comando](#dalla-richiesta-al-comando) e il rimando al formato della giornata.

**Requisito.** `references/workday-format.md` esiste in una sola copia, in `skills/mode/references/`.

**Requisito.** Ogni altra skill comincia con questa riga, e poi contiene solo i passi e le opzioni che riguardano lei:

```markdown
Read [mode](../mode/SKILL.md) first. Its rules apply to every step.
```

**Requisito.** `ct:mode` definisce `<scripts>` come la directory `../../scripts` rispetto alla propria. Le altre skill scrivono i comandi nella forma `python3 <scripts>/add-task.py`.

Va testata per bene con opus, sonnet e haiku

## Regole comuni

**Requisito.** `ct:mode` contiene queste regole, e nessun'altra skill le ripete:

| Tema | Regola |
|---|---|
| Directory | L'agente resta nella directory di lavoro e chiama gli script per percorso, senza `cd` |
| Modifiche | L'agente cambia la giornata solo con gli script. L'utente può modificarla a mano |
| Stream | `--context` è il percorso dello stream, o lo slug se non è ambiguo. Se lo stream non è chiaro, l'agente chiede il percorso |
| Numeri | `--task` e `--parent` contano le checkbox da 1, nell'ordine del file, step compresi. L'agente rilegge l'elenco prima di usare un numero e dopo ogni modifica |
| Posizione | `--at` e `--parent` seguono le stesse regole in `add-task.py` e `move-task.py` |
| Spostamenti | L'agente sposta i task con `move-task.py` e non lascia il lavoro all'utente |
| Attività future | L'agente non apre `future-activities.md` e `future-activities/` durante il lavoro corrente |
| Ricerca | L'agente trova i file di uno stream elencando la directory, perché gli strumenti di ricerca basati su ripgrep saltano i [file ignorati da git](gitignore.md) |
| Risultato | L'agente mostra l'output dello script |

## Dalla richiesta al comando

**Requisito.** `ct:mode` associa le richieste in linguaggio naturale alle skill e agli script che non hanno una skill:

| Richiesta | Comando |
|---|---|
| Iniziare uno stream | skill `start-tracker` |
| Aggiungere task o step | skill `add-task` |
| Rinviare un lavoro | skill `postpone-task` |
| Chiudere la giornata | skill `close-day` |
| Vedere le giornate aperte | skill `find-open-days` |
| Scegliere i giorni lavorativi | skill `setup-cat-tracker` |
| Spuntare un task | `check-task.py --workday <file> --task <n>` |
| Spostare un task | `move-task.py --workday <file> --task <n>`, con `--at` e `--parent` se servono |
| Aggiungere un file `out:` | `add-out.py --workday <file> --task <n> --out <file>` |
| Unire le giornate aperte di uno stream | `merge-days.py --context <stream>`, dopo il sì dell'utente |

**Requisito.** La `description` di `ct:mode` cita Cat-Tracker, `/ct:mode` e le richieste senza una skill propria: spuntare, spostare, aggiungere un `out:`, unire giornate.

**Perché.** L'agente sceglie una skill dalla descrizione, e il nome `mode` da solo non dice nulla.

Che cosa succede quando l'utente lancia `/ct:mode` da solo è la [domanda 2](open-questions.md#2-che-cosa-fa-ctmode-quando-lutente-lo-lancia).

## Test

**Requisito.** I test sulle skill verificano la struttura:

- ogni skill diversa da `mode` rimanda a `../mode/SKILL.md`
- `workday-format.md` esiste solo in `skills/mode/references/`
- ogni script `.py` citato nelle skill esiste in `scripts/`
