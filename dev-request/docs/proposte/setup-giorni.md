# Setup dei giorni lavorativi

## Requisiti

**Requisito.** I giorni lavorativi di default sono lunedì-venerdì.

**Requisito.** Sabato e domenica valgono solo se il setup utente lo ha voluto.

**Requisito.** Le festività si ignorano.

**Requisito.** Setup iniziale, o assenza di setup, significa lunedì-venerdì.

**Requisito.** I nomi dei giorni nel setup sono in inglese.

**Requisito.** Il setup sta sull'utente. Si copia il modello di `setup-pstack`.

## Cosa fa setup-pstack

`setup-pstack` rileva lo stato corrente, chiede conferma, poi scrive un file utente. Su Cursor scrive `~/.cursor/rules/pstack-models.mdc`. Su Claude Code scrive un foglio sotto `$CLAUDE_CONFIG_DIR` oppure `~/.claude`. Su Grok Build il foglio sta in `${GROK_HOME:-~/.grok}/pstack-models.md`. Un foglio di progetto può sostituire quello utente. Rieseguire la skill riscrive il file in modo idempotente. Se il file manca, valgono i default.

`setup-matt-pocock-skills` resta un riferimento di processo: esplora, propone, conferma, poi scrive. Non decide il path.

## Skill setup-cat-tracker

La skill `setup-cat-tracker`, in inglese:

1. Legge i giorni attivi e il file da cui arrivano. Se non c'è un file, la fonte è il default Monday-Friday.
2. Se manca, propone Monday-Friday.
3. Chiede se aggiungere Saturday e Sunday.
4. Mostra la bozza.
5. Chiede dove scrivere: setup utente, oppure override di questo progetto.
6. Scrive il file solo dopo conferma.

Il file è un Markdown corto, giorni in inglese, uno per riga:

```markdown
monday
tuesday
wednesday
thursday
friday
```

Per il sabato si aggiunge `saturday`. Per la domenica, `sunday`.

Nomi ammessi: `monday` `tuesday` `wednesday` `thursday` `friday` `saturday` `sunday`.

Se il file manca, è vuoto, o il setup non è mai stato eseguito, valgono Monday-Friday.

Un nome sconosciuto fa fallire `close-day` con un messaggio. Il comando non indovina.

Il setup non elenca festività. Un Friday resta lavorativo anche se è festa.

## Path, copiati da setup-pstack

| Harness | File utente | Override di progetto |
| --- | --- | --- |
| Grok Build e CLI `grok` | `${GROK_HOME:-~/.grok}/cat-tracker-setup.md` | `.grok/cat-tracker-setup.md` nella directory di lavoro |
| Claude Code | `${CLAUDE_CONFIG_DIR:-~/.claude}/cat-tracker-setup.md` | `.claude/cat-tracker-setup.md` nella directory di lavoro |
| Cursor, se usato | `~/.cursor/cat-tracker-setup.md` | `.cursor/cat-tracker-setup.md` nella directory di lavoro |

Se esiste l'override di progetto, quello vince. I comandi non cercano un setup dentro `<slug-contesto>/`.

`--show` stampa i giorni attivi e la fonte. La fonte è il path del file, oppure `default` se vale Monday-Friday perché manca ogni file.

Senza `--project`, lo script scrive il file utente. Se in questa directory di lavoro esiste già un override di progetto, lo script scrive comunque il file utente e avvisa che l'override vince ancora. La skill chiede dove scrivere prima di lanciare lo script.

## Fuso e oggi

"Oggi" è la data locale della macchina.

`close-day` senza `--day` chiude oggi.

`close-day` non si ferma se oggi non è un giorno lavorativo.

## Prossima giornata lavorativa

Dalla data chiusa, `close-day` avanza di un giorno di calendario alla volta finché trova un giorno presente nel setup. Friday con Monday-Friday porta a Monday. Friday con Saturday nel setup porta a Saturday.

Se si chiude un Saturday e Saturday non è lavorativo, la destinazione di default è comunque il prossimo giorno lavorativo.

Non esiste un calendario di festività da consultare.
