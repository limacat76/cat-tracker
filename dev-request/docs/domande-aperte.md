# Domande aperte

Una domanda per voce.

## Ancora da scegliere

Nessuna.

## Già chiuso

Stellina uguale giorno chiuso. Headline prima riga, senza commento HTML. Reminder corto in fondo al workday, in inglese, con rimando a `references/workday-format.md` nella skill solo se il file è presente. Setup sul modello `setup-pstack`. Marker `in:` e `out:`. Riga senza `in:` o `out:` valida. Nome del file `out:` suggerito dall'agente e passato allo script. `--context` anche come slug, altrimenti si chiede. Più gattini possibili. Merge: sposta solo le checkbox non finite e chiude i giorni vecchi con la stellina. `find-open-days` senza path usa la directory corrente. `find-open-days` suggerisce il merge. Dopo il sì, `merge-days` esegue il merge. Ripresa da `future-activities` spostando il file e mettendolo in `in:`. `postpone-task` anche senza checkbox. Skill utente `setup-cat-tracker`, `find-open-days`, `close-day`, `postpone-task`, `add-task`, `start-tracker`. `start-tracker` è scaffolding: un solo giorno, copia degli step di intento da tutte le giornate dello stream di origine, file non copiati. Progressive disclosure come requisito. Runtime Python 3. Nomi `--context`, `--day` e `--to` confermati. Reminder finale riprovato con Haiku, file di formato assente e presente.

## Fuori da questa revisione

Non si implementa il sistema completo finché non confermi le proposte residue così come stanno.
