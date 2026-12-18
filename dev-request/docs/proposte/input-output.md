# Input e output delle attività

## Requisiti

**Requisito.** Ogni attività può referenziare file in input e file in output.

**Requisito.** Esempio dato:

```text
- [ ] calcolare la radice quadrata di -2 usando `formula_che_ci_hanno_insegnato_gli_alieni.md` mettere i risultati in `risultato.md` e le osservazioni in `difficolta_ad_applicare_la_formula_aliena.md`
```

**Requisito.** Un agente non deve inquinare il workday. Gli esiti non stanno nella descrizione del task.

**Requisito.** La skill è scritta in inglese.

**Requisito.** I marker sono `in:` e `out:`.

## Significato dell'esempio

L'esempio chiede tre cose sulla stessa riga.

- Input. `formula_che_ci_hanno_insegnato_gli_alieni.md`
- Output dei risultati. `risultato.md`
- Output delle osservazioni. `difficolta_ad_applicare_la_formula_aliena.md`

## Forma con marker

Riscrittura dell'esempio:

```markdown
- [ ] calcolare la radice quadrata di -2 in: `formula_che_ci_hanno_insegnato_gli_alieni.md` out: `risultato.md` `difficolta_ad_applicare_la_formula_aliena.md`
```

Stesso task, stessi tre file, ruoli distinti. La descrizione del task può restare in italiano o in un'altra lingua.

Altri casi:

```markdown
- [ ] rileggere `note.md`
- [ ] produrre l'elenco out: `elenco.md`
- [ ] unire `a.md` e `b.md` out: `unione.md`
- [ ] put the pot plant in the pot plant pot in: `pot-plant.md` out: `note.md`
```

Se `in:` o `out:` manca, la riga resta valida. Un task può non avere file.

Il parser accetta i marker. La forma libera non entra nella validazione.

## Path

Giornate e file stanno insieme in `<slug-contesto>/`.

Un path tra backtick è relativo a `<slug-contesto>/`, salvo che sia assoluto.

I file di output possono non esistere ancora. L'agente li crea. I file di input devono esistere quando l'agente esegue il task. Se un input manca, l'agente lascia la checkbox aperta e scrive il problema nel file di output delle osservazioni, se la riga ne nomina uno. Non scrive l'errore sul workday.

## Dove finiscono gli esiti

**Requisito.** Il workday resta minimo.

Risultati e osservazioni stanno solo nei file `out:`.

Se un task non nomina un file `out:`, l'agente può suggerire il nome del file e aggiungerlo passando dallo script come parametro. Poi chiude la checkbox. Il reminder in fondo al workday dice di scrivere gli esiti solo nei file `out:`. Il dettaglio sta nella skill. L'agente non aggiunge un file di log sul workday.

## Attività future

Il lavoro rinviato va in [future-activities](future-activities.md). Non si mescola con gli `in:` e gli `out:` della giornata corrente. Non ci si ritorna.
