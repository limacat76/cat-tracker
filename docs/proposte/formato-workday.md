# Formato del workday

## Requisiti

**Requisito.** Ogni file di workday ha una o più checkbox con i file in todo.

**Requisito.** Le checkbox possono essere ad albero, anche a più livelli.

**Requisito.** Le descrizioni sono volutamente minime. Ogni task deve essere semplice.

**Requisito.** Un agente che legge il workday non deve inquinarsi con risultati o con lo stato di altre attività, e non deve inquinare il workday.

**Requisito.** Ogni workday ha una headline `<slug-contesto> - <data> - <icona>`. La headline basta da sola. Non ci sono commenti HTML né istruzioni extra sotto la headline.

**Requisito.** Il gattino marca un giorno aperto. La stellina marca un giorno chiuso.

## Forma del file

La prima riga è la headline. Poi vengono le checkbox. Niente risultati, niente note di esecuzione.

Giorno aperto:

```markdown
JIRA-910623 - 2026-12-18 - 😺

- [ ] calcolare la radice quadrata di -2. in: `formula_che_ci_hanno_insegnato_gli_alieni.md` out: `risultato.md` `difficolta_ad_applicare_la_formula_aliena.md`
- [ ] rivedere il testo di `bozza.md` out: `bozza.md`
```

Giorno chiuso:

```markdown
JIRA-910623 - 2026-12-18 - ⭐️

- [x] calcolare la radice quadrata di -2. in: `formula_che_ci_hanno_insegnato_gli_alieni.md` out: `risultato.md` `difficolta_ad_applicare_la_formula_aliena.md`
```

Dopo che il primo task è finito, il giorno è ancora aperto:

```markdown
JIRA-910623 - 2026-12-18 - 😺

- [x] calcolare la radice quadrata di -2. in: `formula_che_ci_hanno_insegnato_gli_alieni.md` out: `risultato.md` `difficolta_ad_applicare_la_formula_aliena.md`
- [ ] rivedere il testo di `bozza.md` out: `bozza.md`
```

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

**Proposta.** Uno script illustrativo, non definitivo, aggiungerebbe un task così:

```text
add-task --workday JIRA-910623/2026-12-18.md --text "La discesa dei cavoli in salita" --in discesa.md --out cavoli.md strada.md
```

Risultato atteso:

```markdown
- [ ] La discesa dei cavoli in salita in: `discesa.md` out: `cavoli.md` `strada.md`
```

Il nome dello script e il runtime non sono definitivi.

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
- la riga di quel task, e gli step figli se il task è un albero
- i file elencati in `in:` su quella riga, o sugli step che sta eseguendo

Non legge `future-activities.md` né `future-activities/` durante il lavoro corrente. Non legge i file `out:` di altri task, salvo che quella riga li elenchi come `in:`. Non scrive sul workday. Per barrare una checkbox chiama lo script. Vedi [skill e script](skill-and-scripts.md).

## Cosa non entra nel workday

Risultati, commenti, orari, link a log. Se il task produce osservazioni, quelle vanno nel file `out:` nominato dalla riga.

Se un task non ha `out:`, l'agente può suggerire un nome di file e aggiungerlo passando dallo script come parametro. Esempio: `out: the_descent_of_the_cabbages_on_the_upslope.md`.
