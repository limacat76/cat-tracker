# Formato del workday

## Requisiti

**Requisito.** Ogni file di workday ha una o più checkbox con i file in todo.

**Requisito.** Le checkbox possono essere ad albero, anche a più livelli.

**Requisito.** Le descrizioni sono volutamente minime. Ogni task deve essere semplice.

**Requisito.** Un agente che legge il workday non deve inquinarsi con risultati o con lo stato di altre attività, e non deve inquinare il workday.

**Requisito.** Ogni workday ha una riga di stato `<slug-contesto> - <data> - <icona>`.

## Forma del file

**Feedback accettato.** Il file non è più una lista di sole checkbox. In testa c'è la riga di stato.

**Proposta.** Dopo la riga di stato c'è il commento minimo descritto in [layout](layout.md). Poi vengono solo le checkbox. Niente risultati, niente note di esecuzione.

Giorno aperto:

```markdown
JIRA-910623 - 2026-12-18 - 😺
<!-- cat-tracker workday. skill: cat-tracker. context: JIRA-910623 -->

- [ ] calcolare la radice quadrata di -2. in `formula_che_ci_hanno_insegnato_gli_alieni.md`. out `risultato.md` `difficolta_ad_applicare_la_formula_aliena.md`
- [ ] rivedere il testo di `bozza.md`. out `bozza.md`
```

**Feedback accettato.** Il gattino marca un giorno aperto. Esempio tuo: `JIRA-910623 - 2026-12-18 - 😺`.

**Feedback accettato.** Esiste anche la stellina. Esempio tuo: `JIRA-910623 - 2026-12-18 - ⭐️`.

**Proposta.** La stellina marca un giorno chiuso da `close-day`. Il significato preciso resta una [domanda aperta](../domande-aperte.md).

Dopo che il primo task è finito, il giorno è ancora aperto:

```markdown
JIRA-910623 - 2026-12-18 - 😺
<!-- cat-tracker workday. skill: cat-tracker. context: JIRA-910623 -->

- [x] calcolare la radice quadrata di -2. in `formula_che_ci_hanno_insegnato_gli_alieni.md`. out `risultato.md` `difficolta_ad_applicare_la_formula_aliena.md`
- [ ] rivedere il testo di `bozza.md`. out `bozza.md`
```

## Stati della checkbox

| Segno | Significato |
| --- | --- |
| `- [ ]` | Aperta. Ancora da fare. |
| `- [x]` | Chiusa. Fatta. |
| `- [-]` | Attività ad albero, nel giorno che si chiude, quando restano step aperti. Vedi [albero](albero.md). |

**Feedback accettato.** `- [-]` è il trattino al posto della X.

**Proposta.** `- [-]` non è un task da eseguire. Un agente che lavora la giornata ignora quella riga come lavoro.

Altri segni (`- [~]`, testo barrato, note sotto la riga) non fanno parte di questa proposta.

## Riga di un task

**Feedback accettato.** La forma con campi `in` e `out` va bene. Serve anche a validare input, aggiornamento e spostamento.

**Proposta.** Una riga ha questa forma:

```text
- [ ] <short text>. in `<path>` `<path>`. out `<path>` `<path>`
```

Regole:

- `<short text>` è la descrizione minima del task. Può essere in qualsiasi lingua.
- `in` elenca zero o più file di input. Si omette se non ci sono input.
- `out` elenca zero o più file di output. Si omette se non ci sono output.
- I path stanno tra backtick.
- I nomi di campo restano `in` e `out`, in inglese.
- Niente altro sulla riga. Niente esito, niente data, niente nome di chi ha lavorato.

**Proposta.** Il parser accetta solo questa forma. La riga libera dell'esempio originale resta il significato da preservare, non il formato da validare. Se vuoi accettare anche la forma libera, è una [domanda aperta](../domande-aperte.md).

## Albero

**Feedback accettato.** Già nella prima versione gli alberi possono essere più profondi di un livello.

**Proposta.** Ogni livello si indenta con due spazi.

```markdown
- [ ] scrivere il capitolo. out `capitolo.md`
  - [ ] raccogliere le fonti. out `fonti.md`
    - [ ] cercare gli articoli. out `articoli.md`
  - [ ] stendere la bozza. in `fonti.md`. out `capitolo.md`
```

Un figlio è a sua volta una checkbox. Può avere input e output propri. Può avere altri figli.

## Cosa un agente legge

Quando esegue un task, l'agente legge:

- il file della giornata corrente
- la riga di stato, per sapere contesto, data e se il giorno è aperto
- la riga di quel task, e gli step figli se il task è un albero
- i file elencati in `in` su quella riga, o sugli step che sta eseguendo

Non legge `future-activities.md` né `future-activities/` durante il lavoro corrente. Non legge i file `out` di altri task, salvo che quella riga li elenchi come `in`. Non scrive sul workday. Per barrare una checkbox chiama lo script. Vedi [skill e script](skill-and-scripts.md).

## Cosa non entra nel workday

Risultati, commenti, orari, link a log. Se il task produce osservazioni, quelle vanno nel file `out` nominato dalla riga.
