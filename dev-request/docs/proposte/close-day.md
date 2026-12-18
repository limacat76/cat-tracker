# Comando close-day

## Requisiti

**Requisito.** Deve esistere `close-day`. Chiude il giorno.

**Requisito.** Il comando sposta solo le checkbox non finite su un'altra giornata. L'esempio di destinazione è la prossima giornata lavorativa.

**Requisito.** Per un'attività con sottoattività valgono le regole in [albero](albero.md).

**Requisito.** I giorni di destinazione seguono il [setup dei giorni lavorativi](setup-giorni.md).

**Requisito.** `close-day` chiude anche se oggi non è un giorno lavorativo.

**Requisito.** Comando e parametri sono in inglese.

**Requisito.** La stellina marca un giorno chiuso.

**Requisito.** Il merge di più giorni col gattino sposta solo le checkbox non finite e chiude i giorni vecchi con la stellina.

## Nome e argomenti

```text
close-day --context JIRA-910623
close-day --context JIRA-910623 --day 2026-12-18
close-day --context JIRA-910623 --day 2026-12-18 --to 2026-12-21
```

Senza `--day`, chiude oggi.

`--day` chiude quella data.

`--to` sceglie la giornata di destinazione. Senza `--to`, la destinazione è la prossima giornata lavorativa dopo il giorno chiuso.

`--context` indica lo stream. Vedi [layout](layout.md).

Se `--to` punta a un giorno non lavorativo, il comando si ferma. Chiudere un giorno non lavorativo è ammesso. Spostare lavoro su un giorno non lavorativo no.

## Cosa significa chiudere

`close-day` legge `<slug-contesto>/AAAA-MM-GG.md` del giorno da chiudere.

Poi, per ogni attività di primo livello:

1. Checkbox semplice `- [x]`. Resta sul giorno chiuso.
2. Checkbox semplice `- [ ]`. Esce dal giorno chiuso e entra nel file della giornata di destinazione, in coda, ancora `- [ ]`, stesso testo.
3. Albero. Applica [le regole dell'albero](albero.md).

Le checkbox non finite spariscono dal file originale.

Se la destinazione ha già delle checkbox, le nuove vanno in coda, prima del reminder per gli agenti.

Le checkbox già chiuse non si copiano. Il comando non cancella i file di input o di output. Non tocca `future-activities.md`. Non legge `future-activities/`.

Se il file di destinazione non esiste, `close-day` lo crea con la headline, il gattino e il reminder corto in fondo.

A chiusura riuscita, la headline del giorno chiuso passa dal gattino alla stellina. Il reminder in fondo resta.

## Più giorni col gattino

Uno stream può avere più giornate col gattino, se l'utente è disordinato o si è dimenticato. In quel caso la skill `find-open-days` suggerisce un merge nel giorno corrente. Se oggi è già chiuso, suggerisce il merge nel giorno dopo.

Il merge sposta solo le checkbox non finite dai giorni aperti più vecchi verso il giorno scelto. Poi chiude i giorni svuotati di lavoro aperto, con la stellina. Le checkbox già finite restano sul giorno vecchio. Il reminder in fondo resta su ogni file.

Dopo la conferma, il merge lo esegue lo script dedicato `merge-days`. `find-open-days` lo suggerisce. Non lo esegue da solo. `close-day` resta la chiusura di un giorno verso la prossima giornata lavorativa.

```text
merge-days --context JIRA-910623
```

## Esempio

Giorno `JIRA-910623/2026-12-18.md` prima di `close-day`, Friday, setup Monday-Friday. Il reminder in fondo è omesso in questo frammento. Nel file sta dopo le checkbox.

```markdown
JIRA-910623 - 2026-12-18 - 😺

- [x] calcolare la radice quadrata di -2 in: `formula_che_ci_hanno_insegnato_gli_alieni.md` out: `risultato.md` `difficolta_ad_applicare_la_formula_aliena.md`
- [ ] rivedere il testo di `bozza.md` out: `bozza.md`
```

Dopo `close-day`, `2026-12-18.md`:

```markdown
JIRA-910623 - 2026-12-18 - ⭐️

- [x] calcolare la radice quadrata di -2 in: `formula_che_ci_hanno_insegnato_gli_alieni.md` out: `risultato.md` `difficolta_ad_applicare_la_formula_aliena.md`
```

`2026-12-21.md` (Monday):

```markdown
JIRA-910623 - 2026-12-21 - 😺

- [ ] rivedere il testo di `bozza.md` out: `bozza.md`
```

La checkbox non finita è stata spostata. Sul giorno chiuso restano le checkbox finite e gli alberi parziali descritti in [albero](albero.md). In entrambi i file, in fondo, resta il reminder.

## Idempotenza

Rilanciare `close-day` sullo stesso giorno, a spostamento già fatto, lascia i file com'erano. Non crea doppioni sulla destinazione. Se il primo lancio si è fermato a metà, il secondo completa lo spostamento confrontando le righe già presenti in destinazione.

## Cosa il comando non fa

Non esegue i task. Non legge i file `in:` e `out:`, salvo per copiare la riga così com'è. Non marca da solo una checkbox semplice come fatta. Sulle attività ad albero applica le regole in [albero](albero.md). Non salta le festività. Non tocca altri stream. Non legge `future-activities`. Non cerca gli stream aperti. Quella ricerca è di `find-open-days`. Non unisce più gattini. Quel passo è di `merge-days`.
