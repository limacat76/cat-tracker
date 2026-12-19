# Domande aperte

Una domanda per voce. Queste domande continuano [docs/domande-aperte.md](../docs/domande-aperte.md). Lì le domande della revisione precedente risultano chiuse.

Le risposte del 2026-12-19 stanno in [requisiti in ingresso](requisiti.md) e nelle proposte. Qui restano solo i punti ancora aperti.

## Ancora da scegliere

1. Per `add-task`, il parametro di posizione è `--at <n>`?

Scegli tu.

2. `--at <n>` indica la posizione 1-based tra i fratelli, cioè il primo livello oppure i figli di `--parent`?

Scegli tu.

3. Senza parametro di posizione, `add-task` resta in coda come oggi?

Sì.

4. Serve ancora uno script che sposta un task già scritto, oppure bastano l'inserimento posizionale e il riordino a mano?

Scegli tu.

5. Se l'utente barra a mano la checkbox del lavoro in corso, l'agente annota il fatto nel report finale e basta, senza chiedere?

Sì.

6. L'agente resta l'unico che deve passare dagli script, anche se l'utente può barrare, aggiungere o riordinare a mano?

Sì.

7. Il reminder `Change this file only through the tracker scripts.` resta così?

Sì.

## Già chiuso in questa cartella

Ordinamento automatico per `files` o per `status`: non serve per ora. L'utente può barrare a mano. L'utente può aggiungere a mano una riga di task. L'utente può riordinare a mano mentre l'agente lavora; l'agente cerca di fare il lavoro migliore possibile. Se l'utente barra a mano il lavoro in corso, l'agente lo rileva nel report finale e non si blocca. La mano dell'utente è un'eccezione. Un giorno aperto senza checkbox dopo `postpone-task` è ammesso. `find-open-days` non lo segnala in modo diverso: il gattino è il discriminante.

## Fuori da questa revisione

Non si unisce in `docs` e non si implementa finché queste domande non sono chiuse.
