# Skill e script

## Requisiti

**Requisito.** La skill è scritta in inglese.

**Requisito.** Gli agenti scrivono sul tracker tramite script. Python 3 oppure Node.js è un prerequisito da segnalare nella documentazione.

**Feedback accettato.** Nella prima versione serve una skill, non solo `close-day`. Hai chiesto di guardare pstack e le skill di Matt Pocock.

## Cosa si prende da quelle skill

Le skill di Matt Pocock tengono un `SKILL.md` corto, in inglese, con nome, descrizione e passi. `writing-for-agents` chiede di dire quando usare la skill e di non gonfiare il testo sempre carico. `handoff` mostra come scrivere un contesto per dopo, senza duplicare file già esistenti.

pstack separa skill di setup, skill di lavoro, e script per i passi deterministici. `setup-pstack` scrive un file utente. Gli script stanno accanto alla skill.

**Proposta.** Questo progetto segue lo stesso taglio:

- `cat-tracker` skill, in inglese, per leggere una giornata ed eseguire un task
- `setup-cat-tracker` skill, in inglese, per i giorni lavorativi
- script per `close-day`, `postpone-task`, `find-open-days`, e per aggiornare checkbox, campi `out` e riga di stato

I nomi restano proposte finché non confermi.

## Prerequisito

**Proposta.** La documentazione della skill dice che serve Python 3 oppure Node.js, secondo la scelta ancora aperta.

Su questa macchina, al momento della revisione, ci sono entrambi: Python 3.14.6 e Node.js v26.3.1. Questo non decide il runtime del progetto.

**Proposta.** Si sceglie un solo runtime, per non mantenere due implementazioni. Quale dei due resta una [domanda aperta](../domande-aperte.md).

## Cosa passa dallo script

**Feedback accettato.** L'agente, finito un task, barra la checkbox. Non scrive altro sul workday.

**Proposta.** Barrare, aggiungere `out`, spostare, rinviare, chiudere il giorno e cambiare l'icona passano dallo script. L'agente può scrivere i file `out` del task, perché sono il prodotto del lavoro.

## Cosa la skill dice all'agente

**Proposta.** Testo in inglese, di questo tenore:

- Read only the current workday, the current task, and the files named in `in`.
- Do not open `future-activities.md` or `future-activities/` during current work.
- Write results to the files named in `out`.
- Change the workday only through the scripts.
- If the task has no `out`, write the results to a file, then add `out` through the script.

La skill non è ancora scritta. Questo file è solo design.
