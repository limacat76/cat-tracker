# Domande aperte

Queste domande bloccano l'implementazione se restano aperte. Per ciascuna c'è la proposta già scritta nei documenti di design. Serve la tua scelta.

## Path e nomi

1. Confermi `setup.md`, `giornate/AAAA-MM-GG.md` e `file/` come layout? Oppure preferisci altri nomi, o giornate sparse con un indice?
2. Un tracker per progetto di codice, o un tracker unico per tutto il lavoro?
3. Come deve un agente trovare la radice se non c'è `CAT_TRACKER`? La proposta cerca `setup.md` e `giornate/` dalla directory corrente in su.

## Formato del workday

4. Il file di giornata deve contenere solo checkbox, senza titolo e senza data in testa? La data nel nome del file basta?
5. Confermi `- [-]` come trattino al posto della X?
6. Serve un solo livello di sottoattività, o alberi più profondi già nella prima versione?

## Input e output

7. Il parser deve accettare solo la forma con `in` e `out`, o anche la riga libera del tuo esempio?
8. Se un task non nomina un file `out`, l'agente può chiudere la checkbox senza scrivere un esito da nessuna parte?
9. I path relativi partono dalla radice del tracker, o dalla directory del file di giornata?

## close-day

10. Senza argomenti, close-day chiude oggi? Se oggi non è lavorativo, si ferma?
11. La destinazione di default è sempre la prossima giornata lavorativa? `--verso` serve, o la destinazione deve restare solo quella?
12. Le checkbox non finite sul giorno chiuso spariscono da quel file, come nello spostamento proposto? Oppure restano visibili anche lì?
13. Se la giornata di destinazione ha già delle checkbox, le nuove vanno in coda?

## Albero in chiusura

14. Se tutti gli step figli sono chiusi e la principale è ancora `- [ ]`, close-day può marcare la principale `- [x]`?
15. Se nessuno step è chiuso, l'intero albero si sposta e sul giorno chiuso non resta il trattino? Oppure il trattino resta anche allora?
16. Sul giorno chiuso, gli step non finiti spariscono da sotto la principale, come proposto, perché vengono spostati?

## Setup e calendario

17. I nomi dei giorni in `setup.md` vanno bene in italiano, senza festività e senza fuso scritto nel file?
18. Il sabato e la domenica si accendono solo aggiungendoli al setup, come proposto?

## Uso dentro Grok Build e Claude Code

19. Nella prima versione basta il comando `close-day`, o serve anche una skill che dica all'agente come leggere una giornata e come eseguire un task senza inquinare il file?
20. L'agente, finito un task, barra la checkbox da solo? La proposta dice di sì, e di non scrivere altro sul workday.

## Fuori da questa revisione

Non si implementa codice finché queste domande non hanno una risposta, o finché non confermi le proposte così come stanno.
