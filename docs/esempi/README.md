# Esempi

Questi alberi mostrano il layout. Non sono stream in uso.

- [JIRA-910623](JIRA-910623/). Una giornata aperta con due task semplici. Setup utente assente, quindi Monday-Friday.
- [write-chapter](write-chapter/). Una giornata con un albero a più livelli, e il risultato atteso di `close-day`.

La prima riga di ogni workday è la headline. Sotto ci sono le checkbox e, in fondo, le istruzioni per gli agenti.

I file di output nominati nelle checkbox possono non esistere ancora. Negli esempi stanno i file di input che servono a leggere il formato.

I file `dopo-close-day-*.md` in `write-chapter` sono illustrazioni. In uno stream vivo la destinazione si chiamerebbe `2026-12-21.md`, e il giorno chiuso resterebbe `2026-12-18.md`.

Il setup utente non sta dentro questi stream. Vedi [setup dei giorni](../proposte/setup-giorni.md).

Il layout degli stream segue [layout](../proposte/layout.md): giornate datate nella directory dello stream, file di input e output nella stessa directory, `future-activities.md` e `future-activities/` solo dove c'è lavoro rinviato.
