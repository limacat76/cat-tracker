# Giorno aperto senza checkbox

## Cosa c'è oggi

**Requisito.** Ogni file di giornata ha una o più checkbox con i file in todo. Vedi [requisiti](../../docs/requisiti.md) e [formato del workday](../../docs/proposte/formato-workday.md).

**Requisito.** Il gattino marca un giorno aperto. La stellina marca un giorno chiuso.

**Requisito.** `postpone-task` toglie la checkbox dal workday, se il rinvio parte da una checkbox. Vedi [attività future](../../docs/proposte/future-activities.md).

`start-tracker` crea un giorno con i task detti, o con le checkbox copiate. `add-task` aggiunge task a un giorno che esiste già.

Oggi `postpone-task` può già lasciare un giorno aperto senza checkbox. `find-open-days` elenca lo stream se c'è almeno un gattino. `close-day` su un giorno aperto senza checkbox chiude e non sposta nulla.

## Caso emerso

Dopo `postpone-task` sull'ultimo task aperto, il giorno di destinazione può restare col gattino e senza checkbox. Nel caso di prova è un sabato.

Il piano degli esiti dice che non è un failure state. L'utente può aggiungere task anche a un giorno col gattino e senza checkbox. Quel giorno equivale a un giorno col gattino in cui tutte le checkbox sono barrate.

## Risposte del 2026-12-19

**Requisito.** Un giorno aperto senza checkbox, dopo `postpone-task` sull'ultimo task, è ammesso. Vedi [requisiti in ingresso](../requisiti.md).

**Requisito.** `find-open-days` non segnala quel giorno in modo diverso da un giorno aperto con lavoro. Il gattino è il discriminante.

Il giorno resta aperto finché `close-day` non lo chiude, come un giorno aperto con tutte le checkbox barrate. L'utente può aggiungervi task.

## Cosa cambia quando si unisce in docs

- In `docs`, il requisito "ogni file di giornata ha una o più checkbox" va ristretto: vale alla creazione, e ammette l'eccezione dopo `postpone-task`.
- `find-open-days` resta com'è: elenca gli stream con almeno un gattino.

Il plugin, su questo punto, già lascia il giorno aperto e già elenca il gattino. L'unione in `docs` aspetta che tutto il giro sia azionabile.

## Cosa non si fa ora

Gli script non chiudono da soli un giorno rimasto senza checkbox. `docs` non viene riscritto.
