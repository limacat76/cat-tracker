# Requisiti in ingresso

Questo file continua [docs/requisiti.md](../docs/requisiti.md). Registra ciò che il feedback del 2026-12-19 ha già deciso. Non è ancora il design accettato. `docs` resta com'è finché il giro non è azionabile.

Le proposte stanno in [proposte](proposte/README.md). I punti ancora aperti stanno in [domande aperte](domande-aperte.md).

## Ordine dei task

**Requisito.** Per ora non si introduce un ordinamento automatico per `files` o per `status`.

L'inserimento in una posizione scelta, e lo spostamento di un task già scritto, restano da decidere. Vedi [riordino dei task](proposte/riordino-dei-task.md).

## Workday e mano dell'utente

**Requisito.** L'utente può barrare una checkbox a mano.

**Requisito.** L'utente può aggiungere a mano una riga di task.

**Requisito.** L'utente può riordinare a mano i task mentre l'agente ci sta lavorando.

**Requisito.** La mano dell'utente è un'eccezione. L'agente continua a scrivere sul tracker tramite script.

**Requisito.** Se l'utente barra a mano la checkbox del lavoro in corso, l'agente lo rileva nel report finale e non si blocca.

**Requisito.** Se l'utente riordina i task mentre l'agente ci sta lavorando, l'agente cerca di fare il lavoro migliore possibile.

Resta da decidere come skill, reminder e report applicano questi punti. Vedi [checkbox barrate a mano](proposte/checkbox-barrate-a-mano.md).

## Giorno aperto senza checkbox

**Requisito.** Un giorno aperto può restare senza checkbox dopo che `postpone-task` ha tolto l'ultimo task. Non è un failure state.

**Requisito.** Quel giorno equivale a un giorno aperto con tutte le checkbox barrate. L'utente può aggiungervi task.

**Requisito.** `find-open-days` non segnala in modo diverso un giorno aperto senza checkbox. Il gattino è il discriminante.

Vedi [giorno aperto senza checkbox](proposte/giorno-aperto-senza-checkbox.md).

## Cosa questo file non decide

Il parametro posizionale di `add-task`, l'eventuale script che sposta un task già scritto, e il testo di skill, reminder e report sulla mano dell'utente stanno in [domande aperte](domande-aperte.md).
