# Stream JIRA-910623

Lo slug di contesto è `JIRA-910623`.

La giornata aperta sta in `2026-12-18.md`. La riga di stato ha il gattino.

L'input della prima checkbox è `formula_che_ci_hanno_insegnato_gli_alieni.md`, nella stessa directory. I file `out` non sono creati. Li crea l'agente quando esegue il task.

`future-activities.md` elenca un'attività fuori dallo stream corrente. Il lavoro sulla giornata non la riprende.

`close-day --context JIRA-910623` su questa giornata, se entrambe le checkbox sono ancora aperte, sposta entrambe a `2026-12-21.md` se il 18 è Friday e il setup è Monday-Friday. Poi la riga di stato del 18 passa alla stellina, secondo la proposta ancora aperta.
