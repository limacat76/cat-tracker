# Ricerca dei giorni aperti

## Requisiti

**Requisito.** Esiste `find-open-days`. Cerca, sotto una directory radice, gli stream che hanno almeno un gattino.

**Requisito.** Esiste anche come skill che wrappa il comando.

**Requisito.** Si può invocare senza path. Senza path, la directory di default è la directory corrente.

**Requisito.** Se uno stream ha più gattini, la skill suggerisce il merge.

## Skill e script

La skill `find-open-days` è il livello utente. Lo script è il livello automatico.

```text
/find-open-days
/find-open-days /path/to/streams
find-open-days
find-open-days --path /path/to/streams
```

`--path` è l'unica opzione dello script. Se manca, si usa la directory corrente.

## Cosa elenca

Elenca tutti gli stream che hanno almeno un gattino. Non elenca gli stream tutti chiusi. Un giorno aperto senza checkbox resta un gattino e compare come gli altri.

**Proposta.** Una riga per stream. Se uno stream ha più giorni aperti, la riga dello stream basta, e la skill può aggiungere le date.

```text
JIRA-910623
ALTRO-STREAM
```

Se non c'è nessun gattino, l'output è vuoto e il comando esce con successo.

## Merge

Lo script elenca. Non chiude giornate e non sposta checkbox.

Se trova più gattini nello stesso stream, la skill lo segnala e suggerisce il merge.

Il merge sposta solo le checkbox non finite dai giorni aperti più vecchi verso il giorno scelto. Poi chiude i giorni svuotati di lavoro aperto, con la stellina.

Dopo il sì, la skill chiama lo script dedicato `merge-days`. Vedi [close-day](close-day.md).

## Cosa non fa

Non apre `future-activities`. Non esegue da solo il merge. Non chiude una giornata che ha ancora lavoro aperto, salvo dopo il merge confermato.
