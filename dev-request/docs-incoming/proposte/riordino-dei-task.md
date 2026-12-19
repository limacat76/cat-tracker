# Riordino dei task

## Cosa c'è oggi

**Requisito.** Gli agenti scrivono sul tracker tramite script. Vedi [skill e script](../../docs/proposte/skill-and-scripts.md).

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

I documenti di design in `docs` non dicono se l'ordine delle checkbox è anche l'ordine di esecuzione. Il feedback del 2026-12-18 dice che di massima sì, e che non è importante: l'utente sceglie il prossimo step. Vedi il finding in [feedback](../../feedback/2026-12-18-ordine-dei-task.md).

## Risposte del 2026-12-19

**Requisito.** Per ora non si introduce un ordinamento automatico per `files` o per `status`. Vedi [requisiti in ingresso](../requisiti.md).

Sulla domanda se introdurre uno script per spostare un task, con `--before` e `--after` anche in `add-task`, la risposta è: `add-task` deve aggiungere un task, quindi qualcosa di posizionale ci vuole. Perché non `--at`?

Quella risposta non sceglie ancora `--before` / `--after` oppure `--at`. Non dice se serve ancora uno script che sposta un task già scritto.

**Requisito.** L'utente può riordinare a mano i task mentre l'agente ci sta lavorando. In quel caso l'agente cerca di fare il lavoro migliore possibile. Vedi [checkbox barrate a mano](checkbox-barrate-a-mano.md).

## Proposta ancora aperta: inserimento posizionale

**Proposta.** `add-task` riceve un parametro di posizione. `--before` e `--after` erano la proposta precedente. `--at` è l'alternativa chiesta il 2026-12-19.

`--parent` resta il padre. La posizione vale tra i fratelli: primo livello, oppure figli di quel padre.

Senza parametro di posizione, `add-task` può restare in coda come oggi. Anche questo va confermato.

## Proposta ancora aperta: spostare un task già scritto

**Proposta.** Un comando sposta un task già presente, con tutti i suoi figli, in un'altra posizione tra gli stessi fratelli. Non è una skill utente.

Se l'utente riordina a mano, questo comando può non servire. Va deciso.

## Ordinamento automatico

L'ordinamento per `files` o per `status` non si fa per ora. Non resta in proposta.

## Cosa non si fa ora

Il plugin non guadagna `move-task`, `sort-tasks`, `--before`, `--after` o `--at`. `add-task` resta in coda. Per una lista già scritta, con gli script attuali, il riordino passa dalla mano dell'utente, se la conferma sulla mano resta quella del 2026-12-19.
