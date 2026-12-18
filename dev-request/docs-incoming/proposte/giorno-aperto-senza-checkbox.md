# Giorno aperto senza checkbox

## Cosa c'è oggi

**Requisito.** Ogni file di giornata ha una o più checkbox con i file in todo. Vedi [requisiti](../../docs/requisiti.md) e [formato del workday](../../docs/proposte/formato-workday.md).

**Requisito.** Il gattino marca un giorno aperto. La stellina marca un giorno chiuso.

**Requisito.** `postpone-task` toglie la checkbox dal workday, se il rinvio parte da una checkbox. Vedi [attività future](../../docs/proposte/future-activities.md).

`start-tracker` crea un giorno con i task detti, o con le checkbox copiate. `add-task` aggiunge task a un giorno che esiste già.

## Caso emerso

Dopo `postpone-task` sull'ultimo task aperto, il giorno di destinazione può restare col gattino e senza checkbox. Nel caso di prova è un sabato.

Il piano degli esiti dice che non è un failure state. L'utente può aggiungere task anche a un giorno col gattino e senza checkbox. Quel giorno equivale a un giorno col gattino in cui tutte le checkbox sono barrate.

Quel comportamento non sta in `docs`. Lì ogni workday ha una o più checkbox.

## Proposta

**Proposta.** Un giorno aperto può restare senza checkbox dopo che `postpone-task` ha tolto l'ultimo task. Non si chiude da solo. Non si considera un errore.

**Proposta.** L'utente può aggiungere task a quel giorno con `add-task`. Finché non lo fa, il giorno resta aperto e vuoto di lavoro.

**Proposta.** Un giorno aperto con tutte le checkbox barrate resta aperto finché `close-day` non lo chiude. Il giorno senza checkbox si tratta allo stesso modo.

## Cosa cambia se si conferma

- In `docs`, il requisito "ogni file di giornata ha una o più checkbox" va ristretto: vale alla creazione, oppure ammette l'eccezione dopo `postpone-task`.
- `find-open-days` elenca già gli stream con almeno un gattino. Un giorno aperto senza checkbox resterebbe visibile. Va detto se quella riga deve segnalare il giorno vuoto.
- `close-day` su un giorno aperto senza checkbox oggi chiude e non sposta nulla. Va confermato che quel esito resta valido.

## Cosa non si fa ora

Gli script non chiudono da soli un giorno rimasto senza checkbox. `docs` non viene riscritto. Il plugin non tratta il giorno vuoto come stato nuovo.
