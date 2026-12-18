# Input e output delle attività

## Requisiti

**Requisito.** Ogni attività può referenziare file in input e file in output.

**Requisito.** Esempio dato:

```text
- [ ] calcolare la radice quadrata di -2 usando `formula_che_ci_hanno_insegnato_gli_alieni.md` mettere i risultati in `risultato.md` e le osservazioni in `difficolta_ad_applicare_la_formula_aliena.md`
```

**Requisito.** Un agente non deve inquinare il workday. Gli esiti non stanno nella descrizione del task.

**Requisito.** La skill è scritta in inglese.

## Significato dell'esempio

L'esempio chiede tre cose sulla stessa riga.

- Input. `formula_che_ci_hanno_insegnato_gli_alieni.md`
- Output dei risultati. `risultato.md`
- Output delle osservazioni. `difficolta_ad_applicare_la_formula_aliena.md`

La prosa italiana dice il ruolo di ciascun file. Un agente vede tre path tra backtick e deve ancora capire chi è input e chi è output.

## Forma con campi

**Feedback accettato.** La forma con campi è quella da usare. Permette di validare i campi per inserimento, aggiornamento e spostamento.

Riscrittura dell'esempio:

```markdown
- [ ] calcolare la radice quadrata di -2. in `formula_che_ci_hanno_insegnato_gli_alieni.md`. out `risultato.md` `difficolta_ad_applicare_la_formula_aliena.md`
```

Stesso task, stessi tre file, ruoli distinti. La descrizione del task può restare in italiano o in un'altra lingua. I campi restano `in` e `out`.

Altri casi:

```markdown
- [ ] rileggere `note.md`
- [ ] produrre l'elenco. out `elenco.md`
- [ ] unire `a.md` e `b.md`. out `unione.md`
```

**Proposta.** Se `in` o `out` manca, la riga resta valida. Un task può non avere file.

**Proposta.** Il parser accetta solo i campi. La forma libera non entra nella validazione.

## Path

**Feedback accettato.** Giornate e file stanno insieme in `<slug-contesto>/`.

**Proposta.** Un path tra backtick è relativo a `<slug-contesto>/`, salvo che sia assoluto.

**Proposta.** I file di output possono non esistere ancora. L'agente li crea. I file di input devono esistere quando l'agente esegue il task. Se un input manca, l'agente lascia la checkbox aperta e scrive il problema nel file di output delle osservazioni, se la riga ne nomina uno. Non scrive l'errore sul workday.

## Dove finiscono gli esiti

**Requisito.** Il workday resta minimo.

**Proposta.** Risultati e osservazioni stanno solo nei file `out`.

**Feedback accettato.** Se un task non nomina un file `out`, si suggerisce all'agente di mettere i risultati e di modificare l'attività aggiungendo `out`.

**Proposta.** L'agente scrive i risultati in un file, poi chiama lo script che aggiorna la riga aggiungendo `out` con quel path, poi chiude la checkbox. Non inventa un file di log sul workday. Il nome di default del file, se l'agente deve sceglierlo, resta una [domanda aperta](../domande-aperte.md).

## Attività future

Il lavoro che non entra nello stream corrente va in [future-activities](future-activities.md). Non si mescola con gli `in` e gli `out` della giornata corrente.
