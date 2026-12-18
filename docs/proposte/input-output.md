# Input e output delle attività

## Requisiti

**Requisito.** Ogni attività può referenziare file in input e file in output.

**Requisito.** Esempio dato:

```text
- [ ] calcolare la radice quadrata di -2 usando `formula_che_ci_hanno_insegnato_gli_alieni.md` mettere i risultati in `risultato.md` e le osservazioni in `difficolta_ad_applicare_la_formula_aliena.md`
```

**Requisito.** Un agente non deve inquinare il workday. Gli esiti non stanno nella descrizione del task.

## Significato dell'esempio

L'esempio chiede tre cose sulla stessa riga.

- Input. `formula_che_ci_hanno_insegnato_gli_alieni.md`
- Output dei risultati. `risultato.md`
- Output delle osservazioni. `difficolta_ad_applicare_la_formula_aliena.md`

La prosa (`usando`, `mettere i risultati in`, `e le osservazioni in`) dice il ruolo di ciascun file. Un umano la legge. Un agente, sulla stessa riga, vede tre path tra backtick e deve ancora capire chi è input e chi è output.

## Due forme confrontate

Forma libera. Si tiene l'esempio così com'è. I path restano tra backtick. Il ruolo si ricava dalle parole italiane intorno.

Forma con campi. Si tengono descrizione minima e path, e si marcano i ruoli con `in` e `out`.

| | Forma libera | Forma con campi |
| --- | --- | --- |
| Vicinanza al tuo esempio | Identica | Stesso contenuto, parole di ruolo fisse |
| Lettura da parte di un agente | Deve interpretare la prosa | I ruoli sono espliciti |
| Rischio | Un path può essere scambiato di ruolo | La riga è un po' più secca |
| Inquinamento del workday | Basso, se la prosa resta corta | Basso |

Questa proposta sceglie la forma con campi per i file che il comando e l'agente devono interpretare. La forma libera resta accettabile per un umano che scrive a mano, ed è una [domanda aperta](../domande-aperte.md) se il parser deve accettarla.

## Forma con campi

Riscrittura dell'esempio:

```markdown
- [ ] calcolare la radice quadrata di -2. in `formula_che_ci_hanno_insegnato_gli_alieni.md`. out `risultato.md` `difficolta_ad_applicare_la_formula_aliena.md`
```

Stesso task, stessi tre file, ruoli distinti.

Altri casi:

```markdown
- [ ] rileggere `file/note.md`
- [ ] produrre l'elenco. out `file/elenco.md`
- [ ] unire `file/a.md` e `file/b.md`. out `file/unione.md`
```

Se `in` o `out` manca, la riga resta valida. Un task può non avere file.

## Path

**Proposta.** Un path tra backtick è relativo alla radice del tracker, salvo che sia assoluto.

**Proposta.** I file di output possono non esistere ancora. L'agente li crea. I file di input devono esistere quando l'agente esegue il task. Se un input manca, l'agente lascia la checkbox aperta e scrive il problema nel file di output delle osservazioni, se la riga ne nomina uno. Non scrive l'errore sul workday.

## Dove finiscono gli esiti

**Requisito.** Il workday resta minimo.

**Proposta.** Risultati e osservazioni stanno solo nei file `out`. Il workday registra al massimo che il task è chiuso, con `- [x]`.

Se un task non nomina un file `out`, l'agente esegue il task e barra la checkbox. Non inventa un file di log sul workday. Se serve un posto per l'esito, la riga deve nominare un `out`. Questa regola è da confermare in [domande aperte](../domande-aperte.md).
