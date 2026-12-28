# Documentazione e test

## Documentazione

**Requisito.** Le skill e la documentazione restano in inglese, come il resto del plugin. Questi file cambiano:

| File | Che cosa riceve |
|---|---|
| `skills/run-task/SKILL.md` | La [skill nuova](run-task.md) |
| `skills/ct-mode/SKILL.md` | La [descrizione e le regole](istruzioni-agente.md#descrizione-di-ct-mode). Nella tabella dei comandi: eseguire un task, saltarlo, aggiungere un file a `in:`, mostrare le caselle numerate |
| `skills/ct-mode/references/workday-format.md` | Le [istruzioni in fondo alla workday](istruzioni-agente.md#in-fondo-alla-workday), `- [~]`, quando `in:` e `out:` sono marcatori |
| `skills/close-day/SKILL.md` | Le caselle saltate restano nel giorno chiuso |
| `docs/format.md` | Le stesse cose di `workday-format.md`, gli script nuovi, `--skip`, le caselle numerate. Nell'elenco dei segni fuori dal formato, `- [/]` prende il posto di `- [~]` |
| `docs/usage.md` | Come si esegue un task, come si salta uno step, `/ct:run-task` nella tabella dei comandi |
| `README.md` | `run-task` nell'elenco delle skill, `add-in.py` e `show-tasks.py` tra gli script senza skill, un esempio per ogni comando nuovo |
| `tests/examples/` | Le istruzioni in fondo alle workday |

**Requisito.** `docs/usage.md` consiglia una chat nuova per ogni task: la workday e i file `out:` bastano per ripartire.

**Perché.** Ogni richiesta rilegge tutto il contesto della chat. Aggiungere una riga alla workday in una chat lunga costa più volte la stessa richiesta in una chat nuova.

**Requisito.** La versione del plugin passa a `0.4.0` nei due file `plugin.json`.

## Test

**Requisito.** I test nuovi in `tests/test_plugin.py` coprono questi casi:

| Oggetto | Caso |
|---|---|
| Testo dei task | Ogni riga della [tabella](testo-dei-task.md), con una modifica alla workday e il confronto della riga riscritta |
| `add-in.py` | File aggiunto a un task con e senza `out:`, file già presente |
| `show-tasks.py` | Numeri di un albero a tre livelli, giorno chiuso |
| Caselle numerate | Ogni script con `--workday` stampa le caselle nello stato dopo la modifica |
| `check-task.py --skip` | Ogni riga della [tabella](saltato.md#comando), e un task con step fatti e aperti |
| `close-day.py` e `merge-days.py` | Ogni riga della [tabella](saltato.md#chiusura-del-giorno) |

**Requisito.** L'uso delle skill si prova con un modello, Haiku, su una directory temporanea. La workday contiene un task con `in:`, `out:` e uno step condizionale, e un secondo task con un `out:` già scritto. Il prompt contiene il percorso della workday e il blocco del task, senza nominare `ct`. La prova riesce in questo caso:

- L'agente invoca una skill di `ct` prima di iniziare il lavoro.
- L'agente legge solo i file `in:` del suo task.
- Il risultato è nel file `out:`.
- Lo step condizionale è `- [~]` e il task è `- [x]`.
