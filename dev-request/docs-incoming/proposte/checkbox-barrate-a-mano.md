# Checkbox barrate a mano

## Cosa c'è oggi

**Requisito.** Lo script è l'unico scrittore delle checkbox, della headline, del reminder in fondo al workday, di `future-activities.md` e dei file in `future-activities/`. Vedi [proposte in docs](../../docs/proposte/README.md).

**Requisito.** Gli agenti scrivono sul tracker tramite script. Vedi [requisiti](../../docs/requisiti.md).

**Requisito.** L'agente, finito un task, barra la checkbox tramite script. Non scrive altro sul workday. Vedi [skill e script](../../docs/proposte/skill-and-scripts.md).

Le skill e `references/workday-format.md` dicono di non modificare il workday a mano. `check-task` è lo script che barra.

## Caso emerso

Nel log di prova del 2026-12-18, due task del 18 risultano già barrati e nel log non c'è un `check-task`. Il piano degli esiti attribuisce il caso a un'attività manuale: l'utente può barrare le checkbox, e al limite l'agente deve chiedere.

Quel comportamento non sta in `docs`. Lì lo script resta l'unico scrittore delle checkbox.

## Proposta

**Proposta.** L'utente può barrare una checkbox a mano sul file. L'agente non barra a mano. Se trova una checkbox già `- [x]` senza aver chiamato `check-task`, chiede all'utente e non la riapre da solo.

**Proposta.** Resta vero che l'agente passa da `check-task`. La mano dell'utente è un'eccezione, non un secondo scrittore per l'agente.

## Cosa cambia se si conferma

- In `docs`, il requisito "lo script è l'unico scrittore delle checkbox" va ristretto: unico scrittore per l'agente.
- Nelle skill e in `references/workday-format.md` va detto che l'utente può barrare a mano, e che l'agente chiede se trova una checkbox già chiusa.
- Il reminder in fondo al workday oggi dice `Change this file only through the tracker scripts.` Va deciso se quella frase resta così.

## Cosa non si fa ora

Le skill restano come sono: non si modifica il workday a mano. Lo script resta l'unico scrittore previsto dal plugin.
