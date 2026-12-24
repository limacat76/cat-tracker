# Plugin `ct`

**Requisito.** Le skill hanno il prefisso `ct:`.

## Nome

**Requisito.** Il plugin si chiama `ct` in `.claude-plugin/plugin.json`, in `.grok-plugin/plugin.json` e nella voce di `.claude-plugin/marketplace.json`.

**Perché.** Il prefisso dei comandi è il nome del plugin.

**Requisito.** La directory in `skills/` e il campo `name` di ogni skill sono il comando senza `ct:`. I comandi sono questi:

| Comando | Directory |
|---|---|
| `/ct:ct-mode` | `skills/ct-mode/` |
| `/ct:start-tracker` | `skills/start-tracker/` |
| `/ct:add-task` | `skills/add-task/` |
| `/ct:postpone-task` | `skills/postpone-task/` |
| `/ct:close-day` | `skills/close-day/` |
| `/ct:find-open-days` | `skills/find-open-days/` |
| `/ct:setup-cat-tracker` | `skills/setup-cat-tracker/` |

**Requisito.** In Grok Build il menu mostra il nome senza prefisso, per esempio `/ct-mode`, e aggiunge `ct:` solo quando il nome è ambiguo. Il `README.md` lo dice.

**Requisito.** Il nome `ct` riguarda solo il plugin. Il repository, il marketplace, il titolo "Cat-Tracker" e i file `cat-tracker-setup.md` tengono il loro nome.

**Perché.** Chi ha già scelto i giorni lavorativi non deve rifare il setup.

## Installazione e aggiornamento

**Requisito.** `marketplace.json` contiene la mappa che porta chi ha già `cat-tracker` al nome nuovo in Claude Code:

```json
"renames": {
  "cat-tracker": "ct"
}
```

**Requisito.** La versione nei due `plugin.json` diventa `0.2.0`.

**Perché.** Claude Code aggiorna un plugin installato solo quando la versione cambia.

**Requisito.** Il `README.md` riporta questi comandi di installazione:

```text
/plugin install ct --marketplace limacat76/cat-tracker
grok plugin install limacat76/cat-tracker --trust
```

Per chi aggiorna in Grok Build, il `README.md` dice di eseguire prima `grok plugin uninstall cat-tracker`. Il comando per nome dal catalogo diventa `grok plugin install ct --trust`.

**Requisito.** `docs/usage.md` usa i comandi `/ct:...` nella tabella dei comandi e aggiunge `/ct:ct-mode`.

**Requisito.** L'implementazione è verificata quando `claude plugin validate .` e `grok plugin validate .` passano, e il primo elenca le sette skill con il prefisso `ct:`.
