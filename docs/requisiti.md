# Requisiti

Questo file registra i requisiti. Le proposte stanno in [docs/proposte](proposte/README.md).

## Scopo

Il sistema è leggero. Serve a tracciare il lavoro in task.

Si usa dentro harness testuali. Un harness testuale è un agente a riga di comando o in chat, come Grok Build, la CLI `grok`, o Claude Code. L'utente invoca una skill. La skill chiama gli script. Gli script leggono e scrivono i file del tracker.

Se l'utente passa direttamente un file di giornata e un task specifico, l'agente legge le istruzioni in fondo a quel file. Da quelle istruzioni ricava che è stato invocato per quell'esecuzione e che deve usare le skill associate.

## Supporto

Il sistema si basa su directory e file.

Le directory possono non essere versionate.

Le directory possono stare fuori dal progetto di codice a cui si riferiscono.

## Stream e contesto

Ogni stream di lavoro ha uno `<slug-contesto>`. Comandi e agenti ricevono quel contesto come parametro.

## File di giornata

Uno o più file sono i file di giornata (workday).

Ogni file di giornata ha una headline `<slug-contesto> - <data> - <icona>`. La headline è la prima riga. Non servono commenti HTML sotto la headline.

Dopo la headline vengono le checkbox. In fondo al file stanno le istruzioni per gli agenti, in inglese.

Il gattino marca un giorno aperto. La stellina marca un giorno chiuso.

Ogni file di giornata ha una o più checkbox con i file in todo.

Le checkbox possono essere ad albero, anche a più livelli.

## Descrizioni minime

Le descrizioni dei workday sono volutamente minime.

Ogni task deve essere semplice.

Un agente che legge il workday non deve inquinarsi con dati inutili. Esempi di dati da tenere fuori dalla lettura sono i risultati e lo stato di altre attività.

Un agente non deve inquinare il workday. Le istruzioni in fondo sono regole fisse, non esiti e non stato di esecuzione.

## Input e output

Ogni attività può referenziare file in input e file in output.

Esempio dato:

```text
- [ ] calcolare la radice quadrata di -2 usando `formula_che_ci_hanno_insegnato_gli_alieni.md` mettere i risultati in `risultato.md` e le osservazioni in `difficolta_ad_applicare_la_formula_aliena.md`
```

I marker sulla riga sono `in:` e `out:`.

## Lingua e invocazione

La skill è scritta in inglese. Deve poter essere usata da utenti di altre lingue.

Ci sono due livelli. Le skill le chiama l'utente. Gli script automatizzano il lavoro.

Le skill utente sono `setup-cat-tracker`, `find-open-days`, `close-day`, `postpone-task`, `add-task` e `start-tracker`.

Gli agenti scrivono sul tracker tramite script. Il runtime è Python 3. La documentazione lo segnala come prerequisito.

## Attività future

Il lavoro che non entra nello stream corrente va in `future-activities.md` e in `<slug-contesto>/future-activities/`. Il file sta in quello stream. Il destinatario è un lavoro futuro fuori da quello stream.

Se un'attività è sotto `future-activities.md`, non ci si ritorna. Non si ripropone. Non si esegue. Non si legge durante il lavoro corrente.

Esiste `postpone-task`. Scrive il contesto di un'attività futura. Può nascere anche senza una checkbox già presente.

## Chiusura della giornata

Deve esistere `close-day`. Chiude il giorno.

Il comando sposta solo le checkbox non finite su un'altra giornata. Un esempio di destinazione è la prossima giornata lavorativa.

`close-day` chiude anche se oggi non è un giorno lavorativo.

Uno stream può avere più giorni col gattino. Il merge sposta solo le checkbox non finite e chiude i giorni vecchi con la stellina. `find-open-days` suggerisce quel merge quando trova più gattini.

## Giorni aperti

Esiste `find-open-days`. Cerca, sotto una directory radice, gli stream che hanno almeno un gattino. Esiste anche come skill che wrappa il comando.

Senza path, cerca nella directory corrente.

## Giorni lavorativi

I giorni lavorativi di default sono lunedì, martedì, mercoledì, giovedì e venerdì.

Sabato e domenica sono giorni lavorativi solo se il setup utente lo ha voluto.

Le festività si ignorano.

Setup iniziale, o assenza di setup, significa lunedì-venerdì.

Il setup sta sull'utente, come fa `setup-pstack`.

## Attività ad albero in chiusura

Se un'attività ha sottoattività, nel giorno che si chiude l'attività principale resta, con un trattino al posto della X.

Nel copiare quell'attività principale si copiano solo gli step non ancora chiusi.

## Cosa questo file non decide

Il dettaglio degli script, i flag di `add-task` e `start-tracker`, e il path esatto del file di setup per ogni harness stanno in [docs/proposte](proposte/README.md) e in [domande aperte](domande-aperte.md).
