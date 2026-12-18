# Formato del workday

## Requisiti

**Requisito.** Ogni file di workday ha una o più checkbox con i file in todo.

**Requisito.** Le checkbox possono essere ad albero.

**Requisito.** Le descrizioni sono volutamente minime. Ogni task deve essere semplice.

**Requisito.** Un agente che legge il workday non deve inquinarsi con risultati o con lo stato di altre attività, e non deve inquinare il workday.

## Forma proposta del file

**Proposta.** Il file è Markdown. Contiene solo una lista di checkbox. Non ha titolo, data in testa, note, né risultati. La data sta nel nome del file.

Un file di giornata aperta:

```markdown
- [ ] calcolare la radice quadrata di -2. in `file/formula_che_ci_hanno_insegnato_gli_alieni.md`. out `file/risultato.md` `file/difficolta_ad_applicare_la_formula_aliena.md`
- [ ] rivedere il testo di `file/bozza.md`. out `file/bozza.md`
```

Un file dopo che il primo task è finito:

```markdown
- [x] calcolare la radice quadrata di -2. in `file/formula_che_ci_hanno_insegnato_gli_alieni.md`. out `file/risultato.md` `file/difficolta_ad_applicare_la_formula_aliena.md`
- [ ] rivedere il testo di `file/bozza.md`. out `file/bozza.md`
```

## Stati della checkbox

| Segno | Significato |
| --- | --- |
| `- [ ]` | Aperta. Ancora da fare. |
| `- [x]` | Chiusa. Fatta. |
| `- [-]` | Solo per un'attività principale ad albero, nel giorno che si chiude, quando restano step aperti. Vedi [albero](albero.md). |

**Proposta.** `- [-]` è il trattino al posto della X. Non è un task da eseguire. Un agente che lavora la giornata ignora quella riga come lavoro, e guarda gli step figli se ce ne sono.

Altri segni (`- [~]`, testo barrato, note sotto la riga) non fanno parte di questa proposta.

## Riga di un task

**Proposta.** Una riga ha questa forma:

```text
- [ ] <testo breve>. in `<path>` `<path>`. out `<path>` `<path>`
```

Regole:

- `<testo breve>` è la descrizione minima del task.
- `in` elenca zero o più file di input. Si omette se non ci sono input.
- `out` elenca zero o più file di output. Si omette se non ci sono output.
- I path stanno tra backtick.
- Niente altro sulla riga. Niente esito, niente data, niente nome di chi ha lavorato.

L'esempio che hai dato resta il significato da preservare. La forma con `in` e `out` è la proposta per rendere quel significato leggibile da un agente senza ambiguità. Il confronto con la riga libera sta in [input e output](input-output.md).

## Albero

**Proposta.** Uno step figlio è una checkbox indentata con due spazi, sotto il suo genitore.

```markdown
- [ ] scrivere il capitolo. out `file/capitolo.md`
  - [ ] raccogliere le fonti. out `file/fonti.md`
  - [ ] stendere la bozza. in `file/fonti.md`. out `file/capitolo.md`
```

Un figlio è a sua volta una checkbox. Può avere input e output propri.

**Proposta.** Un solo livello di figli in questa prima forma. Alberi più profondi sono una [domanda aperta](../domande-aperte.md).

## Cosa un agente legge

Quando esegue un task, l'agente legge:

- il file della giornata corrente
- la riga di quel task, e gli step figli se il task è un albero
- i file elencati in `in` su quella riga, o sugli step che sta eseguendo

Non legge le altre giornate. Non legge i file `out` di altri task, salvo che quella riga li elenchi come `in`. Non scrive sul workday altro che il cambio di checkbox del task che ha finito.

## Cosa un agente non scrive sul workday

Non aggiunge risultati, commenti, orari, link a log, né checkbox nuove senza che tu l'abbia chiesto. Se il task produce osservazioni, quelle vanno nel file `out` nominato dalla riga.
