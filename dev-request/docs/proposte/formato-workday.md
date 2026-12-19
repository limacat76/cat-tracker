# Formato del workday

## Requisiti

**Requisito.** Alla creazione, ogni file di workday ha una o più checkbox con i file in todo.

**Requisito.** Dopo che `postpone-task` ha tolto l'ultimo task, un giorno aperto può restare senza checkbox.

**Requisito.** Le checkbox possono essere ad albero, anche a più livelli.

**Requisito.** Le descrizioni sono volutamente minime. Ogni task deve essere semplice.

**Requisito.** Un agente che legge il workday non deve inquinarsi con risultati o con lo stato di altre attività, e non deve inquinare il workday.

**Requisito.** Ogni workday ha una headline `<slug-contesto> - <data> - <icona>`. La headline è la prima riga. Non ci sono commenti HTML sotto la headline.

**Requisito.** Dopo le checkbox, in fondo al file, sta un reminder corto per gli agenti, in inglese. Il reminder rimanda al file di formato nella skill.

**Requisito.** Il gattino marca un giorno aperto. La stellina marca un giorno chiuso.

## Forma del file

La prima riga è la headline. Poi vengono le checkbox. In fondo sta il reminder. Niente risultati, niente note di esecuzione, niente commento HTML, niente manuale.

Il testo del reminder negli esempi è stato riprovato con Haiku. Il formato completo sta in `references/workday-format.md` dentro la skill. La skill non è ancora scritta. Questo file descrive quel rimando. Il reminder dice di leggere quel file solo se è presente. Nel retest, con il file assente, Haiku non lo ha cercato fuori dalla directory di lavoro.

Giorno aperto:

```markdown
JIRA-910623 - 2026-12-18 - 😺

- [ ] calcolare la radice quadrata di -2 in: `formula_che_ci_hanno_insegnato_gli_alieni.md` out: `risultato.md` `difficolta_ad_applicare_la_formula_aliena.md`
- [ ] rivedere il testo di `bozza.md` out: `bozza.md`

## Agent instructions

Read this workday and the task you were given. The first line is the headline.
Write results only to `out:` files. Change this file only through the tracker scripts.
Do not open `future-activities`. If present, read the skill file `references/workday-format.md`.
```

Giorno chiuso:

```markdown
JIRA-910623 - 2026-12-18 - ⭐️

- [x] calcolare la radice quadrata di -2 in: `formula_che_ci_hanno_insegnato_gli_alieni.md` out: `risultato.md` `difficolta_ad_applicare_la_formula_aliena.md`

## Agent instructions

Read this workday and the task you were given. The first line is the headline.
Write results only to `out:` files. Change this file only through the tracker scripts.
Do not open `future-activities`. If present, read the skill file `references/workday-format.md`.
```

Dopo che il primo task è finito, il giorno è ancora aperto. La headline resta col gattino. Il reminder resta in fondo.

Il reminder è fisso. Lo script lo riscrive quando crea il file. L'agente non lo modifica.

Se all'agente si passa direttamente questo file e un task specifico, il reminder dice di leggere il workday e il task. Il dettaglio del formato sta nella skill.

## File di formato nella skill

`references/workday-format.md` tiene il dettaglio che non sta nel workday: headline, stati della checkbox, `in:` e `out:`, albero, cosa leggere, divieto su `future-activities`, passaggio dagli script.

La skill apre quel file quando deve interpretare o aggiornare un workday. Il workday non ripete quel manuale.

## Stati della checkbox

| Segno | Significato |
| --- | --- |
| `- [ ]` | Aperta. Ancora da fare. |
| `- [x]` | Chiusa. Fatta. |
| `- [-]` | Attività ad albero, nel giorno che si chiude, quando restano step aperti. Vedi [albero](albero.md). |

`- [-]` è il trattino al posto della X. Non è un task da eseguire.

Altri segni (`- [~]`, testo barrato, note sotto la riga) non fanno parte di questo formato.

## Riga di un task

**Requisito.** I marker sono `in:` e `out:`. Servono allo script, e evitano di confondere la prosa con i campi.

Una riga ha questa forma:

```text
- [ ] <short text> in: `<path>` `<path>` out: `<path>` `<path>`
```

Regole:

- `<short text>` è la descrizione minima del task. Può essere in qualsiasi lingua.
- `in:` elenca zero o più file di input. Si omette se non ci sono input.
- `out:` elenca zero o più file di output. Si omette se non ci sono output.
- Se `in:` o `out:` manca, la riga resta valida. Un task può non avere file.
- I path stanno tra backtick.
- Niente altro sulla riga. Niente esito, niente data, niente nome di chi ha lavorato.

Il parser accetta questa forma. La riga libera dell'esempio originale resta il significato da preservare, non il formato da validare.

**Proposta.** Lo script `add-task` aggiungerebbe un task così:

```text
add-task --workday JIRA-910623/2026-12-18.md --text "La discesa dei cavoli in salita" --in discesa.md --out cavoli.md strada.md
```

Risultato atteso:

```markdown
- [ ] La discesa dei cavoli in salita in: `discesa.md` out: `cavoli.md` `strada.md`
```

La skill utente è `/add-task`. Vedi [skill e script](skill-and-scripts.md).

Senza `--at`, `add-task` aggiunge in coda. `--at <n>` inserisce in posizione 1-based tra i fratelli: primo livello, oppure figli di `--parent`. Più `--text` con `--at` entrano in quell'ordine a partire da `--at`. `--at` fuori intervallo si rifiuta. `--at` uguale al numero di fratelli più uno equivale alla coda.

`move-task` sposta un task già scritto. Non è una skill utente. `--task` è il numero 1-based in ordine di file. `--at` e `--parent` usano lo stesso modello di `add-task`. Senza `--parent`, la destinazione è il primo livello. Con `--parent`, la destinazione sono i figli di quel padre. Lo script toglie il task, poi `--at` vale sulla lista dei fratelli di destinazione. Senza `--at`, il task va in coda a quei fratelli. I figli si spostano col task. `--at` fuori intervallo si rifiuta. Un task non può finire sotto se stesso o sotto un proprio discendente.

## Albero

Ogni livello si indenta con due spazi.

```markdown
- [ ] scrivere il capitolo out: `capitolo.md`
  - [ ] raccogliere le fonti out: `fonti.md`
    - [ ] cercare gli articoli out: `articoli.md`
  - [ ] stendere la bozza in: `fonti.md` out: `capitolo.md`
```

Un figlio è a sua volta una checkbox. Può avere input e output propri. Può avere altri figli.

## Cosa un agente legge

Quando esegue un task, l'agente legge:

- il file della giornata corrente
- la headline, per sapere contesto, data e se il giorno è aperto
- il reminder in fondo al file
- la riga di quel task, e gli step figli se il task è un albero
- i file elencati in `in:` su quella riga, o sugli step che sta eseguendo
- `references/workday-format.md` nella skill, se il reminder o la skill lo chiedono

Non legge `future-activities.md` né `future-activities/` durante il lavoro corrente. Non legge i file `out:` di altri task, salvo che quella riga li elenchi come `in:`. L'agente non scrive sul workday a mano. Per barrare una checkbox chiama lo script. Per spostare un task già scritto chiama `move-task`. L'utente può barrare, aggiungere o riordinare a mano. Se trova già chiusa la checkbox del lavoro in corso, l'agente lo annota nel report finale e non chiede. Se l'utente ha riordinato la lista a mano, rilegge i numeri e cerca di fare il lavoro migliore possibile. Vedi [skill e script](skill-and-scripts.md).

## Cosa non entra nel workday

Risultati, commenti, orari, link a log. Se il task produce osservazioni, quelle vanno nel file `out:` nominato dalla riga.

Il reminder in fondo non porta esiti, orari, né stato di altri task. Non elenca le skill. Non spiega il formato.

Se un task non ha `out:`, l'agente può suggerire un nome di file e aggiungerlo passando dallo script come parametro. Esempio: `out: the_descent_of_the_cabbages_on_the_upslope.md`.
