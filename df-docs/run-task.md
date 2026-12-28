# `run-task`

**Proposta.** La skill `ct:run-task` riceve una workday e il numero di un task, ed esegue quel task:

```text
/ct:run-task JIRA-910623/2026-12-28.md 9
```

**Perché.** L'utente non deve copiare il blocco del task nel prompt.

Non cambio la forma d'uso del plugin. O mi metti il numero nel file che diventa "- [ ] 48 morto che parla" o nulla. Inoltre deve accettare 

```
/poteto-mode FILE
- [ ] 48 morto che parla
```

## Che cosa riceve

**Proposta.** La skill accetta anche le forme incomplete:

| L'utente dà | Che cosa fa l'agente |
|---|---|
| Uno stream al posto della workday | Usa il giorno aperto dello stream |
| Il testo del task al posto del numero, anche come blocco incollato | Lo cerca nelle caselle di `show-tasks.py` |
| Solo la workday o lo stream | Mostra le caselle aperte e chiede quale eseguire |

**Proposta.** Il numero può indicare un task con step o un singolo step. Con un task con step l'agente esegue tutti gli step aperti, in ordine. Con uno step esegue solo quello, e legge la riga del task che lo contiene per capire il contesto.

**Proposta.** In un giorno chiuso l'agente si ferma, lo dice e nomina il giorno aperto dello stream, se esiste.

## Passi

**Proposta.** La skill `run-task` legge prima `ct-mode`, come le altre, e poi contiene questi passi:

1. Leggere `workday-format.md`, che contiene le regole su che cosa leggere e scrivere.
2. Eseguire `show-tasks.py` e trovare il task.
3. Leggere i file `in:` del task e degli step da eseguire.
4. Fare il lavoro e scrivere i risultati nei file `out:`.
5. Spuntare ogni step appena è finito e verificato. [Saltare](saltato.md#quando-si-salta) quelli condizionali che non servono.
6. Spuntare il task quando tutti i suoi step sono conclusi.
7. Riportare all'utente il risultato, i file scritti e gli step saltati o rimasti aperti.

**Proposta.** `run-task` dice che cosa leggere, dove scrivere e quando spuntare. Se il testo del task o l'utente nomina un'altra skill, come `tdd`, è quella a dire come fare il lavoro.

## Descrizione

**Proposta.** La descrizione della skill è:

```text
Runs one task of a Cat-Tracker workday: reads its input files, does the work, writes its out files, and checks it off. Use when the user gives a workday or a stream and a task to run, pastes a task from a workday, or runs /ct:run-task.
```

**Proposta.** La tabella dei comandi di `ct-mode` manda a `run-task` per eseguire un task.
