# `add-task`

**Requisito.** I task si aggiungono quando l'utente lo chiede, con la skill `add-task`. Sono cose da fare ora, oppure [promemoria](#promemoria).

## Regole di scrittura

**Requisito.** La skill `add-task` contiene queste quattro regole:

| Caso | Come si scrive |
|---|---|
| Più azioni in una richiesta | Un task per azione |
| Una condizione, come "dopo l'arrivo della merge request" | Un task, con le azioni che dipendono da lei come step |
| Il task di un plan | La skill da usare e il numero del task nel testo, il plan in `in:` |
| Un testo che sta altrove, come un commento, un messaggio o una pagina | Il suo id o il suo link |

```markdown
- [ ] after the merge request lands
  - [ ] run task 11 of the plan with the tdd skill in: `plan.md`
  - [ ] answer comment 1852697
```

**Perché.** Un messaggio lungo su una riga sola non si può spuntare a metà.

## Promemoria

**Requisito.** Un promemoria con una data, come "lunedì ricordami di chiamare Gertie", è un task in fondo alla lista, con la data fra parentesi alla fine del testo:

```markdown
- [ ] wash the hippo
- [ ] call Gertie (2027-01-04)
```

**Requisito.** L'agente aggiunge i task nuovi sopra i promemoria con `--at`, e non esegue un promemoria prima della sua data.

**Requisito.** Un promemoria è sempre un task di primo livello. L'agente trasforma "lunedì" nella data completa.

**Requisito.** La regola sulla data sta in `ct-mode` e in `workday-format.md`, perché vale per chiunque esegua un task. La posizione sta nella skill `add-task`.

## Task già finiti

**Requisito.** `add-task.py` accetta `--done` dopo un `--text` e scrive quel task come `- [x]`:

```text
python3 <scripts>/add-task.py --workday JIRA-910623/2026-12-28.md --text "wash the hippo" --done --text "walk the goldfish"
```

```markdown
- [x] wash the hippo
- [ ] walk the goldfish
```

**Perché.** Registra un lavoro già fatto con una sola chiamata, senza rileggere i numeri per spuntarlo.

**Requisito.** `--done` vale solo per il `--text` che lo precede, come `--in` e `--out`. Senza un `--text` prima, lo script esce con un errore. Anche `start-tracker.py` lo accetta, perché legge i task con lo stesso codice.

## Giorno chiuso

**Requisito.** `add-task.py` rifiuta di scrivere in un giorno `⭐️`. Esce con un errore e lascia il file com'è.

**Perché.** Un task aperto in un giorno chiuso non compare fra i giorni aperti.

**Requisito.** L'errore nomina il giorno aperto dello stream, se esiste:

```text
JIRA-910623/2026-12-28.md is closed; the open day is 2026-12-29
```

**Requisito.** L'agente scrive il task nel giorno aperto dello stream. Se manca, lo crea con le regole di [giorni-e-ricerca.md](giorni-e-ricerca.md#un-solo-giorno-aperto).
