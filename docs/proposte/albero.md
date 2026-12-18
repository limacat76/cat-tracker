# Comportamento delle attività ad albero

## Requisiti

**Requisito.** Le checkbox possono essere ad albero.

**Requisito.** Se un'attività ha sottoattività, nel giorno che si chiude l'attività principale resta, con un trattino al posto della X.

**Requisito.** Nel copiare quell'attività principale si copiano solo gli step non ancora chiusi.

**Requisito.** close-day sposta solo le checkbox non finite.

## Forma dell'albero

**Proposta.** L'attività principale è una checkbox di primo livello. Le sottoattività sono checkbox figlie, indentate.

```markdown
- [ ] scrivere il capitolo. out `file/capitolo.md`
  - [x] raccogliere le fonti. out `file/fonti.md`
  - [ ] stendere la bozza. in `file/fonti.md`. out `file/capitolo.md`
```

## Quando l'albero è tutto chiuso

Se ogni step figlio è `- [x]`, **Proposta.** close-day tratta l'attività principale come finita. Se la principale è ancora `- [ ]`, il comando la considera chiusa perché tutti gli step sono chiusi, la lascia sul giorno con `- [x]`, e non copia nulla. Se preferisci che solo tu barri la principale, è una [domanda aperta](../domande-aperte.md).

Esempio, tutto chiuso, resta sul giorno:

```markdown
- [x] scrivere il capitolo. out `file/capitolo.md`
  - [x] raccogliere le fonti. out `file/fonti.md`
  - [x] stendere la bozza. in `file/fonti.md`. out `file/capitolo.md`
```

## Quando restano step aperti

Giorno che si chiude, prima di close-day:

```markdown
- [ ] scrivere il capitolo. out `file/capitolo.md`
  - [x] raccogliere le fonti. out `file/fonti.md`
  - [ ] stendere la bozza. in `file/fonti.md`. out `file/capitolo.md`
  - [x] rileggere `file/capitolo.md`
```

**Requisito.** Sul giorno che si chiude, l'attività principale resta con un trattino al posto della X.

**Proposta.** Quella riga diventa `- [-]`. Gli step già chiusi restano sotto di essa, con `- [x]`. Gli step non chiusi lasciano il giorno, perché close-day sposta solo le checkbox non finite.

Dopo close-day, giorno chiuso:

```markdown
- [-] scrivere il capitolo. out `file/capitolo.md`
  - [x] raccogliere le fonti. out `file/fonti.md`
  - [x] rileggere `file/capitolo.md`
```

**Requisito.** Nel copiare l'attività principale si copiano solo gli step non ancora chiusi.

Giorno di destinazione:

```markdown
- [ ] scrivere il capitolo. out `file/capitolo.md`
  - [ ] stendere la bozza. in `file/fonti.md`. out `file/capitolo.md`
```

Sulla destinazione l'attività principale torna `- [ ]`, perché il lavoro continua. Gli step copiati restano `- [ ]`.

## Attività principale senza figli aperti e figli tutti spostati

Se nessuno step è chiuso, sul giorno che si chiude resterebbe una principale senza figli. **Proposta.** In quel caso l'intero albero si sposta, come una checkbox semplice non finita. Sul giorno chiuso non resta il trattino, perché non c'è nessuno step chiuso da conservare sotto la principale. Se vuoi il trattino anche in questo caso, è una [domanda aperta](../domande-aperte.md).

Prima:

```markdown
- [ ] scrivere il capitolo. out `file/capitolo.md`
  - [ ] raccogliere le fonti. out `file/fonti.md`
  - [ ] stendere la bozza. in `file/fonti.md`. out `file/capitolo.md`
```

Dopo la chiusura, l'albero non resta sul giorno chiuso.

Sulla destinazione compare l'albero intero, ancora aperto.

## Step già `- [-]`

Un giorno già chiuso non si richiude per spostare di nuovo. close-day su un file che contiene `- [-]` e nessuno step `- [ ]` non sposta altro da quell'albero.

## Lettura da parte di un agente

Su una giornata aperta, l'agente esegue gli step `- [ ]`. Non tratta `- [-]` come lavoro da fare. Su una giornata aperta, `- [-]` non dovrebbe comparire. Compare sul giorno chiuso.
