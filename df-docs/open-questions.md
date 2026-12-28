# Domande aperte

1. Serve un comando per riaprire una casella spuntata o saltata per errore, o saltata prima che la sua condizione si verificasse? Oggi si può fare solo a mano.

   **Requisito.** Sì, con `check-task.py --reopen`, che riporta `- [x]` e `- [~]` a `- [ ]`. Su un task con step riapre solo la sua casella.

Solo - [x]