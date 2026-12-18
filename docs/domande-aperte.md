# Domande aperte

Queste domande bloccano l'implementazione se restano aperte. Per ciascuna c'è la proposta già scritta nei documenti di design. Serve la tua scelta.

## Path e nomi

1. Confermi `setup.md`, `giornate/AAAA-MM-GG.md` e `file/` come layout? Oppure preferisci altri nomi, o giornate sparse con un indice?

Ricontrolla FEDDBACK.md

2. Un tracker per progetto di codice, o un tracker unico per tutto il lavoro?

Un tracker per stream. L'utente poi ha la facoltà di avere diversi tracker per diverse attività oppure un tracker solo enorme (sconsigliato).

3. Come deve un agente trovare la radice se non c'è `CAT_TRACKER`? La proposta cerca `setup.md` e `giornate/` dalla directory corrente in su.

Ricontrolla FEDDBACK.md

## Formato del workday

4. Il file di giornata deve contenere solo checkbox, senza titolo e senza data in testa? La data nel nome del file basta?

Ricontrolla FEDDBACK.md

5. Confermi `- [-]` come trattino al posto della X?

Confermo [-]

6. Serve un solo livello di sottoattività, o alberi più profondi già nella prima versione?

Mettiamo già alberi più profondi.

## Input e output

7. Il parser deve accettare solo la forma con `in` e `out`, o anche la riga libera del tuo esempio?

Ricontrolla FEEDBACK.md

8. Se un task non nomina un file `out`, l'agente può chiudere la checkbox senza scrivere un esito da nessuna parte?

Suggerisci all'agente di mettere i risultati e di modificare l'attività con out

9. I path relativi partono dalla radice del tracker, o dalla directory del file di giornata?

Ricontrolla FEEDBACK.md

## close-day

10 a. Senza argomenti, close-day chiude oggi?

Sì. 
Per favore, una domanda per riga.

10 b. Se oggi non è lavorativo, si ferma?

Perché dovrebbe fermarsi?

11. La destinazione di default è sempre la prossima giornata lavorativa? `--verso` serve, o la destinazione deve restare solo quella?

Mi piace l'override, però proponi la keyword in inglese.

12. Le checkbox non finite sul giorno chiuso spariscono da quel file, come nello spostamento proposto? Oppure restano visibili anche lì?

Spariscono dal file originale.

13. Se la giornata di destinazione ha già delle checkbox, le nuove vanno in coda?

In teoria non dovrebbe accadere ma come default è carino.

## Albero in chiusura

14. Se tutti gli step figli sono chiusi e la principale è ancora `- [ ]`, close-day può marcare la principale `- [x]`?

Sì.

15. Se nessuno step è chiuso, l'intero albero si sposta e sul giorno chiuso non resta il trattino? Oppure il trattino resta anche allora?

Se nessuno step è chiuso è una buona cosa spostare tutta l'alberatura, sì, buona idea.

16. Sul giorno chiuso, gli step non finiti spariscono da sotto la principale, come proposto, perché vengono spostati?

Esatto.

## Setup e calendario

17. I nomi dei giorni in `setup.md` vanno bene in italiano, senza festività e senza fuso scritto nel file?

No, in inglese, e forse è meglio rivedere la regola.

18. Il sabato e la domenica si accendono solo aggiungendoli al setup, come proposto?

Esatto.

## Uso dentro Grok Build e Claude Code

19. Nella prima versione basta il comando `close-day`, o serve anche una skill che dica all'agente come leggere una giornata e come eseguire un task senza inquinare il file?

Fai una ricerca su pstack e su mattpopcock-skills

20. L'agente, finito un task, barra la checkbox da solo? La proposta dice di sì, e di non scrivere altro sul workday.

Sì.

## Fuori da questa revisione

Non si implementa codice finché queste domande non hanno una risposta, o finché non confermi le proposte così come stanno.
