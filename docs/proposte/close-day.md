# Comando close-day

## Requisiti

**Requisito.** Deve esistere un comando che chiude il giorno.

**Requisito.** Il comando sposta solo le checkbox non finite su un'altra giornata. L'esempio di destinazione è la prossima giornata lavorativa.

**Requisito.** Per un'attività con sottoattività valgono le regole in [albero](albero.md).

**Requisito.** I giorni di destinazione seguono il [setup dei giorni lavorativi](setup-giorni.md).

**Requisito.** `close-day` chiude anche se oggi non è un giorno lavorativo.

**Feedback accettato.** Comando e parametri sono in inglese.

## Nome e argomenti

**Proposta.** Il comando si chiama `close-day`.

```text
close-day --context JIRA-910623
close-day --context JIRA-910623 --day 2026-12-18
close-day --context JIRA-910623 --day 2026-12-18 --to 2026-12-21
```

**Feedback accettato.** Senza `--day`, chiude oggi.

**Feedback accettato.** L'override della destinazione resta, con una keyword in inglese.

**Proposta.** La keyword è `--to`.

`--day` chiude quella data.

`--to` sceglie la giornata di destinazione. Senza `--to`, la destinazione è la prossima giornata lavorativa dopo il giorno chiuso.

`--context` indica `<slug-contesto>/`. Vedi [layout](layout.md).

**Proposta.** Se `--to` punta a un giorno non lavorativo, il comando si ferma. Chiudere un giorno non lavorativo è ammesso. Spostare lavoro su un giorno non lavorativo no, salvo `--to` esplicito verso un giorno che il setup considera lavorativo.

## Cosa significa chiudere

`close-day` legge `<slug-contesto>/AAAA-MM-GG.md` del giorno da chiudere.

Poi, per ogni attività di primo livello:

1. Checkbox semplice `- [x]`. Resta sul giorno chiuso.
2. Checkbox semplice `- [ ]`. Esce dal giorno chiuso e entra nel file della giornata di destinazione, in coda, ancora `- [ ]`, stesso testo.
3. Albero. Applica [le regole dell'albero](albero.md).

**Feedback accettato.** Le checkbox non finite spariscono dal file originale.

**Feedback accettato.** Se la destinazione ha già delle checkbox, le nuove vanno in coda. In teoria non dovrebbe succedere. Come default va bene.

Le checkbox già chiuse non si copiano. Il comando non cancella i file di input o di output. Non tocca `future-activities.md`.

Se il file di destinazione non esiste, `close-day` lo crea con la riga di stato e il gattino.

**Proposta.** A chiusura riuscita, la riga di stato del giorno chiuso passa dal gattino alla stellina. Vedi la [domanda aperta](../domande-aperte.md) sul significato della stellina.

## Esempio

Giorno `JIRA-910623/2026-12-18.md` prima di `close-day`, Friday, setup Monday-Friday:

```markdown
JIRA-910623 - 2026-12-18 - 😺
<!-- cat-tracker workday. skill: cat-tracker. context: JIRA-910623 -->

- [x] calcolare la radice quadrata di -2. in `formula_che_ci_hanno_insegnato_gli_alieni.md`. out `risultato.md` `difficolta_ad_applicare_la_formula_aliena.md`
- [ ] rivedere il testo di `bozza.md`. out `bozza.md`
```

Dopo `close-day`, `2026-12-18.md`:

```markdown
JIRA-910623 - 2026-12-18 - ⭐️
<!-- cat-tracker workday. skill: cat-tracker. context: JIRA-910623 -->

- [x] calcolare la radice quadrata di -2. in `formula_che_ci_hanno_insegnato_gli_alieni.md`. out `risultato.md` `difficolta_ad_applicare_la_formula_aliena.md`
```

`2026-12-21.md` (Monday):

```markdown
JIRA-910623 - 2026-12-21 - 😺
<!-- cat-tracker workday. skill: cat-tracker. context: JIRA-910623 -->

- [ ] rivedere il testo di `bozza.md`. out `bozza.md`
```

La checkbox non finita è stata spostata. Sul giorno chiuso restano le checkbox finite e gli alberi parziali descritti in [albero](albero.md).

## Idempotenza

**Proposta.** Rilanciare `close-day` sullo stesso giorno, a spostamento già fatto, lascia i file com'erano. Non crea doppioni sulla destinazione. Se il primo lancio si è fermato a metà, il secondo completa lo spostamento confrontando le righe già presenti in destinazione.

## Cosa il comando non fa

Non esegue i task. Non legge i file `in` e `out`, salvo per copiare la riga così com'è. Non marca da solo una checkbox semplice come fatta. Sulle attività ad albero applica le regole confermate in [albero](albero.md). Non salta le festività. Non tocca altri stream. Non legge `future-activities`.
