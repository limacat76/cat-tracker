# Checkbox barrate a mano

## Cosa c'è oggi

**Requisito.** Lo script è l'unico scrittore delle checkbox, della headline, del reminder in fondo al workday, di `future-activities.md` e dei file in `future-activities/`. Vedi [proposte in docs](../../docs/proposte/README.md).

**Requisito.** Gli agenti scrivono sul tracker tramite script. Vedi [requisiti](../../docs/requisiti.md).

**Requisito.** L'agente, finito un task, barra la checkbox tramite script. Non scrive altro sul workday. Vedi [skill e script](../../docs/proposte/skill-and-scripts.md).

Le skill e `references/workday-format.md` dicono di non modificare il workday a mano. `check-task` è lo script che barra.

## Caso emerso

Nel log di prova del 2026-12-18, due task del 18 risultano già barrati e nel log non c'è un `check-task`. Il piano degli esiti attribuisce il caso a un'attività manuale.

## Risposte del 2026-12-19

**Requisito.** L'utente può barrare una checkbox a mano. Vedi [requisiti in ingresso](../requisiti.md).

**Requisito.** L'agente trova checkbox chiuse anche per altre attività. Questo è atteso.

**Requisito.** Se l'utente barra a mano la checkbox del lavoro in corso, l'agente lo rileva nel report finale e non si blocca.

**Requisito.** La mano dell'utente è un'eccezione. I conflitti sul task attuale sono un caso minimo.

**Requisito.** L'utente può aggiungere a mano una riga, per esempio `- [ ] lavare l'auto`, mentre l'agente fa un altro task.

**Requisito.** Se l'utente riordina i task mentre l'agente ci sta lavorando, l'agente cerca di fare il lavoro migliore possibile.

La domanda di questo giro chiedeva anche se l'agente deve chiedere quando trova una checkbox già chiusa. La risposta non ripete quella domanda. Dice di rilevare il caso nel report finale e di non bloccarsi.

## Cosa resta da decidere

- Se l'agente, davanti a una checkbox già chiusa sul lavoro in corso, chiede comunque qualcosa, oppure annota e basta.
- Se l'agente resta l'unico che deve passare dagli script, mentre l'utente può modificare il file a mano.
- Se il reminder `Change this file only through the tracker scripts.` resta così.
- Quale testo di skill e di `references/workday-format.md` descrive la mano dell'utente.

## Cosa non si fa ora

Le skill restano come sono: l'agente non modifica il workday a mano. Lo script resta l'unico scrittore previsto dal plugin. `docs` non viene riscritto.
