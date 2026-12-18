# TODO: cambiare la specifica e risolvere il problema
## Gli script rispettano il design sulla directory di lavoro: come da specifica

```Grok Build
Dal punto di vista della specifica, non è un problema. Il design dice che setup, slug e find-open-days partono dalla directory di lavoro, e gli script fanno proprio quello. Se l’agente resta nel progetto, i comandi funzionano.

Dal punto di vista dell’uso, può esserlo lo stesso. La skill chiede di entrare nella directory della skill, e allora lo script, pur rispettando la specifica, legge la directory sbagliata. Il difetto non è nello script. È che skill e script non concordano su quale directory sia quella di lavoro.

Ti consiglio di risolverlo. Il costo è piccolo: la skill deve chiamare lo script con il suo path e lasciare la directory di lavoro dov’è, come fanno pstack e Matt Pocock. Lasciarlo significa affidarsi al fatto che l’agente ignori l’istruzione scritta nella skill.

Ti consiglio di risolverlo. Il costo è piccolo: la skill deve chiamare lo script con il suo path e lasciare la directory di lavoro dov’è, come fanno pstack e Matt Pocock. Lasciarlo significa affidarsi al fatto che l’agente ignori l’istruzione scritta nella skill.
```

## Nessuno script inserisce, sposta o ordina i task: riprodotto
- add-task aggiunge sempre in coda: riprodotto
- Il workday non si modifica a mano, quindi l'ordine sbagliato resta: riprodotto

Proponi delle modifiche agli script, se hai dubbi chiedi.

# TODO: Chiarire comportamento nelle skill
## Due task del 18 risultano già barrati senza un check-task nel log
Rumore dovuto ad attività manuale: l'utente può barrare le checkbox, al limite l'agente deve chiedere

## Dopo postpone-task il sabato resta aperto e senza checkbox
Non è un failure state, l'utente può decidere di aggiungere task anche un giorno con gattino ma sneza checkbox. Equivale a un giorno gattino ma con tutte le checkbox barrate.

## I numeri dei task slittano dopo add-task: riprodotto
`--task` resta la posizione nel file. Dopo `add-task --parent` i numeri cambiano. Le skill devono dire di rileggere la lista numerata prima di `check-task`.

# TODO: Fixare
- Le skill eseguono gli script dalla directory della skill
    - close-day dalla directory della skill ignora l'override e sposta al giorno sbagliato: riprodotto
    - merge-days dalla directory della skill ignora l'override e sposta al giorno sbagliato: riprodotto
    - find-open-days senza path dalla directory della skill non trova nulla: riprodotto
    - setup-cat-tracker --project dalla directory della skill scrive dentro il plugin: riprodotto
    - start-tracker con uno slug dalla directory della skill crea lo stream dentro il plugin: riprodotto
    - close-day --to sabato dalla directory della skill fallisce: riprodotto
    - close-day con slug dalla directory della skill fallisce: riprodotto
    - I test non usano --project: riprodotto
- check-task stampa solo il numero: riprodotto
    - I numeri dei task slittano e check-task può barrare il task sbagliato: riprodotto
    - Stampare anche il testo del task barrato.

# SKIP: Come da specifica
- find-open-days stampa solo il nome dello stream con un solo giorno aperto
- Il setup utente funziona da qualsiasi directory: riprodotto
- close-day conserva l'ordine relativo degli step: riprodotto

# SKIP: Non è un problema
## I documenti di design non dicono se l'ordine è l'ordine di esecuzione
- I documenti di design verranno cancellati dopo che il plugin è stabile e rivisti in ottica "documentazione vera e propria" (per utenti).
- In ogni caso l'ordine di esecuzione vero e proprio è dato dall'utente che si suppone che dia il file e la checkbox o le checkbox all'agente direttamente come prompt.
