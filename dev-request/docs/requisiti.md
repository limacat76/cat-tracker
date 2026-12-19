# Requisiti

Questo file registra i requisiti. Le proposte stanno in [docs/proposte](proposte/README.md).

## Scopo

Il sistema è leggero. Serve a tracciare il lavoro in task.

Si usa dentro harness testuali. Un harness testuale è un agente a riga di comando o in chat, come Grok Build, la CLI `grok`, o Claude Code. L'utente invoca una skill. La skill chiama gli script. Gli script leggono e scrivono i file del tracker.

Se l'utente passa direttamente un file di giornata e un task specifico, l'agente legge il reminder in fondo a quel file. Dal reminder ricava che è stato invocato per quell'esecuzione. Il formato completo sta nel file della skill `references/workday-format.md`.

## Supporto

Il sistema si basa su directory e file.

Le directory possono non essere versionate.

Le directory possono stare fuori dal progetto di codice a cui si riferiscono.

## Stream e contesto

Ogni stream di lavoro ha uno `<slug-contesto>`. Comandi e agenti ricevono quel contesto come parametro.

## File di giornata

Uno o più file sono i file di giornata (workday).

Ogni file di giornata ha una headline `<slug-contesto> - <data> - <icona>`. La headline è la prima riga. Non servono commenti HTML sotto la headline.

Dopo la headline vengono le checkbox. In fondo al file sta un reminder corto per gli agenti, in inglese, di tre o quattro righe. Il reminder rimanda al file di formato nella skill.

Il gattino marca un giorno aperto. La stellina marca un giorno chiuso.

Alla creazione, ogni file di giornata ha una o più checkbox con i file in todo.

Dopo che `postpone-task` ha tolto l'ultimo task, un giorno aperto può restare senza checkbox. Non è un failure state. Quel giorno equivale a un giorno aperto con tutte le checkbox barrate. L'utente può aggiungervi task.

Le checkbox possono essere ad albero, anche a più livelli.

## Descrizioni minime

Le descrizioni dei workday sono volutamente minime.

Ogni task deve essere semplice.

Un agente che legge il workday non deve inquinarsi con dati inutili. Esempi di dati da tenere fuori dalla lettura sono i risultati e lo stato di altre attività.

Un agente non deve inquinare il workday. Il reminder in fondo è un promemoria fisso, non un manuale, non un esito e non stato di esecuzione.

## Input e output

Ogni attività può referenziare file in input e file in output.

Esempio dato:

```text
- [ ] calcolare la radice quadrata di -2 usando `formula_che_ci_hanno_insegnato_gli_alieni.md` mettere i risultati in `risultato.md` e le osservazioni in `difficolta_ad_applicare_la_formula_aliena.md`
```

I marker sulla riga sono `in:` e `out:`.

## Lingua e invocazione

La skill è scritta in inglese. Deve poter essere usata da utenti di altre lingue.

Le skill sono scritte con progressive disclosure. Vedi [progressive disclosure](proposte/progressive-disclosure.md).

Ci sono due livelli. Le skill le chiama l'utente. Gli script automatizzano il lavoro.

Le skill utente sono `setup-cat-tracker`, `find-open-days`, `close-day`, `postpone-task`, `add-task` e `start-tracker`.

`move-task`, `merge-days`, `check-task` e `add-out` sono script. Non sono skill utente.

`start-tracker` è una skill di scaffolding. Crea un solo giorno, oggi o la data scelta. Se copia da un altro stream, ripropone gli step di intento di tutte le giornate, anche chiuse. Copia le checkbox. Non copia i file.

Gli agenti scrivono sul tracker tramite script. Il runtime è Python 3. La documentazione lo segnala come prerequisito.

L'utente può barrare, aggiungere o riordinare a mano. È un'eccezione. L'agente resta l'unico che deve passare dagli script. Per spostare un task già scritto, l'agente chiama `move-task`. Se l'utente barra a mano la checkbox del lavoro in corso, l'agente lo annota nel report finale e non chiede. Se l'utente riordina i task mentre l'agente ci sta lavorando, l'agente cerca di fare il lavoro migliore possibile.

## Attività future

Il lavoro che non entra nello stream corrente va in `future-activities.md` e in `<slug-contesto>/future-activities/`. Il file sta in quello stream. Il destinatario è un lavoro futuro fuori da quello stream.

Se un'attività è sotto `future-activities.md`, non ci si ritorna. Non si ripropone. Non si esegue. Non si legge durante il lavoro corrente.

Esiste `postpone-task`. Scrive il contesto di un'attività futura. Può nascere anche senza una checkbox già presente.

## Chiusura della giornata

Deve esistere `close-day`. Chiude il giorno.

Il comando sposta solo le checkbox non finite su un'altra giornata. Un esempio di destinazione è la prossima giornata lavorativa.

`close-day` chiude anche se oggi non è un giorno lavorativo.

Uno stream può avere più giorni col gattino. Il merge sposta solo le checkbox non finite e chiude i giorni vecchi con la stellina. `find-open-days` suggerisce quel merge quando trova più gattini. Dopo il sì, lo script `merge-days` esegue il merge.

## Giorni aperti

Esiste `find-open-days`. Cerca, sotto una directory radice, gli stream che hanno almeno un gattino. Esiste anche come skill che wrappa il comando.

Senza path, cerca nella directory corrente.

Un giorno aperto senza checkbox resta un gattino. `find-open-days` non lo segnala in modo diverso. Il gattino è il discriminante.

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

Il dettaglio degli script, il testo definitivo del reminder, e il path esatto del file di setup per ogni harness stanno in [docs/proposte](proposte/README.md) e in [domande aperte](domande-aperte.md).
