# Istruzioni per l'agente

## In fondo alla workday

**Requisito.** Le istruzioni in fondo alla workday dicono di usare la skill `ct:ct-mode`, al posto del percorso `references/workday-format.md`.

**Perché.** Quel percorso vale solo dentro la cartella della skill, e dalla workday non si trova.

**Requisito.** Il rimando sta prima delle regole, e il testo diventa:

```markdown
## Agent instructions

Read this workday and the task you were given. The first line is the headline.
Before you start the task, use the skill `ct:ct-mode`, if it is available.
Write results only to `out:` files. Change this file only through the tracker scripts.
Do not open `future-activities`.
```

**Perché.** Le regole su che cosa leggere e scrivere servono prima di eseguire il task, non dopo.

**Requisito.** Il testo nuovo entra nelle workday create da questa versione in poi. Gli script conservano le istruzioni delle workday esistenti.

In caso di un workday già aperto senza numero numeralo direttamente.

Prova anche il caso l'utente abbia tagliato delle righe.

```
- [ ] 48 morto che parla
- [ ] 50 un numero tondo
```

## Descrizione di `ct-mode`

**Requisito.** La descrizione di `ct-mode` comprende il caso "esegui questo task della workday".

**Perché.** È il caso più comune, e senza di lui l'agente cerca i file del plugin nella cache e può leggerne una versione vecchia.

**Requisito.** La seconda frase della descrizione diventa:

```text
Use when the user runs /ct:ct-mode, asks for Cat-Tracker, gives a workday file and a task to run, or asks to check off or skip a task, move or reorder a task, add an in or out file to a task, or merge open workdays.
```

## Regole di `ct-mode`

**Requisito.** La sezione Start si salta anche quando è la workday a mandare l'agente a `ct-mode`, o quando l'utente ha già indicato il task da eseguire. L'agente passa a [`run-task`](run-task.md).

**Requisito.** La regola Numbers dice di prendere il numero da `show-tasks.py` o dalle caselle stampate dall'ultimo script. Se nel frattempo l'agente ha fatto altro lavoro, esegue di nuovo `show-tasks.py`.

**Perché.** L'utente può modificare la workday a mano mentre l'agente lavora, e i numeri cambiano.

**Requisito.** La regola Result dice di mostrare all'utente il messaggio dello script. Le [caselle numerate](script.md#caselle-numerate-dopo-una-modifica) servono all'agente, che le mostra se l'utente le chiede.

**Requisito.** La regola Directory dice di passare in `--workday` il percorso assoluto quando la shell è in un'altra cartella, per esempio nel repository del codice.

**Perché.** L'agente che lavora in più repository usa `cd` per tornare alla cartella del tracker, e `ct-mode` lo vieta.
