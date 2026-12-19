# Domande aperte

Una domanda per voce. Queste domande continuano [docs/domande-aperte.md](../docs/domande-aperte.md). Lì le domande della revisione precedente risultano chiuse.

## Ancora da scegliere

1. Si introduce uno script per spostare un task, con `--before` e `--after` anche in `add-task`?

`add-task` deve aggiungere un task quindi qualcosa di posizionale ci vuole. Perché non --at?

2. Si introduce anche un ordinamento per `files` o per `status`?

Quello non serve per ora.

3. L'utente può barrare una checkbox a mano, e l'agente deve chiedere se trova una checkbox già chiusa?

L'utente può barrare le checkbox a mano sì, in teoria l'agente trova le checkbox chiuse per altre attività.
Nel caso l'utente barri la checkbox di un lavoro che è in corso con l'agente mi aspetto che l'agente lo rilevi nel report finale ma non blocchi su una cosa così banale. Confermo che mi aspetto che l'utente che barra a mano sia un eccezione, e che i conflitti sul task attuale siano un caso minimo (magari l'utente potrebbe mettere dei task a mano tipo `- [ ] lavare l'auto`, mentre l'agente fa `- [ ] prenotare il parrucchiere`). Se l'utente riordinasse i task mentre l'agente ci sta lavorando sopra dichiariamo che l'agente cerca di fare il lavoro migliore possibile.

4. Un giorno aperto senza checkbox, dopo `postpone-task` sull'ultimo task, è ammesso?

Avevamo detto di sì mi pare.

5. Se quel giorno è ammesso, `find-open-days` deve segnalarlo in modo diverso da un giorno aperto con lavoro?

No, il gattino è il discriminante.

## Già chiuso in questa cartella

Niente. I file in `docs-incoming` sono proposte da iterare.

## Fuori da questa revisione

Non si implementano riordino, barratura a mano, né il giorno aperto senza checkbox finché queste domande non sono chiuse.
