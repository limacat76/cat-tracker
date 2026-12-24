# Skill e `ct:ct-mode`

**Requisito.** Esiste una skill `ct:ct-mode` che fa da cappello alle altre e toglie le duplicazioni. Il modello è `df-mode` di Duck Flamingo.

**Requisito.** Le skill restano in inglese, come il resto del plugin.

## Struttura

**Requisito.** `skills/ct-mode/SKILL.md` contiene le [regole comuni](#regole-comuni), la tabella [dalla richiesta al comando](#dalla-richiesta-al-comando) e il rimando al formato della giornata.

**Requisito.** `references/workday-format.md` esiste in una sola copia, in `skills/ct-mode/references/`.

**Requisito.** Ogni altra skill comincia con questa riga, e poi contiene solo i passi e le opzioni che riguardano lei:

```markdown
Read [ct-mode](../ct-mode/SKILL.md) first. Its rules apply to every step.
```

**Requisito.** `ct:ct-mode` definisce `<scripts>` come la directory `../../scripts` rispetto alla propria. Le altre skill scrivono i comandi nella forma `python3 <scripts>/add-task.py`.

**Requisito.** `ct:ct-mode` dice all'agente di scrivere per intero il percorso assoluto di `<scripts>` in ogni comando, senza variabili di shell.

**Perché.** I permessi concessi a un comando non riconoscono `python3 $S/add-task.py`, e l'utente riceve una richiesta in più.

## Avvio

**Requisito.** Quando l'utente lancia `/ct:ct-mode`, l'agente esegue `find-open-days.py`, mostra gli stream aperti e chiede su quale lavorare se sono più di uno.

**Requisito.** Per il resto della chat l'agente traduce le richieste nei [comandi](#dalla-richiesta-al-comando) e spunta un task quando lo ha finito e verificato. Aggiunge, rinvia, unisce e chiude solo quando l'utente lo chiede.

**Requisito.** Quando l'agente legge `ct:ct-mode` perché un'altra skill lo rimanda lì, salta l'avvio e applica solo le regole.

## Regole comuni

**Requisito.** `ct:ct-mode` contiene queste regole, e nessun'altra skill le ripete:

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

**Requisito.** `ct:ct-mode` associa le richieste in linguaggio naturale alle skill e agli script che non hanno una skill:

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

**Requisito.** La `description` di `ct:ct-mode` cita Cat-Tracker, `/ct:ct-mode` e le richieste senza una skill propria: spuntare, spostare, aggiungere un `out:`, unire giornate.

**Perché.** L'agente sceglie una skill dalla descrizione, e il nome `ct-mode` da solo non dice che cosa fa.

## Test

**Requisito.** I test sulle skill verificano la struttura:

- ogni skill diversa da `ct-mode` rimanda a `../ct-mode/SKILL.md`
- `workday-format.md` esiste solo in `skills/ct-mode/references/`
- ogni script `.py` citato nelle skill esiste in `scripts/`

**Requisito.** Le skill sono provate con Opus, Sonnet e Haiku.

**Requisito.** Ogni scenario gira tre volte per modello con `claude -p --plugin-dir <plugin>`, in un repository temporaneo con due stream aperti e ignorati da git. L'opzione `--setting-sources project` tiene fuori i plugin installati.

| Scenario | Risultato atteso |
|---|---|
| `/ct:add-task` con un task da mettere per primo | il task è il primo della lista, gli altri non cambiano |
| Richiesta in linguaggio naturale: spuntare un task e spostarne un altro in fondo | l'agente carica `ct:ct-mode`, stato e ordine sono giusti |
| `/ct:ct-mode` | l'agente elenca i due stream, chiede quale usare e non modifica nulla |
| `/ct:start-tracker` con uno stream nuovo | l'agente crea lo stream e dice come versionarlo |

In tutti gli scenari l'agente non modifica la giornata a mano e chiama gli script con il percorso assoluto.
