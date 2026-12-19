# Domande aperte

Una domanda per voce.

## Ancora da scegliere

Nessuna.

## Già chiuso

Stellina uguale giorno chiuso. Headline prima riga, senza commento HTML. Reminder corto in fondo al workday, in inglese, con rimando a `references/workday-format.md` nella skill solo se il file è presente. Setup sul modello `setup-pstack`. `--show` stampa i giorni e la fonte, file o `default`. La skill chiede se scrivere il setup utente o l'override di progetto. Se si scrive il file utente mentre vince un override di progetto, lo script avvisa. Marker `in:` e `out:`. Riga senza `in:` o `out:` valida. Nome del file `out:` suggerito dall'agente e passato allo script. `--context` anche come slug, altrimenti si chiede. Più gattini possibili. Merge: sposta solo le checkbox non finite e chiude i giorni vecchi con la stellina. `find-open-days` senza path usa la directory corrente. `find-open-days` suggerisce il merge. Dopo il sì, `merge-days` esegue il merge. Ripresa da `future-activities` spostando il file e mettendolo in `in:`. `postpone-task` anche senza checkbox. Skill utente `setup-cat-tracker`, `find-open-days`, `close-day`, `postpone-task`, `add-task`, `start-tracker`. `start-tracker` è scaffolding: un solo giorno, copia degli step di intento da tutte le giornate dello stream di origine, file non copiati. Progressive disclosure come requisito. Runtime Python 3. Nomi `--context`, `--day` e `--to` confermati. Reminder finale riprovato con Haiku, file di formato assente e presente. Niente ordinamento automatico per file o per stato. Senza posizione, `add-task` resta in coda. `add-task --at <n>` inserisce in posizione 1-based tra i fratelli. `move-task` sposta un task già scritto, con `--task` 1-based in ordine di file e con `--at` e `--parent` come `add-task`. Non è una skill utente. L'agente chiama `move-task` invece di lasciare lo spostamento all'utente. L'utente può barrare, aggiungere o riordinare a mano. L'agente passa dagli script. Se l'utente barra a mano il lavoro in corso, l'agente annota nel report finale e non chiede. Il reminder `Change this file only through the tracker scripts.` resta così. Un giorno aperto senza checkbox dopo `postpone-task` è ammesso. `find-open-days` non lo segnala in modo diverso: il gattino è il discriminante.

## Fuori da questa revisione

Niente in questa revisione.
