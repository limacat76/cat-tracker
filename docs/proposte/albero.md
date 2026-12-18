# Comportamento delle attività ad albero

## Requisiti

**Requisito.** Le checkbox possono essere ad albero.

**Requisito.** Gli alberi possono essere più profondi di un livello già nella prima versione.

**Requisito.** Se un'attività ha sottoattività, nel giorno che si chiude l'attività principale resta, con un trattino al posto della X.

**Requisito.** Nel copiare quell'attività principale si copiano solo gli step non ancora chiusi.

**Requisito.** `close-day` sposta solo le checkbox non finite.

**Feedback accettato.** `- [-]` è il trattino.

**Feedback accettato.** In [FEEDBACK.md](FEEDBACK.md) l'albero della prima proposta andava bene. Le risposte successive hanno confermato le regole di chiusura e hanno chiesto alberi più profondi.

## Forma dell'albero

**Proposta.** Ogni livello si indenta con due spazi.

```markdown
- [ ] scrivere il capitolo. out `capitolo.md`
  - [x] raccogliere le fonti. out `fonti.md`
    - [x] cercare gli articoli. out `articoli.md`
  - [ ] stendere la bozza. in `fonti.md`. out `capitolo.md`
```

## Regola ricorsiva

**Proposta.** Le regole confermate sul primo livello valgono a ogni nodo che ha figli.

Per ogni nodo con figli, `close-day` guarda i discendenti.

- Tutti gli step discendenti sono chiusi. Il nodo resta sul giorno chiuso. Se era `- [ ]`, diventa `- [x]`. Non si copia.
- Nessuno step discendente è chiuso. L'intero sottoalbero si sposta. Sul giorno chiuso quel nodo non resta.
- Alcuni discendenti sono chiusi e alcuni no. Sul giorno chiuso il nodo resta con `- [-]`. Sotto restano solo i discendenti chiusi, e i nodi intermedi necessari a tenerli. Sulla destinazione si copia il nodo come `- [ ]` con i soli step non chiusi, e i nodi intermedi necessari a tenerli.

**Feedback accettato.** Se tutti i figli sono chiusi e la principale è ancora `- [ ]`, `close-day` può marcare la principale `- [x]`.

**Feedback accettato.** Se nessuno step è chiuso, si sposta tutta l'alberatura.

**Feedback accettato.** Sul giorno chiuso gli step non finiti spariscono da sotto la principale, perché vengono spostati.

## Quando l'albero è tutto chiuso

```markdown
- [x] scrivere il capitolo. out `capitolo.md`
  - [x] raccogliere le fonti. out `fonti.md`
    - [x] cercare gli articoli. out `articoli.md`
  - [x] stendere la bozza. in `fonti.md`. out `capitolo.md`
```

Niente va in destinazione.

## Quando restano step aperti

Giorno che si chiude, prima di `close-day`:

```markdown
- [ ] scrivere il capitolo. out `capitolo.md`
  - [x] raccogliere le fonti. out `fonti.md`
    - [x] cercare gli articoli. out `articoli.md`
  - [ ] stendere la bozza. in `fonti.md`. out `capitolo.md`
  - [x] rileggere `capitolo.md`
```

Dopo `close-day`, giorno chiuso:

```markdown
- [-] scrivere il capitolo. out `capitolo.md`
  - [x] raccogliere le fonti. out `fonti.md`
    - [x] cercare gli articoli. out `articoli.md`
  - [x] rileggere `capitolo.md`
```

Giorno di destinazione:

```markdown
- [ ] scrivere il capitolo. out `capitolo.md`
  - [ ] stendere la bozza. in `fonti.md`. out `capitolo.md`
```

## Nessuno step chiuso

Prima:

```markdown
- [ ] scrivere il capitolo. out `capitolo.md`
  - [ ] raccogliere le fonti. out `fonti.md`
  - [ ] stendere la bozza. in `fonti.md`. out `capitolo.md`
```

Dopo la chiusura, l'albero non resta sul giorno chiuso.

Sulla destinazione compare l'albero intero, ancora aperto.

## Nodo intermedio misto

Se un figlio ha a sua volta figli misti, quel figlio prende `- [-]` sul giorno chiuso, e sulla destinazione torna `- [ ]` con i soli nipoti aperti. La regola è la stessa della principale.

## Step già `- [-]`

Un giorno già chiuso non si richiude per spostare di nuovo. `close-day` su un file che contiene `- [-]` e nessuno step `- [ ]` non sposta altro da quell'albero.

## Lettura da parte di un agente

Su una giornata aperta, l'agente esegue gli step `- [ ]`. Non tratta `- [-]` come lavoro da fare. Su una giornata aperta, `- [-]` non dovrebbe comparire. Compare sul giorno chiuso.
