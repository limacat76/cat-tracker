# Skill e script

## Requisiti

**Requisito.** La skill è scritta in inglese.

**Requisito.** Ci sono due livelli. Le skill le chiama l'utente. Gli script automatizzano il lavoro.

**Requisito.** Gli agenti scrivono sul tracker tramite script. Il runtime è Python 3.

**Requisito.** Se l'utente passa un file di giornata e un task specifico, l'agente usa le istruzioni in fondo a quel file.

## Skill utente

- `setup-cat-tracker`. Scrive il setup utente dei giorni lavorativi.
- `find-open-days`. Cerca gli stream con almeno un gattino. Se uno stream ha più gattini, suggerisce il merge.
- `close-day`. Chiude il giorno e sposta le checkbox non finite.
- `postpone-task`. Rinvia un'attività fuori dallo stream corrente.
- `add-task`. Aggiunge uno o più task a un tracker.
- `start-tracker`. Crea un tracker alla giornata di oggi, con uno o più task.

Esempio di invocazione di `start-tracker`: lavorare sul task JIRA-123 e copiare da JIRA-122 le attività di esempio.

Ogni skill chiama lo script omonimo per i passi deterministici.

## Script

Gli script fanno i passi deterministici: creare il tracker, aggiungere un task, barrare una checkbox, aggiungere `out:`, chiudere il giorno, unire più gattini, rinviare, cercare i gattini, aggiornare la headline, scrivere le istruzioni in fondo al workday.

```text
add-task --workday JIRA-910623/2026-12-18.md --text "La discesa dei cavoli in salita" --in discesa.md --out cavoli.md strada.md
```

`add-task` accetta uno o più task nello stesso lancio.

```text
start-tracker --context JIRA-123 --from JIRA-122
```

`start-tracker` crea `<slug-contesto>/` se manca, crea il workday di oggi con headline, checkbox e istruzioni in fondo, e mette i task dati oppure copia le attività di esempio dallo stream indicato.

## Runtime

Il runtime scelto è Python 3. La documentazione lo segnala come prerequisito.

Su questa macchina c'è Python 3.14.6. Le prove precedenti hanno verificato che Python 3 legge e scrive un workday minimale in Grok Build, in `claude -p` e in `grok -p`.

Matt Pocock, nel checkout `/Users/cat/GrokBuild/Inspirations/mattpocock/skills`, usa Node.js per gli script di repo (`scripts/check-frontmatter.mjs`, `scripts/sync-plugin-version.mjs`) e shell per gli script legati alle skill (`scripts/block-dangerous-git.sh`, `template.sh`, `hitl-loop.template.sh`).

pstack, nel plugin Cursor e nel checkout `/Users/cat/GrokBuild/Inspirations/michael-denyer/pstack-claude`, usa soprattutto TypeScript eseguito con Node (`statechart.ts`, script di `reflect`) e shell (`worktree-audit.sh`, `log.sh`). Il tooling di repo è in `.mjs`.

Questi due progetti non usano Python come runtime principale degli script. La scelta per Cat Tracker resta Python 3.

## Cosa passa dallo script

L'agente, finito un task, barra la checkbox tramite script. Non scrive altro sul workday. Non modifica le istruzioni in fondo.

Barrare, aggiungere `out:`, aggiungere un task, spostare, rinviare, chiudere il giorno, unire più gattini, cambiare l'icona della headline e scrivere le istruzioni in fondo passano dallo script. L'agente può scrivere i file `out:` del task, perché sono il prodotto del lavoro.

## Cosa dicono le istruzioni in fondo al workday

Testo in inglese, di questo tenore:

- You were given this workday file. The first line is the headline.
- Read only this workday, the current task, and the files named in `in:`.
- If the user named a specific task, that is the task for this run.
- Write results to the files named in `out:`.
- Change the workday only through the scripts.
- If the task has no `out:`, you may propose a file name and add `out:` through the script.
- Use the associated skills: `setup-cat-tracker`, `find-open-days`, `close-day`, `postpone-task`, `add-task`, `start-tracker`.
- Do not open `future-activities.md` or `future-activities/`. Do not resume postponed work. Do not mention it.

Le skill non sono ancora scritte. Questo file è solo design.
