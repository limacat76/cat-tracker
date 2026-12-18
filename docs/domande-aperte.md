# Domande aperte

Una domanda per voce.

## Ancora da scegliere

1. Per `start-tracker` che copia da un altro stream, si copiano le checkbox del giorno aperto di quello stream?

2. Dopo che `find-open-days` ha suggerito il merge, lo script che lo esegue è `close-day` oppure uno script dedicato?

## Già chiuso

Stellina uguale giorno chiuso. Headline prima riga, senza commento HTML. Istruzioni per gli agenti in fondo al workday, in inglese. Setup sul modello `setup-pstack`. Marker `in:` e `out:`. Riga senza `in:` o `out:` valida. Nome del file `out:` suggerito dall'agente e passato allo script. `--context` anche come slug, altrimenti si chiede. Più gattini possibili. Merge: sposta solo le checkbox non finite e chiude i giorni vecchi con la stellina. `find-open-days` senza path usa la directory corrente. `find-open-days` suggerisce il merge. Ripresa da `future-activities` spostando il file e mettendolo in `in:`. `postpone-task` anche senza checkbox. Skill utente `setup-cat-tracker`, `find-open-days`, `close-day`, `postpone-task`, `add-task`, `start-tracker`. Runtime Python 3. Nomi `--context`, `--day` e `--to` confermati.

## Fuori da questa revisione

Non si implementa il sistema completo finché le domande ancora aperte non hanno una risposta, o finché non confermi le proposte residue così come stanno.
