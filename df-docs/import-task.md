# Skill `ct:import-task`

**Requisito.** La skill `ct:import-task` legge task scritti in formato libero e li porta in uno stream di Cat-Tracker. È un importatore generico, senza riferimenti a un formato o a uno strumento particolare.

**Requisito.** L'agente interpreta i file e scrive i task con `start-tracker.py` e `add-task.py`.

**Requisito.** Ai task importati si applicano le [regole di scrittura](add-task.md#regole-di-scrittura) di `add-task`.

## Quali file legge

**Requisito.** Il comando accetta un file oppure una directory. Con una directory accetta anche un modello di nome:

```text
/ct:import-task Tickets/ "*-handoff.md"
```

**Requisito.** Con una directory senza modello, l'agente elenca i file di testo che contengono righe `- [ ]` e chiede quali importare.

**Requisito.** L'agente cerca anche nelle sottodirectory. Esclude dall'elenco e dal modello i giorni di Cat-Tracker, `future-activities.md`, `future-activities/` e le [directory saltate dalla ricerca](giorni-e-ricerca.md#ricerca-degli-stream).

**Requisito.** La prima riga del file dice se importarlo:

| Prima riga | Cosa fa l'importatore |
|---|---|
| Contiene `🐶` | Importa il file |
| Contiene `⭐` | Salta il file e lo lascia com'è |
| Non contiene nessuna delle due icone | Importa il file |

**Requisito.** `⭐` vale anche nella forma `⭐️`, come negli script.

## In quale stream scrive

**Requisito.** Con una directory, ogni cartella che contiene file importati diventa uno stream, e il giorno nasce in quella cartella. Tutti i file della cartella finiscono nello stesso giorno. Da `Tickets/JIRA-910623/2026-12-16-handoff.md` e `Tickets/JIRA-910623/2026-12-17-handoff.md` nasce un solo giorno in `Tickets/JIRA-910623/`.

**Perché.** Ogni lavoro resta separato, e il giorno sta accanto ai file che i task citano.

**Requisito.** Con un file singolo, l'agente sceglie lo stream in quest'ordine:

1. lo stream nominato nel comando
2. la cartella del file, se contiene già un giorno di Cat-Tracker
3. lo stream che l'utente indica quando l'agente glielo chiede

**Requisito.** I task vanno nel giorno aperto dello stream, anche se non è quello di oggi. Se non c'è un giorno aperto, ne nasce uno con le regole di [giorni-e-ricerca.md](giorni-e-ricerca.md#un-solo-giorno-aperto).

## Quali voci passano

**Requisito.** Passano le voci `[ ]`, con i gruppi che le contengono. Le voci `[x]` e le note restano nel file importato.

**Requisito.** Di un gruppo passano solo i figli aperti, a ogni livello. Un gruppo con tutti i figli `[x]` è finito, anche se la sua casella è `[ ]`.

**Requisito.** In un file senza checkbox, l'agente ricava i task dalle azioni ancora da fare che trova nel testo.

**Requisito.** Una voce ripetuta in più file passa una volta sola. Se è `[ ]` in un file e `[x]` in uno più recente, vale il file più recente.

**Requisito.** Il file più recente è quello con la data maggiore nel nome o nella prima riga. Senza una data conta l'ultima modifica del file.

**Requisito.** Prima di aggiungere, l'agente legge tutti i giorni dello stream, compresi quelli chiusi, e salta i task che ci sono già.

**Perché.** `add-task.py` scrive anche un task che esiste già.

**Requisito.** Due voci sono la stessa quando hanno lo stesso testo e lo stesso gruppo, senza contare maiuscole, spazi e percorsi. Se il gruppo esiste già nel giorno aperto, i figli nuovi si aggiungono sotto quel gruppo.

**Requisito.** Una domanda in attesa di risposta non diventa un task. L'agente elenca queste domande alla fine, divise per file.

## Percorsi

**Requisito.** Quando una voce cita un file da leggere, il percorso passa in `in:` ed è riscritto rispetto alla cartella dello stream. Un percorso assoluto resta com'è.

```markdown
prima: - [ ] Verificare i commit elencati in Tickets/JIRA-910623/contesto-commit.md
dopo:  - [ ] verificare i commit elencati in: `contesto-commit.md`
```

**Perché.** Cat-Tracker legge i percorsi dalla cartella dello stream. Un percorso scritto dalla radice del progetto punterebbe a un file che non esiste.

## File importati

**Requisito.** Dopo l'importazione il file riceve la stella e resta al suo posto. L'agente cambia la prima riga senza chiedere conferma:

| Prima riga | Dopo |
|---|---|
| `# JIRA-910623 — 2026-12-17 · 🐶` | `# JIRA-910623 — 2026-12-17 · ⭐` |
| `# Cose da fare` | `# Cose da fare ⭐` |

**Perché.** Una nuova importazione salta i file già lavorati. Lo storico resta, e per tornare indietro basta cambiare un'icona.

**Requisito.** Se il file comincia con un blocco di metadati fra righe `---`, la prima riga è la prima riga di testo dopo il blocco.

**Requisito.** L'agente mette la stella solo dopo aver riletto il giorno e controllato che contenga tutte le voci aperte di quel file.

**Perché.** Se l'importazione si interrompe, il file resta senza stella e si può importare di nuovo.

## Risposta finale

**Requisito.** L'agente mostra, per ogni stream, il giorno scritto, quanti task ha aggiunto e quanti ne ha saltati perché c'erano già. Poi elenca i file saltati per la stella e le domande in attesa di risposta.
