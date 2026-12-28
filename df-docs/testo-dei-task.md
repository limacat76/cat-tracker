# Testo dei task

**Requisito.** In una riga di task, `in:` e `out:` sono marcatori solo se dopo c'è un percorso tra backtick. Altrimenti sono parole del testo, e il testo resta intero dopo ogni modifica.

**Perché.** Oggi il resto della frase sparisce senza errori alla prima modifica della workday. "controllare in: quale ordine vanno le MR" diventa "controllare".

**Requisito.** Un marcatore vale solo se, dopo i suoi percorsi, la riga finisce oppure continua con `out:` e i suoi percorsi. Tra i percorsi e in fondo alla riga sono ammessi spazi, virgole, punti e punti e virgola. Se dopo i percorsi ci sono altre parole, tutta la riga è testo.

**Perché.** Con il solo controllo sul backtick, ``controllare in: `a.md` quale ordine`` perde "quale ordine".

La colonna "Riga" contiene quello che segue la casella e il suo [numero](numeri.md).

| Riga | Testo | `in:` | `out:` |
|---|---|---|---|
| ``controllare in: quale ordine vanno le MR`` | tutta la riga | | |
| ``controllare in: `a.md` quale ordine`` | tutta la riga | | |
| ``leggere in:`a.md`,`quack.mp3` out: `b.md`.`` | `leggere` | `a.md`, `quack.mp3` | `b.md` |
| ``capire cosa va out: e perché in: `a.md` out: `b.md` `` | `capire cosa va out: e perché` | `a.md` | `b.md` |
| ``leggere out: `b.md` in: `a.md` `` | errore `out: must follow in:` | | |

La lettura della riga è `parse_task_body` in `scripts/cat_tracker/workday.py`.
