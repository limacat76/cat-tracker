# Giorni e ricerca degli stream

## Un solo giorno aperto

**Requisito.** `start-tracker.py` rifiuta di creare un giorno se lo stream ne ha già uno aperto. L'errore dice quale.

```text
JIRA-910623 already has an open day: 2026-12-17
```

**Perché.** Lo script garantisce che uno stream abbia un solo giorno aperto.

**Requisito.** Quando si aggiunge un task a uno stream senza giorni aperti, l'agente crea il giorno con `start-tracker.py`. Il giorno è oggi, oppure il giorno lavorativo successivo se quello di oggi è già `⭐️`.

**Perché.** `close-day.py` non crea il giorno successivo quando tutti i task sono finiti.

**Requisito.** La scelta del giorno sta in `start-tracker.py`: senza `--day`, lo script usa oggi, o il giorno lavorativo successivo se quello di oggi è chiuso. L'agente non calcola date.

## Chiusura in ritardo

**Requisito.** Senza `--to`, `close-day.py` non porta i task in un giorno passato. Se il giorno lavorativo dopo quello chiuso è prima di oggi, la destinazione è oggi, o il primo giorno lavorativo successivo se oggi non è lavorativo.

| Giorno chiuso | Oggi | Destinazione |
|---|---|---|
| giovedì 2026-12-17 | giovedì 2026-12-17 | venerdì 2026-12-18 |
| giovedì 2026-12-17 | lunedì 2026-12-28 | lunedì 2026-12-28 |
| giovedì 2026-12-17 | domenica 2026-12-27 | lunedì 2026-12-28 |

**Requisito.** In questo caso `close-day.py` sceglie il giorno con `merge_destination`, la funzione di `merge-days.py`. Se il giorno di oggi è già chiuso, la destinazione è il giorno lavorativo successivo.

## Ricerca degli stream

**Requisito.** `find-open-days.py` e la ricerca di uno stream per nome in `--context` non entrano nelle directory nascoste e in `node_modules`.

**Perché.** `ct-mode` lancia la ricerca a ogni avvio, e in un progetto grande visitare tutto l'albero richiede molti secondi. Le directory nascoste contengono anche copie degli stream, come i worktree sotto `.claude/`.

**Requisito.** La regola vale per le directory sotto il punto di partenza. La ricerca funziona quindi anche quando parte da un worktree dentro `.claude/`, e un percorso esplicito in `--context` è sempre valido.

**Requisito.** Le due ricerche usano una sola funzione, che scarta queste directory prima di entrarci, per esempio con `os.walk`. `future-activities` resta esclusa.
