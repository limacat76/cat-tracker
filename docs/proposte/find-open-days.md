# Ricerca dei giorni aperti

## Requisiti

**Requisito.** Esiste `find-open-days`. Cerca, sotto una directory radice, gli stream che hanno almeno un gattino.

**Requisito.** Esiste anche come skill che wrappa il comando.

**Requisito.** Si può invocare senza path.

## Skill e script

La skill `find-open-days` è il livello utente. Lo script è il livello automatico.

```text
/find-open-days
/find-open-days /path/to/streams
find-open-days
find-open-days --path /path/to/streams
```

`--path` è l'unica opzione. Se manca, la skill usa la directory corrente, oppure chiede se non è chiaro dove cercare.

## Cosa elenca

Elenca tutti gli stream che hanno almeno un gattino. Non elenca gli stream tutti chiusi.

**Proposta.** Una riga per stream. Se uno stream ha più giorni aperti, la riga dello stream basta, e la skill può aggiungere le date.

```text
JIRA-910623
ALTRO-STREAM
```

Se non c'è nessun gattino, l'output è vuoto e il comando esce con successo.

## Cosa non fa

Non apre `future-activities`. Non chiude giornate. Non fa il merge. Se trova più gattini nello stesso stream, lo segnala. Il merge lo propone la skill `cat-tracker`. Vedi [close-day](close-day.md).
