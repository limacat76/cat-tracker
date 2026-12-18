# Esempi

Questi alberi mostrano il layout. Non sono stream in uso.

- [JIRA-910623](JIRA-910623/). Una giornata aperta con due task semplici. Setup utente assente, quindi Monday-Friday. L'input della prima checkbox è `formula_che_ci_hanno_insegnato_gli_alieni.md`. I file `out:` non sono creati. `future-activities.md` elenca un'attività fuori da questo stream. Se entrambe le checkbox sono ancora aperte, `close-day --context JIRA-910623` le sposta a `2026-12-21.md` quando il 18 è Friday e il setup è Monday-Friday.
- [write-chapter](write-chapter/). Una giornata con un albero a più livelli, e il risultato atteso di `close-day`. `2026-12-18.md` è lo stato prima della chiusura. `dopo-close-day-2026-12-18.md` mostra il giorno chiuso, con `- [-]` sulla principale. `dopo-close-day-2026-12-21.md` mostra la destinazione, ancora col gattino, con i soli step aperti.

La prima riga di ogni workday è la headline. Sotto ci sono le checkbox e, in fondo, un reminder corto per gli agenti. Il testo del reminder è stato riprovato con Haiku.

I file di output nominati nelle checkbox possono non esistere ancora. Negli esempi stanno i file di input che servono a leggere il formato.

I file `dopo-close-day-*.md` in `write-chapter` sono illustrazioni. In uno stream vivo la destinazione si chiamerebbe `2026-12-21.md`, e il giorno chiuso resterebbe `2026-12-18.md`.

Il setup utente non sta dentro questi stream. Vedi [setup dei giorni](../proposte/setup-giorni.md).

Il layout degli stream segue [layout](../proposte/layout.md): giornate datate nella directory dello stream, file di input e output nella stessa directory, `future-activities.md` e `future-activities/` solo dove c'è lavoro rinviato.
