# Proposte di design

Queste pagine descrivono la forma attuale del sistema. Un **Requisito** è un punto chiesto. Una **Proposta** è ancora da confermare.

Ordine di lettura:

1. [Layout di directory e file](layout.md)
2. [Formato del workday](formato-workday.md)
3. [Input e output delle attività](input-output.md)
4. [Setup dei giorni lavorativi](setup-giorni.md)
5. [Comando close-day](close-day.md)
6. [Comportamento delle attività ad albero](albero.md)
7. [Attività future](future-activities.md)
8. [Ricerca dei giorni aperti](find-open-days.md)
9. [Skill e script](skill-and-scripts.md)
10. [Progressive disclosure](progressive-disclosure.md)

I punti da rivedere insieme stanno in [domande aperte](../domande-aperte.md).

## Forma scelta

Ogni stream è una directory `<slug-contesto>/`. Dentro stanno le giornate e i file del lavoro. Il setup dei giorni lavorativi è dell'utente, fuori da quello stream.

Un agente che esegue un task legge la riga di quel task, il reminder in fondo al workday, e i file che la riga nomina. Il formato completo sta in `references/workday-format.md` nella skill. Scrive gli esiti nei file di output. Sul workday l'agente non scrive a mano. Passa da uno script. Per spostare un task già scritto chiama `move-task`. L'utente può barrare, aggiungere o riordinare a mano. È un'eccezione.

Skill, comandi e parametri sono in inglese.

Le skill utente sono `setup-cat-tracker`, `find-open-days`, `close-day`, `postpone-task`, `add-task` e `start-tracker`.

`move-task`, `merge-days`, `check-task` e `add-out` sono script. Non sono skill utente.

Le skill seguono la [progressive disclosure](progressive-disclosure.md).

Due forme restano scartate:

- Una riga libera come l'esempio originale, senza `in:` e `out:`.
- File di metadati accanto a ogni task, distinti dai file di input e output.

## Vincolo di non inquinamento

**Requisito.** Un agente che legge il workday non deve inquinarsi con dati inutili, e non deve inquinare il workday.

**Requisito.** Si sposta più lavoro possibile verso lo scripting. La documentazione segnala Python 3 come prerequisito.

**Requisito.** Per l'agente, lo script è l'unico scrittore delle checkbox, della headline, del reminder in fondo al workday, di `future-activities.md` e dei file in `future-activities/`. L'agente può ancora creare o aggiornare i file `out:` del task, perché quelli sono gli esiti del lavoro. L'utente può modificare il workday a mano. È un'eccezione.
