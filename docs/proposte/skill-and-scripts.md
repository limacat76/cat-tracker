# Skill e script

## Requisiti

**Requisito.** La skill è scritta in inglese.

**Requisito.** Ci sono due livelli. Le skill le chiama l'utente. Gli script automatizzano il lavoro.

**Requisito.** Gli agenti scrivono sul tracker tramite script. Python 3 oppure Node.js è un prerequisito da segnalare nella documentazione.

## Skill utente

- `cat-tracker`. Legge una giornata, esegue un task, propone il merge se ci sono più gattini.
- `setup-cat-tracker`. Scrive il setup utente dei giorni lavorativi.
- `find-open-days`. Wrappa lo script omonimo.
- `close-day`. Wrappa lo script omonimo.
- `postpone-task`. Wrappa lo script omonimo.

## Script

Gli script fanno i passi deterministici: aggiungere un task, barrare una checkbox, aggiungere `out:`, chiudere il giorno, rinviare, cercare i gattini, aggiornare la headline.

Un esempio illustrativo, non definitivo:

```text
add-task --workday JIRA-910623/2026-12-18.md --text "La discesa dei cavoli in salita" --in discesa.md --out cavoli.md strada.md
```

## Runtime

Le prove su questa macchina stanno in [domande aperte](../domande-aperte.md) e nel report interno delle prove. Finché il runtime non è scelto, la documentazione può dire che serve Python 3 oppure Node.js.

Su questa macchina ci sono Python 3.14.6 e Node.js v26.3.1. Ci sono anche `grok` 2.0.21 e `claude` 2.1.346.

## Cosa passa dallo script

L'agente, finito un task, barra la checkbox tramite script. Non scrive altro sul workday.

Barrare, aggiungere `out:`, spostare, rinviare, chiudere il giorno e cambiare l'icona della headline passano dallo script. L'agente può scrivere i file `out:` del task, perché sono il prodotto del lavoro.

## Cosa la skill dice all'agente

Testo in inglese, di questo tenore:

- Read only the current workday, the current task, and the files named in `in:`.
- The first line is the headline. It is enough.
- Do not open `future-activities.md` or `future-activities/`. Do not resume postponed work. Do not mention it.
- Write results to the files named in `out:`.
- Change the workday only through the scripts.
- If the task has no `out:`, you may propose a file name and add `out:` through the script.

La skill non è ancora scritta. Questo file è solo design.
