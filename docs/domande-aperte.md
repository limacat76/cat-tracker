# Domande aperte

Le risposte della revisione precedente sono già entrate nei requisiti e nelle proposte. Restano questi punti. Una domanda per voce.

## Ancora da scegliere

1. La stellina nella riga di stato marca il giorno chiuso?

Sì.

2. Il setup utente sta in quale path? Serve anche un override di progetto, come in pstack?

Copiamo cosa fa `setup-pstack`

3. Gli script sono in Python 3 o in Node.js?

Fai delle prove sia in questo ambito (grok build) che con `claude -p` e con `grok` (linea di comando) e dimmi cosa ti sembra meglio

4. Il parser accetta solo le righe con campi `in` e `out`?

- Conviene che i tag siano in: e out: per non confondere "put the pot plant in the pot plant pot" 
- E se mancano in: e out:

5. Se un task non ha `out`, quale nome di file usa l'agente per i risultati prima di aggiornare la riga?

Può suggerire il nome del file aggiungendolo (passa dallo script come parametro), così se ha bisogno di mettere "out: the_descent_of_the_cabbages_on_the_upslope.md" può farlo

6. `--context` accetta solo il path della directory, o anche il solo slug?

anche il solo slug può andare bene ma deve riuscire a ricavarlo altrimenti può fermarsi e chiedere, se dal contesto e dalle memorie scopre che riguarda un JIRA di progetto e che normalmente usa una directory particolare va bene, e in modalità dove non ci sono abbastanza dati si ferma e chiede

7. Il commento minimo sotto la riga di stato va bene, oppure la riga di stato basta da sola?

Non capisco: quale riga di stato?

8. Uno stream può avere più giornate col gattino insieme?

Se l'utente è disordinato o si è dimenticato sì. In tal caso la skill propone di fare un merge nel giorno corrente (o domani se oggi è già chiuso).

9. Come si riprende un'attività da `future-activities` quando l'utente lo chiede?

Si sposta fuori da future-activities il file di handoff e si inserisce la riga nel gattino con in: che si riferisce il file

10. `postpone-task` come seleziona la checkbox da rinviare?

Se è una cosa nuova (tipo un subagente scopre che  "l'elefante mangia troppo e dovremmo mettere un limite al fieno che mangia") può anche non esserci una checkbox nell'handoff originale. Al limite o l'utente la propone o l'agente lo capisce da solo. Generalmente il postpone-task è per le verifiche che scoprono "C'E' UN PROBLEMA URGENTE".

11. I nomi `cat-tracker`, `setup-cat-tracker`, `find-open-days`, `--context`, `--day` e `--to` vanno bene?

Direi di sì.

## Già chiuso, per memoria

Un tracker per stream. `- [-]` confermato. Alberi profondi già ora. `close-day` chiude oggi e non si ferma se oggi non è lavorativo. Override della destinazione sì. Le non finite spariscono dal file originale. Accodare in destinazione va bene. `close-day` può marcare `- [x]` la principale se tutti i figli sono chiusi. Se nessuno step è chiuso si sposta tutto l'albero. Weekend solo se è nel setup. Giorni del setup in inglese. L'agente barra la checkbox, tramite script. Skill sì, in inglese.

## Fuori da questa revisione

Non si implementa codice finché le domande ancora aperte non hanno una risposta, o finché non confermi le proposte residue così come stanno.
