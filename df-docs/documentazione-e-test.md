# Documentazione e test

## Documentazione

**Requisito.** Le skill e la documentazione restano in inglese, come il resto del plugin. Questi file cambiano:

| File | Che cosa riceve |
|---|---|
| `skills/run-task/SKILL.md` | La [skill nuova](run-task.md) |
| `skills/ct-mode/SKILL.md` | La [descrizione e le regole](istruzioni-agente.md#descrizione-di-ct-mode). Nella tabella dei comandi: eseguire un task, riaprire una casella, aggiungere un file a `in:`, mostrare le caselle numerate |
| `skills/ct-mode/references/workday-format.md` | I [numeri](numeri.md), le [istruzioni in fondo alla workday](istruzioni-agente.md#in-fondo-alla-workday), quando `in:` e `out:` sono marcatori, gli [step saltati o bloccati](run-task.md#step-saltati-o-bloccati), il [task già spuntato](run-task.md#che-cosa-riceve) |
| `skills/add-task/SKILL.md` | `--parent` riceve il numero scritto nella riga, e `--text` contiene il testo senza il numero |
| `skills/import-task/SKILL.md` | Il confronto tra due voci ignora il numero |
| `docs/format.md` | Le stesse cose di `workday-format.md`, gli script nuovi, `--reopen`, le caselle stampate dopo una modifica |
| `docs/usage.md` | Come si esegue un task incollando la sua riga, che cosa succede a uno step saltato o bloccato, come si riapre una casella, che cosa sono i numeri, `/ct:run-task` nella tabella dei comandi |
| `README.md` | `run-task` nell'elenco delle skill, `add-in.py` e `show-tasks.py` tra gli script senza skill, un esempio per ogni comando nuovo |
| `tests/examples/` | I numeri e le istruzioni in fondo alle workday |

**Requisito.** `docs/usage.md` consiglia una chat nuova per ogni task: la workday e i file `out:` bastano per ripartire.

**Perché.** Ogni richiesta rilegge tutto il contesto della chat. Aggiungere una riga alla workday in una chat lunga costa più volte la stessa richiesta in una chat nuova.

**Requisito.** La versione del plugin passa a `0.4.0` nei due file `plugin.json`.

## Test

**Requisito.** I test nuovi in `tests/test_plugin.py` coprono questi casi:

| Oggetto | Caso |
|---|---|
| Testo dei task | Ogni riga della [tabella](testo-dei-task.md), con una modifica alla workday e il confronto della riga riscritta |
| Numeri | Workday aperta senza numeri. Workday nuova in uno stream che ha solo giorni chiusi. Righe tagliate a mano: con le sole caselle 48 e 50, `--task 50` spunta la 50, `--task 49` dà errore, un task nuovo prende il 51. "3 ippopotami da lavare" resta intero dopo un `merge-days.py` in cui il task cambia numero. Una riga copiata a mano con lo stesso numero. Ogni riga della [tabella delle righe a mano](numeri.md#modifiche-a-mano) e della [tabella degli script](numeri.md#tra-una-workday-e-laltra) |
| `add-in.py` | File aggiunto a un task con e senza `out:`, file già presente |
| `show-tasks.py` | Numeri di un albero a tre livelli, giorno chiuso con e senza numeri |
| Caselle dopo una modifica | Ogni script con `--workday` stampa le caselle nello stato dopo la modifica |
| `check-task.py --reopen` | Una casella `- [x]`, un task con step fatti, ogni riga della [tabella](script.md#check-taskpy---reopen) |

**Requisito.** L'uso delle skill si prova con un modello, Haiku, su una directory temporanea. La workday contiene un task con `in:`, `out:` e uno step condizionale, e un secondo task con un `out:` già scritto. Il prompt contiene il percorso della workday e il blocco del task, senza nominare `ct`. La prova riesce in questo caso:

- L'agente invoca una skill di `ct` prima di iniziare il lavoro.
- L'agente legge solo i file `in:` del suo task.
- Il risultato è nel file `out:`.
- Gli step fatti sono `- [x]`. Lo step condizionale resta `- [ ]`, e la risposta dice perché.

**Requisito.** La prova si ripete con il comando di un'altra skill all'inizio del prompt. È una skill minima, scritta nella directory temporanea.
