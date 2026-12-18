# Domande aperte

Le risposte della revisione precedente sono già entrate nei requisiti e nelle proposte. Restano questi punti. Una domanda per voce.

## Ancora da scegliere

1. La stellina nella riga di stato marca il giorno chiuso?

2. Il setup utente sta in quale path? Serve anche un override di progetto, come in pstack?

3. Gli script sono in Python 3 o in Node.js?

4. Il parser accetta solo le righe con campi `in` e `out`?

5. Se un task non ha `out`, quale nome di file usa l'agente per i risultati prima di aggiornare la riga?

6. `--context` accetta solo il path della directory, o anche il solo slug?

7. Il commento minimo sotto la riga di stato va bene, oppure la riga di stato basta da sola?

8. Uno stream può avere più giornate col gattino insieme?

9. Come si riprende un'attività da `future-activities` quando l'utente lo chiede?

10. `postpone-task` come seleziona la checkbox da rinviare?

11. I nomi `cat-tracker`, `setup-cat-tracker`, `find-open-days`, `--context`, `--day` e `--to` vanno bene?

## Già chiuso, per memoria

Un tracker per stream. `- [-]` confermato. Alberi profondi già ora. `close-day` chiude oggi e non si ferma se oggi non è lavorativo. Override della destinazione sì. Le non finite spariscono dal file originale. Accodare in destinazione va bene. `close-day` può marcare `- [x]` la principale se tutti i figli sono chiusi. Se nessuno step è chiuso si sposta tutto l'albero. Weekend solo se è nel setup. Giorni del setup in inglese. L'agente barra la checkbox, tramite script. Skill sì, in inglese.

## Fuori da questa revisione

Non si implementa codice finché le domande ancora aperte non hanno una risposta, o finché non confermi le proposte residue così come stanno.
