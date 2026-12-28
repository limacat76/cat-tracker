# Documentazione e test

## Documentazione

**Requisito.** La documentazione e le skill presentano `import-task` come un importatore generico. Non nominano le skill o gli strumenti che hanno prodotto i file, e gli esempi usano `JIRA-910623`.

**Requisito.** Il plugin `ct` non dipende da altri plugin e non li nomina.

**Requisito.** Le skill e la documentazione restano in inglese, come il resto del plugin. Questi file cambiano:

| File | Cosa riceve |
|---|---|
| `skills/import-task/SKILL.md` | La skill nuova. La prima riga rimanda a `ct-mode`, come nelle altre |
| `skills/add-task/SKILL.md` | Le regole di scrittura, i promemoria, `--done`, cosa fare con un giorno chiuso o mancante |
| `skills/ct-mode/SKILL.md` | La riga di `import-task` e quella di `--done` nella tabella dei comandi, la regola sulla data dei promemoria |
| `skills/ct-mode/references/workday-format.md` | La forma di un promemoria |
| `skills/start-tracker/SKILL.md` | Il rifiuto di un secondo giorno aperto, il giorno scelto senza `--day` |
| `skills/close-day/SKILL.md` | La destinazione di una chiusura in ritardo |
| `README.md` | `import-task` nell'elenco delle skill, un esempio con `--done` |
| `docs/usage.md` | Come si importa un file, come si scrive un promemoria, la chiusura in ritardo |
| `docs/format.md` | La forma di un promemoria, `--done` |

**Requisito.** La versione del plugin passa da `0.2.0` a `0.3.0` nei due file `plugin.json`.

## Test

**Requisito.** Gli script leggono la data di oggi dalla variabile d'ambiente `CAT_TRACKER_TODAY`, se esiste, nella forma `YYYY-MM-DD`. La usano solo i test e `verify-examples.py`.

**Perché.** I test chiudono il 2026-12-18 e aspettano i task il 2026-12-21. Con la regola sulla [chiusura in ritardo](giorni-e-ricerca.md#chiusura-in-ritardo) il risultato dipende dalla data di oggi.

**Requisito.** `test_find_open_days_and_merge` scrive a mano il secondo giorno aperto, perché `start-tracker.py` lo [rifiuta](giorni-e-ricerca.md#un-solo-giorno-aperto).

**Requisito.** I test nuovi coprono questi casi:

| Script | Caso |
|---|---|
| `add-task.py` | `--done` su uno solo di due `--text`, `--done` senza `--text`, rifiuto su un giorno `⭐️` con il file invariato |
| `start-tracker.py` | Rifiuto con un giorno aperto, giorno scelto quando oggi è chiuso |
| `close-day.py` | Le tre righe della tabella sulla chiusura in ritardo, e oggi già chiuso |
| `find-open-days.py` e `--context` | Stream dentro `.claude/` e `node_modules` ignorati, ricerca che parte da una directory nascosta |

**Requisito.** La skill `import-task` si prova con un modello su una directory temporanea che contiene due file `🐶` con una voce in comune, un file `⭐` e un file senza icona. Una seconda importazione non aggiunge nessun task.
