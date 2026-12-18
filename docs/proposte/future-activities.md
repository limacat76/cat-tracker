# Attività future

## Requisiti

**Requisito.** Il lavoro che non entra nello stream corrente va in `future-activities.md`, che referenzia file in `<slug-contesto>/future-activities/`.

**Requisito.** Nel lavoro corrente l'agente non torna su `future-activities`.

**Requisito.** Esiste il comando `postpone-task`, che scrive il contesto dell'attività futura.

## Ispirazione

**Feedback accettato.** `postpone-task` si ispira alla skill `handoff` di Matt Pocock.

Quella skill scrive un documento perché un altro agente riprenda il lavoro. Non duplica ciò che sta già in altri file. Li cita per path. Mette data e ora. Indica le skill suggerite. Toglie segreti.

Qui il destinatario non è una sessione temporanea. È lo stesso stream, in un momento successivo, fuori dalla giornata corrente.

## File

**Proposta.** `<slug-contesto>/future-activities.md` è l'indice.

```markdown
# Future activities

Do not resume these during current work.

- [ ] rivedere il setup dei weekend. see `future-activities/rivedere-il-setup-dei-weekend.md`
```

**Proposta.** Ogni voce punta a un file in `future-activities/`. Quel file tiene il contesto, come un handoff corto:

- data e ora in cui l'attività è stata rinviata
- perché non entra nello stream corrente
- path già esistenti da non copiare
- skill suggerite, se servono
- cosa fare quando qualcuno riprende il lavoro, fuori dalla giornata corrente

**Proposta.** I file in `future-activities/` non sono workday. Non hanno la riga di stato con il gattino.

## Comando postpone-task

**Proposta.**

```text
postpone-task --context JIRA-910623 --from 2026-12-18 --task 2
```

`--context` è lo stream.

`--from` è la giornata da cui togliere il task, se il task sta in un workday.

`--task` è l'indice della checkbox, oppure un selettore stabile da definire.

Lo script:

1. Scrive o aggiorna il file in `future-activities/`.
2. Aggiunge la voce in `future-activities.md`.
3. Toglie la checkbox dal workday, se il task era lì.

**Proposta.** L'agente non modifica a mano `future-activities.md`. Passa da `postpone-task`.

## Regola per gli agenti

Durante il lavoro sulla giornata corrente, l'agente non apre `future-activities.md` e non apre `future-activities/`. Non riporta quelle voci nel workday. Non le esegue.

Si torna su `future-activities` solo se l'utente chiede di riprendere un'attività rinviata. Come si riprende, e se `close-day` deve ignorare del tutto quella directory, resta una [domanda aperta](../domande-aperte.md).
