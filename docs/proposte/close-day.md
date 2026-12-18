# Comando close-day

## Requisiti

**Requisito.** Deve esistere un comando che chiude il giorno.

**Requisito.** Il comando sposta solo le checkbox non finite su un'altra giornata. L'esempio di destinazione è la prossima giornata lavorativa.

**Requisito.** Per un'attività con sottoattività valgono le regole in [albero](albero.md).

**Requisito.** I giorni di destinazione seguono il [setup dei giorni lavorativi](setup-giorni.md).

## Nome e argomenti

**Proposta.** Il comando si chiama `close-day`.

```text
close-day
close-day --giorno 2026-12-18
close-day --giorno 2026-12-18 --verso 2026-12-21
```

Senza argomenti, chiude oggi e usa come destinazione la prossima giornata lavorativa dopo oggi.

`--giorno` chiude quella data.

`--verso` sceglie la giornata di destinazione. Senza `--verso`, la destinazione è la prossima giornata lavorativa dopo il giorno chiuso.

La destinazione deve essere un giorno lavorativo secondo il setup. Se `--verso` punta a un giorno non lavorativo, il comando si ferma.

## Cosa significa chiudere

close-day legge `giornate/AAAA-MM-GG.md` del giorno da chiudere.

Poi, per ogni attività di primo livello:

1. Checkbox semplice `- [x]`. Resta sul giorno chiuso.
2. Checkbox semplice `- [ ]`. Esce dal giorno chiuso e entra nel file della giornata di destinazione, in coda, ancora `- [ ]`, stesso testo.
3. Albero. Applica [le regole dell'albero](albero.md).

Le checkbox già chiuse non si copiano. Il comando non cancella i file di input o di output.

Se il file di destinazione non esiste, close-day lo crea. Se esiste già, aggiunge in coda solo le checkbox che deve spostare, senza duplicare una riga identica già presente.

## Esempio

Giorno `2026-12-18.md` prima di close-day, venerdì, setup lunedì-venerdì:

```markdown
- [x] calcolare la radice quadrata di -2. in `file/formula_che_ci_hanno_insegnato_gli_alieni.md`. out `file/risultato.md` `file/difficolta_ad_applicare_la_formula_aliena.md`
- [ ] rivedere il testo di `file/bozza.md`. out `file/bozza.md`
```

Dopo close-day, `2026-12-18.md`:

```markdown
- [x] calcolare la radice quadrata di -2. in `file/formula_che_ci_hanno_insegnato_gli_alieni.md`. out `file/risultato.md` `file/difficolta_ad_applicare_la_formula_aliena.md`
```

`2026-12-21.md` (lunedì):

```markdown
- [ ] rivedere il testo di `file/bozza.md`. out `file/bozza.md`
```

La checkbox non finita è stata spostata, non copiata. Sul giorno chiuso restano solo le checkbox finite, e gli alberi parziali descritti in [albero](albero.md).

## Idempotenza

**Proposta.** Rilanciare close-day sullo stesso giorno, a spostamento già fatto, lascia i file com'erano. Non crea doppioni sulla destinazione. Se il primo lancio si è fermato a metà, il secondo completa lo spostamento confrontando le righe già presenti in destinazione.

## Cosa il comando non fa

Non esegue i task. Non legge i file `in` e `out`, salvo per copiare la riga così com'è. Non marca da solo una checkbox come fatta. Non salta le festività. Non tocca altri tracker.
