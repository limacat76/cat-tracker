# Proposte di design

Queste pagine descrivono la forma del sistema dopo il feedback. Un **Requisito** è testo tuo. Un **Feedback accettato** è una tua scelta della revisione. Una **Proposta** è ancora da confermare.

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

I punti da rivedere insieme stanno in [domande aperte](../domande-aperte.md).

Il testo originale del feedback sta in [FEEDBACK.md](FEEDBACK.md).

## Forma scelta

**Feedback accettato.** Ogni stream è una directory `<slug-contesto>/`. Dentro stanno le giornate e i file del lavoro. Il setup dei giorni lavorativi è dell'utente, fuori da quello stream.

**Feedback accettato.** Un agente che esegue un task legge la riga di quel task e i file che la riga nomina. Scrive gli esiti nei file di output. Sul workday non scrive a mano. Passa da uno script.

**Feedback accettato.** Skill, comandi e parametri sono in inglese.

Due forme scartate restano scartate:

- Una riga libera come l'esempio originale, senza campi `in` e `out`.
- File di metadati accanto a ogni task, distinti dai file `in` e `out`.

## Vincolo di non inquinamento

**Requisito.** Un agente che legge il workday non deve inquinarsi con dati inutili, e non deve inquinare il workday.

**Feedback accettato.** Si sposta più lavoro possibile verso lo scripting. La documentazione segnala Python 3 oppure Node.js come prerequisito.

**Proposta.** Lo script è l'unico scrittore delle checkbox, della riga di stato, di `future-activities.md` e dei file in `future-activities/`. L'agente può ancora creare o aggiornare i file `out` del task, perché quelli sono gli esiti del lavoro. Quale runtime usare resta una [domanda aperta](../domande-aperte.md).
