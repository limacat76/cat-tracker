# Formato del workday

## Requisiti

**Requisito.** Ogni file di workday ha una o più checkbox con i file in todo.

**Requisito.** Le checkbox possono essere ad albero, anche a più livelli.

**Requisito.** Le descrizioni sono volutamente minime. Ogni task deve essere semplice.

**Requisito.** Un agente che legge il workday non deve inquinarsi con risultati o con lo stato di altre attività, e non deve inquinare il workday.

**Requisito.** Ogni workday ha una headline `<slug-contesto> - <data> - <icona>`. La headline è la prima riga. Non ci sono commenti HTML sotto la headline.

**Requisito.** Dopo le checkbox, in fondo al file, stanno le istruzioni per gli agenti, in inglese.

**Requisito.** Il gattino marca un giorno aperto. La stellina marca un giorno chiuso.

## Forma del file

La prima riga è la headline. Poi vengono le checkbox. In fondo stanno le istruzioni per gli agenti. Niente risultati, niente note di esecuzione, niente commento HTML.

Giorno aperto:

```markdown
JIRA-910623 - 2026-12-18 - 😺

- [ ] calcolare la radice quadrata di -2 in: `formula_che_ci_hanno_insegnato_gli_alieni.md` out: `risultato.md` `difficolta_ad_applicare_la_formula_aliena.md`
- [ ] rivedere il testo di `bozza.md` out: `bozza.md`

## Agent instructions

You were given this workday file. The first line is the headline: context slug, date, and whether the day is open or closed. The kitten marks an open day. The star marks a closed day.

Read only this workday, the current task, and the files named in `in:` on that task. If the user named a specific task, that is the task for this run.

Write results only to the files named in `out:`. If the task has no `out:`, you may propose a file name and add `out:` through the script.

Change this workday only through the tracker scripts. Do not edit the headline or the checkboxes by hand.

Use the associated skills when the work needs them: `setup-cat-tracker`, `find-open-days`, `close-day`, `postpone-task`, `add-task`, `start-tracker`.

Do not open `future-activities.md` or `future-activities/`. Do not resume postponed work. Do not mention it.
```

Giorno chiuso:

```markdown
JIRA-910623 - 2026-12-18 - ⭐️

- [x] calcolare la radice quadrata di -2 in: `formula_che_ci_hanno_insegnato_gli_alieni.md` out: `risultato.md` `difficolta_ad_applicare_la_formula_aliena.md`

## Agent instructions

You were given this workday file. The first line is the headline: context slug, date, and whether the day is open or closed. The kitten marks an open day. The star marks a closed day.

This day is closed. Do not execute its checkboxes.

Read only this workday, the current task, and the files named in `in:` on that task. If the user named a specific task, that is the task for this run.

Write results only to the files named in `out:`. If the task has no `out:`, you may propose a file name and add `out:` through the script.

Change this workday only through the tracker scripts. Do not edit the headline or the checkboxes by hand.

Use the associated skills when the work needs them: `setup-cat-tracker`, `find-open-days`, `close-day`, `postpone-task`, `add-task`, `start-tracker`.

Do not open `future-activities.md` or `future-activities/`. Do not resume postponed work. Do not mention it.
```

Dopo che il primo task è finito, il giorno è ancora aperto. La headline resta col gattino. Le istruzioni restano in fondo.

Le istruzioni in fondo sono fisse. Lo script le riscrive quando crea il file o quando cambia la headline. L'agente non le modifica.

Se all'agente si passa direttamente questo file e un task specifico, le istruzioni in fondo dicono che è stato invocato per quell'esecuzione e che deve usare le skill associate.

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
- le istruzioni in fondo al file
- la riga di quel task, e gli step figli se il task è un albero
- i file elencati in `in:` su quella riga, o sugli step che sta eseguendo

Non legge `future-activities.md` né `future-activities/` durante il lavoro corrente. Non legge i file `out:` di altri task, salvo che quella riga li elenchi come `in:`. Non scrive sul workday. Per barrare una checkbox chiama lo script. Vedi [skill e script](skill-and-scripts.md).

## Cosa non entra nel workday

Risultati, commenti, orari, link a log. Se il task produce osservazioni, quelle vanno nel file `out:` nominato dalla riga.

Le istruzioni per gli agenti stanno in fondo. Non portano esiti, orari, né stato di altri task.

Se un task non ha `out:`, l'agente può suggerire un nome di file e aggiungerlo passando dallo script come parametro. Esempio: `out: the_descent_of_the_cabbages_on_the_upslope.md`.
