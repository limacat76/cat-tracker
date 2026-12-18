# Le skill eseguono gli script dalla directory sbagliata

Data: 2026-12-18. Versione provata: `0068f40`. Harness: Claude Code.
Linea di comando:  `claude --plugin-dir /Users/cat/GrokBuild/Cat-Tracker-Skills-feature-001-plugin`
Pwd: `/Users/cat/Singularities/Wondercat`

## Problema

Ogni `SKILL.md` dice di eseguire gli script "from this skill directory". Gli script però usano la directory corrente come directory di lavoro dell'utente. Seguendo le istruzioni alla lettera, la directory corrente è quella della skill, dentro il plugin.

Conseguenze:

- `close-day` e `merge-days` ignorano l'override di progetto e spostano i task nel giorno sbagliato, senza errori.
- `find-open-days` senza path non trova nulla, senza errori.
- `setup-cat-tracker --project` e `start-tracker` con uno slug scrivono dentro il plugin.

Il setup utente funziona da qualsiasi directory.

## Come è emerso

In `/Users/cat/Singularities/Wondercat` ho eseguito `setup-cat-tracker` scegliendo sabato, domenica e override di progetto. Ho lanciato la scrittura da Wondercat e non dalla directory della skill, perché altrimenti il file sarebbe finito nel plugin. Poi ho letto il setup con `--show`:

| Directory corrente | Giorni letti |
| --- | --- |
| Wondercat | da monday a sunday |
| `skills/close-day` | da monday a friday |

## Prove

Eseguite su una copia temporanea di `skills/` e `scripts/`, con home vuota. Nei casi con setup, l'override di progetto contiene tutti e sette i giorni. Il 2026-12-18 è un Friday. `--context` è un path assoluto, salvo dove è indicato uno slug.

| Comando | Dalla directory della skill | Dalla directory del progetto |
| --- | --- | --- |
| `close-day --day 2026-12-18` | sposta a `2026-12-21`, exit 0 | sposta a `2026-12-19`, exit 0 |
| `close-day --day 2026-12-18 --to 2026-12-19` | `2026-12-19 is not a working day`, exit 1 | non provato |
| `merge-days`, con 16 e 17 aperti e 18 chiuso | sposta a `2026-12-21`, exit 0 | sposta a `2026-12-19`, exit 0 |
| `find-open-days` senza path, con 16 e 17 aperti | nessun output, exit 0 | `demo 2026-12-16 2026-12-17`, exit 0 |
| `close-day --context demo` (slug) | `cannot resolve --context 'demo'`, exit 1 | non provato con questo comando |
| `setup-cat-tracker --project` | scrive in `skills/setup-cat-tracker/.claude/` | scrive in `.claude/` del progetto |
| `start-tracker --context newslug` | crea `skills/start-tracker/newslug/` | con lo slug `demo`, crea `demo/` nel progetto |

I casi più gravi sono quelli con exit 0: né l'utente né l'agente vedono che qualcosa è andato storto.

## Riprodurre

Usare una copia del plugin. `PLUGIN` è il path assoluto della copia, `PROGETTO` quello di una directory vuota.

```sh
cd "$PROGETTO"
python3 "$PLUGIN/scripts/setup-cat-tracker" --saturday --sunday --project --harness claude
python3 "$PLUGIN/scripts/start-tracker" --context demo --day 2026-12-18 --text "open task"

cd "$PLUGIN/skills/close-day"
python3 ../../scripts/close-day --context "$PROGETTO/demo" --day 2026-12-18
```

Atteso: `closed 2026-12-18 -> 2026-12-19`. Ottenuto: `closed 2026-12-18 -> 2026-12-21`.

## Causa

La directory corrente ha due ruoli incompatibili:

1. Nelle skill serve a risolvere il path relativo `../../scripts/...`.
2. Negli script è la directory di lavoro dell'utente. `load_working_days` e `setup_write_path` (`scripts/cat_tracker/setup.py`), `resolve_context` (`scripts/cat_tracker/context.py`), `find_open_days` e `start_tracker` (`scripts/cat_tracker/ops.py`) partono da `Path.cwd()`.

Gli script rispettano il design: `setup-giorni.md` mette l'override "nella directory di lavoro" e `find-open-days.md` usa la directory corrente. Il conflitto nasce dalle istruzioni nelle skill.

`tests/test_plugin.py` non copre il caso: nessun test usa `--project`, e il test sul sabato usa il setup utente.

## Proposte

**A. Cambiare le istruzioni nelle skill (consigliata).** Lo script si chiama con il path assoluto, ricavato dalla directory della skill, restando nella directory di lavoro dell'utente. Risolve tutti i casi sopra e non cambia gli script. Dipende dal fatto che l'agente segua l'istruzione.

**B. Aggiungere agli script un'opzione per la directory del progetto**, per esempio `--project-dir`. La directory diventa esplicita, ma le skill devono comunque cambiare per passarla, e c'è un parametro in più.

**C. Cercare l'override partendo da `--context`.** Corregge `close-day` e `merge-days`, ma non gli altri comandi. Inoltre gli stream possono stare fuori dal progetto, quindi la ricerca può non trovare l'override.

Con qualsiasi scelta conviene aggiungere un test che scriva un override con `--project` e verifichi la destinazione di `close-day`. Un test sugli script non verifica però le istruzioni delle skill: per quelle serve una prova con un agente.

## Soluzione provvisoria

Eseguire gli script dalla directory del progetto, con il loro path assoluto. In alternativa, usare il setup utente, che però vale per tutti i progetti senza override.

## Stato

I file `SKILL.md`, gli script e i test non sono stati modificati.
