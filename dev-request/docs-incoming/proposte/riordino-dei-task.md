# Riordino dei task

## Cosa c'è oggi

**Requisito.** Gli agenti scrivono sul tracker tramite script. Vedi [skill e script](../../docs/proposte/skill-and-scripts.md).

**Requisito.** Il workday non si modifica a mano.

Oggi nessuno script inserisce un task prima di un altro, sposta un task, o ordina la lista. `add-task` aggiunge sempre in coda: alla fine della giornata, oppure alla fine dei figli con `--parent`.

`--task` e `--parent` restano la posizione nel file, a partire da 1. Dopo `add-task --parent` i numeri slittano. Le skill dicono di rileggere la lista numerata prima di `check-task` e di `postpone-task --task`. `check-task` stampa il numero e il testo del task barrato.

## Caso emerso

Stream di prova, giornata con un albero. L'utente chiede due step che vanno fatti prima del lancio. `add-task --parent` li mette in coda:

```markdown
- [ ] test the audio plugin with the Linux OSS kernel on Red Hat 5.2
  - [ ] take the old P90 out of the attic
  - [ ] check if we can put a new power plug on the P90
  - [ ] launch the duck-quack wav player on the old Red Hat Linux
  - [ ] build the player for Red Hat 5.2
  - [ ] burn the CD with the ISO with the player on it
```

Chi legge dall'alto in basso trova il lancio prima della build. `close-day` conserva l'ordine relativo degli step che sposta.

I documenti di design in `docs` non dicono se l'ordine delle checkbox è anche l'ordine di esecuzione. Il feedback del 2026-12-18 dice che di massima sì, e che non è importante: l'utente sceglie il prossimo step. Quel punto resta fuori da questa proposta. Vedi il finding in [feedback](../../feedback/2026-12-18-ordine-dei-task.md).

## Proposta: spostare un task

**Proposta.** Un nuovo script sposta un task, con tutti i suoi figli, prima o dopo un altro. Non è una skill utente. Per ora è solo script, oppure opzione di uno script esistente.

```text
move-task --workday <file> --task 4 --after 6
```

Regole proposte:

- I numeri si riferiscono al file prima dello spostamento.
- Si sposta solo tra task con lo stesso padre. Cambiare padre è un'altra operazione.
- Su un giorno chiuso il comando si rifiuta.
- Il comando stampa la lista numerata aggiornata.

**Proposta.** Le stesse opzioni `--before <n>` e `--after <n>` in `add-task` evitano l'errore già all'inserimento.

## Proposta: ordinare la lista

**Proposta.** Un comando ordina i figli di un task, o il primo livello, secondo un criterio. Anche questo non è una skill utente.

```text
sort-tasks --workday <file> --parent 1 --by files
```

| Criterio | Effetto | Limite |
| --- | --- | --- |
| `files` | Chi produce un file in `out:` viene prima di chi lo usa in `in:` | Serve che i task nominino i file. I cicli vanno segnalati come errore. |
| `status` | Prima i task finiti, poi quelli aperti | Non corregge l'ordine di esecuzione. |

A parità di criterio si conserva l'ordine esistente. Nel caso reale `files` non avrebbe aiutato: nessuno step ha `in:` o `out:`.

## Confronto

| | Riordino | Ordinamento |
| --- | --- | --- |
| Risolve il caso reale | Sì | No, senza `in:` e `out:` |
| Chi decide l'ordine | L'utente o l'agente | Il criterio |
| Lavoro con molti task | Un comando per spostamento | Un comando solo |

**Proposta.** Partire dal riordino, con `--before` e `--after` anche in `add-task`. Aggiungere poi l'ordinamento per `files` se gli stream usano spesso `in:` e `out:`.

## Test da scrivere dopo la conferma

- Spostare un task con figli: i figli lo seguono.
- `--before` e `--after` sul primo e sull'ultimo elemento.
- Rifiutare un giorno chiuso, un numero fuori intervallo e uno spostamento tra padri diversi.
- Ordinare due volte dà lo stesso risultato.
- Ordinare per `files` con un ciclo dà errore e non modifica il file.

## Cosa non si fa ora

Il plugin non guadagna `move-task`, `sort-tasks`, `--before` o `--after`. `add-task` resta in coda. Per una lista già scritta, con gli script attuali, non c'è un riordino pulito.
