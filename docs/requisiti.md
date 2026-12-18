# Requisiti

Questo file registra i requisiti così come li hai dati. Non aggiunge scelte di design. Le proposte stanno in [docs/proposte](proposte/README.md).

## Scopo

Il sistema è leggero. Serve a tracciare il lavoro in task. Si usa dentro ambienti testuali come Grok Build o Claude Code.

## Supporto

Il sistema si basa su directory e file.

Le directory possono non essere versionate.

Le directory possono stare fuori dal progetto di codice a cui si riferiscono.

## File di giornata

Uno o più file sono i file di giornata (workday).

Ogni file di giornata ha una o più checkbox con i file in todo.

Le checkbox possono essere ad albero.

## Descrizioni minime

Le descrizioni dei workday sono volutamente minime.

Ogni task deve essere semplice.

Un agente che legge il workday non deve inquinarsi con dati inutili. Esempi di dati da tenere fuori dalla lettura sono i risultati e lo stato di altre attività.

Un agente non deve inquinare il workday.

## Input e output

Ogni attività può referenziare file in input e file in output.

Esempio dato:

```text
- [ ] calcolare la radice quadrata di -2 usando `formula_che_ci_hanno_insegnato_gli_alieni.md` mettere i risultati in `risultato.md` e le osservazioni in `difficolta_ad_applicare_la_formula_aliena.md`
```

## Chiusura della giornata

Deve esistere un comando che chiude il giorno.

Il comando sposta solo le checkbox non finite su un'altra giornata. Un esempio di destinazione è la prossima giornata lavorativa.

## Giorni lavorativi

I giorni lavorativi di default sono lunedì, martedì, mercoledì, giovedì e venerdì.

Sabato e domenica sono giorni lavorativi solo se il setup utente lo ha voluto.

Le festività si ignorano.

Setup iniziale, o assenza di setup, significa lunedì-venerdì.

## Attività ad albero in chiusura

Se un'attività ha sottoattività, nel giorno che si chiude l'attività principale resta, con un trattino al posto della X.

Nel copiare quell'attività principale si copiano solo gli step non ancora chiusi.

## Cosa questo file non decide

Il formato preciso dei file, i nomi delle directory, il nome del comando, la regola che sceglie la giornata di destinazione, e il testo esatto del trattino sono proposte. Stanno in [docs/proposte](proposte/README.md). I punti ancora aperti stanno in [domande aperte](domande-aperte.md).
