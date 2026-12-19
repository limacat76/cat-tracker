# Skill e script

## Requisiti

**Requisito.** La skill è scritta in inglese.

**Requisito.** Le skill sono scritte con progressive disclosure. Vedi [progressive disclosure](progressive-disclosure.md).

**Requisito.** Ci sono due livelli. Le skill le chiama l'utente. Gli script automatizzano il lavoro.

**Requisito.** Gli agenti scrivono sul tracker tramite script. Il runtime è Python 3.

**Requisito.** Se l'utente passa un file di giornata e un task specifico, l'agente usa il reminder in fondo a quel file.

## Skill utente

- `setup-cat-tracker`. Scrive il setup dei giorni lavorativi. Chiede se scrivere il file utente o l'override di questo progetto.
- `find-open-days`. Cerca gli stream con almeno un gattino. Se uno stream ha più gattini, suggerisce il merge. Dopo il sì, chiama `merge-days`.
- `close-day`. Chiude il giorno e sposta le checkbox non finite.
- `postpone-task`. Rinvia un'attività fuori dallo stream corrente.
- `add-task`. Aggiunge uno o più task a un tracker.
- `start-tracker`. Scaffolding. Crea un tracker con un solo giorno, oggi o la data scelta, e uno o più task.

Ogni skill chiama lo script per i passi deterministici. `SKILL.md` resta corto. Il formato del workday sta in `references/workday-format.md`.

## Script

Gli script fanno i passi deterministici: creare il tracker, aggiungere un task, spostare un task già scritto, barrare una checkbox, aggiungere `out:`, chiudere il giorno, unire più gattini, rinviare, cercare i gattini, aggiornare la headline, scrivere il reminder in fondo al workday.

```text
add-task --workday JIRA-910623/2026-12-18.md --text "La discesa dei cavoli in salita" --in discesa.md --out cavoli.md strada.md
```

`add-task` accetta uno o più task nello stesso lancio.

Senza `--at`, aggiunge in coda: alla fine della giornata, oppure alla fine dei figli con `--parent`. `--at <n>` inserisce in posizione 1-based tra i fratelli. Senza `--parent`, i fratelli sono il primo livello. Con `--parent`, i fratelli sono i figli di quel padre. Più `--text` con `--at` entrano in ordine a partire da `--at`. `--at` fuori intervallo si rifiuta e non modifica il file. `--at` uguale al numero di fratelli più uno equivale alla coda.

`move-task` sposta un task già scritto. Non è una skill utente. `--task` è il numero 1-based in ordine di file, come `check-task`. `--at` e `--parent` usano lo stesso modello di `add-task`. Senza `--parent`, la destinazione è il primo livello. Con `--parent`, la destinazione sono i figli di quel padre. Lo script toglie il task, poi `--at` vale sulla lista dei fratelli di destinazione. Senza `--at`, il task va in coda a quei fratelli. I figli si spostano col task. `--at` fuori intervallo si rifiuta e non modifica il file. Un task non può finire sotto se stesso o sotto un proprio discendente.

```text
move-task --workday JIRA-910623/2026-12-18.md --task 3 --at 1
```

Non c'è un ordinamento automatico per file o per stato.

## start-tracker

```text
/start-tracker voglio fare lo stream metti-a-dieta-lelefante copia da veterinario-per-la-scimmia
start-tracker --context metti-a-dieta-lelefante --from veterinario-per-la-scimmia
```

`start-tracker` crea `<slug-contesto>/` se manca. Crea un solo workday. La data è oggi, oppure la data scelta dall'utente.

Senza `--from`, mette i task detti dall'utente.

Con `--from`, legge le checkbox di tutte le giornate dello stream di origine, aperte e chiuse. Le ripropone come step di intento sul nuovo giorno, di nuovo `- [ ]`. Non copia i file di input e output. Quei path restano sulla riga, da popolare. L'utente poi corregge i testi. Esempio: l'elefante non è il veterinario o il dietologo.

Uno stream modello, per esempio `chiamare-esperto-per-animale`, può già avere i task pronti da copiare.

Non copia `future-activities`. Non riapre i giorni dello stream di origine.

## merge-days

Il merge lo esegue lo script dedicato `merge-days`. Non è una skill utente. `find-open-days` lo suggerisce. Dopo il sì, lo chiama.

```text
merge-days --context JIRA-910623
```

`close-day` chiude un giorno e manda il lavoro aperto al giorno lavorativo dopo. Il merge raccoglie più giorni col gattino verso oggi, o verso il giorno dopo se oggi è già chiuso.

## Runtime

Il runtime scelto è Python 3. La documentazione lo segnala come prerequisito.

Su questa macchina c'è Python 3.14.6. Le prove precedenti hanno verificato che Python 3 legge e scrive un workday minimale in Grok Build, in `claude -p` e in `grok -p`.

Matt Pocock, nel checkout `/Users/cat/GrokBuild/Inspirations/mattpocock/skills`, usa Node.js per gli script di repo (`scripts/check-frontmatter.mjs`, `scripts/sync-plugin-version.mjs`) e shell per gli script legati alle skill (`scripts/block-dangerous-git.sh`, `template.sh`, `hitl-loop.template.sh`).

pstack, nel plugin Cursor e nel checkout `/Users/cat/GrokBuild/Inspirations/michael-denyer/pstack-claude`, usa soprattutto TypeScript eseguito con Node (`statechart.ts`, script di `reflect`) e shell (`worktree-audit.sh`, `log.sh`). Il tooling di repo è in `.mjs`.

Questi due progetti non usano Python come runtime principale degli script. La scelta per Cat Tracker resta Python 3.

## Cosa passa dallo script

L'agente, finito un task, barra la checkbox tramite script. Non scrive altro sul workday. Non modifica il reminder in fondo.

Barrare, aggiungere `out:`, aggiungere un task, spostare un task, rinviare, chiudere il giorno, unire più gattini, cambiare l'icona della headline e scrivere il reminder passano dallo script. L'agente può scrivere i file `out:` del task, perché sono il prodotto del lavoro.

L'utente può barrare, aggiungere o riordinare a mano. È un'eccezione. L'agente resta l'unico che deve passare dagli script. Per spostare un task già scritto, l'agente chiama `move-task`. Non lascia lo spostamento all'utente. Se l'utente barra a mano la checkbox del lavoro in corso, l'agente lo annota nel report finale e non chiede. Se l'utente riordina mentre l'agente lavora, l'agente rilegge la lista e cerca di fare il lavoro migliore possibile.

## Reminder in fondo al workday

Testo riprovato con Haiku, in inglese. File di formato assente e presente.

```markdown
## Agent instructions

Read this workday and the task you were given. The first line is the headline.
Write results only to `out:` files. Change this file only through the tracker scripts.
Do not open `future-activities`. If present, read the skill file `references/workday-format.md`.
```

Il dettaglio sta in `references/workday-format.md`. Vedi [formato del workday](formato-workday.md).

Le skill non sono ancora scritte. Questo file è solo design.
