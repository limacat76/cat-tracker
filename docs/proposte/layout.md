# Layout di directory e file

## Requisiti

**Requisito.** Il sistema si basa su directory e file.

**Requisito.** Le directory possono non essere versionate.

**Requisito.** Le directory possono stare fuori dal progetto di codice a cui si riferiscono.

**Requisito.** Uno o più file sono i file di workday.

**Requisito.** Ogni stream ha uno `<slug-contesto>`. Il contesto si passa come parametro.

**Requisito.** Ogni workday ha una headline `<slug-contesto> - <data> - <icona>`. La headline è la prima riga. In fondo al file stanno le istruzioni per gli agenti.

## Directory dello stream

La directory di lavoro è `<slug-contesto>/`.

Le giornate stanno direttamente in `<slug-contesto>/`. L'agente vede subito giornate e file dello stream.

Non si risolve la radice con una variabile d'ambiente. Non si cerca il setup risalendo le directory.

Un tracker per stream. L'utente può avere più stream, oppure uno solo enorme. Lo stream unico enorme è sconsigliato.

## Come si indica il contesto

**Requisito.** Il parametro è `--context`.

`--context` accetta il path della directory `<slug-contesto>/`, oppure il solo slug se si riesce a ricavare la directory dal contesto e dalle memorie. Se riguarda un ticket di progetto e di solito si usa una directory particolare, quello basta. Se non ci sono abbastanza dati, il comando o la skill si ferma e chiede.

La headline del workday porta già slug, data e icona. Non c'è un commento HTML sotto la headline. Le istruzioni per gli agenti stanno in fondo al file, dopo le checkbox.

## Albero proposto

```text
JIRA-910623/
  2026-12-18.md
  2026-12-21.md
  formula_che_ci_hanno_insegnato_gli_alieni.md
  bozza.md
  risultato.md
  difficolta_ad_applicare_la_formula_aliena.md
  future-activities.md
  future-activities/
    elefante-a-dieta.md
```

| Path | Ruolo |
| --- | --- |
| `<slug-contesto>/AAAA-MM-GG.md` | Un file di workday per data. La prima riga è la headline. In fondo stanno le istruzioni per gli agenti. |
| file nella stessa directory | Input e output nominati dalle checkbox. |
| `future-activities.md` | Indice del lavoro rinviato fuori da questo stream. |
| `future-activities/` | Un file di handoff per ogni attività rinviata. |

Il setup dei giorni non sta in questa directory. Vedi [setup dei giorni](setup-giorni.md).

I path nelle checkbox sono relativi a `<slug-contesto>/`. Un path assoluto è ammesso se il file sta altrove.

Il nome del file di giornata è la data `AAAA-MM-GG.md`. `close-day` usa quel nome per trovare il giorno da chiudere e il giorno di destinazione.

Le note di lettura di un giorno stanno in fondo a quel workday, in inglese, insieme alle istruzioni per gli agenti.

## Cosa non entra nella giornata

Log di sessione, risultati di un task, e stato di altri stream non stanno nel file di workday. I risultati stanno nei file di output. Le giornate chiuse restano su disco. L'agente che lavora oggi non le legge, salvo che un task le nomini.

Durante il lavoro corrente l'agente non legge `future-activities.md` né `future-activities/`.

## Più stream

Ogni `<slug-contesto>/` è indipendente. `close-day` agisce su un solo contesto. [find-open-days](find-open-days.md) può guardare più directory sotto una radice. Senza path, guarda la directory corrente.

Se uno stream ha più giornate col gattino, `find-open-days` suggerisce un merge. Vedi [close-day](close-day.md).
