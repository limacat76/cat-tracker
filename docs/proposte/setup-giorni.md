# Setup dei giorni lavorativi

## Requisiti

**Requisito.** I giorni lavorativi di default sono lunedì-venerdì.

**Requisito.** Sabato e domenica valgono solo se il setup utente lo ha voluto.

**Requisito.** Le festività si ignorano.

**Requisito.** Setup iniziale, o assenza di setup, significa lunedì-venerdì.

## Perché la proposta precedente non basta

**Feedback accettato.** Il setup sta sull'utente, non dentro ogni `<slug-contesto>/`. Un `setup.md` in ogni stream contrasta con directory piccole ed effimere.

**Feedback accettato.** I nomi dei giorni sono in inglese.

**Feedback accettato.** Sabato e domenica si accendono solo se il setup li include.

Hai chiesto di rivedere il setup guardando due skill.

## Cosa fanno le skill citate

`setup-matt-pocock-skills` è una skill a prompt, non uno script deterministico. Esplora il repo, presenta ciò che ha trovato, fa confermare, poi scrive file di configurazione. Una sezione, una domanda. Ogni domanda parte dalla risposta consigliata. Alla fine mostra una bozza e lascia correggere prima di scrivere.

`setup-pstack` rileva lo stato corrente, chiede conferma, poi scrive un foglio di override. Su Cursor scrive `~/.cursor/rules/pstack-models.mdc`, regola utente sempre applicata. Su Claude Code scrive un foglio utente sotto la config, e un foglio di progetto può sostituirlo. Rieseguire la skill riscrive il foglio in modo idempotente.

Nessuna delle due skill gestisce giorni lavorativi. Il modello utile è il processo: setup utente, conferma, file unico, default se il file manca.

## Proposta di setup

**Proposta.** Esiste una skill `setup-cat-tracker`, in inglese, sullo stesso processo:

1. Legge il setup utente se esiste.
2. Se manca, propone Monday-Friday.
3. Chiede se aggiungere Saturday e Sunday.
4. Mostra la bozza.
5. Scrive il file solo dopo conferma.

**Proposta.** Il file utente è un Markdown corto, giorni in inglese, uno per riga:

```markdown
monday
tuesday
wednesday
thursday
friday
```

Per il sabato si aggiunge `saturday`. Per la domenica, `sunday`.

Nomi ammessi: `monday` `tuesday` `wednesday` `thursday` `friday` `saturday` `sunday`.

**Proposta.** Se il file manca, è vuoto, o il setup non è mai stato eseguito, valgono Monday-Friday.

**Proposta.** Un nome sconosciuto fa fallire `close-day` con un messaggio. Il comando non indovina.

**Proposta.** Il setup non elenca festività. Un Friday resta lavorativo anche se è festa.

**Proposta.** Il path del file utente, e se serve anche un override di progetto, restano una [domanda aperta](../domande-aperte.md). Fino ad allora, i comandi leggono il file utente e non cercano `setup.md` dentro `<slug-contesto>/`.

## Fuso e oggi

**Proposta.** "Oggi" è la data locale della macchina.

**Feedback accettato.** `close-day` senza argomenti chiude oggi.

**Feedback accettato.** `close-day` non si ferma se oggi non è un giorno lavorativo.

## Prossima giornata lavorativa

**Proposta.** Dalla data chiusa, `close-day` avanza di un giorno di calendario alla volta finché trova un giorno presente nel setup. Friday con Monday-Friday porta a Monday. Friday con Saturday nel setup porta a Saturday.

Se si chiude un Saturday e Saturday non è lavorativo, la destinazione di default è comunque il prossimo giorno lavorativo, Monday se il setup è Monday-Friday.

Non esiste un calendario di festività da consultare.
