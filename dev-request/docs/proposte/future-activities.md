# Attività future

## Requisiti

**Requisito.** Il lavoro che non entra nello stream corrente va in `future-activities.md`, che referenzia file in `<slug-contesto>/future-activities/`.

**Requisito.** Se un'attività è sotto `future-activities.md`, non ci si ritorna.

**Requisito.** Esiste `postpone-task`. Scrive il contesto dell'attività futura.

**Requisito.** Il file sta fisicamente nello stream corrente. Il destinatario è un lavoro futuro fuori da quello stream.

## Cosa non fare

Durante il lavoro corrente l'agente non apre `future-activities.md`. Non apre `future-activities/`. Non ripropone quelle attività. Non le esegue. Non chiede quando si faranno. Non le rimette nel workday.

Questo vale anche se l'agente ricorda il problema. Un'attività rinviata è fuori da questa storia, come una nota "non in questo ticket" in fondo a un task. Il reminder in fondo al workday ripete questo divieto.

## Esempio

L'agente dice che l'elefante ha mangiato troppo. L'utente dice `/postpone-task` mettere a dieta l'elefante. L'agente scrive le impressioni in `future-activities/elefante-a-dieta.md`. Aggiorna `future-activities.md`. Il lavoro di dieta si farà in un nuovo stream, fuori scope. L'utente potrà usare quella directory e quei file.

## File

`<slug-contesto>/future-activities.md` è l'indice.

```markdown
# Future activities

Do not resume these. They are out of scope for the current stream.

- [ ] mettere a dieta l'elefante. see `future-activities/elefante-a-dieta.md`
```

Ogni voce punta a un file in `future-activities/`. Quel file tiene il contesto, ispirato alla skill `handoff`:

- data e ora del rinvio
- perché è fuori da questo stream
- path già esistenti da non copiare
- skill suggerite, se servono

I file in `future-activities/` non sono workday. Non hanno headline.

## Comando postpone-task

```text
postpone-task --context JIRA-910623 --text "mettere a dieta l'elefante"
postpone-task --context JIRA-910623 --from 2026-12-18 --task 2
```

`--context` è lo stream.

`--text` descrive un'attività nuova. Non serve una checkbox. Un subagente può aver scoperto un problema urgente. Lo propone l'utente, oppure lo capisce l'agente.

`--from` e `--task` servono solo se si rinvia una checkbox già presente nel workday.

Di solito `postpone-task` serve alle verifiche che scoprono un problema urgente.

Lo script:

1. Scrive il file in `future-activities/`.
2. Aggiunge la voce in `future-activities.md`.
3. Toglie la checkbox dal workday, se il rinvio parte da una checkbox.

Se quel rinvio toglie l'ultimo task, il giorno può restare aperto e senza checkbox. Non si chiude da solo.

L'agente non modifica a mano `future-activities.md`. Passa da `postpone-task`.

## Ripresa

Si riprende solo se l'utente lo chiede.

Allora si sposta il file di handoff fuori da `future-activities/`, si toglie la voce da `future-activities.md`, e si inserisce nel giorno col gattino una riga con `in:` che punta a quel file.

Finché l'utente non chiede la ripresa, il divieto resta.
