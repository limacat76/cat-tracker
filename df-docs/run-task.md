# `run-task`

**Requisito.** L'utente indica il task con il file della workday e la riga incollata, anche insieme al comando di un'altra skill:

```text
/poteto-mode JIRA-910623/2026-12-28.md
- [ ] 48: morto che parla
```

**Requisito.** Le regole per eseguire il task stanno in una skill nuova, `ct:run-task`. L'agente ci arriva da `ct-mode`, a cui lo mandano le [istruzioni in fondo alla workday](istruzioni-agente.md#in-fondo-alla-workday) e la [descrizione di `ct-mode`](istruzioni-agente.md#descrizione-di-ct-mode).

**Requisito.** La skill si può anche chiamare con la workday e il [numero](numeri.md) scritto nella riga:

```text
/ct:run-task JIRA-910623/2026-12-28.md 48
```

**Requisito.** `run-task` dice che cosa leggere, dove scrivere e quando spuntare. Se il prompt o il testo del task nomina un'altra skill, come `poteto-mode` o `tdd`, è quella a dire come fare il lavoro.

## Che cosa riceve

**Requisito.** L'agente trova il task così:

| L'utente dà | Che cosa fa l'agente |
|---|---|
| Una riga con il numero, con o senza i due punti | Usa la casella con quel numero. Se il testo di quella casella è diverso, si ferma e chiede |
| Una riga senza numero, o solo il testo | Cerca il testo nelle caselle di `show-tasks.py` |
| Più righe | Esegue solo le righe incollate, nel loro ordine. Vale anche per un task incollato con una parte dei suoi step |
| Uno stream al posto della workday | Usa il giorno aperto dello stream |
| Solo la workday o lo stream | Mostra le caselle aperte e chiede quale eseguire |

**Requisito.** Il numero può indicare un task con step o un singolo step. Con un task con step l'agente esegue tutti gli step aperti, in ordine. Con uno step esegue solo quello, e legge la riga del task che lo contiene per capire il contesto.

**Requisito.** In un giorno chiuso l'agente si ferma, lo dice e nomina il giorno aperto dello stream, se esiste.

**Requisito.** Se il task indicato è già `- [x]`, l'agente non lo rifà e lo dice. Per rifarlo, l'utente chiede prima di [riaprirlo](script.md#check-taskpy---reopen). Se l'utente lo spunta mentre l'agente lavora, l'agente finisce e lo scrive nel riepilogo.

## Passi

**Requisito.** La skill `run-task` legge prima `ct-mode`, come le altre, e poi contiene questi passi:

1. Leggere `workday-format.md`, che contiene le regole su che cosa leggere e scrivere.
2. Eseguire `show-tasks.py` e trovare il task.
3. Leggere i file `in:` del task e degli step da eseguire.
4. Fare il lavoro e scrivere i risultati nei file `out:`.
5. Spuntare ogni step appena è finito e verificato. Lasciare vuoti gli step [saltati o bloccati](#step-saltati-o-bloccati).
6. Spuntare il task quando tutti i suoi step sono spuntati.
7. Riportare all'utente il risultato, i file scritti e gli step rimasti vuoti, con il motivo.

## Step saltati o bloccati

**Requisito.** Uno step saltato o bloccato resta vuoto, `- [ ]`.

**Requisito.** Uno step è saltato quando dipende da una condizione che non si è verificata, come "se una pipeline fallisce, cercare la causa". È bloccato quando adesso non si può fare, per esempio perché manca un file `in:`. In tutti e due i casi resta vuoto anche il task che lo contiene.

## Descrizione

**Requisito.** La descrizione della skill è:

```text
Runs one task of a Cat-Tracker workday: reads its input files, does the work, writes its out files, and checks it off. Use when the user gives a workday or a stream and a task to run, pastes a task from a workday, or runs /ct:run-task.
```

**Requisito.** La tabella dei comandi di `ct-mode` manda a `run-task` per eseguire un task.
