# Setup dei giorni lavorativi

## Requisiti

**Requisito.** I giorni lavorativi di default sono lunedì-venerdì.

**Requisito.** Sabato e domenica valgono solo se il setup utente lo ha voluto.

**Requisito.** Le festività si ignorano.

**Requisito.** Setup iniziale, o assenza di setup, significa lunedì-venerdì.

## File di setup

**Proposta.** Il setup sta in `setup.md` nella radice del tracker.

Se il file manca, è vuoto, o il tracker è appena creato, i giorni lavorativi sono lunedì-venerdì.

Contenuto proposto, giorni elencati uno per riga, nomi italiani:

```markdown
lunedi
martedi
mercoledi
giovedi
venerdi
```

Per aggiungere il sabato, il file include anche `sabato`. Per la domenica, `domenica`.

Nomi ammessi:

- `lunedi` `martedi` `mercoledi` `giovedi` `venerdi` `sabato` `domenica`
- le stesse forme con accento, `lunedì` e così via

**Proposta.** Un nome sconosciuto fa fallire close-day con un messaggio. Il comando non indovina.

**Proposta.** Il setup non elenca festività. Un giorno di calendario che cade in un giorno lavorativo è lavorativo, anche se è festa. close-day non salta il 25 dicembre se quel giorno è un venerdì e venerdì è nel setup.

## Fuso e "oggi"

**Proposta.** "Oggi" è la data locale della macchina. close-day senza argomenti chiude la giornata di oggi. Se oggi non è un giorno lavorativo, close-day si ferma e lo dice. Non sposta task su una giornata non lavorativa, salvo un argomento esplicito. Questo punto è in [domande aperte](../domande-aperte.md).

## Prossima giornata lavorativa

**Proposta.** Dalla data chiusa, close-day avanza di un giorno di calendario alla volta finché trova un giorno presente nel setup. Venerdì con setup lunedì-venerdì porta a lunedì. Venerdì con sabato nel setup porta a sabato.

Non esiste un calendario di festività da consultare.
