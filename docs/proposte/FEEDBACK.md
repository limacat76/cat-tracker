# esempi

Non mi piacciono i file LEGGIMI.md negli esempi.

[text](../esempi/JIRA-910623/LEGGIMI.md)
[text](../esempi/write-chapter/LEGGIMI.md)

Meglio metterlo al fondo dei giorni con la data e come testo in inglese. Ricontrolla che gli esempi seguano [text](layout.md).

# [text](../esempi/README.md)

`La prima riga di ogni workday è la headline. Non c'è altro sotto, oltre alle checkbox.`

Direi "Oltre alle checkbox e alle istruzioni per gli agenti." Aggiorna anche [formato-workday](formato-workday.md) con questa regola e l'esempio (in inglese).

# [text](skill-and-scripts.md)

Rileggendo `cat-tracker` mi sembra un po' troppo vago. Tecnicamente un agente a cui passo direttamente il file `2026-12-18.md` col task specifico dovrebbe ricavare dalle regole al fondo (vedi le istruzioni per agenti sopra) il fatto che sia stato invocato per quell'esecuzione e il dover usare le skill associate.

Le skill utente dovrebbero esssere

/setup-cat-tracker
/find-open-days (che suggerisce il merge per + gattini in aggiunta alla find)
/close-day
/postpone-task

Poi direi

/add-task per aggiungere uno o più task a un tracker
/start-tracker per creare un tracker alla giornata di oggi con uno o più task di esempio (tipo /start-traker lavoriamo sul task JIRA-123 copia da JIRA-122 le attività di esempio)

Runtime: 
Cosa usano matt pocock e pstack?

