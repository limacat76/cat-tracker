# I task non si possono riordinare

Data: 2026-12-18. Versione provata: `0068f40`. Harness: Claude Code.
Linea di comando:  `claude --plugin-dir /Users/cat/GrokBuild/Cat-Tracker-Skills-feature-001-plugin`
Pwd: `/Users/cat/Singularities/Wondercat`

## Problema

`add-task` aggiunge sempre in coda: alla fine della giornata, oppure alla fine dei figli con `--parent`. Nessuno script inserisce un task prima di un altro, sposta un task o ordina la lista. Il workday non si modifica a mano, quindi un ordine sbagliato resta sbagliato.

## Come è emerso

Stream `implement-the-duck-quack`, giornata 2026-12-19. Il task sul Red Hat aveva già tre step. L'utente ne ha chiesti altri due, build e CD, che vanno fatti prima del lancio. Risultato:

```markdown
- [ ] test the audio plugin with the Linux OSS kernel on Red Hat 5.2
  - [ ] take the old P90 out of the attic
  - [ ] check if we can put a new power plug on the P90
  - [ ] launch the duck-quack wav player on the old Red Hat Linux
  - [ ] build the player for Red Hat 5.2
  - [ ] burn the CD with the ISO with the player on it
```

Chi legge la lista dall'alto in basso trova il lancio prima della build. L'impatto è limitato, perché è l'utente a scegliere il prossimo step (vedi [Decisioni](#decisioni)). `close-day` mantiene l'ordine relativo degli step che sposta, quindi l'errore passa al giorno dopo.

## Causa

In `scripts/cat_tracker/ops.py`, `add_task` usa `extend` sulla lista dei task o dei figli. `add-task` accetta solo `--parent` per indicare la posizione.

I documenti di design non dicono se l'ordine delle checkbox è anche l'ordine di esecuzione. La risposta è in [Decisioni](#decisioni).

## Opzioni

I nomi di script e parametri sono proposte.

### 1. Riordino: spostare un task

Un nuovo script sposta un task, con tutti i suoi figli, prima o dopo un altro:

```text
move-task --workday <file> --task 4 --after 6
```

Nell'esempio, il lancio è il task 4 e il CD è il task 6. Basta un comando per ottenere l'ordine giusto.

Regole proposte:

- I numeri si riferiscono al file prima dello spostamento.
- Si sposta solo tra task con lo stesso padre. Cambiare padre è un'altra operazione.
- Su un giorno chiuso il comando si rifiuta.

Le stesse opzioni `--before <n>` e `--after <n>` in `add-task` eviterebbero l'errore già all'inserimento.

### 2. Ordinamento: ordinare la lista

Un comando ordina i figli di un task, o il primo livello, secondo un criterio:

```text
sort-tasks --workday <file> --parent 1 --by files
```

| Criterio | Effetto | Limite |
| --- | --- | --- |
| `files` | Chi produce un file in `out:` viene prima di chi lo usa in `in:` | Serve che i task nominino i file. I cicli vanno segnalati come errore. |
| `status` | Prima i task finiti, poi quelli aperti | Non corregge l'ordine di esecuzione. |

A parità di criterio si conserva l'ordine esistente. Nel caso reale `files` non avrebbe aiutato: nessuno step ha `in:` o `out:`.

### Confronto

| | Riordino | Ordinamento |
| --- | --- | --- |
| Risolve il caso reale | Sì | No, senza `in:` e `out:` |
| Chi decide l'ordine | L'utente o l'agente | Il criterio |
| Lavoro con molti task | Un comando per spostamento | Un comando solo |

**Consiglio.** Partire dal riordino, con `--before` e `--after` anche in `add-task`. Aggiungere poi l'ordinamento per `files` se gli stream usano spesso `in:` e `out:`.

## Attenzione ai numeri dei task

`--task` e `--parent` indicano la posizione nel file. Ogni cambio di ordine cambia i numeri. Succede già oggi, provato su una copia temporanea:

1. Il giorno contiene A, con il figlio `launch`, e B. B è il task 3.
2. `add-task --parent 1 --text "build"` aggiunge un figlio ad A. B diventa il task 4.
3. `check-task --task 3`, pensato per B, barra `build` ed esce con 0.

Con riordino e ordinamento il caso diventa più frequente. Conviene che i comandi che cambiano l'ordine stampino la lista numerata aggiornata, e che `check-task` stampi il testo del task barrato e non solo il numero.

## Test suggeriti

- Spostare un task con figli: i figli lo seguono.
- `--before` e `--after` sul primo e sull'ultimo elemento.
- Rifiutare un giorno chiuso, un numero fuori intervallo e uno spostamento tra padri diversi.
- Ordinare due volte dà lo stesso risultato.
- Ordinare per `files` con un ciclo dà errore e non modifica il file.

## Decisioni

Risposte dell'utente, 2026-12-18.

1. **L'ordine delle checkbox è anche l'ordine di esecuzione?** Di massima sì, ma non è importante. È l'utente a scegliere il prossimo step. L'agente non procede da solo lungo la lista.
2. **Riordino e ordinamento diventano skill utente?** No. Per ora sono solo script, oppure opzioni degli script esistenti.

## Soluzione provvisoria

Passare gli step già nell'ordine giusto quando si crea il task. Per una lista già scritta non c'è una soluzione pulita con gli script attuali.

## Stato

`SKILL.md`, script e test non sono stati modificati. La giornata 2026-12-19 ha ancora l'ordine sbagliato.
