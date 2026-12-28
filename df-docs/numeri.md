# Numeri dei task

**Requisito.** Ogni casella della workday ha un numero, scritto nel file prima del testo:

```markdown
- [ ] 48 morto che parla
- [ ] 50 un numero tondo
```

**Perché.** L'utente indica un task incollando la sua riga nel prompt, e il numero è già nella riga. Oggi l'agente calcola i numeri a mano, e con un numero sbagliato `check-task.py` spunta un altro task senza dare errore.

**Requisito.** Anche gli step hanno il loro numero. Dentro una workday ogni numero compare una volta sola, e non cambia quando i task si aggiungono, si spostano o si cancellano. `--task` e `--parent` ricevono quel numero.

```markdown
- [ ] 1 publish the merge requests in: `review.md`
  - [ ] 2 open the merge requests
  - [ ] 3 if a pipeline fails, find the cause
- [ ] 4 wash the hippo
```

**Requisito.** Un task nuovo prende il numero dopo il più alto della workday, in qualunque posizione entri. In uno stream nuovo i numeri partono da 1.

**Requisito.** Il numero è fatto di sole cifre, non comincia con 0, ed è seguito da uno spazio e dal testo. Non fa parte del testo: gli script lo scrivono da soli, e quello che arriva con `--text` è sempre testo.

## Workday già aperta senza numeri

**Requisito.** Una workday già aperta e senza numeri li riceve direttamente, senza una conferma dell'utente.

**Requisito.** Li scrive il primo script che la usa: [`show-tasks.py`](script.md#show-taskspy) o uno script che la modifica. I numeri seguono l'ordine del file. In un giorno chiuso `show-tasks.py` stampa i numeri e lascia il file com'è.

## Modifiche a mano

**Requisito.** L'utente può tagliare delle righe, e i numeri rimasti restano validi. In una workday con le sole caselle 48 e 50, `--task 50` indica "un numero tondo".

**Requisito.** Un numero che non c'è dà l'errore `task 49 is not in the workday`, e il file non cambia.

**Requisito.** Una riga scritta a mano riceve il numero dal primo script che usa la workday. Nella workday con le caselle 48 e 50:

| Riga scritta a mano | Riga dopo lo script |
|---|---|
| `- [ ] lavare l'ippopotamo` | `- [ ] 51 lavare l'ippopotamo` |
| `- [ ] 48 morto che canta`, sotto la riga che ha già il 48 | `- [ ] 51 48 morto che canta` |
| `- [ ] 007 al lavoro` | `- [ ] 51 007 al lavoro` |

Edge case corretto. Bello.

## Tra una workday e l'altra

**Requisito.** Il numero segue queste regole:

| Script | Numero |
|---|---|
| `close-day.py`, `merge-days.py` | Il task spostato conserva il numero. Se nel giorno di destinazione è già usato, prende quello dopo il più alto. Un task diviso tra due giorni ha lo stesso numero in tutti e due |
| `start-tracker.py --from` | I task copiati ricevono numeri nuovi, da 1 |
| `postpone-task.py` | L'attività futura contiene il testo senza il numero |

**Requisito.** Quando gli script cercano un task già presente, confrontano le caselle senza il numero.
