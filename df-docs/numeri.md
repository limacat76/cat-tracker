# Numeri dei task

**Requisito.** Ogni casella della workday ha un numero, scritto nel file prima del testo e seguito dai due punti:

```markdown
- [ ] 48: morto che parla
- [ ] 50: un numero tondo
```

**Perché.** L'utente indica un task incollando la sua riga nel prompt, e il numero è già nella riga. Oggi l'agente calcola i numeri a mano, e con un numero sbagliato `check-task.py` spunta un altro task senza dare errore.

**Requisito.** Anche gli step hanno il loro numero. Dentro una workday ogni numero compare una volta sola, e non cambia quando i task si aggiungono, si spostano o si cancellano. `--task` e `--parent` ricevono quel numero.

```markdown
- [ ] 1: publish the merge requests in: `review.md`
  - [ ] 2: open the merge requests
  - [ ] 3: if a pipeline fails, find the cause
- [ ] 4: wash the hippo
```

**Requisito.** Un task nuovo prende il numero dopo il più alto della workday, in qualunque posizione entri. I numeri partono da 1 in uno stream nuovo, e anche in una workday nuova di uno stream esistente, se non riceve task da un altro giorno.

**Requisito.** Il rapporto tra i numeri e `--at` lo decide chi implementa.

**Requisito.** Il numero è fatto di sole cifre e non comincia con 0. Dopo vengono i due punti, uno spazio e il testo. Senza i due punti e lo spazio, le cifre sono testo.

**Perché.** Un testo può iniziare con un numero, come "3 ippopotami da lavare", e resta intero anche quando il task passa a un altro giorno e cambia numero.

**Requisito.** Il numero non fa parte del testo: gli script lo scrivono da soli, e quello che arriva con `--text` è sempre testo.

## Workday già aperta senza numeri

**Requisito.** Una workday già aperta e senza numeri li riceve direttamente, senza una conferma dell'utente.

**Requisito.** Li scrive il primo script che la usa: [`show-tasks.py`](script.md#show-taskspy) o uno script che la modifica. I numeri seguono l'ordine del file. In un giorno chiuso `show-tasks.py` stampa i numeri e lascia il file com'è.

## Modifiche a mano

**Requisito.** L'utente può tagliare delle righe, e i numeri rimasti restano validi. In una workday con le sole caselle 48 e 50, `--task 50` indica "un numero tondo".

**Requisito.** Un numero che non c'è dà l'errore `task 49 is not in the workday`, e il file non cambia.

**Requisito.** Una riga scritta a mano riceve il numero dal primo script che usa la workday. Nella workday con le caselle 48 e 50:

| Riga scritta a mano | Riga dopo lo script |
|---|---|
| `- [ ] lavare l'ippopotamo` | `- [ ] 51: lavare l'ippopotamo` |
| `- [ ] 3 ippopotami da lavare` | `- [ ] 51: 3 ippopotami da lavare` |
| `- [ ] 3: ippopotami da lavare` | resta uguale: è il task 3, "ippopotami da lavare" |
| `- [ ] 48 morto che canta` | `- [ ] 51: 48 morto che canta` |
| `- [ ] 007 al lavoro` | `- [ ] 51: 007 al lavoro` |
| `- [ ] 10:30 chiamare Gertie` | `- [ ] 51: 10:30 chiamare Gertie` |

**Requisito.** Se una riga scritta a mano ripete un numero già usato più in alto, con i due punti, riceve un numero nuovo al posto del suo: `- [ ] 48: morto che canta` diventa `- [ ] 51: morto che canta`.

**Perché.** È il caso di chi copia una riga e ne cambia il testo.

## Tra una workday e l'altra

**Requisito.** Il numero segue queste regole:

| Script | Numero |
|---|---|
| `close-day.py`, `merge-days.py` | Il task spostato conserva il numero. Se nel giorno di destinazione è già usato, prende quello dopo il più alto. Un task diviso tra due giorni ha lo stesso numero in tutti e due |
| `start-tracker.py --from` | I task copiati ricevono numeri nuovi, da 1 |
| `postpone-task.py` | L'attività futura contiene il testo senza il numero |

**Requisito.** Quando gli script cercano un task già presente, confrontano le caselle senza il numero.
